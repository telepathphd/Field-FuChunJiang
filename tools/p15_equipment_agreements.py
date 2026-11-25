# -*- coding: utf-8 -*-
"""P15 1#/2# 设备技术协议（冷渣机 / 床下点火）转写入库 + 异厂模板资料的来源订正（CLM-980001 起）。"""
from __future__ import annotations
import json, os
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLM = os.path.join(ROOT, "kb", "ontology", "claims")
HEADER = "# 由 tools/p15_equipment_agreements.py 生成（1#/2# 冷渣机与床下点火技术协议；含 SRC-065/066 来源订正）\n"
ROWS = []


def add(subject, predicate, value, unit, source, locator, confidence="B", status="采用",
        note="", conflicts=()):
    ROWS.append({"subject": subject, "predicate": predicate, "value": value, "unit": unit,
                 "source": source, "locator": locator, "confidence": confidence,
                 "status": status, "note": note, "conflicts_with": list(conflicts)})


def main():
    txt = open(os.path.join(ROOT, "kb", "registry", "sources.yaml"), encoding="utf-8").read()
    reg = json.loads(txt.split("\n", 2)[2])["sources"]
    S = {s["path"].split("/")[-1]: s["id"] for s in reg}
    SLAG = S["冷渣机技术协议供参考（江苏富春江发）.docx"]
    IGN = S["床下点火说明.docx"]
    FAN = S["锅炉一二次风机和引风机返料风机技术协议(最终)20110331.docx"]
    FDR = S["溧阳昆仑给煤机技术协议[2]20120518.docx"]

    # ---- 冷渣机（江苏皓宇，2014-08-07，富春江 2×110t/h 专用）----
    L = "§2 技术参数"
    for b in ("BLR-01", "BLR-02"):
        add(b, "equipment_model", "DSL-13（江苏皓宇合金机械，2014-08-07）", "", SLAG, L + " 型号/供方")
        add(b, "capacity_tph", 6, "t/h", SLAG, L + " 额定出力 0~6 t/h",
            note="额定出力为区间上限 0~6 t/h；与 109J-10 图纸的“排渣量 4 t/h/台（150%）”相容（6>4）")
        add(b, "unit_count", 4, "台", SLAG, L + " 数量 4 台",
            note="4 台/两台炉 = 每炉 2 台，与 109J-10 图纸“冷却及排渣 数量：2台”一致")
        add(b, "outlet_T_C", 80, "℃", SLAG, L + " 出料温度 ≤80℃",
            status="待核", note="设备保证的出料温度 ≤80℃；与 109J-10 图纸“冷却后排渣 150℃”并存——"
            "图纸 150℃ 是设计排渣温度（进冷渣器后允许值），协议 80℃ 是设备能力，两者不是同一口径")
        add(b, "cooling_water_ratio", "4~4.5 吨水/吨渣", "", SLAG, L + " 冷却水流量",
            note="冷却水为除盐水，进水 0.3~1.2MPa、≤40℃，出水 ≤85℃")
        add(b, "motor_kw", 4, "kW", SLAG, L + " 电机功率 4KW / 变频器 4KW",
            note="筒体 φ1300 mm，转速 0~3 r/min，减速机 BWY2715-121（速比 121）")
        add(b, "tube_diameter_mm", 1300, "mm", SLAG, L + " 筒体直径 φ1300",
            note="另：进出口中心距 4480 mm、进料口高度 1800 mm、进料粒度 0~30 mm")

    # ---- 床下点火说明（1#/2#）----
    IL = "§2 结构与系统要求 / §5 运行操作说明"
    for b in ("BLR-01", "BLR-02"):
        add(b, "oil_flow_kgph", 600, "kg/h", IGN, IL + " 2.6 油枪每支油量 600Kg/h",
            note="每支油枪 600 kg/h；两支合计 1200 kg/h，与 109J-4 烟风道接口图“两只燃烧器燃油量合计1200Kg/h”互证")
        add(b, "unit_count", 2, "台", IGN, IL + " 2.4 采用两台燃烧器并排布置",
            note="两台燃烧器并排，接风室前热风道的一次风管直径 1200 mm")
        add(b, "tube_diameter_mm", 1200, "mm", IGN, IL + " 2.4 一次风管直径 1200mm")
        add(b, "oil_P_MPag", "0~2.5", "MPag", IGN, IL + " 2.6 油管路油压 0~2.5MPa",
            note="与 109J-4 技3“燃油压力 2.0-2.5MPa”一致；雾化要求阀后压力 >1.0MPa")
        add(b, "oil_pump_P_MPag", 3.0, "MPag", IGN, IL + " 油泵工作压力建议 3.0MPa",
            note="油泵型式为螺杆泵或齿轮泵")
        add(b, "excess_air_alpha", 1.8, "1", IGN, IL + " 5.2 点火过程维持过剩空气系数 1.8 左右",
            note="点火阶段 α≈1.8 高于额定负荷 1.2（CLM-910110）")
        add(b, "note_text",
            "点火操作要点：点火床料含碳量 ≤2%；点火前关一次风主风门（留漏风）、燃烧风大进风管开度约 30%；"
            "引风机维持炉膛出口负压约 100 Pa；油枪前油压 ≥1.0 MPa；油枪雾化片 Φ1.8/2.0/2.4/2.6 逐级试验；"
            "点火失败立即停油、通风 5 min，三次不成功须断电 15 min；点火后 2 h 为预热阶段，"
            "风室热烟气温度控制在 700℃ 以上（上限数字在 docx 抽取中缺失，需回原文）", "",
            IGN, IL, status="待核", note="部分数值在 docx 转文本时随公式/图片丢失（如床料厚度、各阶段温度上限），需回原 .docx 核对")

    # ---- 来源订正：SRC-065/066 是异厂（溧阳昆仑）模板资料 ----
    add("PLT-FCJ", "note_text",
        "收资夹“1#、2#炉”下的《锅炉一二次风机和引风机返料风机技术协议》（SRC-066）与"
        "《溧阳昆仑给煤机技术协议》（SRC-065）是**溧阳市昆仑热电有限公司 3×150t/h 项目**的资料"
        "（供方 鞍山风机 / 徐州华能），不是本厂 1#/2# 炉（2×110t/h）的选型：风机协议为一次风机 "
        "QALG№20.5D 103880 m³/h / 19500 Pa / 710 kW（3 台）、二次风机 QAG-6№15.5D 85000 / 11580 / 400 kW（3 台）、"
        "引风机 QALY-2№25.5D 175000 / 8510 / 630 kW（6 台）、返料风机 HDSR175 1500 m³/h / 45 kPa / 30 kW（6 台）；"
        "给煤机 NJG-30 2~20 t/h 6 台。这些数字**不能**当作富春江 1#/2# 的设备参数", "",
        FAN, "§2 技术要求 2.1~2.4 + 1.1 适用范围", confidence="B", status="采用",
        note="按“未确认就标未确认”处理：先按异厂模板资料来源登记，避免污染 1#/2# 风机参数")
    add("PLT-FCJ", "note_text",
        "对照结果：109J-10 图册（富春江 1#/2#，110 t/h）一次风 83000 m³/h / 14000 Pa、二次风 68000 / 8000、"
        "引风机 238000 m³/h / 3800 Pa、流化风机 1300 m³/h / 45 kPa，风机台数各 1 台（引风机亦 1 台）；"
        "与 SRC-066 的昆仑 3×150t/h 选型在风量、台数、电机功率上均不同。"
        "唯一可用的是“返料风机/流化风机风压 45 kPa”这一通用参数，以及 109J-10 的“阻力未含储备系数”口径说明", "",
        FDR, "给煤机 §附件1 设备规范（NJG-30，6 台，2~20t/h）", confidence="B", status="采用",
        note="异厂模板只在“口径/规则”层面可借用，参数不可借用")

    n = 980001
    by_src = {}
    final = []
    for r in ROWS:
        r = dict(r)
        r["id"] = "CLM-%06d" % n
        n += 1
        r["mode"] = None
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
