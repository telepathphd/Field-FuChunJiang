
import json, pathlib, sys
sys.path.insert(0, r"C:/Users/zhang/.dsh/skills/gproms-native-process/scripts")
sys.path.insert(0, r"E:/FieldProject/FuChunJiang_ReDian/models/cfb110")
import project as P, cfbwater, cfbprofiles as F
import json as _json
BASE = _json.loads(pathlib.Path(r"C:/Users/zhang/.dsh/skills/gproms-native-process/assets/profiles.json").read_text(encoding="utf-8"))
def _copy(n):
    return _json.loads(_json.dumps(BASE[n]))
P.PROFILES = {"source": _copy("source"), "sink": _copy("sink"), "heater": _copy("heater-temperature")}
P.add_property_pack = cfbwater.add_water_pack
ZERO = {"water": 1.0}
def src(uid, flow, p, t):
    return dict(id=uid, profile="source", composition={"basis": "molar", "fractions": ZERO},
                values={"pressure": {"value": p, "uom": "bar"}, "SP_H.T": {"value": t, "uom": "kelvin"},
                        "SP_F_w.molar_flowrate": {"value": flow, "uom": "kilomole_per_hour"},
                        "SP.flow_scale": {"value": 40.0, "uom": "kilogram_per_second"}})
spec = {"name": "WaterTest", "process": "Design", "horizon": 0,
        "properties": {"name": "WATER_Package", "components": ["water"], "databank": "dippr2021"},
        "units": [src("FW", 2.2049526629 * 3600.0, 114.0, 431.15),
                  dict(id="SH", profile="heater",
                       values={"HEAT.SP_Q(1).SP_H(1).T": {"value": 540.0, "uom": "degree_celsius"}}),
                  dict(id="OUT", profile="sink", values={"P": {"value": 99.0, "uom": "bar"}})],
        "connections": [["FW", "SH.inlet"], ["SH.outlet", "OUT"]]}
out = pathlib.Path("WaterTest.gPJ-PB")
if out.exists(): out.unlink()
print(P.build(spec, out))
