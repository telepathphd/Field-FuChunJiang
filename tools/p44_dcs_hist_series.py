# -*- coding: utf-8 -*-
"""P44 DCS 历史 → 20 s 训练表 + 变量统计 + 转换清单。

输入：_work/dcs_hist_out/<day>/ 下 dcsdat 转出的 parquet
  ANAHIST*.dat_2.parquet  模拟量，period=2，1 s × 600 行
  DIGHIST*.dat_1.parquet  数字量，1 s × 600 行

产出（kb/registry）：
  dcs_hist_20s.csv.gz      模拟量 20 s 表（列=点名，时间按北京时间）
  dcs_hist_dig20s.csv.gz   数字量 20 s 表（取 20 s 桶内最后一个值）
  dcs_hist_varstats.csv    每点统计（个数/唯一值/分位/越量程/坏质量占比）
  dcs_hist_inventory.csv   每天文件数与行数、时间窗、缺测分钟

口径：
- parquet 的 time 已经是北京时间（dcsdat 已把 .dat 文件头的 UTC 换算成本地）。
  数字量 parquet 的 time_s 是「当天 0 点起的秒数」（+8 h 口径），本脚本用 天目录 + time_s 还原。
- 20 s 桶内取均值；STATE 码非 0 的样本按缺测剔除（只对有非零 STATE 的点做掩码）。
- 数字量取桶内最后一个值（运行/自动状态用末值比 any 更贴近"当时状态"）。
- 越量程统计只对清单里有点表量程的点做。
"""
from __future__ import annotations

import csv
import glob
import os

import numpy as np
import pandas as pd
import pyarrow.parquet as pq

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, "kb", "registry")
OUT_DIR = os.path.join(ROOT, "_work", "dcs_hist_out")
SERIES = os.path.join(REG, "dcs_hist_20s.csv.gz")
DIGSER = os.path.join(REG, "dcs_hist_dig20s.csv.gz")
STATS = os.path.join(REG, "dcs_hist_varstats.csv")
INV = os.path.join(REG, "dcs_hist_inventory.csv")
REGISTER = os.path.join(REG, "dcs_hist_need.csv")
TZ_H = 8
BUCKET = "20s"


def files(pattern):
    return sorted(glob.glob(os.path.join(OUT_DIR, "**", pattern), recursive=True))


def load_frame(path, suffix, day):
    """一列一个点；同名 .STATE 列非 0 的样本置空（坏质量）。"""
    t = pq.read_table(path)
    names = set(t.column_names)
    tcol = "time" if "time" in names else "time_s"
    if tcol == "time":
        time = pd.to_datetime(t.column(tcol).to_numpy())
    else:
        time = pd.Timestamp(day) + pd.to_timedelta(
            t.column(tcol).to_numpy().astype("int64"), unit="s")
    data, bad = {}, 0
    for c in t.column_names:
        if not c.endswith("." + suffix):
            continue
        tag = c[: -len(suffix) - 1]
        v = t.column(c).to_numpy()
        sc = tag + ".STATE"
        if sc in names:
            st = t.column(sc).to_numpy()
            nz = st != 0
            if nz.any():
                bad += int(nz.sum())
                v = v.astype("float32").copy()
                v[nz] = np.nan
        data[tag] = v
    df = pd.DataFrame(data)
    df.index = pd.DatetimeIndex(time)
    return df, bad


def to_bucket(df, how):
    idx = df.index.floor(BUCKET)
    g = df.groupby(idx)
    return g.last() if how == "last" else g.mean()


def main():
    analog = files("ANAHIST*.parquet")
    digital = files("DIGHIST*.parquet")
    print("analog parquet", len(analog), "digital parquet", len(digital))

    reg = {r["dcs_pn"]: r for r in csv.DictReader(open(REGISTER, encoding="utf-8-sig"))}
    analog_rows, dig_rows, inv, bad_total = [], [], {}, 0
    per_day = {}
    for path in analog:
        day = os.path.basename(os.path.dirname(path))
        df, bad = load_frame(path, "AV", day)
        bad_total += bad
        if df.empty:
            continue
        b = to_bucket(df, "mean")
        analog_rows.append(b)
        d = per_day.setdefault(day, {"files": 0, "rows": 0, "start": None, "end": None})
        d["files"] += 1
        d["rows"] += len(df)
        s, e = df.index.min(), df.index.max()
        d["start"] = s if d["start"] is None else min(d["start"], s)
        d["end"] = e if d["end"] is None else max(d["end"], e)
    for path in digital:
        day = os.path.basename(os.path.dirname(path))
        try:
            df, _ = load_frame(path, "DV", day)
        except Exception:
            continue
        if df.empty:
            continue
        dig_rows.append(to_bucket(df, "last"))

    if not analog_rows:
        raise SystemExit("没有可用的 ANAHIST parquet，先跑 dcsdat convert")

    A = pd.concat(analog_rows).sort_index()
    A = A.loc[:, ~A.columns.duplicated()]
    # 部分日目录里有 4 个「补充」文件（ANAHIST1_*/ANAHIST10_*）与主文件时段重叠：按时间去重
    n0 = len(A)
    A = A[~A.index.duplicated(keep="first")]
    print("dedupe", n0, "->", len(A))
    A.index.name = "time_cst"
    A.to_csv(SERIES, float_format="%.6g", compression="gzip", encoding="utf-8")
    print("series", A.shape, "->", os.path.relpath(SERIES, ROOT))

    if dig_rows:
        D = pd.concat(dig_rows).sort_index()
        D = D.loc[:, ~D.columns.duplicated()]
        D = D[~D.index.duplicated(keep="first")]
        D.index.name = "time_cst"
        D.to_csv(DIGSER, float_format="%d", compression="gzip", encoding="utf-8")
        print("digital", D.shape, "->", os.path.relpath(DIGSER, ROOT))

    # 统计
    rows = []
    for tag in A.columns:
        s = A[tag].dropna()
        r = reg.get(tag, {})
        lo, hi = r.get("range_lo", ""), r.get("range_hi", "")
        try:
            flo, fhi = float(lo), float(hi)
        except ValueError:
            flo = fhi = None
        below = float((s < flo).mean() * 100) if flo is not None and len(s) else None
        above = float((s > fhi).mean() * 100) if fhi is not None and len(s) else None
        rows.append({
            "tag": tag, "n_20s": int(len(s)),
            "n_unique": int(s.nunique()),
            "pct_duplicated": round(100.0 * (1 - s.nunique() / len(s)), 2) if len(s) else "",
            "min": round(float(s.min()), 6) if len(s) else "",
            "p05": round(float(s.quantile(0.05)), 6) if len(s) else "",
            "mean": round(float(s.mean()), 6) if len(s) else "",
            "p95": round(float(s.quantile(0.95)), 6) if len(s) else "",
            "max": round(float(s.max()), 6) if len(s) else "",
            "unit": r.get("unit", ""), "range_lo": lo, "range_hi": hi,
            "below_range_pct": "" if below is None else round(below, 2),
            "above_range_pct": "" if above is None else round(above, 2),
            "group_": r.get("group", ""),
            "first_ts": s.index.min().strftime("%Y-%m-%d %H:%M:%S") if len(s) else "",
            "last_ts": s.index.max().strftime("%Y-%m-%d %H:%M:%S") if len(s) else "",
        })
    cols = ["tag", "n_20s", "n_unique", "pct_duplicated", "min", "p05", "mean", "p95", "max",
            "unit", "range_lo", "range_hi", "below_range_pct", "above_range_pct",
            "group_", "first_ts", "last_ts"]
    with open(STATS, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow(r)
    print("stats", len(rows), "->", os.path.relpath(STATS, ROOT))

    with open(INV, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["day", "files_converted", "raw_rows_1s", "span_start_cst", "span_end_cst",
                    "minutes_present", "minutes_expected", "missing_minutes"])
        # 按去重后的 20 s 序列统计（日目录里的补充文件与主文件时段重叠，raw 行数会重复计）
        for day_ts, g in A.groupby(A.index.normalize()):
            day = day_ts.strftime("%Y%m%d")
            present = len(g) * 20 / 60.0
            expected = 1440.0
            w.writerow([day, per_day.get(day, {}).get("files", 0), len(g) * 20,
                        g.index.min().strftime("%Y-%m-%d %H:%M:%S"),
                        g.index.max().strftime("%Y-%m-%d %H:%M:%S"),
                        round(present, 1), round(expected, 1), round(max(0.0, expected - present), 1)])
    print("inventory days", len(per_day), "->", os.path.relpath(INV, ROOT))
    print("bad-state samples", bad_total)


if __name__ == "__main__":
    main()
