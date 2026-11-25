# -*- coding: utf-8 -*-
"""P1.4b 人工断言：锅炉铭牌与运行限值（依据 2026-11-25 现场另存的 docx）。

断言编号固定占用 910001 起，不与生成器（000001 起）和早期人工断言（900001 起）冲突。
每条都写来源 SRC 编号 + 章节定位；冲突并列两条并互指 conflicts_with。
"""
from __future__ import annotations
import json, os
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "kb", "ontology", "claims")
os.makedirs(OUT, exist_ok=True)

S_1_2 = "SRC-067"   # 1#、2# 炉锅炉说明书（109J-SM1，UG-110/9.8-M2）
S_3 = "SRC-070"     # 3# 炉锅炉说明书（152J-SM1(Q)，UG-110/9.8-M）
S_RULE = "SRC-073"  # 锅炉运行规程（最终试行版）
LOC_TAB = "§第二章 一、锅炉主要设计参数（表 序号1-20）"

CLAIMS = []   # (subjects, predicate, value, unit, source, locator, conf, note, status, conflicts)


def add(subjects, predicate, value, unit, source, locator, conf="B", note="", status="采用", conflicts=None):
    if isinstance(subjects, str):
        subjects = [subjects]
    for s in subjects:
        CLAIMS.append({"subject": s, "predicate": predicate, "value": value, "unit": unit,
                       "source": source, "locator": locator, "confidence": conf,
                       "note": note, "status": status, "conflicts": conflicts or []})


# ---------- 1#、2# 炉（同型号同说明书） ----------
B12 = ["BLR-01", "BLR-02"]
add(B12, "boiler_model", "UG-110/9.8-M2（109J-SM1），单锅筒横置式、自然循环、全悬吊 π 型", "",
    S_1_2, "§封面", note="无锡华光锅炉股份有限公司，2011 年 1 月")
add(B12, "manufacturer", "无锡华光锅炉股份有限公司（无锡锅炉厂）", "", S_1_2, "§封面")
add(B12, "manufacture_year", "2011", "", S_1_2, "§封面", note="说明书日期 2011 年 1 月")
add(B12, "rated_steam_tph", 110, "t/h", S_1_2, "§一、锅炉基本特性/1、主要工作参数 额定蒸发量")
add(B12, "rated_steam_tph", 110, "t/h", S_RULE, LOC_TAB + " 序号1")
add(B12, "max_continuous_steam_tph", 143, "t/h", S_1_2, "§1、主要工作参数 连续蒸发量")
add(B12, "max_continuous_steam_tph", 143, "t/h", S_RULE, LOC_TAB + " 序号2")
add(B12, "rated_steam_T_C", 540, "℃", S_1_2, "§1、主要工作参数 额定蒸汽温度")
add(B12, "rated_steam_P_MPag", 9.8, "MPag", S_1_2, "§1、主要工作参数 额定蒸汽压力（表压）",
    note="原文明确为表压")
add(B12, "drum_P_MPag", 10.9, "MPag", S_RULE, LOC_TAB + " 序号2 汽包工作压力")
add(B12, "feedwater_T_C", 158, "℃", S_1_2, "§1、主要工作参数 给水温度")
add(B12, "exhaust_gas_T_C", 136, "℃", S_1_2, "§1、主要工作参数 锅炉排烟温度（～136）")
add(B12, "blowdown_pct", 2, "%", S_1_2, "§1、主要工作参数 排污率 ≤2", note="上限值")
add(B12, "air_preheater_inlet_T_C", 20, "℃", S_1_2, "§1、主要工作参数 空预器进风温度")
add(B12, "design_eff_calc_pct", 89.5, "%", S_1_2, "§1、主要工作参数 锅炉计算热效率")
add(B12, "design_eff_guar_pct", 89, "%", S_1_2, "§1、主要工作参数 锅炉保证热效率")
add(B12, "fuel_consumption_tph", 23.85, "t/h", S_1_2, "§1、主要工作参数 燃料消耗量")
add(B12, "primary_hot_air_T_C", 175, "℃", S_1_2, "§1、主要工作参数 一次热风温度")
add(B12, "secondary_hot_air_T_C", 171, "℃", S_1_2, "§1、主要工作参数 二次热风温度")
add(B12, "air_flow_ratio", "55：45", "%", S_1_2, "§1、主要工作参数 一、二次风量比")
add(B12, "circulation_ratio", "20～25", "~", S_1_2, "§1、主要工作参数 循环倍率")
add(B12, "desulf_pct", 85, "%", S_1_2, "§1、主要工作参数 脱硫效率（钙硫摩尔比 2.5）",
    note="下限值 ≥85%")
add(B12, "limestone_consumption_kgph", 1925, "kg/h", S_1_2, "§二/4/(4) 给石灰石",
    note="按钙硫比 2.5 计算")
add(B12, "furnace_section", "7010 mm × 4850 mm（两侧/前后水冷壁中心线）", "",
    S_1_2, "§1、锅炉基本尺寸")
add(B12, "furnace_height_m", 29, "m", S_1_2, "§二/1 炉膛水冷壁（布风板至炉膛顶部 29 m）")
add(B12, "drum_spec", "内径 Ф1600 mm、壁厚 90 mm、全长约 10860 mm、材料 P355GH", "",
    S_1_2, "§二/3 锅筒及锅筒内部设备")
add(B12, "cyclone_spec", "2 只 Ф3600 mm 蜗壳式汽冷旋风分离器，工作温度约 910 ℃", "",
    S_1_2, "§二/2 高效蜗壳式汽冷旋风分离器")
add(B12, "ash_ratio", "底渣 30% : 飞灰 70%", "", S_1_2, "§二/4/(3) 排渣装置")
add(B12, "slag_cooler_tph", 4, "t/h", S_1_2, "§二/4/(3) 冷渣机按 4 t/h 配置", note="每台冷渣机")
add(B12, "design_coal_qnet", "18860 kJ/kg（收到基低位，设计煤种烟煤）", "",
    S_1_2, "§1、主要工作参数/2、设计燃料 煤质表 序号9")
add(B12, "flyash_share_pct", 70, "%", S_RULE, LOC_TAB + " 序号12 锅炉飞灰份额")
add(B12, "drum_centerline_m", 37.7, "m", S_RULE, LOC_TAB + " 序号20 汽包中心线高度")
add(B12, "boiler_water_volume_m3", 67, "m3", S_RULE, "§13. 1#、2#锅炉本体水容积 运行时约 67 m3")
add(B12, "drum_water_volume_m3", 20, "m3", S_RULE, LOC_TAB + " 序号19 汽包水容积 ~20")

# ---------- 3# 炉 ----------
B3 = "BLR-03"
add(B3, "boiler_model", "UG-110/9.8-M（152J-SM1(Q)），单锅筒横置式、自然循环、全悬吊 π 型", "",
    S_3, "§封面", note="无锡华光锅炉股份有限公司，2019 年 12 月")
add(B3, "manufacturer", "无锡华光锅炉股份有限公司（无锡锅炉厂）", "", S_3, "§封面")
add(B3, "manufacture_year", "2019", "", S_3, "§封面")
add(B3, "rated_steam_tph", 110, "t/h", S_3, "§二/1、主要工作参数 铭牌蒸发量")
add(B3, "rated_steam_tph", 110, "t/h", S_RULE, LOC_TAB + " 序号1")
add(B3, "max_continuous_steam_tph", 165, "t/h", S_RULE, LOC_TAB + " 序号2 最大连续运行蒸发量")
add(B3, "rated_steam_T_C", 540, "℃", S_3, "§二/1、主要工作参数 额定蒸汽温度")
add(B3, "rated_steam_P_MPag", 9.8, "MPag", S_3, "§二/1、主要工作参数 额定蒸汽压力（表压）",
    note="原文明确为表压")
add(B3, "drum_P_MPag", 10.8, "MPag", S_RULE, LOC_TAB + " 序号2 汽包工作压力")
add(B3, "feedwater_T_C", 215, "℃", S_3, "§二/1、主要工作参数 给水温度")
add(B3, "exhaust_gas_T_C", 140, "℃", S_3, "§二/1、主要工作参数 锅炉排烟温度（～140）")
add(B3, "blowdown_pct", 1, "%", S_3, "§二/1、主要工作参数 排污率 ≤1", note="上限值")
add(B3, "air_preheater_inlet_T_C", 35, "℃", S_3, "§二/1、主要工作参数 空预器进风温度")
add(B3, "design_eff_calc_pct", 92.4, "%", S_3, "§二/1、主要工作参数 锅炉计算热效率")
add(B3, "design_eff_guar_pct", 92, "%", S_3, "§二/1、主要工作参数 锅炉保证热效率")
add(B3, "fuel_consumption_tph", 19.7, "t/h", S_3, "§二/1、主要工作参数 燃料消耗量（设计煤种）")
add(B3, "primary_hot_air_T_C", 159, "℃", S_3, "§二/1、主要工作参数 一次热风温度")
add(B3, "secondary_hot_air_T_C", 164, "℃", S_3, "§二/1、主要工作参数 二次热风温度")
add(B3, "air_flow_ratio", "50：50", "%", S_3, "§二/1、主要工作参数 一、二次风量比")
add(B3, "circulation_ratio", "20～25", "~", S_3, "§二/1、主要工作参数 循环倍率")
add(B3, "ash_ratio", "灰 6 : 渣 4；排灰 1.7 t/h、排渣 1.1 t/h（设计煤种）", "",
    S_3, "§二/1、主要工作参数 灰渣比/排灰量/排渣量")
add(B3, "design_coal_qnet", "4994 kcal/kg（收到基低位，蒙煤，设计煤种）", "",
    S_3, "§二/2、设计燃料 蒙煤指标")
add(B3, "flyash_share_pct", 60, "%", S_RULE, LOC_TAB + " 序号12 锅炉飞灰份额")
add(B3, "drum_centerline_m", 38, "m", S_RULE, LOC_TAB + " 序号20 汽包中心线高度")
add(B3, "boiler_water_volume_m3", 67, "m3", S_RULE, "§15. 3#锅炉本体水容积 运行时约 67 m3")
add(B3, "drum_water_volume_m3", 20, "m3", S_RULE, LOC_TAB + " 序号19 汽包水容积 ~20")

# ---------- 运行限值与保护（运行规程，1#/2# 与 3# 共用口径） ----------
add(["BLR-01", "BLR-02", "BLR-03"], "mft_bed_temp_C", 1050, "℃", S_RULE,
    "§MFT 跳闸条件第3条：床温高于1050℃", conf="B",
    note="1#、2# 炉六取四，3# 炉四取二；信号来自燃烧控制系统")
add(["BLR-01", "BLR-02", "BLR-03"], "drum_level_highhigh_mm", 250, "mm", S_RULE,
    "§MFT 跳闸条件：汽包水位高高值（高出正常水位+250mm，三取二）")
add(["BLR-01", "BLR-02", "BLR-03"], "drum_level_lowlow_mm", -200, "mm", S_RULE,
    "§MFT 跳闸条件：汽包水位低低值（低出正常水位-200mm，三取二）")
add(["BLR-01", "BLR-02", "BLR-03"], "spray_max_tph", 12, "t/h", S_RULE,
    "§超温调节：设计最大喷水量可达 12 t/h")
add(["BLR-01", "BLR-02", "BLR-03"], "load_range_pct", "30～100", "%", S_RULE,
    "§燃用设计煤种时可在 30～100% 额定负荷稳定燃烧")
add(["BLR-01", "BLR-02", "BLR-03"], "excess_air_alpha", 1.2, "1", S_RULE,
    "§额定负荷时 α=1.2")
add(["BLR-01", "BLR-02"], "overpressure_test_MPag", 13.6, "MPag", S_RULE,
    "§水压试验：1#、2# 炉超压压力 13.6 MPa")
add(B3, "overpressure_test_MPag", 13.5, "MPag", S_RULE, "§水压试验：3# 炉超压压力 13.5 MPa")

# 3# 汽水阻力
add(B3, "note_text", "锅炉本体汽水阻力：汽侧总阻力 0.95 MPa，水侧总阻力 0.35 MPa", "",
    S_RULE, "§14. 3#锅炉本体汽水阻力")

# ---------- 风室压力：设计值与低床压改造后运行值确实不同，按冲突并存处理 ----------
add(["BLR-01", "BLR-02"], "windbox_P", 12000, "Pa", S_1_2, "§二/4/(3) 排渣装置：通常运行时风室压力 12000Pa",
    conf="B", note="说明书设计值（改造前口径），与运行规程低床压改造后的值冲突", status="冲突")
add(["BLR-01", "BLR-02"], "windbox_P", "6.0～7.5", "kPa", S_RULE,
    "§第一章 出渣量：1#、2# 炉低床压改造后通常运行时风室压力 6.0-7.5 kPa",
    conf="B", note="运行规程口径（低床压改造后），采用此值", status="采用")
add(B3, "windbox_P", "5500～7500", "Pa", S_RULE,
    "§第一章 出渣量：3# 炉通常运行时风室压力 5500~7500Pa", conf="B",
    note="按要求根据入炉煤粒度调整")


def main():
    # 编号：910001 起；冲突对用 conflicts 里的占位标记回填真实 ID
    ids = {}
    n = 910001
    for c in CLAIMS:
        c["id"] = "CLM-%06d" % n
        n += 1
    # 冲突对：每个主体的"说明书值(冲突)"指向自己的"运行值(采用)"，下面再补反向指针
    for c in CLAIMS:
        if c["predicate"] == "windbox_P" and c["status"] == "冲突":
            c["conflicts"] = [x["id"] for x in CLAIMS
                              if x["subject"] == c["subject"] and x["predicate"] == "windbox_P"
                              and x["status"] == "采用"]
    # 反向互指
    byid = {c["id"]: c for c in CLAIMS}
    for c in CLAIMS:
        for other in c["conflicts"]:
            if c["id"] not in byid[other]["conflicts"] and other != c["id"]:
                byid[other]["conflicts"].append(c["id"])
    # 按来源分文件（追加到已有文件）
    groups = {}
    for c in CLAIMS:
        groups.setdefault(c["source"], []).append(c)
    for src, rows in groups.items():
        p = os.path.join(OUT, src + ".yaml")
        if os.path.exists(p):
            old = yaml.safe_load(open(p, encoding="utf-8"))
            if old.get("source") != src:
                raise SystemExit("来源文件内容不符：" + p)
            keep = [c for c in old["claims"] if not (910001 <= int(c["id"].split("-")[1]) <= 919999)]
            rows = keep + rows
        payload = {"source": src, "claims": [
            {"id": c["id"], "subject": c["subject"], "predicate": c["predicate"], "value": c["value"],
             "unit": c["unit"], "mode": None, "source": c["source"], "locator": c["locator"],
             "confidence": c["confidence"], "status": c["status"], "extracted_by": "人工",
             "note": c["note"], "conflicts_with": c["conflicts"]} for c in rows]}
        with open(p, "w", encoding="utf-8") as f:
            f.write("# 人工断言：锅炉铭牌与运行限值（tools/p1_claims_manual.py 生成，可手改后重跑校验）\n")
            yaml.safe_dump(payload, f, allow_unicode=True, sort_keys=False)
    print(json.dumps({"claims": len(CLAIMS), "files": sorted(groups)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
