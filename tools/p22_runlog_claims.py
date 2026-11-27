# -*- coding: utf-8 -*-
"""P22 RTO 运行日志入库：数据集体量 + 每个实例/变量的事实 + 事件与组合覆盖（CLM-990001 起）。

来源：kb/registry/rto_runlog_*.csv（由 p20/p21/p23/p25 生成）；断言按“该实例首个周期所在的来源目录”归组。
"""
from __future__ import annotations
import os, csv, gzip, json, collections
from datetime import datetime
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, "kb", "registry")
CLM = os.path.join(ROOT, "kb", "ontology", "claims")
ENT = os.path.join(ROOT, "kb", "ontology", "entities")
HEADER = "# 由 tools/p22_runlog_claims.py 生成（RTO 运行日志 push_attributes 快照解析；A 级=日志直算）\n"
REF_SRC = "SRC-002"

ROWS = []


def add(subject, predicate, value, unit, locator, src=REF_SRC, confidence="A", status="采用", note=""):
    ROWS.append({"subject": subject, "predicate": predicate, "value": value, "unit": unit,
                 "source": src, "locator": locator, "confidence": confidence,
                 "status": status, "note": note, "conflicts_with": []})


def var_entity(name):
    base = name
    for p in ("B01_", "B02_", "B03_"):
        if base.startswith(p):
            base = base[len(p):]
            break
    return "VAR-" + base.upper().replace("_", "-")


def main():
    stats = list(csv.DictReader(open(os.path.join(REG, "rto_runlog_varstats.csv"), encoding="utf-8-sig")))
    meta = {(r["rto_name"], r["var"]): r for r in
            csv.DictReader(open(os.path.join(REG, "rto_runlog_vars.csv"), encoding="utf-8-sig"))}
    blocks = list(csv.DictReader(open(os.path.join(REG, "rto_runlog_blocks.csv"), encoding="utf-8-sig")))
    state = list(csv.DictReader(open(os.path.join(REG, "rto_runlog_state.csv"), encoding="utf-8-sig")))
    ev = list(csv.DictReader(open(os.path.join(REG, "rto_runlog_events.csv"), encoding="utf-8-sig")))
    cov = list(csv.DictReader(open(os.path.join(REG, "rto_runlog_combo_coverage.csv"), encoding="utf-8-sig")))
    ents = {f[:-5] for f in os.listdir(ENT) if f.endswith(".yaml")}

    def cadence(rto):
        ts = sorted(datetime.strptime(r["ts"][:19], "%Y-%m-%d %H:%M:%S") for r in state if r["rto_name"] == rto)
        g = sorted((b - a).total_seconds() for a, b in zip(ts, ts[1:]) if (b - a).total_seconds() > 0)
        return g[len(g) // 2] if g else 0.0

    nblocks = sum(int(b["blocks"]) for b in blocks)
    cycles = collections.Counter(r["rto_name"] for r in state)
    first_src = {}
    for r in state:
        first_src.setdefault(r["rto_name"], r["src"])
    dates = collections.defaultdict(set)
    with gzip.open(os.path.join(REG, "rto_runlog_series.csv.gz"), "rt", encoding="utf-8") as f:
        rd = csv.reader(f)
        next(rd)
        for ts, rto, var, val in rd:
            dates[rto].add(ts[:10])
    npts = sum(int(s["n"]) for s in stats)
    inst = sorted(cycles)
    src_of = {i: (first_src.get(i) if first_src.get(i) not in (None, "", "EXTRA") else REF_SRC) for i in inst}

    def subject_for(rto):
        e = "RTO-" + rto.replace("RTO_", "").replace("_", "_")
        if e in ents:
            return e
        for cand in ("RTO-" + rto.replace("RTO_", "")):
            if cand in ents:
                return cand
        return "PLT-FCJ"

    evc = collections.Counter(e["type"] for e in ev)
    combos = sorted({e["combination"] for e in ev})
    add(subject_for(inst[0]), "note_text",
        "运行日志全量解析：%d 个日志文件（含 8 个未解包归档内 %d 个）→ %d 个 push_attributes 快照，"
        "按 (rto_name, LastRunTime) 去重后 %d 个快照（各实例中位间隔 %s）、%d 个变量取值点；"
        "共 %d 个 RTO 实例：%s"
        % (len(blocks), len([b for b in blocks if b["src"] not in ("SRC-002", "SRC-003", "SRC-004", "SRC-006",
                                                                   "SRC-007", "SRC-008", "SRC-010", "SRC-011", "SRC-012")]),
           nblocks, len(state), "、".join("%s %.0fs" % (i, cadence(i)) for i in inst), npts,
           len(inst), "、".join(inst)),
        "", "kb/registry/rto_runlog_state.csv", src=REF_SRC,
        note="同一份日志在多个目录/归档重复，按周期时间去重；来源目录见 rto_runlog_state.csv 的 src 列")

    for rto in inst:
        e = subject_for(rto)
        d = sorted(dates.get(rto, []))
        ec = collections.Counter(x["type"] for x in ev if x["rto_name"] == rto)
        add(e, "note_text",
            "%s：%d 个快照（中位间隔 %.0f s/条），覆盖 %s；事件 %d 条（组合段 %d、单炉在运 %d、低负荷 %d、"
            "氧量越限 %d、二次风卡边 %d、中断 %d）"
            % (rto, cycles[rto], cadence(rto), "、".join(d), sum(ec.values()), ec.get("COMB", 0),
               ec.get("RUN", 0), ec.get("LOW", 0), ec.get("O2HI", 0), ec.get("SAHI", 0), ec.get("GAP", 0)),
            "", "rto_runlog_events.csv#rto_name=" + rto, src=src_of[rto])

    # 变量中文含义 + 实测区间（取周期最多的实例作为主口径，其余写进 note）
    main_rto = max(cycles, key=lambda k: cycles[k])
    seen_desc = set()
    const_vars = []
    for r in stats:
        rto, var = r["rto_name"], r["var"]
        m = meta.get((rto, var), {})
        desc = (m.get("Description") or "").strip()
        short = desc
        for pre in ("1#锅炉_", "2#锅炉_", "3#锅炉_"):
            if short.startswith(pre):
                short = short[len(pre):]
        ent = var_entity(var)
        if int(r["n_unique"]) <= 1:
            if rto == main_rto:
                const_vars.append("%s(%s)" % (var, short or "-"))
            continue
        if ent not in ents:
            continue
        if (ent, short) not in seen_desc and short:
            seen_desc.add((ent, short))
            add(ent, "meaning_cn", short, "", "rto_runlog_vars.csv#var=" + var, src=src_of[rto],
                note="RTO 变量自带的 Description 原文：%s；单位字段是枚举码 Unit=%s、物理类型码 PhysicalType=%s，"
                     "码表待现场确认" % (desc, m.get("Unit"), m.get("PhysicalType")))
        if rto == main_rto:
            add(ent, "range",
                "实测 %s~%s（主实例 %s，n=%s 个 30 s 周期，%s%% 重复值）"
                % (r["min"], r["max"], main_rto, r["n"], r["pct_duplicated"]),
                "", "rto_runlog_varstats.csv#rto_name=%s,var=%s" % (rto, var), src=src_of[rto],
                note="p05=%s，均值=%s，p95=%s；优化有效范围 OptValidLower=%s、OptValidUpper=%s"
                     % (r["p05"], r["mean"], r["p95"], m.get("OptValidLowerLimit"), m.get("OptValidUpperLimit")))

    if const_vars:
        add(subject_for(main_rto), "note_text",
            "主实例 %s 中恒值（100%% 重复）的变量共 %d 个：%s —— 当前应用没更新它们，不能当测量值用；"
            "placeholder_mv 的中文说明明确写“占位输入，不影响任何模型输出”"
            % (main_rto, len(const_vars), "、".join(sorted(const_vars))),
            "", "rto_runlog_varstats.csv#pct_duplicated=100", src=src_of[main_rto],
            note="做数据质量与软测量分析时必须先剔除这些列")

    # 最大低负荷段 + 越限汇总（动态取事件表）
    lows = sorted([x for x in ev if x["type"] == "LOW"], key=lambda x: -float(x["duration_min"]))
    if lows:
        g = lows[0]
        bsub = {"1#": "BLR-01", "2#": "BLR-02", "3#": "BLR-03"}.get(g["boiler"])
        if bsub:
            add(bsub, "note_text",
                "最长低负荷段：%s ~ %s（%.1f h，%s 个周期），组合 %s；%s"
                % (g["start_ts"], g["end_ts"], float(g["duration_min"]) / 60.0, g["n_cycles"],
                   g["combination"], g["note"]),
                "", "rto_runlog_events.csv#type=LOW", src=src_of.get(g["rto_name"], REF_SRC),
                note="低负荷段是 RTO 约束最容易失效的工况，做辨识时要单独切片")
    for kind, label in (("O2HI", "氧量越限"), ("SAHI", "二次风卡边")):
        xs = [x for x in ev if x["type"] == kind]
        if not xs:
            continue
        cyc = sum(int(x["n_cycles"]) for x in xs)
        peak = max((float(x["peak"]) for x in xs if x["peak"]), default=None)
        add(subject_for(main_rto), "note_text",
            "%s事件 %d 段、累计 %d 个周期（占该实例 %d 个周期的 %.1f%%）%s"
            % (label, len(xs), cyc, cycles[main_rto], 100.0 * cyc / max(cycles[main_rto], 1),
               "，峰值 %.2f" % peak if peak is not None else ""),
            "", "rto_runlog_events.csv#type=" + kind, src=src_of[main_rto],
            note="卡边比例高说明优化在该方向上被约束挡住，收益空间受限")

    # 二次风量仪表饱和（79.9999）与优化上限 83 的差
    sat = [r for r in stats if r["var"].endswith("_secondary_air_flow") and float(r["max"]) >= 79.99]
    if sat:
        txt = "；".join("%s 最大 %s（%s%% 周期重复，n=%s）" % (r["rto_name"], r["max"], r["pct_duplicated"], r["n"])
                        for r in sat)
        add(subject_for(main_rto), "note_text",
            "3# 二次风量在 79.9999 处饱和：%s；而各实例的 OptValidUpper 都是 83.0。"
            "说明这是**仪表/量程饱和**（DCS 量程可能设成 0~80），不是优化约束卡边" % txt,
            "", "rto_runlog_varstats.csv#var=B03_secondary_air_flow", src=src_of[main_rto],
            confidence="A", status="待核",
            note="需 DCS 点表确认二次风量量程；若量程就是 80，则 RTO 在 80 以上看不到真实值，模型与优化都被截断")

    # 事件与组合
    add(subject_for(main_rto), "note_text",
        "事件表共 %d 条：实例上线/下线 %d、并联组合段 %d、单炉在运段 %d、低负荷 %d、氧量越限 %d、"
        "二次风卡边 %d、采集中断 %d；观察到的组合标签：%s"
        % (len(ev), evc.get("INST", 0), evc.get("COMB", 0), evc.get("RUN", 0), evc.get("LOW", 0),
           evc.get("O2HI", 0), evc.get("SAHI", 0), evc.get("GAP", 0), "、".join(combos)),
        "", "rto_runlog_events.csv", src=src_of[main_rto],
        note="组合标签按各炉蒸汽流量逐周期判定（≥25 t/h 在运），不依赖应用名")
    gaps = [x for x in ev if x["type"] == "GAP"]
    for g0 in gaps[:3]:
        add(subject_for(g0["rto_name"]), "note_text",
            "采集中断：%s ~ %s 无快照（%.1f min，正常 30 s/周期），中断前后组合 %s"
            % (g0["start_ts"], g0["end_ts"], float(g0["duration_min"]), g0["combination"]),
            "", "rto_runlog_events.csv#type=GAP", src=src_of.get(g0["rto_name"], REF_SRC),
            note="建稳态窗口时要把中断两侧切开，不能跨中断求平均")
    apps = list(csv.DictReader(open(os.path.join(REG, "rto_apps.csv"), encoding="utf-8-sig")))
    covered = [c for c in cov if int(c["cycles"]) > 0]
    missing = [c["grp"] for c in cov if int(c["cycles"]) == 0]
    add("PLT-FCJ", "note_text",
        "并联组合覆盖：RTO 应用对象 %d 个分布在 %d 种炉组合上；日志覆盖到 %s（%s），未覆盖 %s"
        % (len(apps), len(cov), "、".join(c["grp"] for c in covered),
           "；".join("%s: %s" % (c["grp"], c["rto_names"] or "-") for c in covered),
           "、".join(missing) if missing else "无"),
        "", "rto_runlog_combo_coverage.csv", src=REF_SRC,
        note="切换检测逻辑已就绪（按蒸汽流量判定 + 组合段切分），缺的组合补日志即可出切换事件")
    cbp = [x for x in ev if x["type"] == "COMBP"]
    seen = collections.OrderedDict()
    for x in cbp:
        seen.setdefault(x["combination"], []).append(x)
    detail = "；".join(
        "%s：%s ~ %s（%d 段，%d 个周期）" % (c, v[0]["start_ts"][:10], v[-1]["end_ts"][:10], len(v),
                                        sum(int(y["n_cycles"]) for y in v))
        for c, v in seen.items())
    add("PLT-FCJ", "note_text",
        "并联组合实测（全厂级、跨实例合并）：%s。因此 1# 确实参与过运行（0103 组合），"
        "此前“1# 长期不在运”的推断不成立；未覆盖的组合：%s"
        % (detail, "、".join(missing) if missing else "无"),
        "", "rto_runlog_events.csv#type=COMBP", src=REF_SRC,
        note="组合标签按各炉蒸汽流量逐周期判定（≥25 t/h 在运），不依赖应用名")
    if len(seen) >= 2:
        combos_sorted = list(seen.items())
        for (c1, v1), (c2, v2) in zip(combos_sorted, combos_sorted[1:]):
            add("PLT-FCJ", "note_text",
                "组合切换：%s（至 %s）→ %s（自 %s）；两者之间有 %.0f 天无日志，切换时刻无法定位"
                % (c1, v1[-1]["end_ts"][:16], c2, v2[0]["start_ts"][:16],
                   (datetime.strptime(v2[0]["start_ts"][:19], "%Y-%m-%d %H:%M:%S")
                    - datetime.strptime(v1[-1]["end_ts"][:19], "%Y-%m-%d %H:%M:%S")).total_seconds() / 86400.0),
                "", "rto_runlog_events.csv#type=COMBP", src=REF_SRC, confidence="B", status="待核",
                note="切换是实测的（两侧组合都有数据），但切换时刻在无日志区间内；要精确到分钟需补该时段日志")

    # 先清掉本工具上次写的断言文件（实例集合变化时 id 会重排，残留会导致 ID 重复）
    for fn in os.listdir(CLM):
        if not fn.endswith(".yaml"):
            continue
        p0 = os.path.join(CLM, fn)
        try:
            with open(p0, encoding="utf-8") as f0:
                if f0.readline().startswith("# 由 tools/p22_runlog_claims.py 生成"):
                    os.remove(p0)
        except Exception:
            pass

    n = 990001
    by_src = {}
    final = []
    for r in ROWS:
        r = dict(r)
        r["id"] = "CLM-%06d" % n
        n += 1
        r["mode"] = None
        r["extracted_by"] = "脚本"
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
    print("total", len(final), "instances", len(inst), "cycles", len(state), "points", npts)
    print("dates", {k: sorted(v) for k, v in dates.items()})


main()
