# -*- coding: utf-8 -*-
"""Build the CLOSED-recycle CFB110 v1.5 flowsheet (gPROMS Process 2022.1).

Differences from CFB110_v14 (open loop):
  * ASH_RET source removed; CYCLONE outlet(2) -> RCL_BRK -> MIX_FUEL.inlet(2)
  * circulation ratio is no longer an input: it is set by the cyclone ash_return
    fraction (CR = w_ash * r / (1 - r), w_ash = 0.3365)
  * bed temperature is no longer pinned by an ash-return temperature spec
"""
import json, pathlib, sys
sys.path.insert(0, r"C:/Users/zhang/.dsh/skills/gproms-native-process/scripts")
sys.path.insert(0, r"E:/FieldProject/FuChunJiang_ReDian/_work/gproms")
import project as P, cfbprofiles as F, cfbmaterial, cfbwater

ASSETS = pathlib.Path(r"C:/Users/zhang/.dsh/skills/gproms-native-process/assets")
BASE = json.loads((ASSETS / "profiles.json").read_text(encoding="utf-8"))
COMPS = ["water", "nitrogen", "oxygen", "carbon dioxide", "sulfur dioxide", "COAL", "ASH"]
MEA = r"E:/Program Files/PSE/ProcessAcademicTeaching_2022.1.0.55255/examples/AML-GLC/Post combustion MEA capture plant.gPJ-PB"


def _arg(name, default):
    for _i, _a in enumerate(sys.argv):
        if _a == name:
            return type(default)(sys.argv[_i + 1])
    return default


ASH_RETURN = _arg("--ash-return", 0.985)
NO_BREAKER = "--no-breaker" in sys.argv
STEAM_T_H = _arg("--steam", 142.2)
COAL_T_H = _arg("--coal", 23.50)
U4 = [float(x) for x in _arg("--u", "39.7,50,50,50").split(",")]
SEAL_KPA = _arg("--seal", 7.0)


def cpy(name):
    return json.loads(json.dumps(BASE[name]))


def strify(recs):
    return [{**{k: (v if k in ("tag", "data") else str(v)) for k, v in r.items()}} for r in recs]


def prof(model, settings, ports, size):
    return {"model": model, "library": F.LIB.get(model, "gML Basics"), "ports": ports,
            "settings": strify(settings), "ums_version": 10, "size": list(size),
            "required": [], "array_port": None}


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
P_HXH = F.profile_from(CCS, "STR_HX")
for _r in P_HXH["settings"]:
    if _r.get("name") == "HX.Cold stream thermal specification":
        _r["value"] = "HX.SP_H_c.Saturated vapour (Vapour fraction = 1)"
P_HXH["settings"] += [
    {"tag": "ConfigurationMode", "name": "HX.Condensation or evaporation in heat exchanger",
     "value": "HX.Cold_side_condensation_evaporation"},
    {"tag": "ConfigurationMode", "name": "HX.Cold side boiling point range", "value": "HX.Wide_cold"}]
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
P_COOL = cpy("cooler-temperature")
P_COOL["settings"] = [x for x in P_COOL["settings"] if x.get("name") != "COOL.Thermal specification"]
P_COOL["settings"] += [
    {"tag": "ConfigurationMode", "name": "COOL.Duty specification", "value": "COOL.Specified"},
    {"tag": "ConfigurationMode", "name": "COOL.Thermal specification", "value": "COOL.Heat duty"},
    {"tag": "Value", "name": "COOL.SP_Q(1).Q", "value": "0", "uom": "kilojoule_per_second"}]
P_COOL["required"] = []
P_RX = cpy("reactor-conversion")
P_RX["settings"] = [x for x in P_RX["settings"] if x.get("name") != "ms.Thermal specification"]
P_RX["settings"].append({"tag": "ConfigurationMode", "name": "ms.Thermal specification",
                         "value": "ms.Adiabatic operation"})
P_RX["settings"] = [x for x in P_RX["settings"]
                    if x.get("mode") != "ms.Not adiabatic operation"
                    and x.get("name") != "ms.SP_Q(1).SP_H(1).T"]
P_RX["settings"].append({"tag": "ActiveMode", "mode": "ms.Adiabatic operation Option enabled"})
P_RX["settings"].append({"tag": "ActiveMode", "mode": "ms.Heat duty specification active"})
for _r in P_RX["settings"]:
    if _r.get("name") == "ms.Mode":
        _r["value"] = "ms.Flow-driven"
P_RX["required"] = []

# performance heat exchanger: A, U and a hot-side temperature guess only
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

# recycle breaker (tear unit): carries the circulating ash back to the bed
P_RCL = F.profile_from(MEA, "rb1")
for _r in P_RCL["settings"]:
    if _r.get("name") == "pressure":
        _r["value"] = "1.05"
        _r["uom"] = "bar"
    elif _r.get("name") == "SP_F_w.mass_flowrate":
        _r["value"] = "146.3"
        _r["uom"] = "kilogram_per_second"
    elif _r.get("name") == "SP_H.T":
        _r["value"] = "1173.15"
        _r["uom"] = "kelvin"
    elif _r.get("name") == "SP_F_w.mass_fraction":
        _r["data"] = [{"indices": str(i), "value": ("1" if c == "ASH" else "0")} for i, c in enumerate(COMPS)]
        _r["dimensions"] = str(len(COMPS))

P_CS = F.cyclone(COMPS, ash_return=ASH_RETURN)
P_PO = cpy("pressure-outlet")
P_PO["settings"] = [x for x in P_PO["settings"] if x.get("name") != "SP.Specification mode"]
P_PO["settings"].append({"tag": "ConfigurationMode", "name": "Mode",
                         "value": "Pressure-driven (flow-driven initialisation)"})
P_PI = cpy("pressure-difference")
P_PI["settings"] = [x for x in P_PI["settings"] if x.get("name") != "SP.Specification mode"]
P_PI["settings"].append({"tag": "ConfigurationMode", "name": "Mode",
                         "value": "Pressure-driven (flow-driven initialisation)"})

PROFILES = {"source": P_SRC, "sink": P_SINK, "mixer": P_MIX2, "mixer3": P_MIX3,
            "cooler-temperature": cpy("cooler-temperature"), "cooler-duty": P_COOL,
            "hx-h": P_HXH, "hx-perf": _hx_perf, "recycle": P_RCL, "heat-exchanger": P_HX,
            "cyclone": P_CS, "pressure-outlet": P_PO, "pressure-difference": P_PI,
            "reactor-conversion": P_RX}
for _p in PROFILES.values():
    _p["array_port"] = None
P.PROFILES = PROFILES


def _dual_pack(project, name, components, databank):
    cfbmaterial.add_property_pack(project, name, components, databank)
    cfbwater.add_water_pack(project, "WATER_Package", ["water"], databank)


P.add_property_pack = _dual_pack

# ---------------- design data ----------------
PA_SHARE, LEAK_FRAC = _arg("--pa-share", 0.55), 0.03
ALPHA = _arg("--alpha", 1.2)
COAL_KGS = COAL_T_H * 1000 / 3600.0
MW_COAL_EFF = 14.8272 / 0.581
ASH_MW, H2O_MW = 60.0, 18.015
O2_PER_COAL = 1.1848
COAL_KMOL = COAL_KGS / MW_COAL_EFF
ASH_IN_KMOL = 0.3365 * COAL_KGS / ASH_MW
H2O_KMOL = 0.0825 * COAL_KGS / H2O_MW
FUEL_TOT = COAL_KMOL + ASH_IN_KMOL + H2O_KMOL
ZERO = {c: 0.0 for c in COMPS}
FUEL = {**ZERO, "COAL": COAL_KMOL / FUEL_TOT, "ASH": ASH_IN_KMOL / FUEL_TOT, "water": H2O_KMOL / FUEL_TOT}
AIR_KMOL = COAL_KMOL * O2_PER_COAL * ALPHA / 0.21
PA_KMOL, SA_KMOL = AIR_KMOL * PA_SHARE, AIR_KMOL * (1 - PA_SHARE)
AIR = {**ZERO, "oxygen": 0.21, "nitrogen": 0.78, "water": 0.0097, "carbon dioxide": 0.0003}
STEAM_KMOL = STEAM_T_H * 1000 / 3600.0 / H2O_MW
GAS_KMOL = AIR_KMOL + COAL_KMOL * 0.995
LEAK1_KMOL = GAS_KMOL * LEAK_FRAC
LEAK2_KMOL = GAS_KMOL * LEAK_FRAC * (1 + LEAK_FRAC)
ASH_CIRC_KMOL = 22.4 * COAL_KGS / ASH_MW
P_ATM = 1.013


NO_BREAKER = "--no-breaker" in sys.argv
def arg(name, default):
    for _i, _a in enumerate(sys.argv):
        if _a == name:
            return type(default)(sys.argv[_i + 1])
    return default


STEAM_T_H = arg("--steam", 142.2)
COAL_T_H = arg("--coal", 23.50)
ASH_RETURN = arg("--ash-return", 0.985)
U4 = [float(x) for x in arg("--u", "39.7,50,50,50").split(",")]
SEAL_KPA = arg("--seal", 7.0)     # loop-seal pressure rise ~ bed pressure drop


def src(flow, p, t):
    return {"pressure": {"value": p, "uom": "bar"}, "SP_H.T": {"value": t, "uom": "kelvin"},
            "SP_F_w.molar_flowrate": {"value": flow * 3600.0, "uom": "kilomole_per_hour"},
            "SP.flow_scale": {"value": 100.0, "uom": "kilogram_per_second"}}


def hx(tc=None):
    v = {}
    if tc is not None:
        v["HX.SP_H_c.T"] = {"value": tc, "uom": "degree_celsius"}
    return v


def perf(a, u, th):
    return {"HX.A_spec": {"value": a, "uom": "square_metre"},
            "HX.U_spec": {"value": u, "uom": "watt_per_square_metre_kelvin"},
            "HX.T_h_spec": {"value": th, "uom": "kelvin"}}


BED_RXN = {"basis": "molar", "items": [{"id": "BED_OXID", "base": "oxygen", "conversion": 0.97,
    "stoichiometry": {"oxygen": -1.0, "COAL": -0.8440, "carbon dioxide": 0.8440,
                      "water": 0.3739, "nitrogen": 0.00768, "sulfur dioxide": 0.006752}}]}
DIL_RXN = {"basis": "molar", "items": [{"id": "DIL_OXID", "base": "COAL", "conversion": 0.999,
    "stoichiometry": {"COAL": -1.0, "oxygen": -1.1848, "carbon dioxide": 1.0,
                      "water": 0.443, "nitrogen": 0.0091, "sulfur dioxide": 0.008}}]}

units = [
    dict(id="PA_SRC", profile="source", composition={"basis": "molar", "fractions": AIR}, values=src(PA_KMOL, P_ATM, 293.15)),
    dict(id="PA_FAN", profile="pressure-outlet", values={"SP.P_out_spec": {"value": 1.084, "uom": "bar"}}),
    dict(id="SA_SRC", profile="source", composition={"basis": "molar", "fractions": AIR}, values=src(SA_KMOL, P_ATM, 293.15)),
    dict(id="SA_FAN", profile="pressure-outlet", values={"SP.P_out_spec": {"value": 1.082, "uom": "bar"}}),
    dict(id="COAL", profile="source", composition={"basis": "molar", "fractions": FUEL}, values=src(FUEL_TOT, 1.05, 298.15)),
    dict(id="FW", profile="source", composition={"basis": "molar", "fractions": {**ZERO, "water": 1.0}},
         values=src(STEAM_KMOL, 99.0, 431.15)),
    dict(id="LEAK1", profile="source", composition={"basis": "molar", "fractions": AIR}, values=src(LEAK1_KMOL, P_ATM, 293.15)),
    dict(id="LEAK2", profile="source", composition={"basis": "molar", "fractions": AIR}, values=src(LEAK2_KMOL, P_ATM, 293.15)),
    dict(id="MIX_L1", profile="mixer"),
    dict(id="MIX_L2", profile="mixer"),
    dict(id="APH_PA", profile="heat-exchanger", values=hx(tc=155.0)),
    dict(id="APH_SA", profile="heat-exchanger", values=hx(tc=153.0)),
    dict(id="BED_DP", profile="pressure-difference", values={"SP.PI_spec": {"value": -7.0, "uom": "kilopascal"}}),
    dict(id="MIX_FUEL", profile="mixer3"),
    dict(id="BED_RX", profile="reactor-conversion", reactions=BED_RXN),
    dict(id="BED_HX", profile="hx-perf", values=perf(1550.0, U4[0], 1223.15)),
    dict(id="MIX_SA", profile="mixer"),
    dict(id="SA_NOZ", profile="pressure-difference", values={"SP.PI_spec": {"value": -7.0, "uom": "kilopascal"}}),
    dict(id="DIL_RX", profile="reactor-conversion", reactions=DIL_RXN),
    dict(id="FURN_DP", profile="pressure-difference", values={"SP.PI_spec": {"value": -0.5, "uom": "kilopascal"}}),
    dict(id="SH_FURN", profile="hx-perf", values=perf(590.0, U4[1], 1241.15)),
    dict(id="CYC", profile="cyclone"),
    dict(id="RCL_BRK", profile="recycle") if not NO_BREAKER else None,
    dict(id="RCL_PC", profile="pressure-difference", values={"SP.PI_spec": {"value": SEAL_KPA, "uom": "kilopascal"}}) if NO_BREAKER else None,
    dict(id="SH_BACK", profile="hx-perf", values=perf(780.0, U4[2], 1006.15)),
    dict(id="SH_DP", profile="pressure-difference", values={"SP.PI_spec": {"value": -0.1, "uom": "kilopascal"}}),
    dict(id="ECO", profile="hx-perf", values=perf(1980.0, U4[3], 586.15)),
    dict(id="ECO_DP", profile="pressure-difference", values={"SP.PI_spec": {"value": -0.1, "uom": "kilopascal"}}),
    dict(id="APH_PA_DP", profile="pressure-difference", values={"SP.PI_spec": {"value": -0.25, "uom": "kilopascal"}}),
    dict(id="APH_SA_DP", profile="pressure-difference", values={"SP.PI_spec": {"value": -0.25, "uom": "kilopascal"}}),
    dict(id="LOW_ECO", profile="cooler-temperature", values={"COOL.SP_Q(1).SP_H(1).T": {"value": 136.0, "uom": "degree_celsius"}}),
    dict(id="ID_FAN", profile="pressure-difference", values={"SP.PI_spec": {"value": 1.3, "uom": "kilopascal"}}),
    dict(id="STACK", profile="sink", values={"P": {"value": 1.013, "uom": "bar"}}),
    dict(id="FLYASH", profile="sink", values={"P": {"value": 1.0, "uom": "bar"}}),
    dict(id="STM_OUT", profile="sink", values={"P": {"value": 99.0, "uom": "bar"}}),
]
links = [
    ["PA_SRC", "PA_FAN.inlet"], ["PA_FAN.outlet", "APH_PA.inlet_cold"],
    ["APH_PA.outlet_cold", "BED_DP.inlet"], ["BED_DP.outlet", "MIX_FUEL.inlet(3)"],
    ["SA_SRC", "SA_FAN.inlet"], ["SA_FAN.outlet", "APH_SA.inlet_cold"],
    ["APH_SA.outlet_cold", "SA_NOZ.inlet"], ["SA_NOZ.outlet", "MIX_SA.inlet(2)"],
    ["COAL", "MIX_FUEL.inlet(1)"],
    ["RCL_BRK.outlet", "MIX_FUEL.inlet(2)"] if not NO_BREAKER else ["RCL_PC.outlet", "MIX_FUEL.inlet(2)"],
    ["CYC.outlet(2)", "RCL_PC.inlet"] if NO_BREAKER else None,
    ["MIX_FUEL.outlet", "BED_RX.Inlet"], ["BED_RX.Outlet", "BED_HX.inlet_hot"],
    ["BED_HX.outlet_hot", "MIX_SA.inlet(1)"], ["MIX_SA.outlet", "DIL_RX.Inlet"],
    ["DIL_RX.Outlet", "FURN_DP.inlet"], ["FURN_DP.outlet", "SH_FURN.inlet_hot"],
    ["SH_FURN.outlet_hot", "CYC.inlet"], ["CYC.outlet(1)", "SH_BACK.inlet_hot"],
    ["CYC.outlet(2)", "RCL_BRK.inlet"] if not NO_BREAKER else None,
    ["CYC.outlet(3)", "FLYASH.inlet"],
    ["SH_BACK.outlet_hot", "SH_DP.inlet"], ["SH_DP.outlet", "ECO.inlet_hot"],
    ["ECO.outlet_hot", "ECO_DP.inlet"], ["ECO_DP.outlet", "APH_PA.inlet_hot"],
    ["APH_PA.outlet_hot", "MIX_L1.inlet(1)"], ["LEAK1", "MIX_L1.inlet(2)"], ["MIX_L1.outlet", "APH_PA_DP.inlet"], ["APH_PA_DP.outlet", "APH_SA.inlet_hot"],
    ["APH_SA.outlet_hot", "MIX_L2.inlet(1)"], ["LEAK2", "MIX_L2.inlet(2)"], ["MIX_L2.outlet", "APH_SA_DP.inlet"], ["APH_SA_DP.outlet", "LOW_ECO.inlet"], ["LOW_ECO.outlet", "ID_FAN.inlet"],
    ["ID_FAN.outlet", "STACK.inlet"],
    ["FW", "ECO.inlet_cold"], ["ECO.outlet_cold", "BED_HX.inlet_cold"],
    ["BED_HX.outlet_cold", "SH_FURN.inlet_cold"], ["SH_FURN.outlet_cold", "SH_BACK.inlet_cold"],
    ["SH_BACK.outlet_cold", "STM_OUT.inlet"],
]
units = [u for u in units if u is not None]
links = [l for l in links if l is not None]
spec = {"name": "CFB110", "process": "Design", "horizon": 0,
        "properties": {"name": "CFB_Package", "components": COMPS, "databank": "dippr2021"},
        "units": units, "connections": links}
out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "CFB110_loop.gPJ-PB")
if out.exists():
    out.unlink()
info = P.build(spec, out)
info.update({"air_kmol_s": AIR_KMOL, "coal_kg_s": COAL_KGS, "steam_kmol_s": STEAM_KMOL,
             "ash_in_kmol_s": ASH_IN_KMOL, "ash_circ_kmol_s": ASH_CIRC_KMOL,
             "circulation_ratio": ASH_CIRC_KMOL / ASH_IN_KMOL})

from xml.etree import ElementTree as ET
tree = ET.parse(str(out))
root = tree.getroot()
EXISTING = {sp.get("name") for sp in root.findall("SearchableProject")}
for lib in ("gML Control", "gML Signal"):
    if lib not in EXISTING:
        ET.SubElement(root, "SearchableProject", name=lib)
for u in root.iter("Unit"):
    if u.get("name") != "FW":
        continue
    s = u.find("Specification")
    for v in s.findall("Value"):
        if v.get("name") == "phys_prop":
            v.set("value", "WATER_Package.pfo")
    for d in list(s.findall("DistributedValue")):
        if d.get("name") == "SP_F_w.molar_fraction":
            s.remove(d)
    d = ET.SubElement(s, "DistributedValue", name="SP_F_w.molar_fraction",
                      dimensions="1", possiblyTruncated="false", uom="mole_per_mole")
    ET.SubElement(d, "Datum", indices="0", value="1")
tree.write(str(out), encoding="UTF-8", xml_declaration=True)
print(json.dumps(info, ensure_ascii=False))
