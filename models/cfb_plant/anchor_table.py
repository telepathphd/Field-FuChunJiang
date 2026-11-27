# -*- coding: utf-8 -*-
"""按标签打印若干 gPROMS Results.csv 的关键量对比表。

用法:
  python models/cfb_plant/anchor_table.py --case "v1.0=models/cfb110/results/CFB110_loop_142_Results.csv" \
      --case "drum=models/cfb_plant/results/B2dm_142_Results.csv"
"""
import argparse, csv, pathlib

KEYS = {
    "bed_C": "BED_HX.outlet_hot.T [K]", "steam_C": "SH_BACK.outlet_cold.T [K]",
    "qbed_MW": "BED_HX.HX.Q [kJ/s]", "qshf_MW": "SH_FURN.HX.Q [kJ/s]",
    "qshb_MW": "SH_BACK.HX.Q [kJ/s]", "qfh_MW": "FURN_HX.HX.Q [kJ/s]",
    "qeco_MW": "ECO.HX.Q [kJ/s]", "bed_vf": "BED_HX.outlet_cold.VF [kg/kg]",
    "shin_vf": "SH_FURN.inlet_cold.VF [kg/kg]", "tsat_K": "BED_HX.outlet_cold.T [K]",
    "steam_kgs": "SH_BACK.outlet_cold.F [kg/s]", "rcl_kgs": "MIX_FUEL.inlet(2).F [kg/s]",
    "gas_kgs": "LOW_ECO.inlet.F [kg/s]", "furn_exit_K": "CYC.inlet.T [K]",
    "p_hdr_bar": "STM_OUT.inlet.P [bar]",
}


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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--case", action="append", required=True)
    a = ap.parse_args()
    rows = []
    for spec in a.case:
        label, _, path = spec.partition("=")
        if not pathlib.Path(path).exists():
            rows.append((label, None)); continue
        rows.append((label, read_one(path)))
    hdr = ("label", "bed_C", "steam_C", "qbed", "qsh", "qfh", "qeco", "shinVF", "tsat_C", "steam_kgs", "rcl_kgs")
    print("%-18s %7s %7s %7s %7s %7s %7s %7s %7s %9s %8s" % hdr)
    for label, d in rows:
        if not d:
            print("%-18s  (missing)" % label); continue
        qsh = (d["qshf_MW"] or 0) + (d["qshb_MW"] or 0)
        print("%-18s %7.1f %7.1f %7.2f %7.2f %7.2f %7.2f %7.3f %7.1f %9.2f %8.1f" % (
            label, d["bed_C"] - 273.15, d["steam_C"] - 273.15, (d["qbed_MW"] or 0) / 1000,
            qsh / 1000, (d["qfh_MW"] or 0) / 1000, (d["qeco_MW"] or 0) / 1000,
            d["shin_vf"] or 0, (d["tsat_K"] or 0) - 273.15, d["steam_kgs"] or 0, d["rcl_kgs"] or 0))


if __name__ == "__main__":
    main()
