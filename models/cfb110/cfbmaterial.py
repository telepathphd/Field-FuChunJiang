
"""gProperties material file with fluid components from DIPPR and inline pseudo-components."""
import json, sys, pathlib
sys.path.insert(0, r"C:/Users/zhang/.dsh/skills/gproms-native-process/scripts")
import project as P
from xml.etree import ElementTree as ET

PSEUDO = {
    # name: (MW, cp_molar J/mol/K, hf_ideal J/mol, Tc K, Pc Pa, omega)
    "COAL": {"atoms": {"C": 1.0, "H": 0.886, "O": 0.0894, "N": 0.0182, "S": 0.008},
             "cp": 22.2, "hf": -21711.0, "tc": 150.0, "pc": 5.0e6, "omega": 0.90},
    "ASH": {"atoms": {"Si": 1.0, "O": 2.0},
            "cp": 60.0, "hf": -910900.0, "tc": 120.0, "pc": 5.0e6, "omega": 0.90},
}


def compound_element(name, spec):
    c = ET.Element("compound")
    ET.SubElement(c, "name").text = name
    ET.SubElement(c, "formula").text = "".join(f"{k}{v:g}" for k, v in spec["atoms"].items())
    comp = ET.SubElement(c, "atomicComposition")
    for atom, n in spec["atoms"].items():
        a = ET.SubElement(comp, "atom")
        ET.SubElement(a, "name").text = atom
        ET.SubElement(a, "composition").text = f"{n:g}"
    cp = ET.SubElement(ET.SubElement(c, "idealGasHeatCapacity"), "dippr107")
    for tag, val in (("a", spec["cp"]), ("b", 0.0), ("c", 1.0), ("d", 0.0), ("e", 1.0)):
        ET.SubElement(cp, tag).text = f"{val:g}"
    ET.SubElement(ET.SubElement(c, "enthalpyOfFormation"), "idealGas").text = f"{spec['hf']:g}"
    ET.SubElement(ET.SubElement(c, "entropyOfFormation"), "idealGas").text = "200.0"
    crit = ET.SubElement(c, "criticalPoint")
    ET.SubElement(crit, "temperature").text = f"{spec['tc']:g}"
    ET.SubElement(crit, "pressure").text = f"{spec['pc']:g}"
    ET.SubElement(crit, "molarVolume").text = "1e-04"
    ET.SubElement(c, "acentricFactor").text = f"{spec['omega']:g}"
    sat = ET.SubElement(ET.SubElement(c, "saturationPressure"), "dippr101")
    for tag, val in (("a", -20.0), ("b", 0.0), ("c", 0.0), ("d", 0.0), ("e", 1.0)):
        ET.SubElement(sat, tag).text = f"{val:g}"
    ET.SubElement(c, "parachor").text = "10.0"
    ET.SubElement(c, "normalBoilingTemperature").text = f"{max(spec['tc']-40.0, 1.0):g}"
    return c


def add_property_pack(project, name, components, databank):
    group = ET.SubElement(project, "Group", name="Foreign Objects")
    pfo = ET.SubElement(group, "PfoEntity", name=name, version="1")
    filename = name + ".gproperties"
    ET.SubElement(pfo, "Body").text = json.dumps({
        "version": 1, "foClassName": "gProperties",
        "foInstanceName": "$" + "{pfoDir}/" + filename + " -mass",
        "fields": [
            {"type": "file", "id": "materialFile", "value": filename, "enabled": True},
            {"type": "boolean", "id": "mass", "value": "", "enabled": True},
            {"type": "boolean", "id": "noderiv", "value": "", "enabled": False},
            {"type": "boolean", "id": "exptransform", "value": "", "enabled": False},
        ]}, indent=2)
    misc = ET.SubElement(pfo, "MiscFileEntity", name=filename, version="2")
    material = ET.Element("material")
    ET.SubElement(ET.SubElement(material, "arguments"), "datum").text = "element"
    user = ET.SubElement(material, "masterDatabank")
    for c in [x for x in components if x in PSEUDO]:
        user.append(compound_element(c, PSEUDO[c]))
    ET.SubElement(material, "masterDatabank", id=databank)
    for c in components:
        ET.SubElement(ET.SubElement(material, "compound"), "name").text = c
    for phase, kind in (("Gas", "gas"), ("Liquid", "liquid")):
        d = ET.SubElement(material, "phaseDefinition")
        ET.SubElement(d, "name").text = phase
        ET.SubElement(d, "phaseType").text = kind
    model = ET.SubElement(material, "thermoModel")
    ET.SubElement(model, "name").text = "Peng-Robinson"
    ppe = ET.SubElement(model, "ppe")
    ET.SubElement(ppe, "name").text = "pr-cubic"
    ET.SubElement(ppe, "databank")
    for phase in ("Gas", "Liquid"):
        ET.SubElement(ET.SubElement(material, "phase", ref=phase), "thermoModels", default="Peng-Robinson")
    ET.indent(material)
    ET.SubElement(misc, "Body").text = ET.tostring(material, encoding="unicode")
