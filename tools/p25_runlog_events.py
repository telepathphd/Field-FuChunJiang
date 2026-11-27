# -*- coding: utf-8 -*-
"""P25 运行日志事件表：并联组合 + 单炉投运/停运 + 低负荷 + 越限/卡边 + 采集中断 + 实例上下线。

输入 kb/registry/rto_runlog_wide.csv.gz、rto_apps.csv
输出 kb/registry/rto_runlog_events.csv、rto_runlog_combo_coverage.csv
"""
from __future__ import annotations
import csv, gzip, os, collections
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, "kb", "registry")
WIDE = os.path.join(REG, "rto_runlog_wide.csv.gz")
OUT = os.path.join(REG, "rto_runlog_events.csv")
OUT_COV = os.path.join(REG, "rto_runlog_combo_coverage.csv")

BOILERS = ("B01", "B02", "B03")
RUN_T = 25.0       # t/h 判在运
LOW_T = 60.0       # t/h 判低负荷
GAP_S = 180        # 相邻周期 > 3 min 视为中断
def load_limits():
    """从 rto_runlog_vars.csv 取每个 (rto, 变量) 的优化上限；取不到才退回默认。"""
    up = {}
    p = os.path.join(REG, "rto_runlog_vars.csv")
    if os.path.exists(p):
        for r in csv.DictReader(open(p, encoding="utf-8-sig")):
            try:
                up[(r["rto_name"], r["var"])] = float(r["OptValidUpperLimit"])
            except Exception:
                continue
    return up
COMBOS = ("0102", "0103", "0123", "0203")


def fmt(ts):
    return ts.strftime("%Y-%m-%d %H:%M:%S")


def load():
    per = collections.defaultdict(list)
    with gzip.open(WIDE, "rt", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            try:
                t = datetime.strptime(row["ts"][:19], "%Y-%m-%d %H:%M:%S")
            except Exception:
                continue
            rec = {"ts": t, "rto": row["rto_name"]}
            for b in BOILERS:
                for key in ("steam_flow", "coal_feed", "oxygen", "secondary_air_flow"):
                    v = row.get("%s_%s" % (b, key))
                    rec["%s_%s" % (b, key)] = float(v) if v not in (None, "") else None
            per[row["rto_name"]].append(rec)
    for k in per:
        per[k].sort(key=lambda r: r["ts"])
    return per


def seg(recs, pred):
    out, cur = [], []
    for r in recs:
        if pred(r):
            cur.append(r)
        else:
            if cur:
                out.append(cur)
                cur = []
    if cur:
        out.append(cur)
    return out


def grp_of(rto):
    s = "".join(ch for ch in rto if ch.isdigit())
    for c in COMBOS:
        if c in s:
            return "GRP-" + c
    b = {ch for ch in s if ch in "123"}
    if b == {"2", "3"}:
        return "GRP-0203"
    if b == {"1", "2"}:
        return "GRP-0102"
    if b == {"1", "3"}:
        return "GRP-0103"
    if b == {"1", "2", "3"}:
        return "GRP-0123"
    return "GRP-" + s


def main():
    data = load()
    LIMITS = load_limits()
    events = []
    eid = [0]

    def push(kind, rto, combo, boiler, var, start, end, ncyc, peak, note):
        eid[0] += 1
        events.append({
            "event_id": "EVT-%05d" % eid[0], "type": kind, "grp": grp_of(rto), "rto_name": rto,
            "combination": combo, "boiler": boiler, "variable": var,
            "start_ts": fmt(start), "end_ts": fmt(end),
            "duration_min": round((end - start).total_seconds() / 60.0, 1),
            "n_cycles": ncyc, "peak": peak, "note": note,
        })

    def add(kind, rto, combo, boiler, var, items, note, peak=""):
        push(kind, rto, combo, boiler, var, items[0]["ts"], items[-1]["ts"], len(items), peak, note)

    for rto, recs in sorted(data.items()):
        for r in recs:
            bs = []
            for b in BOILERS:
                v = r.get(b + "_steam_flow")
                if v is not None and v >= RUN_T:
                    bs.append(str(int(b[1:])) + "#")
            r["combo"] = "+".join(bs) if bs else "无炉运行"

        # 实例上下线
        add("INST", rto, recs[0]["combo"], "", "", recs,
            "RTO 实例运行区间；周期 %d 个（30 s），组合 %s" % (len(recs), recs[0]["combo"]))

        # 组合段
        cur = []
        for r in recs:
            if cur and r["combo"] != cur[-1]["combo"]:
                push("COMB", rto, cur[0]["combo"], "", "", cur[0]["ts"], cur[-1]["ts"], len(cur), "",
                     "组合切换：%s -> %s" % (cur[0]["combo"], r["combo"]))
                cur = []
            cur.append(r)
        if cur:
            parts = []
            for b in BOILERS:
                vals = [i[b + "_steam_flow"] for i in cur if i.get(b + "_steam_flow") is not None]
                if vals:
                    parts.append("%s 蒸汽 %.1f~%.1f t/h" % (str(int(b[1:])) + "#", min(vals), max(vals)))
            add("COMB", rto, cur[0]["combo"], "", "", cur,
                "并联组合运行段（本实例出现的炉号）：" + "、".join(parts))

        # 采集中断
        for a, b in zip(recs, recs[1:]):
            dt = (b["ts"] - a["ts"]).total_seconds()
            if dt > GAP_S:
                push("GAP", rto, a["combo"], "", "", a["ts"], b["ts"], 0, "",
                     "采集中断 %.0f s（正常 30 s）" % dt)

        # 单炉投运/停运 + 低负荷 + 越限 + 卡边
        for b in BOILERS:
            bname = str(int(b[1:])) + "#"
            if not any(r.get(b + "_steam_flow") is not None for r in recs):
                continue
            for items in seg(recs, lambda r, b=b: (r.get(b + "_steam_flow") or 0) >= RUN_T):
                add("RUN", rto, items[0]["combo"], bname, b + "_steam_flow", items,
                    "锅炉在运段：蒸汽 %.1f~%.1f t/h" % (
                        min(i[b + "_steam_flow"] for i in items), max(i[b + "_steam_flow"] for i in items)))
            for items in seg(recs, lambda r, b=b: (r.get(b + "_steam_flow") or 0) < RUN_T):
                if len(items) >= 2:
                    add("STOP", rto, items[0]["combo"], bname, b + "_steam_flow", items,
                        "锅炉停运段：蒸汽低于 %.0f t/h" % RUN_T)
            for items in seg(recs, lambda r, b=b: (r.get(b + "_steam_flow") or 0) < LOW_T):
                if len(items) >= 6:
                    o2s = [i[b + "_oxygen"] for i in items if i[b + "_oxygen"] is not None]
                    add("LOW", rto, items[0]["combo"], bname, b + "_steam_flow", items,
                        "低负荷段：蒸汽 %.1f~%.1f t/h（门槛 %.0f），氧量 %.2f~%.2f%%" % (
                            min(i[b + "_steam_flow"] for i in items), max(i[b + "_steam_flow"] for i in items),
                            LOW_T, min(o2s) if o2s else 0, max(o2s) if o2s else 0))
            up = LIMITS.get((rto, b + "_oxygen"))
            if up:
                for items in seg(recs, lambda r, b=b, up=up: (r.get(b + "_oxygen") or 0) > up):
                    add("O2HI", rto, items[0]["combo"], bname, b + "_oxygen", items,
                        "氧量超优化上限 %.2f；峰值 %.2f%%" % (up, max(i[b + "_oxygen"] for i in items)),
                        peak=round(max(i[b + "_oxygen"] for i in items), 3))
            saup = LIMITS.get((rto, b + "_secondary_air_flow"))
            if saup:
                for items in seg(recs, lambda r, b=b, saup=saup: (r.get(b + "_secondary_air_flow") or 0) >= saup - 0.01):
                    if len(items) >= 3:
                        add("SAHI", rto, items[0]["combo"], bname, b + "_secondary_air_flow", items,
                            "二次风卡在上限 %.1f；段内均值 %.2f" % (
                                saup, sum(i[b + "_secondary_air_flow"] for i in items) / len(items)))

    # ---- 全厂级并联组合时间线（跨实例合并；间隙 >1 h 视为断档）----
    timeline = {}
    for rto, recs in data.items():
        for r in recs:
            bs = timeline.setdefault(r["ts"], set())
            for b in BOILERS:
                if (r.get(b + "_steam_flow") or 0) >= RUN_T:
                    bs.add(b)
    keys = sorted(timeline)
    segs, cur = [], []
    for ts in keys:
        combo = "+".join(str(int(b[1:])) + "#" for b in sorted(timeline[ts])) or "无炉运行"
        if cur and (combo != cur[-1][0] or (ts - cur[-1][1]).total_seconds() > 3600):
            segs.append(cur)
            cur = []
        cur.append((combo, ts))
    if cur:
        segs.append(cur)
    prev_end = None
    for items in segs:
        combo, start = items[0]
        end = items[-1][1]
        eid[0] += 1
        note = "全厂并联组合段（跨实例合并）：%d 个周期" % len(items)
        if prev_end is not None:
            gap = (start - prev_end).total_seconds() / 60.0
            if gap > 60:
                note += "；与上一段之间有 %.0f min 无日志（无数据，不代表停机）" % gap
        events.append({
            "event_id": "TMP", "type": "COMBP", "grp": grp_of(combo.replace("#", "").replace("+", "")),
            "rto_name": "（全厂）", "combination": combo, "boiler": "", "variable": "",
            "start_ts": fmt(start), "end_ts": fmt(end),
            "duration_min": round((end - start).total_seconds() / 60.0, 1),
            "n_cycles": len(items), "peak": "", "note": note,
        })
        prev_end = end

    events.sort(key=lambda e: (e["start_ts"], e["type"]))
    for i, e in enumerate(events, 1):
        e["event_id"] = "EVT-%05d" % i
    cols = ["event_id", "type", "grp", "rto_name", "combination", "boiler", "variable",
            "start_ts", "end_ts", "duration_min", "n_cycles", "peak", "note"]
    with open(OUT, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for e in events:
            w.writerow(e)

    # 组合覆盖表
    apps = list(csv.DictReader(open(os.path.join(REG, "rto_apps.csv"), encoding="utf-8-sig")))
    cov = []
    for c in COMBOS:
        a = [x["app"] for x in apps if x["app"].startswith(c)]
        seen = [e for e in events if e["type"] == "INST" and e["grp"] == "GRP-" + c]
        cov.append({"grp": "GRP-" + c, "combo": c, "apps": len(a), "app_names": " | ".join(a),
                    "log_instances": len({e["rto_name"] for e in seen}),
                    "rto_names": " | ".join(sorted({e["rto_name"] for e in seen})),
                    "cycles": sum(e["n_cycles"] for e in seen),
                    "first_ts": min((e["start_ts"] for e in seen), default=""),
                    "last_ts": max((e["end_ts"] for e in seen), default="")})
    with open(OUT_COV, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(cov[0].keys()))
        w.writeheader()
        w.writerows(cov)

    cnt = collections.Counter(e["type"] for e in events)
    print("events", len(events), dict(cnt))
    for e in events:
        if e["type"] in ("INST", "COMB", "GAP", "STOP"):
            print("%-5s %-9s %-16s %-8s %s ~ %s %8.1fmin n=%-5s %s" % (
                e["type"], e["grp"], e["rto_name"], e["combination"], e["start_ts"][5:16],
                e["end_ts"][5:16], e["duration_min"], e["n_cycles"], e["note"][:50]))
    for c in cov:
        print("COV %s apps=%d instances=%d cycles=%d %s" % (c["grp"], c["apps"], c["log_instances"],
                                                            c["cycles"], c["rto_names"]))


main()
