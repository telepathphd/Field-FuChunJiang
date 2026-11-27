# -*- coding: utf-8 -*-
"""NOx load-case and sensitivity sweep built on nox_model.py (literature kinetics, uncalibrated).

Staging correction (declared, not fitted): CFB air staging suppresses fuel-N conversion roughly
linearly with the share of air injected above the dense bed.  Calibrated only to the qualitative
literature range 25-45 %/55-75 % PA:SA; S = 1 at 55:45 (the plant design split).
"""
import sys, json, math
sys.path.insert(0, r"E:/FieldProject/FuChunJiang_ReDian/models/cfb110")
import nox_model as N

R = 8.314
def staging(pa_share):
    # 0.55 -> 1.00 ; 0.50 -> 1.06 ; 0.60 -> 0.93 (fuel-N only)
    return 1.0 - 1.3 * (pa_share - 0.55)

def run(coal_kgs, t_exit_c, t_bed_c, o2_pct, gas_kmol_s, pa_share=0.55):
    x_th = N.thermal_no_ppm(t_exit_c + 273.15, o2_pct / 100.0, 0.75, tau_s=1.0)
    eta, x_fuel = N.fuel_no_ppm(coal_kgs, t_bed_c + 273.15, gas_kmol_s)
    eta *= staging(pa_share)
    x_fuel = x_fuel * staging(pa_share)
    x = x_th + x_fuel
    return {"thermal_ppm": round(x_th * 1e6, 2), "fuel_ppm": round(x_fuel * 1e6, 1),
            "total_ppm": round(x * 1e6, 1),
            "mg6": round(N.to_mg(x, o2_pct), 1),
            "after_scr80_sncr50": round(N.to_mg(x * 0.5 * 0.2, o2_pct), 1)}

cases = [
    ("case_78", 13.10 / 3.6, 867.0, 897.4, 3.3, 0.965 + 0.142),
    ("case_101", 16.44 / 3.6, 930.0, 930.7, 3.3, 1.211 + 0.179),
    ("case_140", 23.50 / 3.6, 973.0, 952.4, 3.3, 1.731 + 0.256),
]
print("== base (O2 3.3 %, PA:SA 55:45) ==")
for nm, coal, tex, tbed, o2, gas in cases:
    print(nm, json.dumps(run(coal, tex, tbed, o2, gas), ensure_ascii=False))

print("\n== sensitivity at case_101 ==")
base = cases[1]
nm, coal, tex, tbed, o2, gas = base
for label, kw in [
    ("bed -30 K", dict(t_bed_c=tbed - 30)), ("bed +30 K", dict(t_bed_c=tbed + 30)),
    ("O2 1.5 %", dict(o2_pct=1.5)), ("O2 5.5 %", dict(o2_pct=5.5)),
    ("PA:SA 50:50", dict(pa_share=0.50)), ("PA:SA 60:40", dict(pa_share=0.60)),
    ("furnace exit -50 K", dict(t_exit_c=tex - 50)), ("furnace exit +50 K", dict(t_exit_c=tex + 50)),
]:
    args = dict(coal_kgs=coal, t_exit_c=tex, t_bed_c=tbed, o2_pct=o2, gas_kmol_s=gas)
    args.update(kw)
    print("%-20s" % label, json.dumps(run(**args), ensure_ascii=False))
