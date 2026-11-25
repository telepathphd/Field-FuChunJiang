# -*- coding: utf-8 -*-
"""P14 安全阀计算书（SRC-068）+ 燃油点火说明书（SRC-072）转写入库：断言生成（CLM-970001 起）。"""
from __future__ import annotations
import json, os
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLM = os.path.join(ROOT, "kb", "ontology", "claims")
HEADER = "# 由 tools/p14_safety_ignition.py 生成（安全阀计算书 XLS + 燃油点火说明书 PDF 文本层）\n"


def load_sources():
    txt = open(os.path.join(ROOT, "kb", "registry", "sources.yaml"), encoding="utf-8").read()
    return json.loads(txt.split("\n", 2)[2])["sources"]


ROWS = []


def add(subject, predicate, value, unit, source, locator, confidence="B", status="采用",
        note="", conflicts=()):
    ROWS.append({"subject": subject, "predicate": predicate, "value": value, "unit": unit,
                 "source": source, "locator": locator, "confidence": confidence,
                 "status": status, "note": note, "conflicts_with": list(conflicts)})


def main():
    S = {s["path"].split("/")[-1]: s["id"] for s in load_sources()}
    SV = S["152J-JS15(Q)安全阀说明书.XLS"]
    IG = S["20002-1 江苏富春江燃油点火说明书.pdf"]
    L = "安全阀计算书 计算书页"

    add("BLR-03", "rated_steam_tph", 150, "t/h", SV, L + " 序号1 锅炉额定蒸发量 D=150000 kg/h",
        status="冲突", conflicts=("CLM-910072",),
        note="计算书以 150 t/h 为额定蒸发量、165 t/h 为最大连续蒸发量；与铭牌 110 t/h（CLM-910072，SRC-070）"
             "差 40 t/h。150/165 的比例（1.1）比 110/165（1.5）更符合常规，怀疑铭牌蒸发量抄录或口径有误，"
             "向厂家确认（Q3）。本条按冲突并列，不覆盖铭牌值")
    add("BLR-03", "max_continuous_steam_tph", 165, "t/h", SV, L + " 序号2 最大连续蒸发量 D=165000 kg/h",
        note="与运行规程 SRC-073 的 165 t/h 一致，互为印证")
    add("BLR-03", "drum_P_MPag", 10.75, "MPag", SV, L + " 序号4 锅筒工作压力 Pg2=10.75 MPa",
        note="计算书口径为锅筒工作压力（含汽水阻力 10.75）；运行规程汽包压力 10.8（CLM-910?，SRC-073），"
             "两者相差 0.05 MPa，属工作压力与运行压力不同口径，不按冲突处理")
    add("BLR-03", "safety_valve_set_P_MPag", 10.29, "MPag", SV,
        L + " 序号5 汇汽集箱安全阀整定压力 P1=1.08×Pg1",
        note="1.08×9.8=10.58，计算书取 10.29（另一口径 1.05×9.8）；本值以计算书为准")
    add("BLR-03", "safety_valve_set_P_MPag", 11.64, "MPag", SV,
        L + " 序号6 锅筒安全阀整定压力 P2=1.08×Pg2",
        note="1.08×10.75=11.61，计算书取 11.64；对应锅筒安全阀")
    add("BLR-03", "valve_spec",
        "汇汽集箱安全阀 P54110V DN65（1 只）；汽包安全阀 PN200 DN80（1 只）", "", SV,
        L + " 序号9~10 安全阀型式", note="每处各 1 只，共 2 只；与 1#/2# 109J 图册的 4 只（各 2 只）不同")
    add("BLR-03", "note_text",
        "安全阀排汽量：汇汽集箱 68689 kg/h + 汽包 119400 kg/h = 188089 kg/h，大于最大连续蒸发量 165000 kg/h，"
        "计算书判定“满足”（序号13~14）", "", SV, L + " 序号11~14", note="这是 Q3 待补的“安全门起座/回座压力与流量”的流量半边")
    add("BLR-03", "note_text",
        "安全阀整定压力规则按工作压力的 1.08 倍取（Pg1 汇汽集箱 9.8→10.29 实际取 1.05 档；Pg2 锅筒 10.75→11.64）。"
        "用同一规则反算 1#/2# 炉（109J）：锅筒工作压力 10.9 → 1.08×10.9≈11.77，与 109J-7 图纸的 11.78 MPa 吻合；"
        "汇汽集箱 9.8 → 1.05~1.08 档 ≈ 10.29~10.58，与图纸的 10.29/10.58 两只吻合", "",
        SV, L + " 序号5~6 + 109J-7 对照", note="跨机型交叉核实：1#/2# 图纸的 4 个整定压力由此解释")

    IL = "第 3 页 一、系统组成"
    add("BLR-03", "note_text",
        "点火系统由 DHK-II 就地点火控制柜、JGD-20 高能点火装置、JDTZ-300 电动推进装置、"
        "JHJ-Ⅰ-2 火焰检测装置、机械雾化油枪 JJYQ-600 组成（江阴创捷电气）；为 DCS 提供无源触点动作信号", "",
        IG, IL, note="与 109J-3（1#/2#）的床下点火测点表互为对照：1#/2# 油枪为机械雾化、油压 2.0~2.5MPa")
    add("BLR-03", "note_text",
        "点火控制三种方式：就地手操、远方盘面点动、远方 DCS 程控；可实现就地/远方切换、火焰监视与运行工况指示", "",
        IG, "第 3 页 二、系统主要控制逻辑")
    add("BLR-03", "note_text",
        "点火系统工作条件：控制/油阀/点火 AC220V，推进器电机 AC380V，额定功率 1.5 kW；"
        "就地控制柜环境温度 ≤50℃、点火器与推进器 ≤80℃，海拔 ≤1000 m", "", IG, "第 3 页 三、工作条件")
    add("BLR-03", "note_text",
        "点火操作时序：吹扫点火管路 2~3 min → 进点火枪 → 开油阀并点火 → 火检亮后伴烧 10 s → 退点火枪；"
        "油枪停投后必须吹扫；温度超 850℃ 需报警（后者见 109J-3 注5）", "", IG, "第 4 页 五、操作过程")
    add("BLR-03", "note_text",
        "就地控制柜外形 1400×650×400 mm（防尘防水柜式），防爆/仪控接口详见说明书附图（原理图与端子连接图）", "",
        IG, "第 5 页 六、安装")

    n = 970001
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
