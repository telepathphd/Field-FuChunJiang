
"""Build the single-boiler CFB mechanistic flowsheet (gPROMS Process 2022.1). v2."""
import json, pathlib, sys
sys.path.insert(0, r"C:/Users/zhang/.dsh/skills/gproms-native-process/scripts")
sys.path.insert(0, r"E:/FieldProject/FuChunJiang_ReDian/_work/gproms")
import project as P, cfbprofiles as F, cfbmaterial, cfbwater

ASSETS = pathlib.Path(r"C:/Users/zhang/.dsh/skills/gproms-native-process/assets")
BASE = json.loads((ASSETS / "profiles.json").read_text(encoding="utf-8"))
COMPS = ["water", "nitrogen", "oxygen", "carbon dioxide", "sulfur dioxide", "COAL", "ASH"]

def cpy(name):
    return json.loads(json.dumps(BASE[name]))

def strify(recs):
    return [{**{k: (v if k in ("tag", "data") else str(v)) for k, v in r.items()}} for r in recs]

def prof(model, settings, ports, size):
    return {"model": model, "library": F.LIB.get(model, "gML Basics"), "ports": ports,
            "settings": strify(settings), "ums_version": 10, "size": list(size),
            "required": [], "array_port": None}

# profiles
P_SRC = cpy("source"); P_SRC["ums_version"] = P_SRC.get("ums_version", 10)
P_SINK = cpy("sink"); P_SINK["ums_version"] = P_SINK.get("ums_version", 10)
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
P_HXH = F.profile_from(CCS, "STR_HX")
P_COOL = cpy("cooler-temperature")
P_COOL["settings"] = [x for x in P_COOL["settings"]
                      if x.get("name") != "COOL.Thermal specification"]
P_COOL["settings"] += [
    {"tag": "ConfigurationMode", "name": "COOL.Duty specification", "value": "COOL.Specified"},
    {"tag": "ConfigurationMode", "name": "COOL.Thermal specification", "value": "COOL.Heat duty"},
    {"tag": "Value", "name": "COOL.SP_Q(1).Q", "value": "0", "uom": "kilojoule_per_second"},
]
P_COOL["required"] = []
for _r in P_HXH["settings"]:
    if _r.get("name") == "HX.Cold stream thermal specification":
        _r["value"] = "HX.SP_H_c.Enthalpy"
P_HX["size"] = [74, 62]
P_HX["settings"] = [x for x in P_HX["settings"]
                    if x.get("name") not in ("HX.Hot stream thermal specification", "HX.Thermal specification")]
P_HX["settings"] += [
    {"tag": "ConfigurationMode", "name": "HX.Cold stream thermal specification", "value": "HX.SP_H_c.Temperature"},
    {"tag": "ConfigurationMode", "name": "HX.Flow configuration", "value": "HX.Counter-current"},
    {"tag": "ConfigurationMode", "name": "HX.Thermal specification", "value": "HX.Cold stream specification"},
]
P_HX["required"] = []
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
P_CS = F.cyclone(COMPS)
CCGT = "gML Power/CCGT flowsheet.gPJ-PB"
P_ECO = F.profile_from(CCGT, "Economiser")
P_SHF = F.profile_from(CCGT, "Superheater")
_hx_h = F.profile_from("Application areas/Carbon capture and storage/Whole chain CCS.gPJ-PB", "STR_HX")
for _r in _hx_h["settings"]:
    if _r.get("name") == "HX.Cold stream thermal specification":
        _r["value"] = "HX.SP_H_c.Enthalpy"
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
    {"tag": "ConfigurationMode", "name": "HX.Cold side boiling point range", "value": "HX.Wide_cold"},
]
for _r in _hx_h["settings"]:
    if _r.get("name") == "HX.Cold stream thermal specification":
        _r["value"] = "HX.SP_H_c.Saturated vapour (Vapour fraction = 1)"
_hx_h["settings"] += [
    {"tag": "ConfigurationMode", "name": "HX.Condensation or evaporation in heat exchanger",
     "value": "HX.Cold_side_condensation_evaporation"},
    {"tag": "ConfigurationMode", "name": "HX.Cold side boiling point range", "value": "HX.Wide_cold"},
]
P_EVA = F.profile_from(CCGT, "Evaporator")
ROBUST_IP = "IP_Automatic_Robust_Design"
for _p in (P_ECO, P_SHF, P_EVA):
    _found = False
    for _r in _p["settings"]:
        if _r.get("name") == "Initialisation procedure":
            _r["value"] = ROBUST_IP
            _found = True
    if not _found:
        _p["settings"].append({"tag": "ConfigurationMode", "name": "Initialisation procedure",
                               "value": ROBUST_IP})
P_PO = cpy("pressure-outlet")
P_PO["settings"] = [x for x in P_PO["settings"] if x.get("name") != "SP.Specification mode"]
P_PO["settings"].append({"tag": "ConfigurationMode", "name": "Mode",
                         "value": "Pressure-driven (flow-driven initialisation)"})
P_PI = cpy("pressure-difference")
P_PI["settings"] = [x for x in P_PI["settings"] if x.get("name") != "SP.Specification mode"]
P_PI["settings"].append({"tag": "ConfigurationMode", "name": "Mode",
                         "value": "Pressure-driven (flow-driven initialisation)"})

PROFILES = {"cooler-temperature": cpy("cooler-temperature"),"heater-duty": cpy("heater-duty"), "source": P_SRC, "sink": P_SINK, "mixer": P_MIX2, "mixer3": P_MIX3,
            "heat-exchanger": P_HX, "hx-h": P_HXH, "cooler-duty": P_COOL, "hx": F.profile_from("Application areas/Carbon capture and storage/Whole chain CCS.gPJ-PB", "STR_HX"),
    "hx-perf": _hx_perf,
    "hx-h": _hx_h, "cyclone": F.cyclone(COMPS), "pressure-outlet": P_PO, "pressure-difference": P_PI, "reactor-conversion": P_RX, "component-splitter": P_CS,
            "pressure-outlet": P_PO, "pressure-difference": P_PI}
for _p in PROFILES.values():
    _p["array_port"] = None
P.PROFILES = PROFILES
def _dual_pack(project, name, components, databank):
    cfbmaterial.add_property_pack(project, name, components, databank)
    cfbwater.add_water_pack(project, "WATER_Package", ["water"], databank)
P.add_property_pack = _dual_pack

# ---------------- design data (2# boiler UG-110/9.8-M2, MCR 143 t/h) ----------------
PA_SHARE = 0.55
LEAK_FRAC = 0.03
CIRC_RATIO = 22.0
ASH_RET_T = 1183.15
COAL_T_H = 23.85
MW_COAL = 14.8272
MW_COAL_EFF = 14.8272 / 0.581   # kg coal per kmol of COAL pseudo-component
ASH_MW, H2O_MW = 60.0, 18.015
ALPHA = 1.2
O2_PER_COAL = 1.1848
COAL_KGS = COAL_T_H * 1000 / 3600.0
COAL_KMOL = COAL_KGS / MW_COAL_EFF
ASH_KMOL = 0.3365 * COAL_KGS / ASH_MW
H2O_KMOL = 0.0825 * COAL_KGS / H2O_MW
FUEL_TOT = COAL_KMOL + ASH_KMOL + H2O_KMOL
ZERO = {"water": 0.0, "nitrogen": 0.0, "oxygen": 0.0, "carbon dioxide": 0.0,
        "sulfur dioxide": 0.0, "COAL": 0.0, "ASH": 0.0}
FUEL = {**ZERO, "COAL": COAL_KMOL / FUEL_TOT, "ASH": ASH_KMOL / FUEL_TOT, "water": H2O_KMOL / FUEL_TOT}
AIR_KMOL = COAL_KMOL * O2_PER_COAL * ALPHA / 0.21
PA_KMOL, SA_KMOL = AIR_KMOL * PA_SHARE, AIR_KMOL * (1 - PA_SHARE)
AIR = {**ZERO, "oxygen": 0.21, "nitrogen": 0.78, "water": 0.0097, "carbon dioxide": 0.0003}
STEAM_KMOL = 143.0 * 1000 / 3600.0 / H2O_MW
ASH_RET_KMOL = CIRC_RATIO * COAL_KGS / ASH_MW
GAS_KMOL = AIR_KMOL + COAL_KMOL * 0.995  # approximate flue gas molar flow
LEAK1_KMOL = GAS_KMOL * LEAK_FRAC
LEAK2_KMOL = GAS_KMOL * LEAK_FRAC * (1 + LEAK_FRAC)
P_ATM = 1.013

def src(flow, p, t):
    return {"pressure": {"value": p, "uom": "bar"}, "SP_H.T": {"value": t, "uom": "kelvin"},
            "SP_F_w.molar_flowrate": {"value": flow * 3600.0, "uom": "kilomole_per_hour"},
            "SP.flow_scale": {"value": 100.0, "uom": "kilogram_per_second"}}

def eco(tc, a):
    return {"SP_economiser.SP_H.T": {"value": tc, "uom": "degree_celsius"},
            "SP_economiser.A": {"value": a, "uom": "square_metre"},
            "SP_economiser.DP_steam": {"value": 0.05, "uom": "megapascal"}}


def sh(tc):
    return {"SP_superheater.SP_H.T": {"value": tc, "uom": "degree_celsius"},
            "SP_superheater.DP_steam": {"value": 0.05, "uom": "megapascal"}}


U_ECO = {"SP_economiser.U": {"values": [50.0, 50.0], "uom": "watt_per_square_metre_kelvin"}}
U_SH = {"SP_superheater.U": {"values": [40.0, 40.0], "uom": "watt_per_square_metre_kelvin"}}


def cool(duty_kw):
    return {"COOL.SP_Q(1).Q": {"value": duty_kw, "uom": "kilojoule_per_second"}}

def hx(tc=None, hc=None, pd_c=None, pd_h=None):
    v = {}
    if tc is not None:
        v["HX.SP_H_c.T"] = {"value": tc, "uom": "degree_celsius"}
    if hc is not None:
        v["HX.SP_H_c.H"] = {"value": hc, "uom": "kilojoule_per_kilogram"}
    return v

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
    dict(id="ASH_RET", profile="source", composition={"basis": "molar", "fractions": {**ZERO, "ASH": 1.0}},
         values=src(ASH_RET_KMOL, 1.05, ASH_RET_T)),
    dict(id="FW", profile="source", composition={"basis": "molar",
         "fractions": {**ZERO, "water": 1.0}},
         values=src(STEAM_KMOL, 114.0, 431.15)),
    dict(id="LEAK1", profile="source", composition={"basis": "molar", "fractions": AIR},
         values=src(LEAK1_KMOL, P_ATM, 293.15)),
    dict(id="LEAK2", profile="source", composition={"basis": "molar", "fractions": AIR},
         values=src(LEAK2_KMOL, P_ATM, 293.15)),
    dict(id="MIX_L1", profile="mixer"),
    dict(id="MIX_L2", profile="mixer"),
    dict(id="APH_PA", profile="heat-exchanger", values=hx(tc=155.0)),
    dict(id="APH_SA", profile="heat-exchanger", values=hx(tc=153.0)),
    dict(id="BED_DP", profile="pressure-difference", values={"SP.PI_spec": {"value": -7.0, "uom": "kilopascal"}}),
    dict(id="MIX_FUEL", profile="mixer3"),
    dict(id="BED_RX", profile="reactor-conversion", reactions=BED_RXN),
    dict(id="%s", profile="hx-perf", values={"HX.A_spec": {"value": %s, "uom": "square_metre"}, "HX.U_spec": {"value": %s, "uom": "watt_per_square_metre_kelvin"}, "HX.T_h_spec": {"value": %s, "uom": "kelvin"}}),
    dict(id="MIX_SA", profile="mixer"),
    dict(id="SA_NOZ", profile="pressure-difference", values={"SP.PI_spec": {"value": -7.0, "uom": "kilopascal"}}),
    dict(id="DIL_RX", profile="reactor-conversion", reactions=DIL_RXN),
    dict(id="FURN_DP", profile="pressure-difference", values={"SP.PI_spec": {"value": -0.5, "uom": "kilopascal"}}),
    dict(id="%s", profile="hx-perf", values={"HX.A_spec": {"value": %s, "uom": "square_metre"}, "HX.U_spec": {"value": %s, "uom": "watt_per_square_metre_kelvin"}, "HX.T_h_spec": {"value": %s, "uom": "kelvin"}}),
    dict(id="CYC", profile="cyclone"),
    dict(id="%s", profile="hx-perf", values={"HX.A_spec": {"value": %s, "uom": "square_metre"}, "HX.U_spec": {"value": %s, "uom": "watt_per_square_metre_kelvin"}, "HX.T_h_spec": {"value": %s, "uom": "kelvin"}}),
    dict(id="SH_DP", profile="pressure-difference", values={"SP.PI_spec": {"value": -0.1, "uom": "kilopascal"}}),
    dict(id="%s", profile="hx-perf", values={"HX.A_spec": {"value": %s, "uom": "square_metre"}, "HX.U_spec": {"value": %s, "uom": "watt_per_square_metre_kelvin"}, "HX.T_h_spec": {"value": %s, "uom": "kelvin"}}),
    dict(id="ECO_DP", profile="pressure-difference", values={"SP.PI_spec": {"value": -0.1, "uom": "kilopascal"}}),
    dict(id="APH_PA_DP", profile="pressure-difference", values={"SP.PI_spec": {"value": -0.25, "uom": "kilopascal"}}),
    dict(id="APH_SA_DP", profile="pressure-difference", values={"SP.PI_spec": {"value": -0.25, "uom": "kilopascal"}}),
    dict(id="LOW_ECO", profile="cooler-temperature", values={"COOL.SP_Q(1).SP_H(1).T": {"value": 136.0, "uom": "degree_celsius"}}),
    dict(id="ID_FAN", profile="pressure-difference", values={"SP.PI_spec": {"value": 1.3, "uom": "kilopascal"}}),
    dict(id="STACK", profile="sink", values={"P": {"value": 1.013, "uom": "bar"}}),
    dict(id="ASH_LOOP", profile="sink", values={"P": {"value": 1.05, "uom": "bar"}}),
    dict(id="FLYASH", profile="sink", values={"P": {"value": 1.0, "uom": "bar"}}),
    dict(id="STM_OUT", profile="sink", values={"P": {"value": 99.0, "uom": "bar"}}),
]
links = [
    ["PA_SRC", "PA_FAN.inlet"], ["PA_FAN.outlet", "APH_PA.inlet_cold"],
    ["APH_PA.outlet_cold", "BED_DP.inlet"], ["BED_DP.outlet", "MIX_FUEL.inlet(3)"],
    ["SA_SRC", "SA_FAN.inlet"], ["SA_FAN.outlet", "APH_SA.inlet_cold"],
    ["APH_SA.outlet_cold", "SA_NOZ.inlet"], ["SA_NOZ.outlet", "MIX_SA.inlet(2)"],
    ["COAL", "MIX_FUEL.inlet(1)"], ["ASH_RET", "MIX_FUEL.inlet(2)"],
    ["MIX_FUEL.outlet", "BED_RX.Inlet"], ["BED_RX.Outlet", "BED_HX.inlet_hot"],
    ["BED_HX.outlet_hot", "MIX_SA.inlet(1)"], ["MIX_SA.outlet", "DIL_RX.Inlet"],
    ["DIL_RX.Outlet", "FURN_DP.inlet"], ["FURN_DP.outlet", "SH_FURN.inlet_hot"],
    ["SH_FURN.outlet_hot", "CYC.inlet"], ["CYC.outlet(1)", "SH_BACK.inlet_hot"],
    ["SH_BACK.outlet_hot", "SH_DP.inlet"], ["SH_DP.outlet", "ECO.inlet_hot"],
    ["ECO.outlet_hot", "ECO_DP.inlet"], ["ECO_DP.outlet", "APH_PA.inlet_hot"],
    ["APH_PA.outlet_hot", "MIX_L1.inlet(1)"], ["LEAK1", "MIX_L1.inlet(2)"], ["MIX_L1.outlet", "APH_PA_DP.inlet"], ["APH_PA_DP.outlet", "APH_SA.inlet_hot"],
    ["APH_SA.outlet_hot", "MIX_L2.inlet(1)"], ["LEAK2", "MIX_L2.inlet(2)"], ["MIX_L2.outlet", "APH_SA_DP.inlet"], ["APH_SA_DP.outlet", "LOW_ECO.inlet"], ["LOW_ECO.outlet", "ID_FAN.inlet"],
    ["ID_FAN.outlet", "STACK.inlet"], ["CYC.outlet(2)", "ASH_LOOP.inlet"],
    ["CYC.outlet(3)", "FLYASH.inlet"],
    ["FW", "ECO.inlet_cold"], ["ECO.outlet_cold", "BED_HX.inlet_cold"],
    ["BED_HX.outlet_cold", "SH_FURN.inlet_cold"], ["SH_FURN.outlet_cold", "SH_BACK.inlet_cold"],
    ["SH_BACK.outlet_cold", "STM_OUT.inlet"],
]
spec = {"name": "CFB110", "process": "Design", "horizon": 0,
        "properties": {"name": "CFB_Package", "components": COMPS, "databank": "dippr2021"},
        "units": units, "connections": links}
out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "CFB110.gPJ-PB")
if out.exists(): out.unlink()
info = P.build(spec, out)
info.update({"air_kmol_s": AIR_KMOL, "pa_kmol_s": PA_KMOL, "sa_kmol_s": SA_KMOL,
             "coal_kmol_s": COAL_KMOL, "steam_kmol_s": STEAM_KMOL,
             "air_kg_s": AIR_KMOL * 28.85, "coal_kg_s": COAL_KGS, "ash_ret_kmol_s": ASH_RET_KMOL})
from xml.etree import ElementTree as ET

tree = ET.parse(str(out))
root = tree.getroot()
EXISTING = {sp.get("name") for sp in root.findall("SearchableProject")}
for lib in ("gML Control", "gML Signal"):
    if lib not in EXISTING:
        el = ET.SubElement(root, "SearchableProject", name=lib)
for u in root.iter("Unit"):
    if u.get("name") != "FW":
        continue
    spec_el = u.find("Specification")
    for v in spec_el.findall("Value"):
        if v.get("name") == "phys_prop":
            v.set("value", "WATER_Package.pfo")
    for d in list(spec_el.findall("DistributedValue")):
        if d.get("name") == "SP_F_w.molar_fraction":
            spec_el.remove(d)
    d = ET.SubElement(spec_el, "DistributedValue", name="SP_F_w.molar_fraction",
                      dimensions="1", possiblyTruncated="false", uom="mole_per_mole")
    ET.SubElement(d, "Datum", indices="0", value="1")
tree.write(str(out), encoding="UTF-8", xml_declaration=True)
info["water_stream"] = "FW patched to WATER_Package (IAPWS-95)"
print(json.dumps(info, ensure_ascii=False))
