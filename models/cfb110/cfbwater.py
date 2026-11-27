
"""gProperties material file for the steam-water side: pure water with IAPWS-95."""
import sys, pathlib, json
sys.path.insert(0, r"C:/Users/zhang/.dsh/skills/gproms-native-process/scripts")
import project as P
from xml.etree import ElementTree as ET


def add_water_pack(project, name, components=None, databank=None):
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
    ET.SubElement(material, "masterDatabank")
    ET.SubElement(ET.SubElement(material, "compound"), "name").text = "water"
    for phase, kind in (("Gas", "gas"), ("Liquid", "liquid")):
        d = ET.SubElement(material, "phaseDefinition")
        ET.SubElement(d, "name").text = phase
        ET.SubElement(d, "phaseType").text = kind
        ET.SubElement(ET.SubElement(d, "compound"), "name").text = "water"
    tm = ET.SubElement(material, "thermoModel")
    ET.SubElement(tm, "name").text = "IAPWS-95"
    ppe = ET.SubElement(tm, "ppe")
    ET.SubElement(ppe, "name").text = "iapws95"
    ET.SubElement(ppe, "databank")
    for phase in ("Liquid", "Gas"):
        ET.SubElement(ET.SubElement(material, "phase", ref=phase), "thermoModels", default="IAPWS-95")
    ET.indent(material)
    ET.SubElement(misc, "Body").text = ET.tostring(material, encoding="unicode")
