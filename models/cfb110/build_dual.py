
import json, pathlib, sys
sys.path.insert(0, r"C:/Users/zhang/.dsh/skills/gproms-native-process/scripts")
sys.path.insert(0, r"E:/FieldProject/FuChunJiang_ReDian/models/cfb110")
import project as P, cfbprofiles as F, cfbmaterial, cfbwater
from xml.etree import ElementTree as ET

BASE = json.loads(pathlib.Path(r"C:/Users/zhang/.dsh/skills/gproms-native-process/assets/profiles.json").read_text(encoding="utf-8"))
def cpy(n): return json.loads(json.dumps(BASE[n]))
CCGT = "gML Power/CCGT flowsheet.gJ-PB".replace("gJ-PB", "gPJ-PB")
P_SHF = F.profile_from(CCGT, "Superheater")
P_HX = F.profile_from("Application areas/Carbon capture and storage/Whole chain CCS.gPJ-PB", "STR_HX")
P.add_property_pack = None  # set per project below

COMPS = ["water", "nitrogen", "oxygen", "carbon dioxide", "sulfur dioxide", "COAL", "ASH"]
ZERO = {c: 0.0 for c in COMPS}
GAS = {**ZERO, "carbon dioxide": 0.12, "water": 0.10, "nitrogen": 0.75, "oxygen": 0.03}

def dual_pack_gas(project, name, components, databank):
    cfbmaterial.add_property_pack(project, name, components, databank)
    cfbwater.add_water_pack(project, "WATER_Package", ["water"], databank)

def patch_water_source(out, unit="STM_SRC"):
    tree = ET.parse(str(out)); root = tree.getroot()
    for u in root.iter("Unit"):
        if u.get("name") != unit: continue
        sp = u.find("Specification")
        for v in sp.findall("Value"):
            if v.get("name") == "phys_prop":
                v.set("value", "WATER_Package.pfo")
        for d in list(sp.findall("DistributedValue")):
            if d.get("name") == "SP_F_w.molar_fraction":
                sp.remove(d)
        d = ET.SubElement(sp, "DistributedValue", name="SP_F_w.molar_fraction",
                          dimensions="1", possiblyTruncated="false", uom="mole_per_mole")
        ET.SubElement(d, "Datum", indices="0", value="1")
    existing = {sp.get("name") for sp in root.findall("SearchableProject")}
    for lib in ("gML Control", "gML Signal", "gML Power Basics"):
        if lib not in existing:
            ET.SubElement(root, "SearchableProject", name=lib)
    tree.write(str(out), encoding="UTF-8", xml_declaration=True)

def build(name, heat_model, profile, extra_values=None, extra_arrays=None):
    units = [
        dict(id="GAS", profile="source", composition={"basis": "molar", "fractions": GAS},
             values={"pressure": {"value": 1.008, "uom": "bar"}, "SP_H.T": {"value": 1173.15, "uom": "kelvin"},
                     "SP_F_w.molar_flowrate": {"value": 1.9 * 3600, "uom": "kilomole_per_hour"},
                     "SP.flow_scale": {"value": 60.0, "uom": "kilogram_per_second"}}),
        dict(id="STM_SRC", profile="source", composition={"basis": "molar", "fractions": {**ZERO, "water": 1.0}},
             values={"pressure": {"value": 110.0, "uom": "bar"}, "SP_H.T": {"value": 593.15, "uom": "kelvin"},
                     "SP_F_w.molar_flowrate": {"value": 2.2 * 3600, "uom": "kilomole_per_hour"},
                     "SP.flow_scale": {"value": 40.0, "uom": "kilogram_per_second"}}),
        dict(id="HX", profile=profile, values=extra_values or {}, arrays=extra_arrays or {}),
        dict(id="GAS_OUT", profile="sink", values={"P": {"value": 1.0, "uom": "bar"}}),
        dict(id="STM_OUT", profile="sink", values={"P": {"value": 99.0, "uom": "bar"}}),
    ]
    if heat_model == "hrsg":
        links = [["GAS", "HX.inlet_gas"], ["STM_SRC", "HX.inlet_steam"],
                 ["HX.outlet_gas", "GAS_OUT"], ["HX.outlet_steam", "STM_OUT"]]
    else:
        links = [["GAS", "HX.inlet_hot"], ["STM_SRC", "HX.inlet_cold"],
                 ["HX.outlet_hot", "GAS_OUT"], ["HX.outlet_cold", "STM_OUT"]]
    spec = {"name": name, "process": "Design", "horizon": 0,
            "properties": {"name": "CFB_Package", "components": COMPS, "databank": "dippr2021"},
            "units": units, "connections": links}
    out = pathlib.Path(name + ".gPJ-PB")
    if out.exists(): out.unlink()
    P.build(spec, out)
    patch_water_source(out)
    print("built", out)

BASE_PROFILES = {"source": cpy("source"), "sink": cpy("sink")}
P.add_property_pack = dual_pack_gas

# A: HRSG superheater
P.PROFILES = {**BASE_PROFILES, "shrsg": P_SHF}
build("Dual_HRSG", "hrsg", "shrsg",
      extra_values={"SP_superheater.SP_H.T": {"value": 540.0, "uom": "degree_celsius"},
                    "SP_superheater.DP_steam": {"value": 0.05, "uom": "megapascal"}},
      extra_arrays={"SP_superheater.U": {"values": [40.0, 40.0], "uom": "watt_per_square_metre_kelvin"}})

# B: standard heat exchanger
P.PROFILES = {**BASE_PROFILES, "hx": P_HX}
build("Dual_HX", "hx", "hx",
      extra_values={"HX.SP_H_c.T": {"value": 540.0, "uom": "degree_celsius"}})
