# -*- coding: utf-8 -*-
"""P41 三炉稳态工况点：从 20 s 训练时序（9 个 xlsx，B01/B02/B03）提稳态窗，
按负荷分档输出中位数，供 gPROMS 三炉模型对拍。

输入：热电8月前/训练时序_20251209/汇总运行数据.zip（SRC-154，未解压，直接读成员）
输出：kb/registry/boiler_steady_points.csv   每炉每负荷档一行
      kb/registry/boiler_steady_windows.csv  每个稳态窗一行（可追溯时间戳）

窗口规则：45 点 = 15 min，步长 15 点（5 min）；
  在运 load>=25 t/h、窗内 load_std<=1.5 t/h、床温_std<=5 K、给煤>0。
"""
import io, os, re, sys, csv, zipfile, datetime, statistics
import warnings
warnings.filterwarnings("ignore")
import openpyxl

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ZP = os.path.join(ROOT, "热电8月前/训练时序_20251209/汇总运行数据.zip")
REG = os.path.join(ROOT, "kb", "registry")

# 中文含义 -> 统一字段（去空格/全角）
CN = {
    "一次风": "pa", "二次风": "sa", "给煤": "coal", "给水流量": "fw_F", "给水压力": "fw_P",
    "给水温度": "fw_T", "主蒸汽流量": "steam_F", "主蒸汽温度": "steam_T", "主蒸汽压力": "steam_P",
    "氧量": "o2", "炉膛负压": "fur_neg", "床温": "bed_T", "料层差压": "layer_dp",
    "煤热值": "coal_cv", "二次风压": "sa_P", "排烟温度": "exhaust_T", "出口NOX": "nox",
    "出口NOx": "nox", "吨煤产汽": "t_per_t", "效率": "eff", "一减流量": "spr1",
    "二减流量": "spr2", "炉膛差压": "fur_dp", "母管压力": "head_P",
}
NUMS = ["pa", "sa", "coal", "fw_F", "fw_P", "fw_T", "steam_F", "steam_T", "steam_P", "o2",
        "fur_neg", "bed_T", "layer_dp", "coal_cv", "sa_P", "exhaust_T", "nox", "t_per_t",
        "eff", "spr1", "spr2", "fur_dp", "head_P"]


def gbk(i):
    try:
        return i.filename.encode("cp437").decode("gbk")
    except Exception:
        return i.filename


def parse_ts(s):
    s = str(s).strip()
    for fmt in ("%y/%m/%d %H:%M:%S", "%Y/%m/%d %H:%M:%S", "%Y-%m-%d %H:%M:%S",
                "%y/%m/%d %H:%M", "%Y-%m-%d %H:%M"):
        try:
            return datetime.datetime.strptime(s, fmt)
        except Exception:
            continue
    return None


def num(v):
    try:
        f = float(v)
        return f if f == f else None
    except Exception:
        return None


def windows_from_member(buf, boiler):
    wb = openpyxl.load_workbook(io.BytesIO(buf), read_only=True, data_only=True)
    ws = wb[wb.sheetnames[0]]
    it = ws.iter_rows(values_only=True)
    tags = [str(v).strip().lstrip("\t") for v in next(it)]
    cn = [str(v).strip() for v in next(it)]
    idx = {}
    for j, c in enumerate(cn):
        key = CN.get(c.replace(" ", "").replace("\u3000", ""))
        if key and key not in idx:
            idx[key] = j
    if "steam_F" not in idx or "bed_T" not in idx:
        wb.close()
        return []
    # 重复列保护：3# 的 二次风（SAF_P2_PV）与 氧量（BOC_AS_PV）是同一列（DCS 组态错），
    # 逐值相同 >90% 时丢弃 sa，只保留 o2（docs/plan/07 §4.5 已记）。
    probe = []
    rows = []
    for rec in it:
        if rec is None or rec[0] is None:
            continue
        ts = parse_ts(rec[0])
        if ts is None:
            continue
        vals = {}
        for k, j in idx.items():
            vals[k] = num(rec[j]) if j < len(rec) else None
        rows.append((ts, vals))
        if len(probe) < 400:
            probe.append((vals.get("sa"), vals.get("o2")))
    wb.close()
    if idx.get("sa") is not None and probe:
        same = sum(1 for a, b in probe if a is not None and b is not None and a == b)
        if same > 0.9 * len(probe):
            idx.pop("sa", None)
            for _ts, _v in rows:
                _v.pop("sa", None)
    rows.sort(key=lambda x: x[0])
    out = []
    W, STEP = 45, 15
    for s in range(0, max(0, len(rows) - W + 1), STEP):
        seg = rows[s:s + W]
        load = [v["steam_F"] for _, v in seg if v["steam_F"] is not None]
        if len(load) < W * 0.8:
            continue
        lmean = statistics.fmean(load)
        if lmean < 25.0 or lmean - min(load) > 3 or max(load) - lmean > 3:
            continue
        if statistics.pstdev(load) > 1.5:
            continue
        beds = [v["bed_T"] for _, v in seg if v["bed_T"] is not None]
        if len(beds) < W * 0.8 or statistics.pstdev(beds) > 5.0:
            continue
        coal = [v["coal"] for _, v in seg if v["coal"] is not None]
        if not coal or statistics.fmean(coal) <= 0:
            continue
        rec = {"boiler": boiler, "combo": "", "win_start": seg[0][0].strftime("%Y-%m-%d %H:%M:%S"),
               "win_mid": seg[W // 2][0].strftime("%Y-%m-%d %H:%M:%S"),
               "n": W, "load_sd": round(statistics.pstdev(load), 3),
               "bed_sd": round(statistics.pstdev(beds), 2)}
        for k in NUMS:
            vv = [v[k] for _, v in seg if v.get(k) is not None]
            rec[k] = round(statistics.median(vv), 3) if vv else ""
        out.append(rec)
    return out


def derive(rec):
    pa, sa = rec.get("pa"), rec.get("sa")
    if pa and sa and (pa + sa) > 0:
        rec["pa_share"] = round(pa / (pa + sa), 4)
        rec["air_m3h"] = round(pa + sa, 1)
    else:
        rec["pa_share"] = ""
        rec["air_m3h"] = ""
    o2 = rec.get("o2")
    rec["alpha"] = round(21.0 / (21.0 - o2), 4) if o2 not in ("", None) and o2 < 21 else ""
    return rec


def main():
    allw, per_boiler = [], {}
    with zipfile.ZipFile(ZP) as z:
        for i in z.infolist():
            if i.is_dir() or not i.filename.lower().endswith(".xlsx"):
                continue
            name = gbk(i)
            base = os.path.basename(name)
            boiler = base.split(" ")[0].split(".")[0]
            if boiler not in ("B01R1", "B02R1", "B03R1"):
                continue
            combo = name.split("/")[1] if "/" in name else ""
            buf = z.read(i)
            ws = windows_from_member(buf, boiler)
            for r in ws:
                r["combo"] = combo
            per_boiler.setdefault(boiler, []).extend(ws)
            print("%-46s %-12s windows=%d" % (base, combo, len(ws)), flush=True)
            del buf
    # 去重（同炉同窗中点）
    for b, ws in per_boiler.items():
        seen, uniq = set(), []
        for r in sorted(ws, key=lambda x: x["win_mid"]):
            if r["win_mid"] in seen:
                continue
            seen.add(r["win_mid"])
            uniq.append(derive(r))
        per_boiler[b] = uniq
        print("%s unique windows=%d" % (b, len(uniq)), flush=True)

    # 窗口明细
    WOUT = os.path.join(REG, "boiler_steady_windows.csv")
    fields = ["boiler", "combo", "win_start", "win_mid", "n", "load_sd", "bed_sd"] + NUMS + ["pa_share", "air_m3h", "alpha"]
    with open(WOUT, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for b in sorted(per_boiler):
            for r in per_boiler[b]:
                w.writerow({k: r.get(k, "") for k in fields})

    # 按负荷分档（10 t/h）中位数
    POUT = os.path.join(REG, "boiler_steady_points.csv")
    pfields = ["boiler", "load_bin", "n_windows", "load_tph"] + NUMS + ["pa_share", "air_m3h", "alpha"]
    rows = []
    for b in sorted(per_boiler):
        bins = {}
        for r in per_boiler[b]:
            bins.setdefault(int(r["steam_F"] // 10) * 10, []).append(r)
        for lo in sorted(bins):
            grp = bins[lo]
            row = {"boiler": b, "load_bin": "%d-%d" % (lo, lo + 10), "n_windows": len(grp),
                   "load_tph": round(statistics.fmean([g["steam_F"] for g in grp]), 2)}
            for k in NUMS:
                vv = [g[k] for g in grp if g.get(k) not in ("", None)]
                row[k] = round(statistics.median(vv), 3) if vv else ""
            for k in ("pa_share", "air_m3h", "alpha"):
                vv = [g[k] for g in grp if g.get(k) not in ("", None)]
                row[k] = round(statistics.median(vv), 4) if vv else ""
            rows.append(row)
    with open(POUT, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=pfields)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in pfields})
    print("\n%-6s %-10s %5s %8s %7s %7s %7s %7s %7s %7s" % (
        "boiler", "bin", "n", "load", "coal", "O2", "alpha", "bedC", "steamT", "exhC"))
    for r in rows:
        print("%-6s %-10s %5s %8s %7s %7s %7s %7s %7s %7s" % (
            r["boiler"], r["load_bin"], r["n_windows"], r["load_tph"], r["coal"], r["o2"],
            r["alpha"], r["bed_T"], r["steam_T"], r["exhaust_T"]))
    print("\nWROTE", POUT)
    print("WROTE", WOUT)


if __name__ == "__main__":
    main()
