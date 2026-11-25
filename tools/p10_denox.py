# -*- coding: utf-8 -*-
"""P10 脱硝工艺图纸（1#/2#，2×110t/h SNCR，2014 浙江浩普）转写入库：断言生成（CLM-960001 起）。

来源：raw/extracted/nested/脱硝工艺图纸/（14 张 DWG 的矢量文本转写 + 设备清单.xls）
原则同上（p7_dwg_109j）：矢量文本直读 = B；设备规格表来自厂家设备一览表 = B/采用；
布置类判断（喷枪支数与 DCS 画面 6+8 的对应）未闭合的标 待核。
"""
from __future__ import annotations
import json, os
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLM = os.path.join(ROOT, "kb", "ontology", "claims")
HEADER = "# 由 tools/p10_denox.py 生成（脱硝工艺图纸 DWG 矢量文本 + 设备清单.xls；1#/2# SNCR，2014 浙江浩普设计）\n"


def load_sources():
    txt = open(os.path.join(ROOT, "kb", "registry", "sources.yaml"), encoding="utf-8").read()
    return json.loads(txt.split("\n", 2)[2])["sources"]


def src_of(sources, suffix):
    hit = [s["id"] for s in sources if s["path"].endswith(suffix)]
    if not hit:
        raise SystemExit("找不到来源：" + suffix)
    return hit[0]


ROWS = []


def add(subject, predicate, value, unit, source, locator, confidence="B", status="采用", note=""):
    ROWS.append({"subject": subject, "predicate": predicate, "value": value, "unit": unit,
                 "source": source, "locator": locator, "confidence": confidence,
                 "status": status, "note": note})


def main():
    sources = load_sources()
    S_IDX = src_of(sources, "图纸目录.md")
    S_LEG = src_of(sources, "图例说明.md")
    S_FLOW = src_of(sources, "江苏富春江热电脱硝工艺流程图.md")
    S_EQ = src_of(sources, "设备清单.xls")
    S_LAY = src_of(sources, "江苏富春环保脱硝布置图.md")
    S_GUN = src_of(sources, "喷枪图.md")

    # ---- 项目与图纸范围 ----
    add("SYS-DENOX", "note_text",
        "1#、2# 炉脱硝为 SNCR（炉内喷氨水），工程名“2×110t/h锅炉SNCR脱硝工程”，"
        "浙江浩普环保工程有限公司 2014.12 施工图（设计 董林龙 / 校核 郑政明 / 审核 林炜），"
        "图号 TX14002S-J0100~J0112，共 17 张（含设计说明、设备清单、综合材料表、图例说明、工艺流程图、"
        "公用系统平面/立面、分离器开孔图、喷枪安装图、泵安装图、氨区管路、外管网、1#-2# 炉区管路、"
        "氨区喷淋管路、支吊架、管段表）",
        "", S_IDX, "图纸目录 TX14002S-J0100 图纸清单", note="册内只给了 14 张 DWG + 1 份设备清单 xls，"
        "设计说明（.doc）与公用系统平面/立面布置图未随本包（见 docs/plan/01 §8）")
    add("SYS-DENOX", "note_text",
        "本包只覆盖 1#、2# 炉区（图名“1#-2# 炉区管路布置图”）；3# 炉脱硝不在其中（3# 有 SCR，见 SRC-087）。"
        "因此“SCR 反应器布置位置”这一待确认问题的适用范围是 3# 炉，1#/2# 无 SCR 反应器",
        "", S_IDX, "图纸目录 图名 + 设备清单 项目名", confidence="B", status="采用",
        note="对 docs/plan/05 Q11 的收窄：把 SCR 问题限定到 3# 炉")

    # ---- 管道代号体系（图例说明）----
    add("SYS-DENOX", "note_text",
        "管道代号体系（图例说明）：介质 PW=除盐水、AMW=氨水/氨气、GW=消防水、PA=压缩空气、"
        "LA=保护风、BD=排污水、DW=生活用水；管道等级第二位 0=<1.0MPa、1=1.0MPa、2=1.6MPa；"
        "材质 A1=碳钢20#、J1=不锈钢304、D=镀锌钢管；保温 H=保温、P=防烫；"
        "例 AMW-0011-65-1-J1 = 氨水管道、DN65、1.0MPa、304 不锈钢",
        "", S_LEG, "图例说明 管道等级号说明/介质代号/材质代号", note="读图与对位号的钥匙；位号风格 AMWT001/AMWP003/WT001")

    # ---- 流程 ----
    add("SYS-DENOX", "note_text",
        "流程：罐车卸氨 → 氨水卸载泵(AMWP001/002) → 氨水罐(AMWT001/002) → 氨水输送泵(AMWP003/004，一用一备) → "
        "计量模块柜 → 喷枪(14 套) 喷入炉膛；稀释水：除盐水罐(WT001) → 稀释水泵(WP001/002，一用一备) → 与氨水混合；"
        "另有压缩空气伴喷、氨泄漏仪 HA001/HA002、安全喷淋与洗眼装置、排污泵 AMWP005",
        "", S_FLOW, "工艺流程图 主流程与位号", confidence="B", status="采用")

    # ---- 设备清单 ----
    L = "设备一览表 TX14002S-J0102"
    add("EQP-NH3-TANK", "capacity_m3", 35, "m3", S_EQ, L + " 序号1.1 氨水罐 AMWT001/002",
        note="两台并联，组合件；与 DCS 画面“两台并联”一致")
    add("EQP-NH3-TANK", "set_count", 2, "套", S_EQ, L + " 序号1.1")
    add("EQP-NH3-PUMP", "pump_flow_m3h", 1.0, "m3/h", S_EQ, L + " 序号1.3 氨水输送泵 AMWP003/004",
        note="扬程 H=150m；2 台一用一备")
    add("EQP-NH3-PUMP", "pump_head_m", 150, "m", S_EQ, L + " 序号1.3")
    add("EQP-NH3-PUMP", "unit_count", 2, "台", S_EQ, L + " 序号1.3", note="一用一备")
    add("EQP-NH3-PUMP", "note_text",
        "卸载泵 AMWP001/002：30 m³/h、H=20m、2 台；排污泵 AMWP005：15 m³/h、H=20m、1 台",
        "", S_EQ, L + " 序号1.2 / 4.1", note="同一实体下并列记录三组泵，避免再拆实体")
    add("EQP-DILWATER", "capacity_m3", 6, "m3", S_EQ, L + " 序号2.1 除盐水罐 WT001",
        note="稀释水来自除盐水，非工艺软化水")
    add("EQP-DILWATER", "pump_flow_m3h", 3.0, "m3/h", S_EQ, L + " 序号2.2 稀释水泵 WP001/002",
        note="扬程 H=150m；2 台一用一备")
    add("EQP-DILWATER", "pump_head_m", 150, "m", S_EQ, L + " 序号2.2")
    add("EQP-DILWATER", "unit_count", 2, "台", S_EQ, L + " 序号2.2", note="一用一备")
    add("EQP-SNCR-GUN", "set_count", 14, "套", S_EQ, L + " 序号3.1 喷枪",
        status="待核", note="设备表写“14 套，两套，含备品备件”；DCS 画面为 1#/2# 各 1#-6# 喷枪（12 支）+ 3# 1#-8#，"
        "14 套中在役 12 支 + 备品 2 支的对应关系待现场核对")
    add("EQP-SNCR-GUN", "note_text",
        "喷射系统：喷枪 14 套（含备品）+ 计量模块柜 2 套；喷枪安装图与分离器开孔图给出开孔位置（图纸 TX14002S-J0105/J0104）",
        "", S_GUN, "喷枪图 / 设备一览表 序号3.1~3.2")
    add("SYS-DENOX", "set_count", 1, "套", S_EQ, L + " 序号4.2 洗眼装置",
        note="其它项：洗眼装置 1、喷淋装置 1、检修平台 2、管道阀门 2 套")

    # ---- 布置图 ----
    add("SYS-DENOX", "note_text",
        "布置：氨区（氨水罐/卸载泵/输送泵/除盐水罐/稀释水泵/排污泵）与炉区（1#/2# 喷枪与管路）分设；"
        "外管网连接氨区与炉区；氨区设喷淋管路与氨泄漏探测；支吊架示意图与管段表给出管道支吊与管段清单",
        "", S_LAY, "脱硝布置图 平面/立面 + 图纸目录", confidence="B", status="运行" if False else "采用",
        note="具体坐标与标高在布置图转写里，未逐点入断言")

    # ---- 写文件 ----
    n = 960001
    by_src = {}
    final = []
    for r in ROWS:
        r = dict(r)
        r["id"] = "CLM-%06d" % n
        n += 1
        r["mode"] = None
        r["conflicts_with"] = []
        r["extracted_by"] = "人工"
        final.append(r)
        by_src.setdefault(r["source"], []).append(r)
    order = ("id", "subject", "predicate", "value", "unit", "mode", "source", "locator",
             "confidence", "status", "extracted_by", "note", "conflicts_with")
    for src, rs in sorted(by_src.items()):
        p = os.path.join(CLM, src + ".yaml")
        payload = {"source": src, "claims": [{k: c[k] for k in order} for c in rs]}
        with open(p, "w", encoding="utf-8") as f:
            f.write(HEADER)
            yaml.safe_dump(payload, f, allow_unicode=True, sort_keys=False)
        print("%s %-3d claims" % (src, len(rs)))
    print("total", len(final))


main()
