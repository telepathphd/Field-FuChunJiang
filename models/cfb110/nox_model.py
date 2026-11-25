"""Lumped mechanistic NOx estimator for the CFB110 model (literature kinetics, uncalibrated).

Inputs are taken from the gPROMS design-point solution (or given on the command line):
  python nox_model.py 6.625 851 883 1.4        # coal kg/s, T_furnace_exit C, T_bed C, O2 dry %

Model:
  * Thermal NO: Zeldovich kinetics with O-atom partial equilibrium, integrated over the
    furnace residence time (not equilibrium-limited, which would grossly overpredict):
      [O]eq = 3.97e5 T^-0.5 [O2]^0.5 exp(-31090/T)   (mol/cm3)
      d[NO]/dt = 2 k1 [O][N2],  k1 = 1.8e11 exp(-38370/T) cm3/mol/s
  * Fuel NO: a fraction of coal nitrogen converts to NO, decreasing with bed temperature:
      eta_fuel = 0.12 exp(-9000/(R T_bed))   (3-8% for air-staged CFB, literature, not fitted)
  * Reported at 6 % O2, dry basis.
"""
import json, math, sys

R = 8.314
MW_NO2 = 46.0055
X_N_COAL = 0.01


def thermal_no_ppm(T_K, o2_frac, n2_frac, tau_s, p_bar=1.013):
    c_tot = p_bar * 1e5 / (R * T_K) * 1e-6          # mol/cm3
    o2 = max(o2_frac * c_tot, 1e-30)
    n2 = max(n2_frac * c_tot, 1e-30)
    o_eq = 3.97e5 * T_K ** -0.5 * math.sqrt(o2) * math.exp(-31090.0 / T_K)
    k1 = 1.8e11 * math.exp(-38370.0 / T_K)
    d_no = 2.0 * k1 * o_eq * n2                      # mol/cm3/s
    x_no = d_no * tau_s / c_tot
    return x_no


def fuel_no_ppm(coal_kgs, T_bed_K, gas_kmol_s):
    eta = 0.12 * math.exp(-9000.0 / (R * T_bed_K))
    n_fuel_kmol = coal_kgs * X_N_COAL / 14.0067
    no_kmol = n_fuel_kmol * eta
    return eta, no_kmol / max(gas_kmol_s, 1e-9)


def to_mg(x_no, o2_dry_pct, target=6.0):
    mg = x_no * 1e6 * MW_NO2 / 22.414
    return mg * (21.0 - target) / max(21.0 - o2_dry_pct, 1e-6)


def main():
    coal = float(sys.argv[1]) if len(sys.argv) > 1 else 6.625
    t_exit = float(sys.argv[2]) if len(sys.argv) > 2 else 851.0
    t_bed = float(sys.argv[3]) if len(sys.argv) > 3 else 883.0
    o2_pct = float(sys.argv[4]) if len(sys.argv) > 4 else 1.4
    gas_kmol_s = float(sys.argv[5]) if len(sys.argv) > 5 else 1.60
    o2 = o2_pct / 100.0
    n2 = 0.75
    x_th = thermal_no_ppm(t_exit + 273.15, o2, n2, tau_s=1.0)
    eta, x_fuel = fuel_no_ppm(coal, t_bed + 273.15, gas_kmol_s)
    x_tot = x_th + x_fuel
    out = {"coal_t_h": round(coal * 3.6, 2), "T_furnace_exit_C": t_exit, "T_bed_C": t_bed,
           "O2_dry_pct": o2_pct, "NO_thermal_ppm": round(x_th * 1e6, 2),
           "fuel_N_to_NO_fraction": round(eta, 4), "NO_fuel_ppm": round(x_fuel * 1e6, 1),
           "NO_furnace_ppm": round(x_tot * 1e6, 1),
           "NOx_furnace_mg_Nm3_6pctO2": round(to_mg(x_tot, o2_pct), 1),
           "NOx_after_SNCR50_SCR80_mg": round(to_mg(x_tot * 0.5 * 0.2, o2_pct), 1),
           "note": "literature kinetics, uncalibrated; no site NOx measurement"}
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()