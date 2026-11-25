# -*- coding: utf-8 -*-
"""P7.2 109J / 81J96 图册（1#、2# 炉）DWG 转写入库：断言生成。

链路：DWG --accoreconsole/DXFOUT--> DXF --ezdxf--> 矢量文本 --> raw/extracted/nested/锅炉系统图/*.md
      本脚本把转写里的设计值变成断言（CLM-950001 起）。

原则：
 - 矢量文本直读 = confidence B（设计文件印刷值），不是 OCR 的 C；
   凡含义/单位/归属需要推定的，status=待核 并在 note 写明推定依据；
 - 1#、2# 两炉同一图册：锅炉级参数同时挂 BLR-01 / BLR-02；
   明细表（测点、阀门、集管）只挂 BLR-01，note 说明 1#、2# 共用；
 - 与 3# 炉（152J 图册）数值不同属机型不同，不作冲突；单位是 m3/h 而 3# 是 Nm3/h，
   口径不同，note 标注。
"""
from __future__ import annotations
import json, os
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLM = os.path.join(ROOT, "kb", "ontology", "claims")
HEADER = "# 由 tools/p7_dwg_109j.py 生成（109J/81J96 图册 DWG 矢量文本直读；数值为图纸印刷值，含义推定见 note）\n"


def load_sources():
    txt = open(os.path.join(ROOT, "kb", "registry", "sources.yaml"), encoding="utf-8").read()
    return json.loads(txt.split("\n", 2)[2])["sources"]


def src_of(sources, suffix):
    hit = [s["id"] for s in sources if s["path"].endswith(suffix)]
    if not hit:
        raise SystemExit("找不到来源：" + suffix)
    return hit[0]


ROWS = []


def add(subject, predicate, value, unit, source, locator,
        confidence="B", status="采用", note=""):
    ROWS.append({"subject": subject, "predicate": predicate, "value": value, "unit": unit,
                 "source": source, "locator": locator, "confidence": confidence,
                 "status": status, "note": note})


def both(predicate, value, unit, source, locator, confidence="B", status="采用", note=""):
    for b in ("BLR-01", "BLR-02"):
        add(b, predicate, value, unit, source, locator, confidence, status, note)


# 109J-9 测点明细表（序号、名称、数量、介质、运行范围、备注）
MP = [
    (1, "沸下温度", 6, "烟气", "0~1100℃", "前四后二"),
    (2, "沸中温度", 4, "烟气", "0~1100℃", "左右各二"),
    (3, "燃烧室中部温度", 4, "烟气", "0~1100℃", "左右各二"),
    (4, "炉膛出口温度", 2, "烟气", "0~1050℃", "左右各一"),
    (5, "高温过热器进口烟气温度", 2, "烟气", "0~1000℃", "左右各一"),
    (6, "高温过热器出口烟气温度", 2, "烟气", "0~800℃", "左右各一"),
    (7, "低温过热器出口烟气温度", 2, "烟气", "0~600℃", "左右各一"),
    (8, "省煤器出口烟气温度", 2, "烟气", "0~400℃", "左右各一"),
    (9, "上级一次风空预器出口烟气温度", 2, "烟气", "0~300℃", "左右各一"),
    (10, "二次风空预器出口烟气温度", 2, "烟气", "0~300℃", "左右各一"),
    (11, "排烟温度", 2, "烟气", "0~200℃", "左右各一"),
    (12, "返料床床料温度", 2, "烟气", "0~1100℃", "左右各一"),
    (13, "风室温度", 2, "烟气+空气", "0~900℃", "前二"),
    (14, "炉室差压", 2, "烟气", "0~1500Pa", "技6：取测点15与17之间的压差，14 接此两点"),
    (15, "燃烧室中部压力", 2, "烟气", "±6000Pa", "左右各一"),
    (16, "旋风筒出口压力", 2, "烟气", "0~-2000Pa", "左右各一"),
    (17, "炉膛出口压力", 8, "烟气", "±1000Pa", "左右各四"),
    (18, "高温过热器进口压力", 2, "烟气", "0~-2100Pa", "左右各一"),
    (19, "高温过热器出口压力", 2, "烟气", "0~-2150Pa", "左右各一"),
    (20, "低温过热器出口压力", 2, "烟气", "0~-2250Pa", "左右各一"),
    (21, "省煤器出口压力", 2, "烟气", "0~-2750Pa", "左右各一"),
    (22, "上级一次风空预器出口压力", 2, "烟气", "0~-3100Pa", "左右各一"),
    (23, "二次风空预器出口压力", 2, "烟气", "0~-3500Pa", "左右各一"),
    (24, "排烟处烟气压力", 2, "烟气", "0~-4000Pa", "左右各一"),
    (25, "返料风风压（前部）", 2, "空气", "0~30000Pa", "左右各一"),
    (26, "返料风风压（后部）", 2, "空气", "0~30000Pa", "左右各一"),
    (27, "二次风风压", 2, "空气", "0~8000Pa", "前、后各一；技5：必须布置在调节阀后"),
    (28, "风室压力", 4, "空气", "0~15000Pa", "前、后各二"),
    (29, "播煤风风压", 9, "空气", "0~15000Pa", "技5：必须布置在调节阀后"),
    (30, "旋风筒出口温度", 2, "烟气", "0~1000℃", "左右各一"),
    (31, "燃烧器低温段温度", 2, "烟气", "0~1000℃", "左右各一"),
    (32, "O2 测点", 2, "烟气", "（未给）", "技4：除测点32外，设计院可在适当位置考虑布置氧量测点"),
    (33, "一次热风出口温度", 1, "空气", "0~300℃", ""),
    (34, "二次热风出口温度", 1, "空气", "0~300℃", ""),
    (35, "一次热风出口压力", 1, "空气", "0~16000Pa", ""),
    (36, "二次热风出口压力", 1, "空气", "0~10000Pa", ""),
    (37, "返料风风量（前部）", 2, "空气", "0~1500m3/h", "左右各一"),
    (38, "返料风风量（后部）", 2, "空气", "0~1500m3/h", "左右各一"),
    (39, "炉膛下部压力", 4, "烟气", "±8000Pa", "左右各二"),
]


def main():
    sources = load_sources()
    S = {
        "gen": src_of(sources, "109J-02锅炉总图.md"),
        "comb": src_of(sources, "109J-10燃烧系统图.md"),
        "air": src_of(sources, "109J-6配风系统图.md"),
        "duct": src_of(sources, "109J-4烟风道接口图.md"),
        "ign": src_of(sources, "109J-3点火系统测点布置图.md"),
        "sw": src_of(sources, "109J-7汽水系统图.md"),
        "mp": src_of(sources, "109J-9测点布置图.md"),
        "load": src_of(sources, "109J-1基础负荷图.md"),
        "exp": src_of(sources, "109J-2热膨胀系统图.md"),
        "man": src_of(sources, "81J96-0(Ⅰ)锅炉人孔门.md"),
    }
    L_GEN = "109J-02锅炉总图 §一、锅炉规范"
    L_COMB = "109J-10燃烧系统图 系统标注（按列 x 坐标绑定到设备）"
    L_AIR = "109J-6配风系统图 系统标注 + 技术要求"
    L_DUCT = "109J-4烟风道接口图 技术要求"
    L_IGN = "109J-3点火系统测点布置图 测量仪表清单"
    L_SW = "109J-7汽水系统图 阀门明细/集箱规格/安全阀"
    L_MP = "109J-9测点布置图 明细表"
    L_LOAD = "109J-1基础负荷图 技术要求/基本荷载表"
    L_EXP = "109J-2热膨胀系统图 膨胀中心线"
    L_MAN = "81J96-0(Ⅰ)锅炉人孔门 技术要求"

    # ---- 109J-02 锅炉总图：锅炉规范（与 SRC-067 说明书逐项比对）----
    both("boiler_series", "109J", "", S["gen"], L_GEN, note="图纸系列号；1#、2# 炉共用")
    both("drawing_no", "109J-02", "", S["gen"], L_GEN, note="锅炉总图图号")
    both("rated_steam_tph", 110, "t/h", S["gen"], L_GEN + " 锅炉蒸发量",
         note="与 SRC-067 说明书 CLM-910007/910008 的 110 t/h 一致（交叉核实通过）")
    both("rated_steam_P_MPag", 9.8, "MPag", S["gen"], L_GEN + " 额定蒸汽压力",
         note="图纸只写 MPa；与说明书 CLM-910017/910018 的 9.8 MPag（表压）一致")
    both("rated_steam_T_C", 540, "℃", S["gen"], L_GEN + " 额定蒸汽温度",
         note="与说明书 CLM-910015/910016 一致")
    both("feedwater_T_C", 158, "℃", S["gen"], L_GEN + " 给水温度",
         note="与说明书 CLM-910021/910022 一致；注意 3# 炉为 215℃（CLM-910078），两炉型不同")
    both("exhaust_gas_T_C", 136, "℃", S["gen"], L_GEN + " 排烟温度（原图写作 ～136）",
         note="原图为约值（～136）；与说明书 CLM-910023/910024 的 136℃ 一致")
    both("design_eff_calc_pct", 89.5, "%", S["gen"], L_GEN + " 锅炉设计效率",
         note="图纸写“锅炉设计效率 89.5%”；说明书 CLM-910029/910030 为“计算热效率 89.5%”，口径一致")
    both("overpressure_test_MPag", 13.6, "MPag", S["gen"], L_GEN + " 锅炉整体水压试验压力",
         note="图纸原文 MPa；按整体水压试验表压取 MPag")
    both("fuel", "烟煤", "", S["gen"], L_GEN + " 锅炉设计燃料",
         note="与说明书设计煤种一致；煤质参数见 SRC-067 煤质表")
    both("note_text",
         "109J-02 总图的锅炉规范 8 项（蒸发量/压力/温度/给水温度/排烟温度/效率/水压试验压力/燃料）与 SRC-067 说明书逐项一致，交叉核实通过",
         "", S["gen"], L_GEN, note="本图册与说明书互证，未发现冲突")

    # ---- 109J-10 燃烧系统图：烟风量与阻力（按列 x 绑定）----
    both("fan_flow_m3h", 83000, "m3/h", S["comb"], L_COMB + " 一次风机列（x≈18875）",
         status="待核",
         note="图纸文字为“风量：83000m/h”，上标 3 在 DXF 文本中缺失，单位按 m3/h 推定；"
              "同一图未标是否标态，无法与 3# 炉的 65000 Nm3/h（CLM-930030）直接比较")
    both("resistance_pa", 14000, "Pa", S["comb"], L_COMB + " 一次风机列",
         note="技2：风侧阻力指空预器进口压力，未考虑储备系数")
    both("unit_count", 1, "台", S["comb"], L_COMB + " 一次风机数量",
         note="技5：鼓、引风机数量具体由设计院确定")
    both("fan_flow_m3h", 68000, "m3/h", S["comb"], L_COMB + " 二次风机列（x≈25957）",
         status="待核", note="同上，单位为 m3/h 推定")
    both("resistance_pa", 8000, "Pa", S["comb"], L_COMB + " 二次风机列",
         note="与 3# 炉二次风侧阻力 8000Pa（CLM-930033）同值")
    both("unit_count", 1, "台", S["comb"], L_COMB + " 二次风机数量")
    both("idf_flow_m3h", 238000, "m3/h", S["comb"],
         L_COMB + " 引风机列（x≈33913，图纸文字“总风量：238000m/h”）",
         status="待核",
         note="图纸把它标作“总风量”，但列位置在引风机下方，且 83000+68000=151000 m3/h≠238000；"
              "按引风机烟气体积流量理解（238000 m3/h @ 排烟温度 ≈ 1.59e5 Nm3/h，与 151000 m3/h 风量自洽），"
              "结论待现场/设计院确认")
    both("resistance_pa", 3800, "Pa", S["comb"], L_COMB + " 引风机列",
         note="技2：烟侧阻力指空预器出口压力；与 3# 炉引风机阻力 3800Pa（CLM-930034）同值")
    both("unit_count", 1, "台", S["comb"], L_COMB + " 引风机数量")
    both("coal_feed_tph", 13, "t/h", S["comb"], L_COMB + " 给煤机列（x≈6912）",
         note="单台给煤机出力；技4：给煤量按二台工作即可满负荷考虑（2×13=26 t/h）")
    both("unit_count", 3, "台", S["comb"], L_COMB + " 给煤机数量")
    both("slag_output_tph", 4, "t/h", S["comb"], L_COMB + " 冷却及排渣列（x≈11823）",
         note="单台冷渣器排渣量；技4：排渣量按一台工作即可满负荷（4 t/h）")
    both("unit_count", 2, "台", S["comb"], L_COMB + " 冷却及排渣数量")
    both("slag_cooler_type", "水冷灰渣冷却器", "", S["comb"], L_COMB + " 冷却及排渣列",
         note="3# 炉为水冷滚筒冷渣器，1#/2# 为水冷灰渣冷却器，机型不同")
    both("slag_inlet_T_C", 900, "℃", S["comb"], "109J-10燃烧系统图 注3",
         note="注3：锅炉本体排渣温度为 900℃，冷却后排渣 150℃")
    both("slag_outlet_T_C", 150, "℃", S["comb"], "109J-10燃烧系统图 注3",
         note="注3 原文；与排渣量行“150℃”相互印证")
    both("fan_flow_m3h", 1300, "m3/h", S["comb"], L_COMB + " 流化风机（x≈23031）",
         status="待核", note="图纸写“风量：1300m/h/台”，单位按 m3/h 推定；3# 炉为 600 Nm3/h（CLM-930027）")
    both("pressure_kpa", 45, "kPa", S["comb"], L_COMB + " 流化风机",
         note="与 3# 炉流化风机风压 45kPa（CLM-930028）同值")
    both("unit_count", 2, "台", S["comb"], L_COMB + " 流化风机",
         note="图纸原文“数量：2台，1台备用”；3# 炉为 3 台（1 台备用）")
    both("excess_air_alpha", 1.2, "1", S["comb"], "109J-10燃烧系统图 注1",
         note="注1：炉膛出口过剩空气系数按 1.2 考虑，且烟风量未考虑储备系数")
    both("note_text",
         "109J-10 燃烧系统图的一次风/二次风/引风机流量、阻力与台数为设计图纸印刷值；"
         "“总风量 238000 m3/h”位于引风机列，与 151000 m3/h 风量不闭合，已按引风机烟气体积流量入账并标待核",
         "", S["comb"], "109J-10燃烧系统图 系统标注", status="待核")

    # ---- 109J-6 配风系统图 ----
    both("air_share_pct", "55~60", "%", S["air"], L_AIR + " 一次风支路",
         note="图纸标“55~60%Q”；Q 为锅炉总风量（技5）")
    both("air_share_pct", "40~45", "%", S["air"], L_AIR + " 二次风支路",
         note="图纸标“40~45%Q”；与 109J-4 的技1“一次风55%/二次风45%”同量级")
    both("note_text",
         "配风支路：一次风分送煤风/播煤风/辅助送煤风/看火孔用风/密封(火检冷却)风；"
         "返料风与松动风由罗茨风机供（含备用）；一次风、二次风空预器各分上/中/下三段，二次热风可单侧或两侧进风",
         "", S["air"], L_AIR, note="技1/技3/技9：风门由设计院布置，电动风门")
    both("note_text",
         "109J-6 技4：图中示出测压点位置，其余温度/流量测点按 109J-9 测点布置图或由设计院设计；"
         "技1：设计院应布置一次风量、二次风量及返料风量的测量",
         "", S["air"], "109J-6配风系统图 技术要求 1/4")

    # ---- 109J-4 烟风道接口图 ----
    both("air_share_pct", "55", "%", S["duct"], L_DUCT + " 技1（一次风占总风量 55%）",
         note="技1 原文：一次风占总风量 55%，二次风占总风量 45%；与 109J-6 的 55~60/40~45 并存不冲突")
    both("air_share_pct", "45", "%", S["duct"], L_DUCT + " 技1（二次风占总风量 45%）")
    both("oil_P_MPag", "2.0~2.5", "MPag", S["duct"], L_DUCT + " 技3",
         note="技3：燃油压力 2.0-2.5MPa；与 109J-3 的“～2.5MPa(机械雾化)”一致")
    both("oil_flow_kgph", 1200, "kg/h", S["duct"], L_DUCT + " 技3",
         note="技3：两只燃烧器燃油量合计 1200kg/h（单只 600kg/h；轻柴油 ρ≈0.83 折 ≈723 L/h，"
              "落在 109J-3 流量计 60~800 L/h 量程内，自洽）")
    both("pipe_spec", "Ø426×8 烟气出口（左右各一）；一次热风出口/二次热风出口见 A~D 向接口",
         "", S["duct"], L_DUCT + " 接口标注",
         note="接口尺寸取自图纸标注；法兰 Pn0.6、Dn350（左右各一）")
    both("note_text",
         "烟风道接口边界：一次冷/热风入口与出口、二次冷/热风入口与出口、烟气出口、返料风、"
         "石灰石接入口、落灰管口、火检冷却风、混合风/燃烧风；技6 要求设计院考虑锅炉本体与风道热膨胀（见 109J-2）",
         "", S["duct"], L_DUCT + " 技1~技9")

    # ---- 109J-3 点火系统测点布置图 ----
    both("ignition_air_flow_m3h", 12000, "m3/h", S["ign"], L_IGN + " V31/V32 燃烧风",
         note="图纸“12000 m/h, 10KPa(表), 20℃”；上标 3 缺失，按 m3/h 推定")
    both("ignition_air_flow_m3h", 7500, "m3/h", S["ign"], L_IGN + " V41/V42 进风",
         note="图纸“7500 m/h, 10KPa(表), 20℃”")
    both("ignition_air_flow_m3h", 45000, "m3/h", S["ign"], L_IGN + " V51/V52 混合风",
         note="图纸“45000 m/h, 14KPa(表), 180℃”；180℃ 说明是热风混合")
    both("oil_flow_Lph", "60~800", "L/h", S["ign"], L_IGN + " Q01/Q02 转子或浮子流量计",
         note="单只流量计范围，介质轻柴油；技7：Q01、Q02 流量计必须装设")
    both("alarm_T_C", 850, "℃", S["ign"], "109J-3点火系统测点布置图 注5",
         note="注5：温度超 850℃ 需报警（点火燃烧器温度）")
    both("valve_spec", "油进口 M22×1.5；截止阀 Pn4/Dn15；闸阀 Pn1.0；蝶阀 Pn0.6", "",
         S["ign"], L_IGN,
         note="注3 油进口接口 M22×1.5；V11/V12/V21/V22 需接一次冷风，其余接一次热风（注6）")
    both("thermocouple_count", 4, "个", S["ign"], L_IGN + " T11/T12/T21/T22",
         note="EU(K) 热电偶：T11/T12 900℃ 各 2 只，T21/T22 1000℃ 各 2 只；注2：T11/T12 就地显示，T21/T22 接控制柜")

    # ---- 109J-7 汽水系统图 ----
    both("safety_valve_set_P_MPag", 11.78, "MPag", S["sw"], L_SW + " 安全阀整定压力",
         status="待核", note="图纸“整定压力 一只为 11.78MPa / 另一只为 11.45MPa”；哪只阀对应哪个值需回原图核对")
    both("safety_valve_set_P_MPag", 11.45, "MPag", S["sw"], L_SW + " 安全阀整定压力",
         status="待核", note="同上，一对一成对入账")
    both("safety_valve_set_P_MPag", 10.58, "MPag", S["sw"], L_SW + " 安全阀整定压力",
         status="待核", note="图纸“整定压力 一只为 10.58MPa / 另一只为 10.29MPa”；对应另一只安全阀（PAT-749F）")
    both("safety_valve_set_P_MPag", 10.29, "MPag", S["sw"], L_SW + " 安全阀整定压力",
         status="待核", note="同上")
    add("BLR-01", "pipe_spec", "Ø194×15 主给水；8-Ø76×6 省煤器出口至锅筒；3-Ø133×10 饱和蒸汽引出",
        "", S["sw"], L_SW + " 集箱规格",
        note="1#、2# 炉共用；管径取自图纸标注（3# 炉对应 3-Ø133×10，见 CLM-930013 系列）")
    add("BLR-01", "pipe_spec", "Ø273 汇汽集箱；Ø219 旋风筒上/下环形集箱；Ø16×3 取样管",
        "", S["sw"], L_SW + " 集箱规格", note="1#、2# 炉共用")
    add("BLR-01", "valve_spec",
        "主蒸汽电动闸阀 Z962Y-Pw10V DN225；给水操作台电动闸阀 Z962Y-20 DN150；"
        "减温水电动调节阀 DN20/DN50/DN150；安全阀 PAT-7414F、PAT-749F（全量型）",
        "", S["sw"], L_SW + " 阀门明细表",
        note="阀门明细共 29 项；厂家供货范围仅以本图为限（技5），给水操纵台/喷水减温/定期排污由设计院负责")
    add("BLR-01", "note_text",
        "汽水流程：给水操纵台 → 省煤器（吊挂管）→ 锅筒 → 包墙（前/后/左/右，上/下集箱各一）→ 低温过热器 → "
        "一级喷水减温器 → 高温过热器 → 汇汽集箱 → 主蒸汽；另有连续排污、紧急放水、再循环、加药、"
        "汽水取样（给水/炉水/饱和汽三路冷却器）、双色水位表与电接点水位表",
        "", S["sw"], L_SW, note="1#、2# 炉共用；结构关系梳理自图纸标注与技1~技5")

    # ---- 109J-9 测点布置图：39 个测点 ----
    for idx, name, cnt, medium, rng, remark in MP:
        note = "序号%d｜数量%d｜介质：%s｜运行范围：%s" % (idx, cnt, medium, rng)
        if remark:
            note += "｜" + remark
        add("BLR-01", "measurement_point", name, "", S["mp"], L_MP + " 序号%d" % idx,
            note="1#、2# 炉共用。" + note)
    add("BLR-01", "note_text",
        "109J-9 明细表共 39 个测点；技8：表内测量范围为“运行数值”，不是仪表量程。"
        "技1/技2：一次风、二次风风量及鼓风机出口风压、返料风风量、尾部排烟温度与压力、"
        "引风机进出口温压的测点由设计院设置；技3：汽水侧测点参照 109J-7 按常规布置，本图未示出",
        "", S["mp"], L_MP + " 技术要求 1/2/3/8", note="1#、2# 炉共用")
    add("BLR-01", "note_text",
        "测点15 燃烧室中部压力与测点17 炉膛出口压力之间的压差即炉室差压（测点14），"
        "物料循环量与床压诊断依赖该差压信号；风室压力（测点28）运行范围 0~15000Pa，"
        "与说明书设计值 12000Pa（CLM-910117/910118）、运行规程低床压改造后 6.0~7.5kPa 为三种不同口径",
        "", S["mp"], L_MP + " 技术要求 6 + 序号14/28", status="待核",
        note="口径差异需现场确认，见 docs/plan/05")
    add("BLR-02", "note_text",
        "测点定义与 1# 炉共用同一份图纸（109J-9 测点布置图，39 个测点）；逐点断言挂在 BLR-01",
        "", S["mp"], L_MP, note="避免重复入账")

    # ---- 109J-1 基础负荷图 / 109J-2 热膨胀 ----
    add("BLR-01", "note_text",
        "109J-1 基础负荷图：钢架柱 K1~K4（左 L1/右 R1）柱底基本荷载（轴力 N 最大 4828kN 于 K2）、"
        "风作用与地震作用；按 7 度地震、半露天布置统计；荷载为标准值未乘分项系数；柱底板标高 -500mm",
        "", S["load"], L_LOAD, note="非工艺量，仅用于钢架/基础校核；1#、2# 炉共用")
    add("BLR-01", "note_text",
        "109J-2 热膨胀系统图给出各集箱/管束的膨胀方向（A~G 向）与膨胀中心线；"
        "设计院在设计风道、给煤系统时必须按本图考虑锅炉本体与风道的热膨胀（109J-4 技6）",
        "", S["exp"], L_EXP, note="1#、2# 炉共用")

    # ---- 81J96-0 人孔门 ----
    both("test_sleeve_count", 36, "个", S["man"], L_MAN + " 技4",
         note="技4：炉膛处测试套管共 36 点，安装时向下倾斜 30°；技8：水冷风室处现场开 6-Ø58 孔")
    both("note_text",
        "门孔：人孔门 500×350、防爆门 Ø450/Ø550、测试孔若干；技3：锅炉本体测点布置详见 81J-9(Ⅰ)；"
        "技2：所有膜式壁处门类支架必须密封焊接",
        "", S["man"], L_MAN + " 技1~技8")

    # ---- 写断言文件 ----
    n = 950001
    by_src = {}
    final = []
    for r in ROWS:
        r = dict(r)
        r["id"] = "CLM-%06d" % n
        n += 1
        final.append(r)
        r["mode"] = None
        r["conflicts_with"] = []
        r["extracted_by"] = "人工"
        by_src.setdefault(r["source"], []).append(r)

    order = ("id", "subject", "predicate", "value", "unit", "mode", "source", "locator",
             "confidence", "status", "extracted_by", "note", "conflicts_with")
    total = 0
    for src, rs in sorted(by_src.items()):
        p = os.path.join(CLM, src + ".yaml")
        payload = {"source": src, "claims": [{k: c[k] for k in order} for c in rs]}
        with open(p, "w", encoding="utf-8") as f:
            f.write(HEADER)
            yaml.safe_dump(payload, f, allow_unicode=True, sort_keys=False)
        total += len(rs)
        print("%s %-3d claims  %s" % (src, len(rs), os.path.basename(p)))
    # ---- 测点明细表另存为 registry CSV（39 点 × 1 炉，1#/2# 共用）----
    import csv
    mp_rows = [r for r in final if r["predicate"] == "measurement_point"]
    csvp = os.path.join(ROOT, "kb", "registry", "measurement_points_109j.csv")
    with open(csvp, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["boiler", "drawing", "doc_index", "point_name", "count",
                    "medium", "run_range", "remark", "clm_id", "source"])
        for (idx, name, cnt, medium, rng, remark), r in zip(MP, mp_rows):
            w.writerow(["BLR-01/BLR-02", "109J-9", idx, name, cnt, medium, rng, remark, r["id"], r["source"]])
    print("measurement points csv:", len(mp_rows))
    print("total", total)


main()
