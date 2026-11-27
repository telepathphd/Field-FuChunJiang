# -*- coding: utf-8 -*-
"""Extract the boiler-family key signals from a gPROMS Results.csv (wide table)."""
import argparse, csv, json, math, pathlib, re, sys

COMMON = {
    "bed_C": [r"BED_HX\.outlet_hot\.T \[K\]"],
    "furn_exit_C": [r"SH_FURN\.outlet_hot\.T \[K\]"],
    "cyclone_out_C": [r"CYC\.outlet\(1\)\.T \[K\]"],
    "stack_C": [r"STACK\.inlet\.T \[K\]"],
    "mix_sa_C": [r"MIX_SA\.outlet\.T \[K\]"],
    "gibbs_T": [r"DIL_RX\.Outlet\.T \[K\]"],
    "Q_bed": [r"BED_HX\.HX\.Q \[kJ/s\]"],
    "Q_shfurn": [r"SH_FURN\.HX\.Q \[kJ/s\]"],
    "bed_vf": [r"BED_HX\.outlet_cold\.VF \[kg/kg\]"],
    "sh_in_vf": [r"SH_FURN\.inlet_cold\.VF \[kg/kg\]"],
    "eco_out_C": [r"ECO\.outlet_cold\.T \[K\]"],
    "coal_kgs": [r"COAL\.outlet\.F \[kg/s\]"],
    "coal_kmol_h": [r"COAL\.outlet\.F_molar \[kmol/h\]"],
    "air_kmol_h": [r"PA_SRC\.outlet\.F_molar \[kmol/h\]"],
    "sa_kmol_h": [r"SA_SRC\.outlet\.F_molar \[kmol/h\]"],
    "fw_kmol_h": [r"FW\.outlet\.F_molar \[kmol/h\]"],
    "fw_kgs": [r"FW\.outlet\.F \[kg/s\]"],
    "fw_T_C": [r"FW\.outlet\.T \[K\]"],
    "fw_P_bar": [r"FW\.outlet\.P \[bar\]"],
    "rcl_kgs": [r"MIX_FUEL\.inlet\(2\)\.F \[kg/s\]"],
    "rcl_T_C": [r"MIX_FUEL\.inlet\(2\)\.T \[K\]"],
    "cyc_in_kgs": [r"CYC\.inlet\.F \[kg/s\]"],
    "gas_kgs": [r"LOW_ECO\.inlet\.F \[kg/s\]"],
    "p_steam_bar": [r"STM_OUT\.inlet\.P \[bar\]"],
    "p_windbox_bar": [r"BED_DP\.inlet\.P \[bar\]"],
    "p_furnexit_bar": [r"CYC\.inlet\.P \[bar\]"],
    "p_idfan_bar": [r"ID_FAN\.inlet\.P \[bar\]"],
    "Q_loweco": [r"LOW_ECO\.COOL\.Q \[kJ/s\]", r"LOW_ECO\.HX\.Q \[kJ/s\]"],
    "o2_stack_pct": [r"STACK\.inlet\.O2 \[mol%\]", r"STACK\.inlet\.mole_fraction\(oxygen\) \[mol%\]"],
}
FAMILY_A = {
    "shback_gas_C": [r"SH_BACK\.outlet_hot\.T \[K\]"],
    "eco_gas_C": [r"ECO\.outlet_hot\.T \[K\]"],
    "main_steam_C": [r"SH_BACK\.outlet_cold\.T \[K\]"],
    "main_steam_kgs": [r"SH_BACK\.outlet_cold\.F \[kg/s\]"],
    "Q_shback": [r"SH_BACK\.HX\.Q \[kJ/s\]"],
    "Q_eco": [r"ECO\.HX\.Q \[kJ/s\]"],
}
FAMILY_B = {
    "sh_h_gas_C": [r"SH_H\.outlet_hot\.T \[K\]"],
    "sh_l_gas_C": [r"SH_L\.outlet_hot\.T \[K\]"],
    "eco_up_gas_C": [r"ECO_UP\.outlet_hot\.T \[K\]"],
    "eco_lo_gas_C": [r"ECO_LO\.outlet_hot\.T \[K\]"],
    "scr_in_C": [r"SCR\.inlet\.T \[K\]"],
    "scr_out_C": [r"SCR\.outlet\.T \[K\]"],
    "aph_pa_gas_C": [r"APH_PA\.outlet_hot\.T \[K\]"],
    "main_steam_C": [r"SH_H\.outlet_cold\.T \[K\]"],
    "main_steam_kgs": [r"SH_H\.outlet_cold\.F \[kg/s\]"],
    "sh_l_steam_C": [r"SH_L\.outlet_cold\.T \[K\]"],       # 一减前
    "sh_furn_steam_C": [r"SH_FURN\.outlet_cold\.T \[K\]"],  # 二减前
    "Q_sh_h": [r"SH_H\.HX\.Q \[kJ/s\]"],
    "Q_sh_l": [r"SH_L\.HX\.Q \[kJ/s\]"],
    "Q_eco_up": [r"ECO_UP\.HX\.Q \[kJ/s\]"],
    "Q_eco_lo": [r"ECO_LO\.HX\.Q \[kJ/s\]"],
    "Q_aph_pa": [r"APH_PA\.HX\.Q \[kJ/s\]"],
    "Q_aph_sa": [r"APH_SA\.HX\.Q \[kJ/s\]"],
}


def read_row(path):
    lines = pathlib.Path(path).read_bytes().decode("utf-8-sig", errors="replace").split("\n")
    hdr_i = None
    for i, ln in enumerate(lines[:400]):
        row = next(csv.reader([ln]))
        if row and row[0].strip() == "Time":
            hdr_i = i
            break
    if hdr_i is None:
        raise SystemExit("no header row")
    hdr = next(csv.reader([lines[hdr_i]]))
    n = len(hdr)
    best = None
    for ln in lines[hdr_i + 1:]:
        if not ln.strip():
            continue
        row = next(csv.reader([ln]))
        if len(row) != n:
            continue
        try:
            float(row[1]); float(row[n // 2])
        except (ValueError, IndexError):
            continue
        best = row
    return dict(zip(hdr, best))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", required=True)
    ap.add_argument("--family", default="A", choices=["A", "B"])
    ap.add_argument("--qnet", type=float, default=None, help="coal Qnet kJ/kg for efficiency")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    sig = dict(COMMON)
    sig.update(FAMILY_B if a.family == "B" else FAMILY_A)
    d = read_row(a.csv)
    out = {}
    for k, pats in sig.items():
        v = None
        for pat in pats:
            rx = re.compile(pat + "$")
            for kk, vv in d.items():
                if rx.search(kk) and vv not in ("", None):
                    try:
                        v = float(vv)
                    except ValueError:
                        v = None
                    break
            if v is not None:
                break
        out[k] = v
    # unit conversions
    for k in list(out):
        if k.endswith("_C") and out[k] is not None:
            out[k] = round(out[k] - 273.15, 3)
    # duties MW
    qkeys = [k for k in out if k.startswith("Q_")]
    water = [k for k in qkeys if not k.startswith("Q_aph")]
    out["Q_total_MW"] = round(sum(out[k] for k in water if out[k] is not None) / 1000.0, 3) if water else None
    if a.qnet and out.get("coal_kgs"):
        out["eta_pct"] = round(100.0 * sum(out[k] for k in water if out[k] is not None)
                               / 1000.0 / (out["coal_kgs"] * a.qnet / 1000.0), 3)
    if out.get("pa_kmol_h") and out.get("sa_kmol_h"):
        out["pa_share"] = round(out["pa_kmol_h"] / (out["pa_kmol_h"] + out["sa_kmol_h"]), 4)
    if out.get("air_kmol_h") and out.get("coal_kmol_h"):
        out["air_coal_molar"] = round(out["air_kmol_h"] / out["coal_kmol_h"], 4)
    txt = json.dumps(out, ensure_ascii=False, indent=1)
    if a.out:
        pathlib.Path(a.out).write_text(txt, encoding="utf-8")
    print(txt)


if __name__ == "__main__":
    main()
