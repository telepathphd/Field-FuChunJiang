
"""Build gPROMS Process 2022.1 projects for a CFB boiler from cloned library specs."""
import json, pathlib, sys
SKILL = pathlib.Path(r"C:/Users/zhang/.dsh/skills/gproms-native-process/scripts")
sys.path.insert(0, str(SKILL))
import project as P

TPL = pathlib.Path(__file__).with_name("templates")

LIB = {
    "Source_material_gML": "gML Basics",
    "Sink_material_gML": "gML Basics",
    "Mixer_gML": "gML Basics",
    "Splitter_gML": "gML Basics",
    "Component_splitter_gML": "gML Basics",
    "Tank_gML": "gML Basics",
    "Stream_analyzer_gML": "gML Basics",
    "Heater_gML": "gML Heat Exchange",
    "Cooler_gML": "gML Heat Exchange",
    "Heat_exchanger_gML": "gML Heat Exchange",
    "Reactor_conversion_gML": "gML Reaction",
    "Reactor_gibbs_gML": "gML Reaction",
    "Pressure_changer_gML": "gML Flow Transportation",
    "Valve_gML": "gML Flow Transportation",
    "Pump_gML": "gML Flow Transportation",
    "Blower_gML": "gML Flow Transportation",
    "Separator_gML": "gML Separations - Fluid-Fluid",
    "Economiser_HRSG_gML": "gML Power Conventional Power Generation",
    "Superheater_HRSG_gML": "gML Power Conventional Power Generation",
    "Evaporator_HRSG_gML": "gML Power Conventional Power Generation",
}
SIZE = {
    "Heat_exchanger_gML": (74, 62),
    "Reactor_conversion_gML": (68, 74),
    "Source_material_gML": (60, 40),
    "Sink_material_gML": (60, 40),
    "Mixer_gML": (46, 46),
    "Splitter_gML": (46, 46),
    "Component_splitter_gML": (64, 74),
    "Pressure_changer_gML": (64, 46),
}
DROP = {"setport", "axis_in", "axis_out"}


def pid(model):
    return model.replace("_gML", "").lower().replace("_", "-")


def template(model):
    return json.loads((TPL / (model + ".json")).read_text(encoding="utf-8"))


def direction(name, model):
    n = name.lower()
    if n.startswith("inlet") or n in ("inlet", "in", "feed") or n.startswith("feeds"):
        return "in"
    if n.startswith("outlet") or n in ("outlet", "out") or n == "liq_out":
        return "out"
    if n.startswith("dist_liq"):
        return "out"
    return "out"


def profile(model, settings=None, ports=None):
    t = template(model)
    sets = settings if settings is not None else [dict(s) for s in t["specification"]]
    norm = []
    for rec in sets:
        item = {}
        for k, v in rec.items():
            if k in ("tag", "data"):
                item[k] = v
            else:
                item[k] = str(v)
        norm.append(item)
    sets = norm
    ps = ports or t["ports"]
    ports_out = []
    for p in ps:
        nm = str(p["port"])
        if nm.lower() in DROP or "bus" in nm.lower():
            continue
        item = {"id": int(p["id"]), "name": nm, "direction": direction(nm, model)}
        if "portFirst" in p:
            item["index"] = int(p["portFirst"])
        ports_out.append(item)
    return {
        "model": model,
        "library": LIB.get(model, "gML Basics"),
        "ports": ports_out,
        "settings": sets,
        "ums_version": t["ums_version"],
        "size": list(SIZE.get(model, (62, 62))),
        "required": [],
        "array_port": None,
    }


def multi_outlet(model, n, fractions):
    """n-outlet splitter: ports inlet + outlet(1..n) and an (n x 1) split fraction array."""
    t = template(model)
    key = "MB.spec_split_fraction" if model == "Component_splitter_gML" else "ms.SP_split(1).S_spec"
    ports = [{"id": 1, "port": "inlet"} if model == "Component_splitter_gML" else {"id": 1, "port": "Inlet"}]
    for i in range(1, n + 1):
        ports.append({"id": i + 1, ("port" if model == "Component_splitter_gML" else "port"): "outlet" if model == "Component_splitter_gML" else "Outlet", "portFirst": i})
    prof = profile(model, ports=ports)
    prof["settings"] = [x for x in prof["settings"] if x.get("name") != key]
    prof["settings"].append({
        "tag": "DistributedValue", "name": key, "dimensions": "%d,1" % n,
        "possiblyTruncated": "false", "uom": "fraction",
        "data": [{"indices": "%d,0" % i, "value": str(v)} for i, v in enumerate(fractions)]})
    return prof


import xml.etree.ElementTree as ET

EXAMPLES = pathlib.Path(r"E:/Program Files/PSE/ProcessAcademicTeaching_2022.1.0.55255/examples")


def instance(path, unit_name):
    root = ET.parse(str(EXAMPLES / path)).getroot()
    for u in root.iter("Unit"):
        if u.get("name") == unit_name:
            return u
    raise KeyError(f"{unit_name} not found in {path}")


def profile_from(path, unit_name, size=(74, 62)):
    u = instance(path, unit_name)
    model = u.get("model")
    spec = u.find("Specification")
    settings = []
    for r in spec:
        item = {k: v for k, v in r.attrib.items()}
        item["tag"] = r.tag
        data = [dict(d.attrib) for d in r.findall("Datum")]
        if data:
            item["data"] = data
        settings.append(item)
    ports = []
    for p_ in u.findall("ConnectionPoints/ConnectionPoint"):
        nm = p_.get("port")
        if nm.lower() in DROP or "bus" in nm.lower():
            continue
        item = {"id": int(p_.get("id")), "name": nm, "direction": direction(nm, model)}
        if p_.get("portFirst"):
            item["index"] = int(p_.get("portFirst"))
        ports.append(item)
    return {"model": model, "library": LIB.get(model, "gML Basics"), "ports": ports,
            "settings": settings, "ums_version": spec.get("umsVersion"),
            "size": list(size), "required": [], "array_port": None}


def cyclone(components, ash_name="ASH", ash_return=0.985, gas_to_outlet1=1.0):
    """3-outlet component splitter, array orientation (component, outlet-1).

    gML specifies, per component, the fraction to each outlet except the last one
    (the last outlet takes the remainder).  Example array is (3 components, 1 outlet)
    for a 2-outlet unit.
    """
    n_out = 3
    prof = profile("Component_splitter_gML", ports=[
        {"id": 1, "port": "inlet"},
        {"id": 2, "port": "outlet", "portFirst": 1},
        {"id": 3, "port": "outlet", "portFirst": 2},
        {"id": 4, "port": "outlet", "portFirst": 3},
    ], settings=[x for x in template("Component_splitter_gML")["specification"]
                 if x.get("name") != "MB.spec_split_fraction"])
    data = []
    for j, comp in enumerate(components):
        for i in range(n_out - 1):
            if i == 0:
                val = 0.0 if comp == ash_name else gas_to_outlet1
            else:
                val = ash_return if comp == ash_name else 0.0
            data.append({"indices": f"{j},{i}", "value": str(val)})
    prof["settings"].append({"tag": "DistributedValue", "name": "MB.spec_split_fraction",
                             "dimensions": "%d,%d" % (len(components), n_out - 1),
                             "possiblyTruncated": "false", "uom": "fraction", "data": data})
    return prof
