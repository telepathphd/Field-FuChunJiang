# -*- coding: utf-8 -*-
"""三向对比：v1.0（湿蒸汽进过热器） / VF=1（潜热全进蒸发段） / FURN_HX（蒸发段拆成床内+上部炉膛）。

用法: python models/cfb_plant/step1_compare.py
读取 models/cfb110/results 与 models/cfb_plant/results 下的锚点结果 CSV。
"""
import csv, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
ANCH = [("79.3", "78", "CFB110_loop_78n78_Results.csv", "897.4", "541.5"),
        ("99.5", "101", "CFB110_loop_101n78_Results.csv", "930.7", "519.3"),
        ("142.2", "142", "CFB110_loop_142_Results.csv", "952.4", "537.5")]
KEYS = {"bed": "BED_HX.outlet_hot.T [K]", "steam": "SH_BACK.outlet_cold.T [K]",
        "qbed": "BED_HX.HX.Q [kJ/s]", "qshf": "SH_FURN.HX.Q [kJ/s]",
        "qshb": "SH_BACK.HX.Q [kJ/s]", "vf": "BED_HX.outlet_cold.VF [kg/kg]",
        "shin_vf": "SH_FURN.inlet_cold.VF [kg/kg]", "qfh": "FURN_HX.HX.Q [kJ/s]",
        "Tfh": "FURN_HX.outlet_hot.T [K]"}


def read_one(p):
    lines = pathlib.Path(p).read_bytes().decode("utf-8-sig", errors="replace").split("\n")
    hi = None
    for i, ln in enumerate(lines[:400]):
        r = next(csv.reader([ln]))
        if r and r[0].strip() == "Time":
            hi = i
            break
    hdr = next(csv.reader([lines[hi]])); n = len(hdr); best = None
    for ln in lines[hi + 1:]:
        if not ln.strip():
            continue
        r = next(csv.reader([ln]))
        if len(r) != n:
            continue
        try:
            float(r[1]); float(r[n // 2])
        except Exception:
            continue
        best = r
    d = dict(zip(hdr, best)); out = {}
    for k, suf in KEYS.items():
        v = None
        for kk, vv in d.items():
            if kk.endswith(suf):
                try:
                    v = float(vv)
                except Exception:
                    v = None
                break
        out[k] = v
    return out


def fmt(x, nd=1):
    return "—" if x is None else ("%.*f" % (nd, x))


cases = {"v1.0": {}, "VF=1": {}, "FURN_HX": {}}
for steam, short, v10file, dcs_bed, dcs_steam in ANCH:
    p10 = ROOT / "models" / "cfb110" / "results" / v10file
    cases["v1.0"][steam] = read_one(p10) if p10.exists() else None
    p_sv = ROOT / "models" / "cfb_plant" / "results" / ("B2sv_%s_Results.csv" % short)
    cases["VF=1"][steam] = read_one(p_sv) if p_sv.exists() else None
    p_fh = ROOT / "models" / "cfb_plant" / "results" / ("B2fh_%s_Results.csv" % short)
    cases["FURN_HX"][steam] = read_one(p_fh) if p_fh.exists() else None

print("锚点 | 口径 | 床温 ℃ | 主汽 ℃ | 蒸发段 MW | 过热器 MW | 上部炉膛 MW | SH 进口 VF")
for steam, short, v10file, dcs_bed, dcs_steam in ANCH:
    for tag in ("v1.0", "VF=1", "FURN_HX"):
        d = cases[tag][steam]
        if not d:
            continue
        sh = (d["qshf"] or 0) + (d["qshb"] or 0)
        print("%5s | %-8s | %7s | %7s | %8s | %7s | %8s | %s" % (
            steam, tag, fmt(d["bed"] - 273.15), fmt(d["steam"] - 273.15),
            fmt((d["qbed"] or 0) / 1000, 2), fmt(sh / 1000, 2),
            fmt((d["qfh"] or 0) / 1000, 2) if d["qfh"] else "—",
            fmt(d["shin_vf"], 3)))
    print("      | DCS      | %7s | %7s |" % (dcs_bed, dcs_steam))
    print()
