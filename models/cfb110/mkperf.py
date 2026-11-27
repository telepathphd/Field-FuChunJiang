
import csv, pathlib, xml.etree.ElementTree as ET
from copy import deepcopy
ROOT = pathlib.Path(r"E:/FieldProject/FuChunJiang_ReDian/models/cfb110")
CCS = pathlib.Path(r"E:/Program Files/PSE/ProcessAcademicTeaching_2022.1.0.55255/examples/gML Heat Exchange/gML Heat Exchange examples.gPJ-PB")
src = ET.parse(str(CCS)).getroot()
proto = None
for u in src.iter("Unit"):
    if u.get("name") == "Heat_exchanger_03a":
        proto = u.find("Specification"); break
assert proto is not None
proj = ET.parse(str(ROOT/"CFB110_leak.gPJ-PB"))
proot = proj.getroot()
UA = {"BED_HX": (1550.0, 1145.76), "SH_FURN": (590.0, 1187.92),
      "SH_BACK": (780.0, 997.27), "ECO": (1980.0, 587.28)}
for u in proot.iter("Unit"):
    nm = u.get("name")
    if nm not in UA: continue
    a, th = UA[nm]
    spec = deepcopy(proto)
    for r in list(spec):
        t = r.tag; n = r.get("name")
        if t == "Value":
            if n in ("HX.PD_c_spec", "HX.PD_h_spec", "HX.PDM_c(1).PD_SIMPLE(1).Cv", "HX.PDM_h(1).PD_SIMPLE(1).Cv"):
                spec.remove(r)
            elif n == "HX.A_spec": r.set("value", str(a))
            elif n == "HX.U_spec": r.set("value", "50.0")
            elif n == "HX.T_h_spec": r.set("value", str(th))
        elif t == "ConfigurationMode":
            if n == "HX.Flow configuration": r.set("value", "HX.Counter-current")
            elif n == "HX.Pressure drop cold": r.set("value", "HX.Pressure drop off cold")
            elif n == "HX.Pressure drop hot": r.set("value", "HX.Pressure drop off hot")
    spec.append(ET.Element("ConfigurationMode", name="HX.Condensation or evaporation in heat exchanger",
                           value="HX.Cold_side_condensation_evaporation"))
    spec.append(ET.Element("ConfigurationMode", name="HX.Cold side boiling point range", value="HX.Wide_cold"))
    old = u.find("Specification")
    u.remove(old)
    u.append(spec)
out = ROOT/"CFB110_perf.gPJ-PB"
if out.exists(): out.unlink()
proj.write(str(out), encoding="UTF-8", xml_declaration=True)
print("written", out)
