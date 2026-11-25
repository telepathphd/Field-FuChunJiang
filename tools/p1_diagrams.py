# -*- coding: utf-8 -*-
"""P1.6 系统图转写入库：把 3#炉系统图的友好化转写（md/yaml）变成实体、断言与拓扑草图。

转写来源（用户 2026-11-25 提供）：
  152J-7(Q)汽水系统图.md / 152J-10(Q)锅炉燃烧系统图.yaml / 4.3配风系统图.md / 152J-01(Q)锅炉总图.md
原则：图纸是 OCR 转写，凡数值一律 confidence=C、status=待核，定位写到转写文件的章节；
      结构关系（谁接谁）放 refs 与 topology_piping.yaml，并标注“待核对原图”。
"""
from __future__ import annotations
import json, os
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENT = os.path.join(ROOT, "kb", "ontology", "entities")
CLM = os.path.join(ROOT, "kb", "ontology", "claims")
TOP = os.path.join(ROOT, "kb", "ontology", "topology_piping.yaml")
HEADER = "# 由 tools/p1_diagrams.py 生成（3#炉系统图转写）；手工内容放 props/note，改首行即视为人工文件。\n"
GEN_TAG = "# 由 tools/p1_diagrams.py 生成"


def load_sources():
    txt = open(os.path.join(ROOT, "kb", "registry", "sources.yaml"), encoding="utf-8").read()
    return json.loads(txt.split("\n", 2)[2])["sources"]


def src_of(sources, suffix):
    hit = [s["id"] for s in sources if s["path"].endswith(suffix)]
    if not hit:
        raise SystemExit("找不到来源：" + suffix)
    return hit[0]


S = {}  # filled in main


def E(ident, kind, name_cn, refs=None, props=None, note="", aliases=None, status="未知"):
    return {"id": ident, "kind": kind, "name_cn": name_cn, "aliases": aliases or [],
            "status": status, "note": note, "refs": refs or {}, "props": props or {}}


def main():
    sources = load_sources()
    global S
    S = {
        "sw": src_of(sources, "152J-7(Q)汽水系统图.md"),
        "comb": src_of(sources, "152J-10(Q)锅炉燃烧系统图.yaml"),
        "air": src_of(sources, "4.3配风系统图.md"),
        "gen": src_of(sources, "152J-01(Q)锅炉总图.md"),
    }
    DRAW_SW, DRAW_COMB, DRAW_AIR, DRAW_GEN = "152J-7(Q)", "152J-10(Q)", "152J-6(Q)", "152J-01(Q)"

    ents = []
    # ---- 子系统 ----
    for ident, name, draw, note in [
        ("SYS-STEAMWATER", "汽水系统", DRAW_SW, "给水→省煤器→汽包→包墙→低温过热器→一级减温→4 路过渡→二级减温→高温过热器→汇汽集箱→主汽"),
        ("SYS-AIR", "配风系统", DRAW_AIR, "一次风、二次风各 50%Q；送煤风/播煤风各 3×0.5%Q；密封风 1%Q；罗茨风机供返料风与松动风"),
        ("SYS-COMBUST", "燃烧系统", DRAW_COMB, "煤→煤仓→给煤机×3→炉膛；物料经旋风分离器与返料器循环；烟气经尾部烟道→除尘器→引风机→烟囱"),
        ("SYS-BLOWDOWN", "定期排污系统", DRAW_SW, "8 路 DN20 支管、每条 2 只串联截止阀；经定排母管与总阀 32 排出"),
        ("SYS-SPRAY", "喷水减温系统", DRAW_SW, "减温水取自给水操作台，经流量计与阀 4/8/14 分别进入一级、二级减温器"),
        ("SYS-SAMPLING", "汽水取样系统", DRAW_SW, "给水、炉水/饱和汽、过热蒸汽三路取样，经冷却器组"),
    ]:
        ents.append(E(ident, "system", name, {"boiler": ["BLR-03"]},
                      {"drawing": draw, "source": "系统图转写"}, note))
    # ---- 集箱/母管 ----
    ents.append(E("HDR-MAIN", "header", "汇汽集箱（Ø273）",
                  {"system": ["SYS-STEAMWATER"], "boiler": ["BLR-03"]},
                  {"drawing": DRAW_SW, "spec": "Ø273"},
                  "高温过热器出口汇合后经主汽阀送出的集箱；带安全阀、压力表组、温度计、疏水与取样接口。"))
    ents.append(E("HDR-BLOWDOWN", "header", "定期排污汇总母管",
                  {"system": ["SYS-BLOWDOWN"], "boiler": ["BLR-03"]},
                  {"drawing": DRAW_SW},
                  "汇合 8 路 DN20 排污支管，经总阀 32 排出；带反冲洗接口（阀 12）。"))
    # ---- 汽水侧设备 ----
    ents.append(E("EQP-ECO", "eqp", "省煤器", {"system": ["SYS-STEAMWATER"], "boiler": ["BLR-03"]},
                  {"drawing": DRAW_SW}, "给水经省煤器后以 8-Ø76×6 进入汽包；汽包经 Ø76×6 再循环管回省煤器。"))
    ents.append(E("EQP-DRUM", "eqp", "汽包（锅筒）", {"system": ["SYS-STEAMWATER"], "boiler": ["BLR-03"]},
                  {"drawing": DRAW_SW}, "饱和蒸汽经上下两路 3-Ø133×10 引至包墙/过渡受热面。"))
    ents.append(E("EQP-WALLSH", "eqp", "包墙/过渡受热面", {"system": ["SYS-STEAMWATER"]},
                  {"drawing": DRAW_SW}, "汽包出来的饱和蒸汽先经包墙（汽冷包墙）再过低温过热器。"))
    ents.append(E("EQP-LTSH", "eqp", "低温过热器", {"system": ["SYS-STEAMWATER"]},
                  {"drawing": DRAW_SW}, "带自用蒸汽阀 12、放气 17、疏水 14。"))
    ents.append(E("EQP-DESH1", "eqp", "一级喷水减温器（Ø273）",
                  {"system": ["SYS-STEAMWATER", "SYS-SPRAY"]}, {"drawing": DRAW_SW},
                  "布置在低温过热器与 4 路过渡管束之间。"))
    ents.append(E("EQP-DESH2", "eqp", "二级喷水减温器（Ø273）",
                  {"system": ["SYS-STEAMWATER", "SYS-SPRAY"]}, {"drawing": DRAW_SW},
                  "布置在 4 路过渡管束之后、高温过热器之前。"))
    ents.append(E("EQP-HTSH", "eqp", "高温过热器", {"system": ["SYS-STEAMWATER"]},
                  {"drawing": DRAW_SW}, "出口以 6-Ø159×12 接汇汽集箱。"))
    # ---- 风烟/燃烧侧设备 ----
    ents.append(E("EQP-FURNACE", "eqp", "炉膛（燃烧室）",
                  {"system": ["SYS-COMBUST", "SYS-AIR"], "boiler": ["BLR-03"]},
                  {"drawing": DRAW_COMB}, "全膜式水冷壁，下部密相区、锥体、布风板与水冷风室；三跨布置的左跨（跨度 9400 mm）。"))
    ents.append(E("EQP-DISTRIB", "eqp", "布风板（含水冷风室）",
                  {"system": ["SYS-AIR", "SYS-COMBUST"], "part_of": ["EQP-FURNACE"]},
                  {"drawing": DRAW_COMB}, "一次风经风帽进入炉膛流化床料。"))
    ents.append(E("EQP-WINDBOX", "eqp", "风室", {"system": ["SYS-AIR"], "part_of": ["EQP-FURNACE"]},
                  {"drawing": DRAW_COMB}, "一次风进入风室后经布风板分配；风室压力是排渣控制的主要依据。"))
    ents.append(E("EQP-CYCLONE", "eqp", "旋风分离器",
                  {"system": ["SYS-COMBUST"], "boiler": ["BLR-03"]}, {"drawing": DRAW_COMB},
                  "中跨（跨度 6100 mm）布置；分离物料经立管进入返料器，烟气去尾部烟道。"))
    ents.append(E("EQP-LOOPSEAL", "eqp", "返料器（回料阀）",
                  {"system": ["SYS-COMBUST"], "boiler": ["BLR-03"]}, {"drawing": DRAW_COMB},
                  "返料风与松动风由罗茨风机提供。"))
    ents.append(E("EQP-LOOPFAN", "eqp", "流化风机（罗茨风机，含备用）",
                  {"system": ["SYS-AIR", "SYS-COMBUST"]}, {"drawing": DRAW_COMB},
                  "为返料箱提供返料风与松动风。"))
    ents.append(E("EQP-COALFEEDER", "eqp", "称重给煤机",
                  {"system": ["SYS-COMBUST"], "boiler": ["BLR-03"]}, {"drawing": DRAW_COMB},
                  "3 台；送煤风、播煤风、密封风取自一次风侧。"))
    ents.append(E("EQP-SLAGCOOLER", "eqp", "水冷滚筒冷渣器",
                  {"system": ["SYS-COMBUST"], "boiler": ["BLR-03"]}, {"drawing": DRAW_COMB},
                  "底渣 900 ℃ 进入，冷却到 150 ℃ 排出。"))
    ents.append(E("EQP-APH-PA", "eqp", "一次风空气预热器",
                  {"system": ["SYS-AIR"], "boiler": ["BLR-03"]}, {"drawing": DRAW_AIR},
                  "下段→中段→上段三行程；风侧阻力测点为空预器进口压力。"))
    ents.append(E("EQP-APH-SA", "eqp", "二次风空气预热器",
                  {"system": ["SYS-AIR"], "boiler": ["BLR-03"]}, {"drawing": DRAW_AIR},
                  "下段→中段→上段三行程；二次热风两侧进风，具体布置由设计院确定。"))
    ents.append(E("EQP-PAF", "eqp", "一次风机", {"system": ["SYS-AIR"], "boiler": ["BLR-03"]},
                  {"drawing": DRAW_AIR}, "承担约 50% 总风量；供一次风、送煤风、播煤风、密封风。"))
    ents.append(E("EQP-SAF", "eqp", "二次风机", {"system": ["SYS-AIR"], "boiler": ["BLR-03"]},
                  {"drawing": DRAW_AIR}, "承担约 50% 总风量；去二次风箱与后墙二次风。"))
    ents.append(E("EQP-IDF", "eqp", "引风机", {"system": ["SYS-COMBUST"], "boiler": ["BLR-03"]},
                  {"drawing": DRAW_COMB}, "尾部烟气经除尘器后由引风机送烟囱。"))
    ents.append(E("EQP-DUST", "eqp", "除尘器", {"system": ["SYS-COMBUST"]}, {"drawing": DRAW_COMB},
                  "尾部烟道之后、引风机之前。"))
    ents.append(E("EQP-STACK", "eqp", "烟囱", {"system": ["SYS-COMBUST"]}, {"drawing": DRAW_COMB}, ""))

    # 上游/下游关系（结构，不是断言）
    flow = {
        "EQP-ECO": {"upstream": [], "downstream": ["EQP-DRUM"]},
        "EQP-DRUM": {"downstream": ["EQP-WALLSH"]},
        "EQP-WALLSH": {"downstream": ["EQP-LTSH"]},
        "EQP-LTSH": {"downstream": ["EQP-DESH1"]},
        "EQP-DESH1": {"downstream": ["EQP-DESH2"]},
        "EQP-DESH2": {"downstream": ["EQP-HTSH"]},
        "EQP-HTSH": {"downstream": ["HDR-MAIN"]},
        "EQP-FURNACE": {"downstream": ["EQP-CYCLONE"]},
        "EQP-CYCLONE": {"downstream": ["EQP-LOOPSEAL", "EQP-DUST"]},
        "EQP-LOOPSEAL": {"downstream": ["EQP-FURNACE"]},
        "EQP-COALFEEDER": {"downstream": ["EQP-FURNACE"]},
        "EQP-PAF": {"downstream": ["EQP-APH-PA"]},
        "EQP-SAF": {"downstream": ["EQP-APH-SA"]},
        "EQP-APH-PA": {"downstream": ["EQP-WINDBOX"]},
        "EQP-APH-SA": {"downstream": ["EQP-FURNACE"]},
        "EQP-WINDBOX": {"downstream": ["EQP-DISTRIB"]},
        "EQP-DISTRIB": {"downstream": ["EQP-FURNACE"]},
        "EQP-FURNACE2": {},
        "EQP-SLAGCOOLER": {"upstream": ["EQP-FURNACE"], "downstream": []},
        "EQP-DUST": {"upstream": ["EQP-CYCLONE"], "downstream": ["EQP-IDF"]},
        "EQP-IDF": {"downstream": ["EQP-STACK"]},
        "EQP-LOOPFAN": {"downstream": ["EQP-LOOPSEAL"]},
        "EQP-STACK": {"upstream": ["EQP-IDF"]},
        "HDR-MAIN": {"upstream": ["EQP-HTSH"], "downstream": []},
        "HDR-BLOWDOWN": {},
    }
    # 只保留合法的 refs 键（upstream/downstream/part_of/system/boiler）
    for e in ents:
        extra = flow.get(e["id"], {})
        for k, v in extra.items():
            if v:
                e["refs"][k] = v
    # 合并 part_of 进 refs 已在 E() 里放 refs；这里清理不存在的键
    valid_keys = {"upstream", "downstream", "part_of", "system", "boiler", "plant", "datasets", "app", "group"}
    for e in ents:
        e["refs"] = {k: v for k, v in e["refs"].items() if k in valid_keys and v}

    # 写实体（不覆盖人工文件）
    for e in ents:
        p = os.path.join(ENT, e["id"] + ".yaml")
        if os.path.exists(p):
            with open(p, encoding="utf-8") as f:
                if not f.readline().startswith(GEN_TAG):
                    continue
        with open(p, "w", encoding="utf-8") as f:
            f.write(HEADER)
            yaml.safe_dump(e, f, allow_unicode=True, sort_keys=False)

    # ---- 断言 ----
    rows = []  # (subject, predicate, value, unit, src, locator, conf, status, note)

    def add(subject, predicate, value, unit, src, locator, note="", conf="C", status="待核"):
        rows.append({"subject": subject, "predicate": predicate, "value": value, "unit": unit,
                     "source": src, "locator": locator, "confidence": conf,
                     "status": status, "note": note})

    LOC_SW1 = "§1 主工艺流向拓扑（Mermaid）"
    LOC_SW2 = "§2 节点与阀门映射表（YAML）"
    LOC_SW4 = "§2 热电偶测点配置表"
    LOC_SW6 = "§2 定期排污与反冲洗系统拓扑图"
    LOC_GEN = "§2 关键标高与尺寸数据表"
    LOC_AIR = "§2 系统风路拓扑与风量分配"
    LOC_COMB = "§2 核心设备与烟风参数（YAML）"

    add("SYS-STEAMWATER", "note_text",
        "给水→给水操作台→省煤器→汽包→包墙/过渡受热面→低温过热器→一级喷水减温→4 路过渡管束→二级喷水减温→高温过热器→汇汽集箱→主汽阀", "", S["sw"], LOC_SW1)
    add("SYS-AIR", "note_text",
        "一次风机/二次风机各 50%Q；送煤风 3×0.5%Q、播煤风 3×0.5%Q、密封风 1%Q 取自一次风；罗茨风机供返料风与松动风", "", S["air"], LOC_AIR)
    add("SYS-COMBUST", "note_text",
        "煤→煤仓→给煤机×3→炉膛；物料经旋风分离器、返料器循环回炉膛；烟气经尾部烟道→除尘器→引风机→烟囱", "", S["comb"], "§1 系统拓扑与工艺流程")
    add("SYS-BLOWDOWN", "branch_count", 8, "个", S["sw"], LOC_SW6, "8 路 DN20 排污支管（集中下降管 2、左右水冷壁各 2、前后墙各 1）")
    add("SYS-BLOWDOWN", "valve_count", 16, "个", S["sw"], LOC_SW6, "每条支路 2 只串联截止阀（14 号阀 J61Y-320 DN20）")
    add("SYS-SPRAY", "note_text", "减温水取自给水操作台，经流量计与阀 4/8/14 分别送入一、二级减温器", "", S["sw"], LOC_SW2)

    add("HDR-MAIN", "pipe_spec", "Ø273 汇汽集箱；出口经主汽阀 21（Z962YP-140）", "", S["sw"], LOC_SW2)
    add("HDR-MAIN", "valve_spec", "安全阀 19（PAT-749 DN65）；反冲洗阀 13（DN50）；疏水 15（DN20）；取样 Ø16×3", "", S["sw"], LOC_SW2)
    add("HDR-MAIN", "thermocouple_count", 2, "个", S["sw"], LOC_SW4, "汇汽集箱 Ø273 热电偶 2 点")

    add("EQP-ECO", "pipe_spec", "主给水 Ø194×15（t>427℃）入口；出口 8-Ø76×6 进汽包；汽包再循环 Ø76×6", "", S["sw"], LOC_SW2)
    add("EQP-DRUM", "pipe_spec", "饱和蒸汽上下两路 3-Ø133×10", "", S["sw"], LOC_SW2)
    add("EQP-DRUM", "valve_spec", "安全阀 20（PAT-74144 DN80）；紧急放水 7（DN50）；连续排污 13/14", "", S["sw"], LOC_SW2)
    add("EQP-WALLSH", "pipe_spec", "接管 3-Ø133×10（来自汽包）", "", S["sw"], LOC_SW2)
    add("EQP-DESH1", "pipe_spec", "Ø273（一级喷水减温器）", "", S["sw"], LOC_SW2)
    add("EQP-DESH1", "thermocouple_count", 2, "个", S["sw"], LOC_SW4)
    add("EQP-DESH2", "pipe_spec", "Ø273（二级喷水减温器）", "", S["sw"], LOC_SW2)
    add("EQP-DESH2", "thermocouple_count", 2, "个", S["sw"], LOC_SW4)
    add("EQP-HTSH", "pipe_spec", "出口 6-Ø159×12 接汇汽集箱", "", S["sw"], LOC_SW2)

    add("EQP-COALFEEDER", "capacity_tph", 12, "t/h", S["comb"], LOC_COMB, "单台出力")
    add("EQP-COALFEEDER", "unit_count", 3, "台", S["comb"], LOC_COMB)
    add("EQP-COALFEEDER", "redundancy", "2 台运行（24 t/h）即可满足满负荷", "", S["comb"], LOC_COMB)
    add("EQP-SLAGCOOLER", "capacity_tph", 3, "t/h", S["comb"], LOC_COMB, "单台处理量")
    add("EQP-SLAGCOOLER", "unit_count", 3, "台", S["comb"], LOC_COMB)
    add("EQP-SLAGCOOLER", "inlet_T_C", 900, "℃", S["comb"], LOC_COMB, "炉膛排渣温度")
    add("EQP-SLAGCOOLER", "outlet_T_C", 150, "℃", S["comb"], LOC_COMB, "冷却后排出温度要求")
    add("EQP-SLAGCOOLER", "redundancy", "1 台运行（3 t/h）即可满足满负荷", "", S["comb"], LOC_COMB)
    add("EQP-LOOPFAN", "flow_nm3h", 600, "Nm3/h", S["comb"], LOC_COMB, "单台风量")
    add("EQP-LOOPFAN", "pressure_kpa", 45, "kPa", S["comb"], LOC_COMB)
    add("EQP-LOOPFAN", "unit_count", 3, "台", S["comb"], LOC_COMB, "共 3 台，其中 1 台备用")
    add("EQP-APH-PA", "flow_nm3h", 65000, "Nm3/h", S["comb"], LOC_COMB, "设计煤种；校核煤种 66500 Nm³/h")
    add("EQP-APH-PA", "resistance_pa", 10000, "Pa", S["comb"], LOC_COMB, "风侧阻力，按空预器进口压力计；未含储备系数")
    add("EQP-APH-SA", "flow_nm3h", 65000, "Nm3/h", S["comb"], LOC_COMB, "设计煤种；校核煤种 66500 Nm³/h")
    add("EQP-APH-SA", "resistance_pa", 8000, "Pa", S["comb"], LOC_COMB, "风侧阻力，按空预器进口压力计")
    add("EQP-PAF", "air_share_pct", 50, "%", S["air"], LOC_AIR, "占总风量 50%Q 量级")
    add("EQP-SAF", "air_share_pct", 50, "%", S["air"], LOC_AIR, "占总风量 50%Q 量级")
    add("EQP-IDF", "flow_nm3h", 146000, "Nm3/h", S["comb"], LOC_COMB, "设计煤种烟气量；校核 149000 Nm³/h；不含 SCR 阻力")
    add("EQP-IDF", "resistance_pa", 3800, "Pa", S["comb"], LOC_COMB, "烟侧阻力，按空预器出口压力计")

    # 总图：三跨与标高（锅炉本体）
    add("BLR-03", "total_width_mm", 21100, "mm", S["gen"], LOC_GEN, "三跨合计（9400+6100+5600）")
    add("BLR-03", "furnace_span_mm", 9400, "mm", S["gen"], LOC_GEN, "左跨：炉膛与燃烧室")
    add("BLR-03", "cyclone_span_mm", 6100, "mm", S["gen"], LOC_GEN, "中跨：旋风分离器与返料器")
    add("BLR-03", "tail_span_mm", 5600, "mm", S["gen"], LOC_GEN, "右跨：尾部对流烟道")
    add("BLR-03", "top_elevation_mm", 42600, "mm", S["gen"], LOC_GEN, "锅炉钢架顶板")
    add("BLR-03", "drum_center_elevation_mm", 38000, "mm", S["gen"], LOC_GEN, "汽包区域标高（另一标注 39300）")
    add("BLR-03", "operating_floor_mm", 8000, "mm", S["gen"], LOC_GEN, "主运转层")

    # 写断言文件（按来源分组、整体重写本工具负责的三类来源）
    n = 930001
    by_src = {}
    for r in rows:
        r["id"] = "CLM-%06d" % n
        n += 1
        r["mode"] = None
        r["conflicts_with"] = []
        r["extracted_by"] = "LLM"
        by_src.setdefault(r["source"], []).append(r)
    for src, rs in by_src.items():
        p = os.path.join(CLM, src + ".yaml")
        payload = {"source": src, "claims": [
            {k: c[k] for k in ("id", "subject", "predicate", "value", "unit", "mode", "source",
                               "locator", "confidence", "status", "extracted_by", "note", "conflicts_with")}
            for c in rs]}
        with open(p, "w", encoding="utf-8") as f:
            f.write("# 由 tools/p1_diagrams.py 生成（3#炉系统图转写，OCR 来源一律 待核/C）\n")
            yaml.safe_dump(payload, f, allow_unicode=True, sort_keys=False)

    # 拓扑草图
    topo = {"generated_by": "tools/p1_diagrams.py",
            "note": "3#炉系统图转写的流向草图，不是断言；数值以 claims 为准。所有边待核对原图。",
            "boiler": "BLR-03",
            "medium": {
                "water": "给水", "steam": "蒸汽", "flue": "烟气", "air": "空气", "coal": "煤", "ash": "灰渣"},
            "nodes": [e["id"] for e in ents],
            "edges": [
                {"from": "EQP-ECO", "to": "EQP-DRUM", "medium": "water", "pipe": "8-Ø76×6", "drawing": DRAW_SW},
                {"from": "EQP-DRUM", "to": "EQP-WALLSH", "medium": "steam", "pipe": "3-Ø133×10", "drawing": DRAW_SW},
                {"from": "EQP-WALLSH", "to": "EQP-LTSH", "medium": "steam", "drawing": DRAW_SW},
                {"from": "EQP-LTSH", "to": "EQP-DESH1", "medium": "steam", "drawing": DRAW_SW},
                {"from": "EQP-DESH1", "to": "EQP-DESH2", "medium": "steam", "pipe": "4 路并行过渡管束", "drawing": DRAW_SW},
                {"from": "EQP-DESH2", "to": "EQP-HTSH", "medium": "steam", "drawing": DRAW_SW},
                {"from": "EQP-HTSH", "to": "HDR-MAIN", "medium": "steam", "pipe": "6-Ø159×12", "drawing": DRAW_SW},
                {"from": "EQP-PAF", "to": "EQP-APH-PA", "medium": "air", "drawing": DRAW_AIR},
                {"from": "EQP-SAF", "to": "EQP-APH-SA", "medium": "air", "drawing": DRAW_AIR},
                {"from": "EQP-APH-PA", "to": "EQP-WINDBOX", "medium": "air", "drawing": DRAW_AIR},
                {"from": "EQP-APH-SA", "to": "EQP-FURNACE", "medium": "air", "drawing": DRAW_AIR},
                {"from": "EQP-WINDBOX", "to": "EQP-DISTRIB", "medium": "air", "drawing": DRAW_COMB},
                {"from": "EQP-DISTRIB", "to": "EQP-FURNACE", "medium": "air", "drawing": DRAW_COMB},
                {"from": "EQP-COALFEEDER", "to": "EQP-FURNACE", "medium": "coal", "drawing": DRAW_COMB},
                {"from": "EQP-FURNACE", "to": "EQP-CYCLONE", "medium": "flue", "drawing": DRAW_COMB},
                {"from": "EQP-CYCLONE", "to": "EQP-LOOPSEAL", "medium": "ash", "drawing": DRAW_COMB},
                {"from": "EQP-LOOPSEAL", "to": "EQP-FURNACE", "medium": "ash", "drawing": DRAW_COMB},
                {"from": "EQP-LOOPFAN", "to": "EQP-LOOPSEAL", "medium": "air", "drawing": DRAW_COMB},
                {"from": "EQP-FURNACE", "to": "EQP-SLAGCOOLER", "medium": "ash", "drawing": DRAW_COMB},
                {"from": "EQP-CYCLONE", "to": "EQP-DUST", "medium": "flue", "drawing": DRAW_COMB},
                {"from": "EQP-DUST", "to": "EQP-IDF", "medium": "flue", "drawing": DRAW_COMB},
                {"from": "EQP-IDF", "to": "EQP-STACK", "medium": "flue", "drawing": DRAW_COMB},
            ]}
    with open(TOP, "w", encoding="utf-8") as f:
        f.write("# 3#炉系统图拓扑草图（由 tools/p1_diagrams.py 生成，待核对原图）\n")
        yaml.safe_dump(topo, f, allow_unicode=True, sort_keys=False)

    print(json.dumps({"entities": len(ents), "claims": len(rows),
                      "sources": S, "edges": len(topo["edges"])}, ensure_ascii=False))


if __name__ == "__main__":
    main()
