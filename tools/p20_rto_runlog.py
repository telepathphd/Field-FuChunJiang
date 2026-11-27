# -*- coding: utf-8 -*-
"""P20 RTO 运行日志解析：push_attributes 快照 -> 运行状态表 + 变量长表 + 变量元数据。

每个 push_attributes 块 = 一次优化周期（30 s）的全量变量快照：
  rto_name, RTO_attributes(107 项：优化器状态/决策变量/模型参数/历史向量), var(29 个变量：中文名/单位码/角色/上下限/当前值/软测量配置)
输出（kb/registry/）：
  rto_runlog_state.csv     一次周期一行：状态、工况、目标函数、拟合参数、计算耗时
  rto_runlog_series.csv.gz 长表：ts,rto,var,value（连续测量值）
  rto_runlog_vars.csv      变量元数据（中文含义/单位码/角色/上下限/软测量配置）
  rto_runlog_blocks.csv    每个日志块的统计（文件、块序号、行数、变量数）
"""
from __future__ import annotations
import os, re, json, sys, gzip, csv, collections, hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, "kb", "registry")
TS = re.compile(r"^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}\.\d{3}) \[(\w+)\] \[([^\]]*)\] (.*)$")

STATE_KEYS = ["LastRunTime", "LastOptimizationResults", "CurrentStatus", "ComputationalCost",
              "ExecutionCycle", "x2", "x3", "steam1", "coal1", "steam3", "coal3",
              "OptRunStatus", "OptBestObjFuncRawValue", "OptInitialObjFuncRawValue",
              "OptTaskCost", "OptTimeout", "OptIsEnable", "OptObjectiveFunction",
              "fit_code", "fit_trig", "init_trig", "a_n", "n_buf", "r2_2", "r2_3",
              "k2", "k3", "a0", "a1", "b0", "b1", "d", "e", "b", "m",
              "cap", "ma_n", "min_n", "COMin", "COMout", "alpha1", "alpha3", "m1", "m3", "n1", "n3"]
VAR_KEYS = ["Description", "Unit", "PhysicalType", "OptRole", "CurrentValue",
            "OptValidLowerLimit", "OptValidUpperLimit", "OptSearchLowerLimit", "OptSearchUpperLimit",
            "OptInitialValue", "OptValue", "OptLastValue", "OptConstrainType",
            "SSDEnabled", "SSMethod", "SSFlag", "SSTrendFlag", "SSTimeSpan", "SSDeviation",
            "Tolerance", "TrendTolerance", "OptMissionAStatus", "OptInputValueStrategy"]


def parse_file(path):
    """yield dict(ts, rto, attrs, vars)"""
    ts = None
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        it = iter(f)
        pending = []
        for raw in it:
            line = raw.rstrip("\n")
            m = TS.match(line)
            if m:
                ts = m.group(1)
                msg = m.group(4)
                if msg.rstrip().endswith("{"):
                    body = [msg[msg.index("{"):]]
                    depth = body[0].count("{") - body[0].count("}")
                    for raw2 in it:
                        l2 = raw2.rstrip("\n")
                        body.append(l2)
                        depth += l2.count("{") - l2.count("}")
                        if depth <= 0:
                            break
                    txt = "\n".join(body)
                    if '"var_attributes"' not in txt:
                        continue
                    try:
                        obj = json.loads(txt)
                    except Exception:
                        continue
                    yield {"ts": ts, "obj": obj}


def main():
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    reg = json.loads(open(os.path.join(REG, "sources.yaml"), encoding="utf-8").read().split("\n", 2)[2])
    logdirs = [s for s in reg["sources"] if s["kind"] == "logdir"]
    files = []
    for s in logdirs:
        d = os.path.join(ROOT, s["path"])
        for fn in sorted(os.listdir(d)):
            if fn.endswith(".log"):
                files.append((s["id"], s["path"], os.path.join(d, fn)))
    # 后补解出的日志归档（SRC-005/009/013~018），来源 id 记到归档本身
    extra = os.path.join(ROOT, "raw", "extracted", "logs_extra")
    if os.path.isdir(extra):
        stem_src = {}
        for s in reg["sources"]:
            if s["kind"] == "archive":
                stem = os.path.splitext(os.path.basename(s["path"]))[0]
                stem_src[stem] = s["id"]
        for dirpath, _, fns in os.walk(extra):
            for fn in sorted(fns):
                if fn.endswith(".log"):
                    rel = os.path.relpath(os.path.join(dirpath, fn), extra).replace(os.sep, "/")
                    top = rel.split("/")[0]
                    sid = stem_src.get(top, "EXTRA")
                    files.append((sid, "logs_extra/" + rel, os.path.join(dirpath, fn)))
    if limit:
        files = files[:limit]
    print("log files:", len(files), flush=True)

    f_state = open(os.path.join(REG, "rto_runlog_state.csv"), "w", encoding="utf-8-sig", newline="")
    w_state = csv.writer(f_state)
    w_state.writerow(["src", "log_file", "ts", "rto_name"] + STATE_KEYS)
    f_blocks = open(os.path.join(REG, "rto_runlog_blocks.csv"), "w", encoding="utf-8-sig", newline="")
    w_blocks = csv.writer(f_blocks)
    w_blocks.writerow(["src", "log_file", "blocks", "first_ts", "last_ts"])
    f_series = gzip.open(os.path.join(REG, "rto_runlog_series.csv.gz"), "wt", encoding="utf-8", newline="")
    w_series = csv.writer(f_series)
    w_series.writerow(["ts", "rto_name", "var", "value"])

    varmeta = {}
    seen = set()
    total_blocks = 0
    dups = 0
    for src, relpath, path in files:
        n = 0
        first_ts = last_ts = None
        for rec in parse_file(path):
            obj = rec["obj"]
            rto = obj.get("rto_name") or ""
            attrs = {a["name"]: a["value"] for a in obj.get("RTO_attributes", [])}
            lrt = attrs.get("LastRunTime") or rec["ts"]
            key = (rto, lrt)
            n += 1
            total_blocks += 1
            if first_ts is None:
                first_ts = rec["ts"]
            last_ts = rec["ts"]
            if key in seen:
                dups += 1
                continue
            seen.add(key)
            w_state.writerow([src, os.path.basename(path), rec["ts"], rto] +
                             [attrs.get(k, "") for k in STATE_KEYS])
            for v in obj.get("var", []):
                name = v.get("var_name")
                a = {x["name"]: x["value"] for x in v.get("var_attributes", [])}
                varmeta.setdefault((rto, name), a)
                cv = a.get("CurrentValue")
                if cv is None:
                    continue
                w_series.writerow([rec["ts"], rto, name, cv])
        w_blocks.writerow([src, os.path.basename(path), n, first_ts or "", last_ts or ""])
        print("%s %s blocks=%d" % (src, os.path.basename(path), n), flush=True)
    f_state.close()
    f_blocks.close()
    f_series.close()

    f_vars = open(os.path.join(REG, "rto_runlog_vars.csv"), "w", encoding="utf-8-sig", newline="")
    w_vars = csv.writer(f_vars)
    w_vars.writerow(["rto_name", "var"] + VAR_KEYS)
    for (rto, name), a in sorted(varmeta.items()):
        w_vars.writerow([rto, name] + [a.get(k, "") for k in VAR_KEYS])
    f_vars.close()
    print("blocks=%d unique=%d dups=%d vars=%d" % (total_blocks, len(seen), dups, len(varmeta)))


main()
