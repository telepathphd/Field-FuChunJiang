# -*- coding: utf-8 -*-
"""P46 从 20 s DCS 历史出「现场负荷带」表，供机理模型标定/对拍用。

输入：kb/registry/dcs_hist_20s.csv.gz（SRC-172，17 天，2026-11-10~11-26）
产出：
  kb/registry/dcs_load_bands.csv    每 10 t/h 负荷带的中位数（主汽/给水/床温/风量/风比/α/排烟/风室…）
  kb/registry/dcs_steady_points.csv 稳态代表点（20 min 窗内负荷波动 < 2 t/h，按负荷带挑一个）

口径：
- 只取 3# 炉在运时段（主汽流量 > 60 t/h）；1# 停（主汽流量恒 10.16），2# 无本体点。
- 一二次风比用 B03_PAF_FT_PV（左右热风量之和，km3/h）/ ( + B03_SAF_FT_PV3/1000 )。
  **二次风总风量在 80000 m3/h 封顶**（见 SRC-172 的 unit_anomaly），做风比时剔除封顶样本，
  否则高负荷段的风比会被系统性拉高。
- α 由氧量反算：α = 21/(21-O2)，O2 取自 B03_BOC_AS_PV（处理后氧量）。
- 排烟温度取 B03_SET_AS_PV1；注意它比 DCS 画面 stage7 低 25~30 K，差值是低省（待核 Q-3#-01）。
"""
from __future__ import annotations

import csv
import os

import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, "kb", "registry")
SERIES = os.path.join(REG, "dcs_hist_20s.csv.gz")
BANDS = os.path.join(REG, "dcs_load_bands.csv")
STEADY = os.path.join(REG, "dcs_steady_points.csv")

TAGS = {
    "load": "B03_MSF_AS_PV1", "pa": "B03_PAF_FT_PV", "sa": "B03_SAF_FT_PV3",
    "o2": "B03_BOC_AS_PV", "bed": "B03_BBT_AS_PV", "st": "B03_MST_AS_PV1",
    "sp": "B03_MSP_AS_PV1", "drum_p": "B03_DPE_AS_PV", "drum_lvl": "B03_DWL_AS_PV",
    "fwT": "B03_FWT_AS_PV1", "fw": "B03_FWF_AS_PV1", "coal": "B03_CF_AS_PV",
    "exh": "B03_SET_AS_PV1", "wind": "B03_SCM_PT_PV", "bfdp": "B03_SCM_DPT_PV",
    "bfp": "B03_BFP_AS_PV", "sa1": "B03_SAF_FT_PV1", "sa2": "B03_SAF_FT_PV2",
}
BIN_EDGES = [60, 100, 110, 120, 130, 140, 150, 160]
BIN_LABELS = ["60-100", "100-110", "110-120", "120-130", "130-140", "140-150", "150-160"]


def main():
    A = pd.read_csv(SERIES, index_col=0, parse_dates=True)
    d = pd.DataFrame({k: A[v] for k, v in TAGS.items() if v in A.columns}).dropna(subset=["load"])
    d = d[d["load"] > 60].copy()
    d["sa_km3"] = d["sa"] / 1000.0
    d["pa_share"] = d["pa"] / (d["pa"] + d["sa_km3"])
    d["alpha"] = 21.0 / (21.0 - d["o2"].clip(upper=15))
    d["sa_capped"] = d["sa"] >= 79999.0
    # 风比只在未封顶样本上统计
    d["pa_share_ok"] = d["pa_share"].where(~d["sa_capped"])

    band = pd.cut(d["load"], bins=BIN_EDGES, labels=BIN_LABELS, right=False)
    cols = ["load", "pa", "sa_km3", "pa_share_ok", "o2", "alpha", "bed", "st", "sp", "drum_p",
            "drum_lvl", "fwT", "fw", "coal", "exh", "wind", "bfdp", "bfp"]
    g = d.groupby(band, observed=True)
    rows = []
    for label, df in g:
        r = {"band": str(label), "n_20s": len(df),
             "sa_capped_pct": round(100 * df["sa_capped"].mean(), 2)}
        for c in cols:
            if c not in df:
                continue
            s = df[c].dropna()
            if not len(s):
                continue
            r[c] = round(float(s.median()), 3)
            r[c + "_p05"] = round(float(s.quantile(0.05)), 3)
            r[c + "_p95"] = round(float(s.quantile(0.95)), 3)
        rows.append(r)
    with open(BANDS, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print("bands", len(rows), "->", os.path.relpath(BANDS, ROOT))

    # 稳态窗：20 min（60 个 20 s 点）内负荷波动 < 2 t/h，且二次风未封顶
    roll = d["load"].rolling(60, min_periods=60)
    steady = ((roll.max() - roll.min()) < 2.0) & (~d["sa_capped"])
    d["steady"] = steady
    picks = []
    for label in BIN_LABELS:
        mask = (band == label) & d["steady"]
        idx = d.index[mask]
        if not len(idx):
            continue
        # 取该带稳态段的中点（20 min 窗的中心）
        t = idx[len(idx) // 2]
        win = d.loc[t - pd.Timedelta(minutes=10): t + pd.Timedelta(minutes=10)]
        win = win[~win["sa_capped"]]
        if len(win) < 30:
            continue
        r = {"band": label, "window_mid": t.strftime("%Y-%m-%d %H:%M:%S"), "n_20s": len(win)}
        for c in cols:
            if c in win:
                r[c] = round(float(win[c].median()), 3)
        picks.append(r)
    if picks:
        with open(STEADY, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(picks[0].keys()))
            w.writeheader()
            w.writerows(picks)
        print("steady points", len(picks), "->", os.path.relpath(STEADY, ROOT))
    print("steady share %.1f%%" % (100 * d["steady"].mean()))
    print(d.groupby(band, observed=True)["pa_share_ok"].median().round(3).to_string())


if __name__ == "__main__":
    main()
