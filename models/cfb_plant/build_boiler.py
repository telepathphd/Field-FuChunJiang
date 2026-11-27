# -*- coding: utf-8 -*-
"""Three-boiler family builder: one JSON spec -> one gPROMS Process project.

Family A (BLR-01/02): bed combustion -> in-bed evaporator -> secondary air -> dilute
combustion -> platen SH -> cyclone -> tail SH -> economiser -> APH(PA/SA) -> low-temp
economiser -> ID fan -> stack.  Water: FW -> ECO -> BED_HX -> SH_FURN -> SH_BACK -> header.

Family B (BLR-03): same furnace, but tail is  high-T SH -> low-T SH -> upper ECO -> SCR ->
lower ECO -> APH ...  Water: FW -> lower ECO -> upper ECO -> BED_HX -> low-T SH ->
platen SH -> high-T SH -> header.

usage:
  python build_boiler.py --boiler BLR-03 --out projects/BLR-03_design.gPJ-PB
  python build_boiler.py --boiler BLR-02 --steam 142.2 --alpha 1.2 --out ...
"""
import argparse, json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent              # models/cfb_plant
REPO = ROOT.parent.parent                                   # repo root
CFB = REPO / "models" / "cfb110"
sys.path.insert(0, r"C:/Users/zhang/.dsh/skills/gproms-native-process/scripts")
sys.path.insert(0, str(CFB))
import project as P                      # noqa: E402
import cfbprofiles as F                  # noqa: E402
import cfbmaterial                       # noqa: E402
import cfbwater                          # noqa: E402

ASSETS = pathlib.Path(r"C:/Users/zhang/.dsh/skills/gproms-native-process/assets")
BASE = json.loads((ASSETS / "profiles.json").read_text(encoding="utf-8"))
COMPS = ["water", "nitrogen", "oxygen", "carbon dioxide", "sulfur dioxide", "COAL", "ASH"]
MEA = r"E:/Program Files/PSE/ProcessAcademicTeaching_2022.1.0.55255/examples/AML-GLC/Post combustion MEA capture plant.gPJ-PB"


def cpy(name):
    return json.loads(json.dumps(BASE[name]))


def strify(recs):
    return [{**{k: (v if k in ("tag", "data") else str(v)) for k, v in r.items()}} for r in recs]


def prof(model, settings, ports, size):
    return {"model": model, "library": F.LIB.get(model, "gML Basics"), "ports": ports,
            "settings": strify(settings), "ums_version": 10, "size": list(size),
            "required": [], "array_port": None}


# ---------------- unit profiles (same construction as models/cfb110/build_cfb17.py) ----------
P_SRC = cpy("source")
P_SINK = cpy("sink")
P_MIX2 = cpy("mixer")
P_MIX2["ports"] = [{"id": 1, "name": "inlet", "direction": "in", "index": 1},
                   {"id": 2, "name": "inlet", "direction": "in", "index": 2},
                   {"id": 3, "name": "outlet", "direction": "out"}]
P_MIX3 = json.loads(json.dumps(P_MIX2))
P_MIX3["ports"] = [{"id": 1, "name": "inlet", "direction": "in", "index": 1},
                   {"id": 2, "name": "inlet", "direction": "in", "index": 2},
                   {"id": 3, "name": "inlet", "direction": "in", "index": 3},
                   {"id": 4, "name": "outlet", "direction": "out"}]
CCS = "Application areas/Carbon capture and storage/Whole chain CCS.gPJ-PB"
P_HX = F.profile_from(CCS, "STR_HX")
P_HX["size"] = [74, 62]
P_HX["settings"] = [x for x in P_HX["settings"]
                    if x.get("name") not in ("HX.Hot stream thermal specification", "HX.Thermal specification")]
P_HX["settings"] += [
    {"tag": "ConfigurationMode", "name": "HX.Cold stream thermal specification", "value": "HX.SP_H_c.Temperature"},
    {"tag": "ConfigurationMode", "name": "HX.Flow configuration", "value": "HX.Counter-current"},
    {"tag": "ConfigurationMode", "name": "HX.Thermal specification", "value": "HX.Cold stream specification"},
]
P_HX["required"] = []
# 汽包口径蒸发段：冷侧规格 = 饱和汽（VF=1），潜热全部留在蒸发段（v5 的"IAPWS 饱和汽"同构）
P_HXSV = F.profile_from(CCS, "STR_HX")
for _r in P_HXSV["settings"]:
    if _r.get("name") == "HX.Cold stream thermal specification":
        _r["value"] = "HX.SP_H_c.Saturated vapour (Vapour fraction = 1)"
P_HXSV["settings"] += [
    {"tag": "ConfigurationMode", "name": "HX.Condensation or evaporation in heat exchanger",
     "value": "HX.Cold_side_condensation_evaporation"},
    {"tag": "ConfigurationMode", "name": "HX.Cold side boiling point range", "value": "HX.Wide_cold"}]
P_HXSV["required"] = []

P_COOL = cpy("cooler-temperature")
P_COOL["settings"] = [x for x in P_COOL["settings"] if x.get("name") != "COOL.Thermal specification"]
P_COOL["settings"] += [
    {"tag": "ConfigurationMode", "name": "COOL.Duty specification", "value": "COOL.Specified"},
    {"tag": "ConfigurationMode", "name": "COOL.Thermal specification", "value": "COOL.Heat duty"},
    {"tag": "Value", "name": "COOL.SP_Q(1).Q", "value": "0", "uom": "kilojoule_per_second"}]
P_COOL["required"] = []
# 定热负荷加热器：Duty specification = Specified，热负荷 = HEAT.SP_Q(1).Q（+ 为加热）
P_HEAT = cpy("heater-duty")
P_HEAT["required"] = []
P_RX = cpy("reactor-conversion")
P_RX["settings"] = [x for x in P_RX["settings"] if x.get("name") != "ms.Thermal specification"]
P_RX["settings"] = [x for x in P_RX["settings"]
                    if x.get("mode") != "ms.Not adiabatic operation"
                    and x.get("name") != "ms.SP_Q(1).SP_H(1).T"]
P_RX["settings"].append({"tag": "ConfigurationMode", "name": "ms.Thermal specification",
                         "value": "ms.Adiabatic operation"})
P_RX["settings"].append({"tag": "ActiveMode", "mode": "ms.Adiabatic operation Option enabled"})
P_RX["settings"].append({"tag": "ActiveMode", "mode": "ms.Heat duty specification active"})
for _r in P_RX["settings"]:
    if _r.get("name") == "ms.Mode":
        _r["value"] = "ms.Flow-driven"
P_RX["required"] = []

_hx_perf = F.profile_from("gML Heat Exchange/gML Heat Exchange examples.gPJ-PB", "Heat_exchanger_03a")
_hx_perf["settings"] = [x for x in _hx_perf["settings"]
                        if x.get("name") not in ("HX.PDM_c(1).PD_SIMPLE(1).Cv",
                                                 "HX.PDM_h(1).PD_SIMPLE(1).Cv",
                                                 "HX.PD_c_spec", "HX.PD_h_spec")]
for _r in _hx_perf["settings"]:
    if _r.get("name") == "HX.Flow configuration":
        _r["value"] = "HX.Counter-current"
    if _r.get("name") == "HX.Pressure drop cold":
        _r["value"] = "HX.Pressure drop off cold"
    if _r.get("name") == "HX.Pressure drop hot":
        _r["value"] = "HX.Pressure drop off hot"
_hx_perf["settings"] += [
    {"tag": "ConfigurationMode", "name": "HX.Condensation or evaporation in heat exchanger",
     "value": "HX.Cold_side_condensation_evaporation"},
    {"tag": "ConfigurationMode", "name": "HX.Cold side boiling point range", "value": "HX.Wide_cold"}]

# 让 satvap 与 perf 的端口/离散结构一致：否则 BED_HX.outlet_cold = FURN_HX.inlet_cold 会报
# "The dimensions on each side of the constraint are not compatible"（STR_HX 默认结构不同）
for _s in _hx_perf["settings"]:
    if _s.get("tag") == "ConfigurationMode" and _s.get("name") in (
            "HX.Heat exchanger type", "HX.Discretisation intervals"):
        if not any(x.get("name") == _s.get("name") for x in P_HXSV["settings"]):
            P_HXSV["settings"].append(dict(_s))

P_PO = cpy("pressure-outlet")
P_PO["settings"] = [x for x in P_PO["settings"] if x.get("name") != "SP.Specification mode"]
P_PO["settings"].append({"tag": "ConfigurationMode", "name": "Mode",
                         "value": "Pressure-driven (flow-driven initialisation)"})
P_PI = cpy("pressure-difference")
P_PI["settings"] = [x for x in P_PI["settings"] if x.get("name") != "SP.Specification mode"]
P_PI["settings"].append({"tag": "ConfigurationMode", "name": "Mode",
                         "value": "Pressure-driven (flow-driven initialisation)"})

PROFILES = {"source": P_SRC, "sink": P_SINK, "mixer": P_MIX2, "mixer3": P_MIX3,
            "cooler-duty": P_COOL, "cooler-temperature": cpy("cooler-temperature"),
            "heater-duty": P_HEAT,
            "hx-perf": _hx_perf, "hx-satvap": P_HXSV, "heat-exchanger": P_HX,
            "splitter": cpy("splitter"),
            "pressure-outlet": P_PO, "pressure-difference": P_PI,
            "reactor-conversion": P_RX}
for _p in PROFILES.values():
    _p["array_port"] = None
P.PROFILES = PROFILES


def _dual_pack(project, name, components, databank):
    cfbmaterial.add_property_pack(project, name, components, databank)
    cfbwater.add_water_pack(project, "WATER_Package", ["water"], databank)


P.add_property_pack = _dual_pack


# ---------------- helpers ----------------
def src(flow_kmol_s, p_bar, t_K):
    return {"pressure": {"value": p_bar, "uom": "bar"},
            "SP_H.T": {"value": t_K, "uom": "kelvin"},
            "SP_F_w.molar_flowrate": {"value": flow_kmol_s * 3600.0, "uom": "kilomole_per_hour"},
            "SP.flow_scale": {"value": 100.0, "uom": "kilogram_per_second"}}


def perf(ht, guess_key="T_h_guess_K"):
    return {"HX.A_spec": {"value": ht["A_m2"], "uom": "square_metre"},
            "HX.U_spec": {"value": ht["U"], "uom": "watt_per_square_metre_kelvin"},
            "HX.T_h_spec": {"value": ht[guess_key], "uom": "kelvin"}}


def hx_tc(tc_C):
    return {"HX.SP_H_c.T": {"value": tc_C, "uom": "degree_celsius"}}


def dp(kpa):
    return {"SP.PI_spec": {"value": kpa, "uom": "kilopascal"}}


# ---------------- boiler spec -> model ----------------
def coal_hf(ps, comb_frac, Qnet_kJ_kg):
    """COAL 生成焓：由 Qnet 反算（与 v1.0 的 -21 711 J/mol 同一算法）."""
    hf_co2, hf_h2o, hf_so2 = -393509.0, -241826.0, -296830.0
    prod = hf_co2 + (ps["H_over_C"] / 2.0) * hf_h2o + ps["S_over_C"] * hf_so2
    heat_j_per_mol = Qnet_kJ_kg * (ps["MW"] / comb_frac)
    return prod + heat_j_per_mol


def build(spec_path, out_path, steam=None, coal=None, alpha=None, pa_share=None,
          u_scale=None, eta=None, fw_T=None, low_eco_T=None, qnet=None, p_out=None,
          bed_mode=None, furn_hx=None, furn_hx_mode=None, drum=None, p_drum=None,
          blowdown=None, ash_return=None, spray1=None, spray2=None,
          t_spray1=None, t_spray2=None, evap_split=None, furn_q=None):
    spec = json.loads(pathlib.Path(spec_path).read_text(encoding="utf-8"))
    d = dict(spec["design"])
    if steam is not None:
        d["steam_tph"] = steam
    if eta is not None:
        d["eta"] = eta
    if alpha is not None:
        d["alpha"] = alpha
    if pa_share is not None:
        d["pa_share"] = pa_share
    if fw_T is not None:
        d["fw_T_C"] = fw_T
    if low_eco_T is not None:
        d["exhaust_T_C"] = low_eco_T
    if p_out is not None:
        d["steam_P_bar"] = p_out
    if bed_mode is not None:
        d["bed_mode"] = bed_mode
    if furn_hx is not None:
        d["furn_hx"] = bool(furn_hx)
    if furn_hx_mode is not None:
        d["furn_hx_mode"] = furn_hx_mode
    if furn_q is not None:
        d["furn_duty_kW"] = furn_q
    if drum:
        d.setdefault("drum", {})["enabled"] = True
    if p_drum is not None:
        d.setdefault("drum", {})["p_drum_bar"] = p_drum
    if blowdown is not None:
        d.setdefault("drum", {})["blowdown_frac"] = blowdown
    if ash_return is not None:
        d["ash_return"] = ash_return
    if spray1 is not None:
        d["spray1_tph"] = spray1
    if spray2 is not None:
        d["spray2_tph"] = spray2
    if t_spray1 is not None:
        d["spray1_T_C"] = t_spray1
    if t_spray2 is not None:
        d["spray2_T_C"] = t_spray2
    spray1_tph = float(d.get("spray1_tph") or 0.0)
    spray2_tph = float(d.get("spray2_tph") or 0.0)
    t_spray1_C = d.get("spray1_T_C")
    t_spray2_C = d.get("spray2_T_C")
    if evap_split is not None:
        d["evap_split"] = evap_split
    evap_split = float(d.get("evap_split") or 0.0)
    topo = spec["topology"]
    fam = spec["family"]
    coal_spec = spec["coal"]
    ps = coal_spec["pseudo"]
    ht = spec["ht"]

    # --- coal pseudo component: switch the module-level PSEUDO entry before property pack
    qnet = coal_spec["Qnet_kJ_kg"] if qnet is None else qnet
    comb0 = 1.0 - coal_spec["Mar"] / 100.0 - coal_spec["Aar"] / 100.0
    cfbmaterial.PSEUDO["COAL"] = {
        "atoms": {"C": 1.0, "H": ps["H_over_C"], "O": ps["O_over_C"],
                  "N": ps["N_over_C"], "S": ps["S_over_C"]},
        "cp": ps["cp_J_molK"], "hf": coal_hf(ps, comb0, qnet),
        "tc": 150.0, "pc": 5.0e6, "omega": 0.90,
    }

    # --- flows from design point energy balance
    dh = 2789.0 if d["fw_T_C"] < 180 else 2555.0          # kJ/kg, 540 C outlet vs feedwater
    q_out = d["steam_tph"] / 3.6 * dh / 1000.0            # MW
    coal_kgs = d["design_coal_tph"] * 1000 / 3600.0 if coal is None else coal * 1000 / 3600.0
    coal_from_eta = q_out * 1000.0 / (d["eta"] * qnet)
    coal_kgs = coal_from_eta
    coal_tph = coal_kgs * 3.6
    mw_coal = ps["MW"]
    comb_frac = 1.0 - coal_spec["Mar"] / 100.0 - coal_spec["Aar"] / 100.0
    mw_eff = mw_coal / comb_frac                 # kg coal per kmol COAL (ash+water excluded)
    o2_per_coal = ps["o2_per_coal"]
    coal_kmol = coal_kgs / mw_eff
    ash_frac = coal_spec["Aar"] / 100.0
    h2o_frac = coal_spec["Mar"] / 100.0
    ash_kmol = ash_frac * coal_kgs / 60.0
    h2o_kmol = h2o_frac * coal_kgs / 18.015
    fuel_tot = coal_kmol + ash_kmol + h2o_kmol
    z = {c: 0.0 for c in COMPS}
    fuel = {**z, "COAL": coal_kmol / fuel_tot, "ASH": ash_kmol / fuel_tot, "water": h2o_kmol / fuel_tot}
    air = {**z, "oxygen": 0.21, "nitrogen": 0.78, "water": 0.0097, "carbon dioxide": 0.0003}
    air_kmol = coal_kmol * o2_per_coal * d["alpha"] / 0.21
    pa_kmol = air_kmol * d["pa_share"]
    sa_kmol = air_kmol * (1 - d["pa_share"])
    steam_kmol = d["steam_tph"] * 1000 / 3600.0 / 18.015
    # 减温水（族 B）：母管流量是锚，喷水从给水里扣，一减前汽量 = 母管 - 两路喷水
    spray_kmol = (spray1_tph + spray2_tph) * 1000 / 3600.0 / 18.015
    if fam != "B" and spray1_tph + spray2_tph > 0:
        raise SystemExit("减温水目前只实现了族 B（3# 炉一减/二减）")
    steam_pre_kmol = steam_kmol - spray_kmol
    spray_frac = (spray_kmol / steam_kmol) if steam_kmol else 0.0
    gas_kmol = air_kmol + coal_kmol * 0.995
    leak = d.get("leak_frac", 0.03)
    leak1 = gas_kmol * leak
    leak2 = gas_kmol * leak * (1 + leak)
    p_atm = 1.013

    # --- reaction stoichiometry from the coal pseudo component
    h2o_per_coal = ps["H_over_C"] / 2.0
    so2_per_coal = ps["S_over_C"]
    n2_per_coal = ps["N_over_C"] / 2.0
    coal_per_o2 = 1.0 / o2_per_coal
    bed_rxn = {"basis": "molar", "items": [{
        "id": "BED_OXID", "base": "oxygen", "conversion": 0.97,
        "stoichiometry": {"oxygen": -1.0, "COAL": -coal_per_o2, "carbon dioxide": coal_per_o2,
                          "water": coal_per_o2 * h2o_per_coal, "nitrogen": coal_per_o2 * n2_per_coal,
                          "sulfur dioxide": coal_per_o2 * so2_per_coal}}]}
    dil_rxn = {"basis": "molar", "items": [{
        "id": "DIL_OXID", "base": "COAL", "conversion": 0.999,
        "stoichiometry": {"COAL": -1.0, "oxygen": -o2_per_coal, "carbon dioxide": 1.0,
                          "water": h2o_per_coal, "nitrogen": n2_per_coal,
                          "sulfur dioxide": so2_per_coal}}]}

    # --- U scaling with load (U = U_d*(m/m_d)^0.78), same law as v1.0 baseline
    if u_scale is None:
        u_scale = (d["steam_tph"] / spec["design"]["steam_tph"]) ** 0.78
    htu = {}
    for k, v in ht.items():
        if isinstance(v, dict) and "U" in v:
            htu[k] = {"A_m2": v["A_m2"], "U": v["U"] * u_scale, "T_h_guess_K": v["T_h_guess_K"]}
    pr = ht["pressure"]
    stream_seq = ["FW"] + (["ECO_LO", "ECO_UP"] if fam == "B" else ["ECO"]) + ["BED_HX"] + \
                 (["SH_L", "SH_FURN", "SH_H"] if fam == "B" else ["SH_FURN", "SH_BACK"]) + ["STM_OUT"]

    units, links = [], []

    def U(uid, profile, **kw):
        units.append(dict(id=uid, profile=profile, **kw))

    def L(a, b):
        links.append([a, b])

    # air / fuel / water sources
    U("PA_SRC", "source", composition={"basis": "molar", "fractions": air},
      values=src(pa_kmol, p_atm, d["air_T_C"] + 273.15))
    U("PA_FAN", "pressure-outlet", values={"SP.P_out_spec": {"value": 1.084, "uom": "bar"}})
    U("SA_SRC", "source", composition={"basis": "molar", "fractions": air},
      values=src(sa_kmol, p_atm, d["air_T_C"] + 273.15))
    U("SA_FAN", "pressure-outlet", values={"SP.P_out_spec": {"value": 1.082, "uom": "bar"}})
    U("COAL", "source", composition={"basis": "molar", "fractions": fuel},
      values=src(fuel_tot, 1.05, 298.15))
    drum = d.get("drum") or {}
    drum_on = bool(drum.get("enabled"))
    p_drum = drum.get("p_drum_bar", d["steam_P_bar"] + 4.0)
    blow = drum.get("blowdown_frac", 0.01)
    p_water = p_drum if drum_on else d["steam_P_bar"]
    # 汽包分支：母管蒸汽流量是锚（给水 = 蒸汽/(1-排污)），不是把给水钉死
    if drum_on:
        fw_kmol = steam_kmol / (1.0 - blow)
    else:
        # 族 B 喷水从给水里分流（不额外加压力边界），给水总量仍 = 母管蒸汽
        fw_kmol = steam_kmol
    U("FW", "source", composition={"basis": "molar", "fractions": {**z, "water": 1.0}},
      values=src(fw_kmol, p_water, d["fw_T_C"] + 273.15))   # v1.x 口径：水侧与母管同压
    if fam == "B" and spray_kmol > 0:
        # 一减/二减：给水分流 -> 两路喷水 -> mixer 混入汽线。
        # 关键：喷水不额外引入压力边界（用 splitter 从 FW 分，不建独立 source），否则 ill-posed。
        U("FW_SPL2", "splitter", values={"ms.SP_split(1).S_spec": {"value": 1.0 - spray_frac}})
        if spray1_tph > 0 and spray2_tph > 0:
            U("SPR_SPL", "splitter", values={"ms.SP_split(1).S_spec":
                                             {"value": spray1_tph / (spray1_tph + spray2_tph)}})
        U("SPRAY1", "mixer"); U("SPRAY2", "mixer")
    U("LEAK1", "source", composition={"basis": "molar", "fractions": air}, values=src(leak1, p_atm, 293.15))
    U("LEAK2", "source", composition={"basis": "molar", "fractions": air}, values=src(leak2, p_atm, 293.15))
    U("MIX_L1", "mixer")
    U("MIX_L2", "mixer")
    U("APH_PA", "heat-exchanger", values=hx_tc(ht["APH_PA"]["T_cold_out_C"]))
    U("APH_SA", "heat-exchanger", values=hx_tc(ht["APH_SA"]["T_cold_out_C"]))
    U("BED_DP", "pressure-difference", values=dp(pr["BED_DP_kPa"]))
    U("MIX_FUEL", "mixer3")
    U("BED_RX", "reactor-conversion", reactions=bed_rxn)
    bed_mode = d.get("bed_mode", "perf")
    if bed_mode == "satvap":
        U("BED_HX", "hx-satvap")          # 冷侧钉 VF=1，潜热全在蒸发段；U 不再是旋钮
    else:
        U("BED_HX", "hx-perf", values=perf(htu["BED_HX"]))
    U("MIX_SA", "mixer")
    U("SA_NOZ", "pressure-difference", values=dp(pr["SA_NOZ_kPa"]))
    U("DIL_RX", "reactor-conversion", reactions=dil_rxn)
    U("FURN_DP", "pressure-difference", values=dp(pr["FURN_DP_kPa"]))
    furn_hx = bool(d.get("furn_hx"))
    furn_mode = d.get("furn_hx_mode", "satvap")
    furn_q = float(d.get("furn_duty_kW") or 0.0)
    if furn_hx and furn_mode == "duty":
        # 定热负荷对（等效上部炉膛水冷壁）：气侧抽 -Q，水侧加 +Q。
        # 两相流不串/不混，避免上次 satvap/perf/parallel 三种接法都 ill-posed 的问题。
        if furn_q <= 0:
            raise SystemExit("furn_hx_mode=duty 需要 furn_duty_kW > 0（单位 kW）")
        U("FURN_HX_CL", "cooler-duty",
          values={"COOL.SP_Q(1).Q": {"value": -furn_q, "uom": "kilojoule_per_second"}})
        U("FURN_HX_HT", "heater-duty",
          values={"HEAT.SP_Q(1).Q": {"value": furn_q, "uom": "kilojoule_per_second"}})
    elif furn_hx:
        # 上部炉膛水冷壁（稀相区蒸发段）：把"最后一段蒸发"从过热器挪回炉膛
        if furn_mode in ("perf", "parallel"):
            U("FURN_HX", "hx-perf", values=perf(htu["FURN_HX"]))
        else:
            U("FURN_HX", "hx-satvap")
    if furn_hx and d.get("furn_hx_mode") == "parallel":
        # 两段蒸发「并联」：给水在省煤器后分成两路，各自蒸发，再汇合去低过（等效汽包分离）
        U("EV_SPL", "splitter", values={"ms.SP_split(1).S_spec": {"value": 1.0 - evap_split}})
        U("EV_MIX", "mixer")
    U("SH_FURN", "hx-perf", values=perf(htu["SH_FURN"]))
    ash_return = d.get("ash_return")
    if ash_return is None:
        ash_return = 0.985
    PROFILES["cyclone"] = F.cyclone(COMPS, ash_return=ash_return)
    PROFILES["cyclone"]["array_port"] = None
    P.PROFILES = PROFILES
    U("CYC", "cyclone")
    U("RCL_PC", "pressure-difference", values=dp(pr["SEAL_kPa"]))
    if fam == "B":
        U("SH_H", "hx-perf", values=perf(htu["SH_H"]))
        U("SH_L", "hx-perf", values=perf(htu["SH_L"]))
        U("ECO_UP", "hx-perf", values=perf(htu["ECO_UP"]))
        U("ECO_LO", "hx-perf", values=perf(htu["ECO_LO"]))
        U("SCR", "pressure-difference", values=dp(ht["SCR"]["dP_kPa"]))
        U("ECO_DP", "pressure-difference", values=dp(pr["ECO_DP_kPa"]))
    else:
        U("SH_BACK", "hx-perf", values=perf(htu["SH_BACK"]))
        U("SH_DP", "pressure-difference", values=dp(pr["SH_DP_kPa"]))
        U("ECO", "hx-perf", values=perf(htu["ECO"]))
        U("ECO_DP", "pressure-difference", values=dp(pr["ECO_DP_kPa"]))
    U("APH_PA_DP", "pressure-difference", values=dp(pr["APH_DP_kPa"]))
    U("APH_SA_DP", "pressure-difference", values=dp(pr["APH_DP_kPa"]))
    U("LOW_ECO", "cooler-temperature",
      values={"COOL.SP_Q(1).SP_H(1).T": {"value": d["exhaust_T_C"], "uom": "degree_celsius"}})
    U("ID_FAN", "pressure-difference", values=dp(pr["ID_FAN_kPa"]))
    U("STACK", "sink", values={"P": {"value": 1.013, "uom": "bar"}})
    U("FLYASH", "sink", values={"P": {"value": 1.0, "uom": "bar"}})
    U("STM_OUT", "sink", values={"P": {"value": d["steam_P_bar"], "uom": "bar"}})
    if drum_on:
        # 集总汽包：给水 -> 饱和汽 + 排污；P_drum 由「母管 + 过热器压降」锚定，钉死 T_sat。
        # 不做下降管再循环（稳态循环倍率消元），因此没有撕裂流。
        U("FW_SPLIT", "splitter", values={"ms.SP_split(1).S_spec": {"value": 1.0 - blow}})
        U("BLOWDOWN", "sink", values={"P": {"value": p_drum, "uom": "bar"}})
        U("STM_DP", "pressure-difference", values=dp(-(p_drum - d["steam_P_bar"]) * 100.0))

    # air path
    L("PA_SRC", "PA_FAN.inlet"); L("PA_FAN.outlet", "APH_PA.inlet_cold")
    L("APH_PA.outlet_cold", "BED_DP.inlet"); L("BED_DP.outlet", "MIX_FUEL.inlet(3)")
    L("SA_SRC", "SA_FAN.inlet"); L("SA_FAN.outlet", "APH_SA.inlet_cold")
    L("APH_SA.outlet_cold", "SA_NOZ.inlet"); L("SA_NOZ.outlet", "MIX_SA.inlet(2)")
    L("COAL", "MIX_FUEL.inlet(1)")
    L("RCL_PC.outlet", "MIX_FUEL.inlet(2)")
    L("CYC.outlet(2)", "RCL_PC.inlet")
    L("CYC.outlet(3)", "FLYASH.inlet")
    # furnace
    L("MIX_FUEL.outlet", "BED_RX.Inlet"); L("BED_RX.Outlet", "BED_HX.inlet_hot")
    L("BED_HX.outlet_hot", "MIX_SA.inlet(1)"); L("MIX_SA.outlet", "DIL_RX.Inlet")
    L("DIL_RX.Outlet", "FURN_DP.inlet")
    if furn_hx and furn_mode == "duty":
        L("FURN_DP.outlet", "FURN_HX_CL.inlet")
        L("FURN_HX_CL.outlet", "SH_FURN.inlet_hot")
    elif furn_hx:
        L("FURN_DP.outlet", "FURN_HX.inlet_hot")
        L("FURN_HX.outlet_hot", "SH_FURN.inlet_hot")
    else:
        L("FURN_DP.outlet", "SH_FURN.inlet_hot")
    L("SH_FURN.outlet_hot", "CYC.inlet")
    # tail gas + cold chain
    if fam == "B":
        L("CYC.outlet(1)", "SH_H.inlet_hot")
        L("SH_H.outlet_hot", "SH_L.inlet_hot")
        L("SH_L.outlet_hot", "ECO_UP.inlet_hot")
        L("ECO_UP.outlet_hot", "SCR.inlet")
        L("SCR.outlet", "ECO_LO.inlet_hot")
        L("ECO_LO.outlet_hot", "ECO_DP.inlet")
        L("ECO_DP.outlet", "APH_PA.inlet_hot")
        # 给水：无喷水时直接进 ECO_LO；有喷水时先分流（喷水从给水里抽，不新增压力边界）
        if spray_kmol > 0:
            L("FW", "FW_SPL2.Inlet")
            L("FW_SPL2.Outlet(1)", "ECO_LO.inlet_cold")
        else:
            L("FW", "ECO_LO.inlet_cold")
        L("ECO_LO.outlet_cold", "ECO_UP.inlet_cold")
        # 蒸发面：定热负荷对 / 串联（默认）/ 并联（等效汽包分离）
        if furn_hx and furn_mode == "duty":
            L("ECO_UP.outlet_cold", "BED_HX.inlet_cold")
            L("BED_HX.outlet_cold", "FURN_HX_HT.inlet")
            L("FURN_HX_HT.outlet", "SH_L.inlet_cold")
        elif furn_hx and furn_mode == "parallel":
            L("ECO_UP.outlet_cold", "EV_SPL.Inlet")
            L("EV_SPL.Outlet(1)", "BED_HX.inlet_cold")
            L("EV_SPL.Outlet(2)", "FURN_HX.inlet_cold")
            L("BED_HX.outlet_cold", "EV_MIX.inlet(1)")
            L("FURN_HX.outlet_cold", "EV_MIX.inlet(2)")
            L("EV_MIX.outlet", "SH_L.inlet_cold")
        elif furn_hx:
            L("ECO_UP.outlet_cold", "BED_HX.inlet_cold")
            L("BED_HX.outlet_cold", "FURN_HX.inlet_cold")
            L("FURN_HX.outlet_cold", "SH_L.inlet_cold")
        else:
            L("ECO_UP.outlet_cold", "BED_HX.inlet_cold")
            L("BED_HX.outlet_cold", "SH_L.inlet_cold")
        # 减温水：低过出口 -> 一减(mixer) -> 屏过 -> 二减(mixer) -> 高过
        if spray_kmol > 0:
            L("SH_L.outlet_cold", "SPRAY1.inlet(1)")
            L("SPRAY1.outlet", "SH_FURN.inlet_cold")
            L("SH_FURN.outlet_cold", "SPRAY2.inlet(1)")
            L("SPRAY2.outlet", "SH_H.inlet_cold")
            if spray1_tph > 0 and spray2_tph > 0:
                L("FW_SPL2.Outlet(2)", "SPR_SPL.Inlet")
                L("SPR_SPL.Outlet(1)", "SPRAY1.inlet(2)")
                L("SPR_SPL.Outlet(2)", "SPRAY2.inlet(2)")
            elif spray1_tph > 0:
                L("FW_SPL2.Outlet(2)", "SPRAY1.inlet(2)")
            else:
                L("FW_SPL2.Outlet(2)", "SPRAY2.inlet(2)")
        else:
            L("SH_L.outlet_cold", "SH_FURN.inlet_cold")
            L("SH_FURN.outlet_cold", "SH_H.inlet_cold")
        L("SH_H.outlet_cold", "STM_OUT.inlet")
    else:
        L("CYC.outlet(1)", "SH_BACK.inlet_hot")
        L("SH_BACK.outlet_hot", "SH_DP.inlet")
        L("SH_DP.outlet", "ECO.inlet_hot")
        L("ECO.outlet_hot", "ECO_DP.inlet")
        L("ECO_DP.outlet", "APH_PA.inlet_hot")
        L("FW", "ECO.inlet_cold")
        if drum_on:
            L("ECO.outlet_cold", "FW_SPLIT.Inlet")
            L("FW_SPLIT.Outlet(1)", "BED_HX.inlet_cold")
            L("FW_SPLIT.Outlet(2)", "BLOWDOWN.inlet")
        else:
            L("ECO.outlet_cold", "BED_HX.inlet_cold")
        if furn_hx:
            L("BED_HX.outlet_cold", "FURN_HX.inlet_cold")
            L("FURN_HX.outlet_cold", "SH_FURN.inlet_cold")
        else:
            L("BED_HX.outlet_cold", "SH_FURN.inlet_cold")
        L("SH_FURN.outlet_cold", "SH_BACK.inlet_cold")
        if drum_on:
            L("SH_BACK.outlet_cold", "STM_DP.inlet")
            L("STM_DP.outlet", "STM_OUT.inlet")
        else:
            L("SH_BACK.outlet_cold", "STM_OUT.inlet")
    L("APH_PA.outlet_hot", "MIX_L1.inlet(1)"); L("LEAK1", "MIX_L1.inlet(2)")
    L("MIX_L1.outlet", "APH_PA_DP.inlet"); L("APH_PA_DP.outlet", "APH_SA.inlet_hot")
    L("APH_SA.outlet_hot", "MIX_L2.inlet(1)"); L("LEAK2", "MIX_L2.inlet(2)")
    L("MIX_L2.outlet", "APH_SA_DP.inlet"); L("APH_SA_DP.outlet", "LOW_ECO.inlet")
    L("LOW_ECO.outlet", "ID_FAN.inlet"); L("ID_FAN.outlet", "STACK.inlet")

    out = pathlib.Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists():
        out.unlink()
    spec_out = {"name": spec["id"].replace("-", "_"), "process": "Design", "horizon": 0,
                "properties": {"name": "CFB_Package", "components": COMPS, "databank": "dippr2021"},
                "units": units, "connections": links}
    info = P.build(spec_out, out)

    from xml.etree import ElementTree as ET
    tree = ET.parse(str(out))
    root = tree.getroot()
    have = {sp.get("name") for sp in root.findall("SearchableProject")}
    for lib in ("gML Control", "gML Signal"):
        if lib not in have:
            ET.SubElement(root, "SearchableProject", name=lib)
    for u in root.iter("Unit"):
        if u.get("name") not in ("FW", "SPRAY_W1", "SPRAY_W2"):
            continue
        s = u.find("Specification")
        for v in s.findall("Value"):
            if v.get("name") == "phys_prop":
                v.set("value", "WATER_Package.pfo")
        for dd in list(s.findall("DistributedValue")):
            if dd.get("name") == "SP_F_w.molar_fraction":
                s.remove(dd)
        dd = ET.SubElement(s, "DistributedValue", name="SP_F_w.molar_fraction",
                           dimensions="1", possiblyTruncated="false", uom="mole_per_mole")
        ET.SubElement(dd, "Datum", indices="0", value="1")
    tree.write(str(out), encoding="UTF-8", xml_declaration=True)

    info.update({"boiler": spec["id"], "family": fam, "steam_tph": d["steam_tph"],
                 "coal_tph": coal_tph, "coal_from_eta": coal_from_eta, "eta": d["eta"],
                 "alpha": d["alpha"], "pa_share": d["pa_share"], "u_scale": round(u_scale, 4),
                 "air_kmol_s": round(air_kmol, 5), "steam_kmol_s": round(steam_kmol, 5),
                 "spray1_tph": spray1_tph, "spray2_tph": spray2_tph, "furn_hx": bool(furn_hx),
                 "furn_hx_mode": furn_mode, "furn_q_kW": furn_q,
                 "o2_per_coal": o2_per_coal, "coal_mw": mw_coal,
                 "hw": "af_ratio=%.4f" % (air_kmol / coal_kmol), "out": str(out)})
    return info


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--boiler", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--steam", type=float, default=None)
    ap.add_argument("--coal", type=float, default=None)
    ap.add_argument("--alpha", type=float, default=None)
    ap.add_argument("--pa-share", type=float, default=None)
    ap.add_argument("--u-scale", type=float, default=None)
    ap.add_argument("--fw-T", type=float, default=None)
    ap.add_argument("--exhaust-T", type=float, default=None)
    ap.add_argument("--qnet", type=float, default=None)
    ap.add_argument("--p-out", type=float, default=None)
    ap.add_argument("--bed-mode", default=None, choices=["perf", "satvap"])
    ap.add_argument("--furn-hx", action="store_true", default=None)
    ap.add_argument("--no-furn-hx", dest="furn_hx", action="store_false", default=None)
    ap.add_argument("--furn-hx-mode", default=None, choices=["satvap", "perf", "duty", "parallel"])
    ap.add_argument("--furn-q", type=float, default=None,
                    help="定热负荷对的热负荷 kW（气侧抽热/水侧加热，furn_hx_mode=duty 时必填）")
    ap.add_argument("--drum", action="store_true")
    ap.add_argument("--p-drum", type=float, default=None)
    ap.add_argument("--blowdown", type=float, default=None)
    ap.add_argument("--ash-return", type=float, default=None)
    ap.add_argument("--spray1", type=float, default=None, help="一减喷水 t/h（母管流量里扣）")
    ap.add_argument("--spray2", type=float, default=None, help="二减喷水 t/h")
    ap.add_argument("--t-spray1", type=float, default=None, help="一减后汽温 ℃（汽线冷却器出口）")
    ap.add_argument("--t-spray2", type=float, default=None, help="二减后汽温 ℃")
    ap.add_argument("--evap-split", type=float, default=None,
                    help="并联两段蒸发时进炉膛水冷壁的给水份额（其余进密相床）")
    a = ap.parse_args()
    spec = ROOT / "boilers" / (a.boiler + ".json")
    if not spec.exists():
        spec = pathlib.Path(a.boiler)
    info = build(spec, a.out, steam=a.steam, coal=a.coal, alpha=a.alpha,
                 pa_share=a.pa_share, u_scale=a.u_scale, fw_T=a.fw_T,
                 low_eco_T=a.exhaust_T, qnet=a.qnet, p_out=a.p_out, bed_mode=a.bed_mode,
                 spray1=a.spray1, spray2=a.spray2, t_spray1=a.t_spray1, t_spray2=a.t_spray2,
                 evap_split=a.evap_split, furn_q=a.furn_q,
                 furn_hx=True if a.furn_hx else None, furn_hx_mode=a.furn_hx_mode,
                 drum=True if a.drum else None, p_drum=a.p_drum, blowdown=a.blowdown,
                 ash_return=a.ash_return)
    print(json.dumps(info, ensure_ascii=False))


if __name__ == "__main__":
    main()
