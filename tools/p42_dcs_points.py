# -*- coding: utf-8 -*-
"""P42 DCS 点表入库：把和利时 MACS 点表导出（raw/B03.xlsx，SRC-155）拆成结构化表与断言。

来源：用户 2026-11-26 提供的 DCS 点表导出，六张表：
  MODULE/MODULE_NEW  IO 模块与站号组态
  AMI  模拟量输入点 824 个（单位/量程/报警限）
  AS   模拟量设定与内部点 420 个
  DMI  开关量输入点 380 个（置1/置0 说明）
  DS   开关量设定点 48 个

口径（与 CONTEXT.md 五条硬规则一致）：
- 单位/量程/报警限是 DCS **组态值**（B），既不是工艺设计值也不是实测值；量程只记录，
  表压/绝压口径未确认，不换算、不猜（kb/registry/units.yaml）。
- 组态自身的矛盾（量程不覆盖实测、对称负量程、处理前后量程不一致、前缀与描述不符）
  写 unit_anomaly，一律 status=待核。
- 逐点数据进 kb/registry/dcs_points.csv（不与断言重复），断言只写被引用的点与全局事实。

产出：
  kb/registry/dcs_points.csv           全量点表
  kb/registry/dcs_point_groups.csv     机组_系统 分组点数（描述文法分解）
  kb/registry/dcs_station_modules.csv  IO 站号与模块 + 每站点数
  kb/registry/tag_dcs_ranges.csv       45 个训练位号 ↔ DCS 点（单位/量程/实测区间比对）
  kb/ontology/entities/DS-DCS-POINTS.yaml
  kb/ontology/claims/SRC-155.yaml     CLM-968001 起
"""
from __future__ import annotations

import csv
import json
import os
import re
from collections import Counter, defaultdict

import openpyxl
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, "kb", "registry")
CLM = os.path.join(ROOT, "kb", "ontology", "claims")
ENT = os.path.join(ROOT, "kb", "ontology", "entities")
XLSX = os.path.join(ROOT, "raw", "B03.xlsx")


def src_id(suffix):
    """按路径查 SRC 编号（编号由 tools/p1_registry.py 分配，脚本不硬编码）。"""
    with open(os.path.join(REG, "sources.yaml"), encoding="utf-8") as f:
        txt = f.read()
    data = json.loads(txt.split("\n", 2)[2])
    hit = [s["id"] for s in data["sources"] if s["path"].endswith(suffix)]
    if not hit:
        raise SystemExit("来源未登记：%s（先跑 python tools/p1_registry.py）" % suffix)
    return hit[0]


SRC = src_id("raw/B03.xlsx")
CSV_POINTS = os.path.join(REG, "dcs_points.csv")
CSV_GROUPS = os.path.join(REG, "dcs_point_groups.csv")
CSV_MODULES = os.path.join(REG, "dcs_station_modules.csv")
CSV_TAGS = os.path.join(REG, "tag_dcs_ranges.csv")
YAML_OUT = os.path.join(CLM, SRC + ".yaml")
ENT_OUT = os.path.join(ENT, "DS-DCS-POINTS.yaml")
GEN = "由 tools/p42_dcs_points.py 生成"
BASE_ID = 968001

UNIT_NORM = {
    "%": "%", "℃": "℃", "pa": "Pa", "kpa": "kPa", "mpa": "MPa", "a": "A",
    "hz": "Hz", "t": "t", "t/h": "t/h", "l": "L", "m": "m", "mm": "mm",
    "mm/s": "mm/s", "mw": "MW", "m3/h": "m3/h", "km3/h": "km3/h",
    "kg/t": "kg/t", "mg/nm3": "mg/Nm3", "mg/m3": "mg/m3",
}
POINT_TYPES = {
    "AMI": "模拟量输入",
    "AS": "模拟量设定/内部",
    "DMI": "开关量输入",
    "DS": "开关量设定",
}


def norm_unit(u: str) -> str:
    k = (u or "").strip().lower()
    return UNIT_NORM.get(k, (u or "").strip())


def num(s):
    s = (s or "").strip()
    if not s:
        return None
    try:
        return float(s)
    except ValueError:
        return None


def fmt_num(v):
    if v is None:
        return ""
    if abs(v - round(v)) < 1e-9:
        return str(int(round(v)))
    return ("%.6g" % v)


def read_sheet(wb, name):
    ws = wb[name]
    rows = list(ws.iter_rows(values_only=True))
    if not rows:
        return [], []
    hdr = [("" if v is None else str(v).strip()) for v in rows[0]]
    out = []
    for r in rows[2:]:
        if not r or all(v is None or str(v).strip() == "" for v in r):
            continue
        d = {}
        for i, h in enumerate(hdr):
            if not h:
                continue
            v = r[i] if i < len(r) else None
            d[h] = "" if v is None else str(v).strip()
        out.append(d)
    return hdr, out


def load_points():
    wb = openpyxl.load_workbook(XLSX, data_only=True)
    pts = []
    for sheet in ("AMI", "AS", "DMI", "DS"):
        _, rows = read_sheet(wb, sheet)
        for d in rows:
            p = {
                "pn": d.get("PN", ""),
                "desc": d.get("DS", ""),
                "point_type": POINT_TYPES[sheet],
                "sheet": sheet,
                "station": d.get("SN", ""),
                "kks": d.get("KKS", ""),
                "unit_raw": d.get("UT", ""),
                "unit_norm": norm_unit(d.get("UT", "")),
                "range_lo": d.get("MD", ""),
                "range_hi": d.get("MU", ""),
                "alarm_hh": d.get("HH", ""),
                "alarm_ah": d.get("AH", ""),
                "alarm_al": d.get("AL", ""),
                "alarm_ll": d.get("LL", ""),
                "sample_500ms": d.get("HISCP", ""),
                "on_network": d.get("NET", ""),
                "flag_1": d.get("E1", ""),
                "flag_0": d.get("E0", ""),
            }
            pts.append(p)
    _, mods = read_sheet(wb, "MODULE_NEW")
    return pts, mods


def main():
    pts, mods = load_points()
    by_pn = {p["pn"]: p for p in pts}
    assert len(by_pn) == len(pts), "点名有重复"

    cols = ["pn", "desc", "point_type", "sheet", "station", "kks", "unit_raw", "unit_norm",
            "range_lo", "range_hi", "alarm_hh", "alarm_ah", "alarm_al", "alarm_ll",
            "sample_500ms", "on_network", "flag_1", "flag_0"]
    with open(CSV_POINTS, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for p in pts:
            w.writerow({k: p.get(k, "") for k in cols})

    groups = defaultdict(lambda: {"points": 0, "analog": 0, "digital": 0, "sample": []})
    segs = Counter()
    for p in pts:
        parts = p["desc"].split("_") if p["desc"] else []
        segs[len(parts)] += 1
        g = parts[0] if parts else "(空)"
        s = parts[1] if len(parts) > 1 else "(空)"
        groups[(g, s)]["points"] += 1
        if p["sheet"] in ("AMI", "AS"):
            groups[(g, s)]["analog"] += 1
        else:
            groups[(g, s)]["digital"] += 1
        if len(groups[(g, s)]["sample"]) < 2:
            groups[(g, s)]["sample"].append(p["pn"])
    with open(CSV_GROUPS, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["unit_group", "subsystem", "points", "analog", "digital",
                    "example_pn", "example_pn2"])
        for (g, s), v in sorted(groups.items(), key=lambda kv: (-kv[1]["points"], kv[0])):
            ex = v["sample"] + ["", ""]
            w.writerow([g, s, v["points"], v["analog"], v["digital"], ex[0], ex[1]])

    per_station = Counter(p["station"] for p in pts)
    with open(CSV_MODULES, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["station", "points", "module_addr", "module_type", "module_class",
                    "protocol", "redundant", "io_link"])
        seen = set()
        for m in mods:
            st = m.get("SN", "")
            w.writerow([st, per_station.get(st, 0), m.get("DN", ""), m.get("MT", ""),
                        m.get("MODT", ""), m.get("PROT", ""), m.get("RD", ""),
                        m.get("IO_LPS", "")])
            seen.add(st)
        for st in sorted(per_station, key=lambda x: (len(x), x)):
            if st not in seen:
                w.writerow([st, per_station[st], "", "", "", "", "", ""])

    tags = list(csv.DictReader(open(os.path.join(REG, "tag_mapping.csv"), encoding="utf-8-sig")))
    ents = {f[:-5] for f in os.listdir(ENT) if f.endswith(".yaml")}
    varstats = defaultdict(lambda: [None, None])
    vs_path = os.path.join(REG, "rto_runlog_varstats.csv")
    if os.path.exists(vs_path):
        for r in csv.DictReader(open(vs_path, encoding="utf-8-sig")):
            if (r.get("pct_duplicated") or "") and float(r["pct_duplicated"]) >= 99.9:
                continue
            lo, hi = num(r.get("min")), num(r.get("max"))
            if lo is None or hi is None:
                continue
            cur = varstats[r["var"]]
            cur[0] = lo if cur[0] is None else min(cur[0], lo)
            cur[1] = hi if cur[1] is None else max(cur[1], hi)

    joined = []
    for r in tags:
        tag = r["tag"]
        base = tag.split(".")[0]
        eid = "TAG-" + tag.replace("_", "-").replace(".", "-").replace("#", "")
        p = by_pn.get(base)
        rom = r.get("unit_hint", "")
        rec = {
            "tag": tag, "base": base, "entity": eid if eid in ents else "",
            "meaning_cn": r.get("meaning_cn", ""), "dcs_pn": "", "dcs_desc": "",
            "point_type": "", "station": "", "dcs_unit": "", "dcs_unit_norm": "",
            "range_lo": "", "range_hi": "", "rom_unit_hint": rom,
            "unit_agree": "", "measured_min": "", "measured_max": "",
            "range_covers_measured": "", "note": "",
        }
        if p:
            rec.update({"dcs_pn": p["pn"], "dcs_desc": p["desc"], "point_type": p["point_type"],
                        "station": p["station"], "dcs_unit": p["unit_raw"],
                        "dcs_unit_norm": p["unit_norm"], "range_lo": p["range_lo"],
                        "range_hi": p["range_hi"]})
            if rom:
                rec["unit_agree"] = "是" if norm_unit(rom) == p["unit_norm"] else "否"
        mn = mx = None
        for v in (r.get("rto_var", "") or "").split("|"):
            v = v.strip()
            if not v:
                continue
            if r["base"].startswith("B0") and not v.startswith(r["base"][:3]):
                continue
            lo, hi = varstats.get(v, [None, None])
            if lo is None:
                continue
            mn = lo if mn is None else min(mn, lo)
            mx = hi if mx is None else max(mx, hi)
        if mn is not None:
            rec["measured_min"], rec["measured_max"] = fmt_num(mn), fmt_num(mx)
            lo, hi = num(rec["range_lo"]), num(rec["range_hi"])
            if lo is not None and hi is not None:
                rec["range_covers_measured"] = "是" if (mn >= lo - 1e-9 and mx <= hi + 1e-9) else "否"
        if not p:
            rec["note"] = "点表无此点名（点表只覆盖 3# 炉本体 + 母管/汽机/双减）"
        elif not p["unit_raw"] and rom:
            rec["note"] = "点表无单位；rom meta 提示 %s" % rom
        elif rec["unit_agree"] == "否":
            rec["note"] = "DCS 单位 %s vs rom meta 提示 %s" % (p["unit_raw"], rom)
        joined.append(rec)

    tcols = ["tag", "base", "entity", "meaning_cn", "dcs_pn", "dcs_desc", "point_type", "station",
             "dcs_unit", "dcs_unit_norm", "range_lo", "range_hi", "rom_unit_hint", "unit_agree",
             "measured_min", "measured_max", "range_covers_measured", "note"]
    with open(CSV_TAGS, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=tcols)
        w.writeheader()
        for r in joined:
            w.writerow({k: r.get(k, "") for k in tcols})

    claims = []

    def C(subject, predicate, value, unit="", conf="B", status="采用", locator="", note="", loc=None):
        claims.append({"subject": subject, "predicate": predicate, "value": value, "unit": unit,
                       "mode": None, "source": SRC, "locator": locator or (loc or ""),
                       "confidence": conf,
                       "status": status, "extracted_by": "脚本", "note": note,
                       "conflicts_with": []})

    for r in joined:
        if not r["dcs_pn"] or not r["entity"]:
            continue
        loc = "kb/registry/dcs_points.csv#pn=" + r["dcs_pn"]
        note = "DCS 组态，点描述：%s（站号 %s，%s）" % (r["dcs_desc"], r["station"], r["point_type"])
        if r["dcs_unit"]:
            u_note = note
            if r["dcs_unit_norm"] != r["dcs_unit"]:
                u_note += "；组态原样写 %s，归一为 %s" % (r["dcs_unit"], r["dcs_unit_norm"])
            if r["rom_unit_hint"]:
                u_note += "；与 rom meta 关键词提示 %s %s" % (
                    r["rom_unit_hint"], "一致" if r["unit_agree"] == "是" else "不一致")
            C(r["entity"], "unit", r["dcs_unit_norm"], "", loc=loc, note=u_note)
        if r["range_lo"] != "" or r["range_hi"] != "":
            r_note = note + "；量程为组态值，表压/绝压口径未确认，不换算"
            if r["range_covers_measured"] == "否":
                r_note += ("；该量程不覆盖实测 %s~%s，见同名 unit_anomaly"
                           % (r["measured_min"], r["measured_max"]))
            C(r["entity"], "range", "%s~%s" % (r["range_lo"], r["range_hi"]),
              r["dcs_unit_norm"],
              loc="kb/registry/tag_dcs_ranges.csv#tag=" + r["tag"], note=r_note)
        C(r["entity"], "dcs_desc", r["dcs_desc"], "", loc=loc, note=note)

    pref = Counter(p["pn"].split("_")[0] for p in pts)
    n_an = sum(1 for p in pts if p["sheet"] in ("AMI", "AS"))
    n_di = len(pts) - n_an
    C("PLT-FCJ", "dcs_point_count", len(pts), "个",
      loc="raw/B03.xlsx#AMI+AS+DMI+DS",
      note="DCS 点表导出（和利时 MACS）全厂 %d 点：模拟量 %d、开关量 %d；按站号 %s"
           % (len(pts), n_an, n_di,
              "、".join("%s:%d" % (k, v) for k, v in sorted(per_station.items()))))
    C("PLT-FCJ", "dcs_station",
      "IO 站号 %s；模块 K-CU01（控制单元）/K-AI01（含用户参数 URPA0~3），见 dcs_station_modules.csv"
      % "/".join(sorted(per_station)), "",
      loc="raw/B03.xlsx#MODULE_NEW",
      note="站号 10/13/23/40 各一对 CU01+AI01；模块清单仅 8 行，组态明细落在点的单位/量程上")
    C("PLT-FCJ", "note_text",
      "DCS 点表覆盖范围：%s。3# 炉本体（B03_*）%d 点最全；母管协调（CHS_*）%d 点含三炉负荷分量与"
      "RTO 回读心跳；汽机（T01/T02）与双减（DS01）只有蒸汽流量/功率；智能测点（AIBG_*）%d 点（风机轴承"
      "温度/振动）。2# 炉本体只有 %d 点（且 B02_OPT_COM_* 的描述写成 3#炉），1# 炉 %d 点。"
      "因此本点表不能替代 1#/2# 炉点表。"
      % ("、".join("%s %d" % (k, v) for k, v in pref.most_common(9)), pref.get("B03", 0),
         pref.get("CHS", 0), pref.get("AIBG", 0), pref.get("B02", 0), pref.get("B01", 0)),
      "", loc="kb/registry/dcs_points.csv")
    hit = [r for r in joined if r["dcs_pn"]]
    C("PLT-FCJ", "note_text",
      "45 个训练位号里 %d 个在点表里找到同名点（base 命中 %d/%d）：B03 全中、CHS_MSP_P1_PV 中；"
      "B02 的 20 个与 B03_NOX_AS_PV 未命中（点表只有 B03_NOX_AS_PV1/PV2 带序号，2# 炉本体未导出）。"
      "命中点的单位/量程已落 TAG-* 断言（unit/range/dcs_desc），未命中点仍无仪表量程。"
      % (len(hit), len(hit), len(joined)), "", loc="kb/registry/tag_dcs_ranges.csv")

    C("PLT-FCJ", "note_text",
      "点描述文法：机组_系统_测点_属性，以下划线分段；实测 %d 点中 %d 点恰 3 段、%d 点 4 段以上，"
      "首段是机组/母管（3#炉/母管/1#汽机/2#汽机/1#双减…），次段是系统（引风/一次风/二次风/给煤/主汽流量…），"
      "末段是测点属性（测量值1/测量值处理后/目标值/目标上限值/DCS反馈/OPT指令/偏置值…）。"
      % (len(pts), segs.get(3, 0), sum(v for k, v in segs.items() if k > 3)),
      "", loc="kb/registry/dcs_point_groups.csv",
      note="该文法是 kb/registry/dcs_point_groups.csv 的分组依据；点名 PN 与描述不总一致（见 unit_anomaly）")

    def anomaly(subject, text, note=""):
        C(subject, "unit_anomaly", text, "", conf="B", status="待核",
          loc="kb/registry/tag_dcs_ranges.csv", note=note)

    bad = [r for r in joined if r["range_covers_measured"] == "否"]
    for r in bad:
        subj = r["entity"] or "DS-DCS-POINTS"
        anomaly(subj,
                "%s 组态量程 %s~%s %s 不覆盖实测 %s~%s（rto_runlog_varstats.csv），"
                "疑似组态上限抄错；以 PV1 类原始点为准，勿用该点的百分比换算"
                % (r["dcs_pn"], r["range_lo"], r["range_hi"], r["dcs_unit_norm"],
                   r["measured_min"], r["measured_max"]),
                note="实测区间来自 kb/registry/rto_runlog_varstats.csv（运行日志，已剔除 100% 重复值变量）")

    pairs = []
    for p in pts:
        if p["pn"].endswith("_AS_PV") and (p["pn"] + "1") in by_pn:
            q = by_pn[p["pn"] + "1"]
            if (p["range_lo"], p["range_hi"]) != (q["range_lo"], q["range_hi"]):
                pairs.append((p, q))
    if pairs:
        anomaly("DS-DCS-POINTS",
                "处理前后同族点量程不一致 %d 组：%s。处理后点（_AS_PV）的量程不能当原始点（_AS_PV1）用"
                % (len(pairs), "；".join("%s %s~%s vs %s %s~%s"
                                         % (p["pn"], p["range_lo"], p["range_hi"],
                                            q["pn"], q["range_lo"], q["range_hi"]) for p, q in pairs)),
                note="同族点指 PN 相同的 _AS_PV 与 _AS_PV1；量程差异会直接改变显示与报警")

    # 只判"物理上必然非负"的量；水位/负压/差压/偏置天生双向量程，不算异常
    NONNEG = r"流量|风量|氧量|NOX|NOx|功率|效率|电流|频率|转速|温度|水分|灰分|硫分|含碳|开度|煤量|负荷|蒸汽"
    weird = []
    for p in pts:
        lo, hi = num(p["range_lo"]), num(p["range_hi"])
        if lo is None or hi is None or lo >= 0:
            continue
        if abs(lo + hi) > 1e-9:
            continue
        if not re.search(NONNEG, p["desc"]):
            continue
        if re.search(r"偏置|偏差|修正|变化率|指令|显示|目标值|水位|负压", p["desc"]):
            continue
        weird.append(p)
    if weird:
        anomaly("DS-DCS-POINTS",
                "对称负量程（正负同值）却用在物理上非负的量上 %d 点：%s；按 4-20mA 换算时须先确认零点"
                % (len(weird), "；".join("%s（%s，%s~%s %s）" % (p["pn"], p["desc"], p["range_lo"],
                                                              p["range_hi"], p["unit_norm"])
                                          for p in weird[:6])),
                note="典型：NOx 用 -3000~3000 mg/Nm3 表达 0~3000，负半区无物理意义")

    def boilers_in(desc):
        return set(re.findall(r"([123])#炉", desc)) | set(re.findall(r"#([123])炉", desc))

    mism = []
    for p in pts:
        m = re.match(r"^B0([123])_", p["pn"])
        if not m:
            continue
        got = boilers_in(p["desc"])
        if got and m.group(1) not in got:
            mism.append((p, m.group(1), sorted(got)))
    if mism:
        anomaly("DS-DCS-POINTS",
                "点名前缀机组与描述里的炉号不符 %d 点：%s；按描述归炉、按点名取数会串炉"
                % (len(mism), "；".join("%s 是 %s，描述写 %s#炉（%s）"
                                        % (p["pn"], own + "#炉", "/".join(g), p["desc"])
                                        for p, own, g in mism[:6])),
                note="判据：点名 B0n_ 前缀的炉号必须出现在描述里；只写汽机/母管/内部量的点不算不符")

    umis = [r for r in joined if r["dcs_pn"] and r["dcs_unit"] and r["rom_unit_hint"]
            and r["unit_agree"] == "否"]
    for r in umis:
        anomaly(r["entity"],
                "%s（%s）组态单位写 %s，但该物理量是%s（rom meta 语义单位 %s）；"
                "训练表按 %s 取值，换算与量程请按语义单位，勿按组态单位"
                % (r["dcs_pn"], r["dcs_desc"], r["dcs_unit"], r["meaning_cn"],
                   r["rom_unit_hint"], r["rom_unit_hint"]),
                note="DCS 组态与 rom meta 语义单位的冲突，待厂家确认真值")
    blank = [r for r in joined if r["dcs_pn"] and not r["dcs_unit"]]
    if blank:
        anomaly("PLT-FCJ",
                "%d 个命中位号在点表里没有单位（%s），都是调节量/计算量点；它们的单位只能沿用 rom meta 推定"
                % (len(blank), "、".join(r["base"] for r in blank)),
                note="无单位的是 DCS 内部计算点，不是变送器点")

    saf = [p for p in pts if p["pn"].startswith("B03_SAF_")]
    saf_ft = [p for p in saf if re.search(r"FT|风量", p["pn"] + p["desc"])]
    if saf and not saf_ft:
        anomaly("BLR-03",
                "点表 B03_SAF_* 共 %d 点，只有压力（PT）、调节量（P2/P3_PV）、指令（AO）、前馈（OC）与前馈修正，"
                "没有二次风量（FT）点；与已知坑「3# 二次风位号与氧量列逐值相同（DCS 组态错）」一致："
                "3# 炉没有独立二次风量测点，一二次风比只能用 DCS 画面（59.6:40.4）" % len(saf),
                note="检索条件：PN 含 B03_SAF_ 且 PN/描述含 FT 或 风量")

    ent = {
        "id": "DS-DCS-POINTS",
        "kind": "dataset",
        "name_cn": "DCS 点表导出（和利时 MACS，全厂）",
        "aliases": ["B03.xlsx 点表"],
        "status": "未知",
        "note": ("用户 2026-11-26 提供的 DCS 组态点表导出，六张表：AMI 模拟量输入 %d 点、AS 模拟量设定 %d 点、"
                 "DMI 开关量输入 %d 点、DS 开关量设定 %d 点，另有 MODULE/MODULE_NEW 的 IO 模块组态。"
                 "单位/量程/报警限是组态值（B），不是设计值也不是实测值；2# 炉本体未导出。"
                 % (sum(1 for p in pts if p["sheet"] == "AMI"),
                    sum(1 for p in pts if p["sheet"] == "AS"),
                    sum(1 for p in pts if p["sheet"] == "DMI"),
                    sum(1 for p in pts if p["sheet"] == "DS"))),
        "refs": {"plant": ["PLT-FCJ"], "boilers": ["BLR-03"]},
        "props": {
            "source": SRC,
            "file": "raw/B03.xlsx",
            "sheets": "MODULE/MODULE_NEW/AMI/AS/DMI/DS",
            "rows": str(len(pts)),
            "tables": "kb/registry/dcs_points.csv、dcs_point_groups.csv、dcs_station_modules.csv、tag_dcs_ranges.csv",
        },
    }
    with open(ENT_OUT, "w", encoding="utf-8") as f:
        f.write("# %s（DCS 点表导出）；手工内容放 props/note，改首行即视为人工文件。\n" % GEN)
        yaml.safe_dump(ent, f, allow_unicode=True, sort_keys=False)

    for i, c in enumerate(claims):
        c["id"] = "CLM-%06d" % (BASE_ID + i)
    order = ("id", "subject", "predicate", "value", "unit", "mode", "source", "locator",
             "confidence", "status", "extracted_by", "note", "conflicts_with")
    with open(YAML_OUT, "w", encoding="utf-8") as f:
        f.write("# %s（DCS 点表导出 SRC-155 → 单位/量程/描述 + 组态异常；异常一律待核）\n" % GEN)
        yaml.safe_dump({"source": SRC, "claims": [{k: c[k] for k in order} for c in claims]},
                       f, allow_unicode=True, sort_keys=False)

    print(yaml.safe_dump({
        "points": len(pts), "analog": n_an, "digital": n_di,
        "stations": dict(per_station), "prefix": dict(pref.most_common(12)),
        "groups": len(groups), "tags_joined": len(joined), "tags_hit": len(hit),
        "unit_disagree": [r["base"] for r in joined if r["unit_agree"] == "否"],
        "range_bad": [(r["base"], r["range_lo"], r["range_hi"], r["measured_min"], r["measured_max"])
                      for r in bad],
        "pv_pairs": len(pairs), "neg_range": len(weird),
        "prefix_mismatch": [p["pn"] for p, _, _ in mism], "claims": len(claims),
        "unit_blank": [r["base"] for r in blank], "unit_mismatch": [r["base"] for r in umis],
    }, allow_unicode=True, sort_keys=False))


if __name__ == "__main__":
    main()
