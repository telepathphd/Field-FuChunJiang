# -*- coding: utf-8 -*-
"""P1.2 RTO 配置抽取：把 raw/rto/*/off_*.csv 抽成 kb/registry 下的规整表。

输出（全部由本脚本生成，不要手改）：
  kb/registry/rto_apps.csv            优化应用对象（按对象名去重，含变体）
  kb/registry/rto_variables.csv       RTO 标准变量 × 对象矩阵
  kb/registry/rto_models.csv          ROM 模型清单
  kb/registry/rto_model_ports.csv     模型端口（含量程与归一化参数）
  kb/registry/rto_scripts.csv         计算脚本索引；脚本文本落到 kb/sources/rto_scripts/
  kb/registry/collection_checklist.csv 模型开发收资清单（来自 SRC 的 xls）
  kb/registry/tags.csv                数据集里的 DCS 位号
"""
from __future__ import annotations
import csv, hashlib, io, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RTO_DIR = os.path.join(ROOT, "raw", "rto")
REG = os.path.join(ROOT, "kb", "registry")
os.makedirs(REG, exist_ok=True)

def readcsv(p):
    for enc in ("utf-8-sig", "gbk", "utf-16"):
        try:
            with open(p, encoding=enc) as f:
                return list(csv.reader(f)), enc
        except Exception:
            continue
    raise SystemExit("unreadable " + p)

def load_sources():
    p = os.path.join(REG, "sources.yaml")
    txt = open(p, encoding="utf-8").read()
    txt = txt.split("\n", 2)[2]
    data = json.loads(txt)
    return {s["path"]: s["id"] for s in data["sources"]}

def app_name_from_dir(d):
    return d.split("__")[0]

FAMILY = {"CFBP": "优化", "CFBPC": "优化+控制", "CFBC": "优化(含BC)", "BC": "控制器", "B": "控制器"}

def family_of(name):
    if name.endswith("CFBPC"): return "优化+控制"
    if name.endswith("CFBP"): return "优化"
    if name.endswith("CFBC"): return "优化(含BC)"
    if name.endswith("BC控制器"): return "控制器(BC)"
    if name.endswith("B控制器"): return "控制器(B)"
    if name == "热电0821": return "全厂历史导出"
    return "未知"

def main():
    srcmap = load_sources()
    apps = {}   # (app, variant) -> info
    var_matrix = {}
    models = []
    ports = []
    scripts = []
    os.makedirs(os.path.join(ROOT, "kb", "sources", "rto_scripts"), exist_ok=True)
    for d in sorted(os.listdir(RTO_DIR)):
        ad = os.path.join(RTO_DIR, d)
        if not os.path.isdir(ad):
            continue
        name = app_name_from_dir(d)
        variant = d.split("__", 1)[1] if "__" in d else d
        rec = {"app": name, "variant": variant}
        # variables
        p = os.path.join(ad, "off_variable_info.csv")
        if os.path.exists(p):
            rows, _ = readcsv(p)
            hdr = rows[0]
            ix = {h: i for i, h in enumerate(hdr)}
            for r in rows[1:]:
                vn = r[ix["name"]]
                var_matrix.setdefault(vn, set()).add(name)
            rec["vars"] = len(rows) - 1
        # models
        p = os.path.join(ad, "off_model_basic_info.csv")
        mid2name = {}
        if os.path.exists(p):
            rows, _ = readcsv(p)
            ix = {h: i for i, h in enumerate(rows[0] if rows else [])}
            for r in rows[1:]:
                mid2name[r[ix["id"]]] = r[ix["name"]]
                models.append({
                    "app": name, "variant": d, "model_name": r[ix["name"]],
                    "description": r[ix["description"]], "outputs": r[ix["outputNum"]],
                    "inputs": r[ix["inputNum"]], "original_file": r[ix["originalFile"]],
                    "create_time": r[ix["createTime"]], "model_path": r[ix["modelPath"]],
                })
            rec["models"] = len(rows) - 1
        # ports
        p = os.path.join(ad, "off_model_port_info.csv")
        if os.path.exists(p):
            rows, _ = readcsv(p)
            ix = {h: i for i, h in enumerate(rows[0] if rows else [])}
            for r in rows[1:]:
                ports.append({
                    "app": name, "variant": variant,
                    "model_name": mid2name.get(r[ix["modelId"]], r[ix["modelId"]]),
                    "port_name": r[ix["name"]], "type": r[ix["type"]], "unit": r[ix["unit"]],
                    "range_min": r[ix["rangeMin"]], "range_max": r[ix["rangeMax"]],
                    "nor_mean": r[ix["norMean"]], "nor_std": r[ix["norStd"]],
                    "sort_index": r[ix["sortIndex"]],
                })
        # scripts
        p = os.path.join(ad, "off_calculation_script_info.csv")
        if os.path.exists(p):
            rows, _ = readcsv(p)
            ix = {h: i for i, h in enumerate(rows[0] if rows else [])}
            for r in rows[1:]:
                txt = r[ix["script"]]
                sha = hashlib.sha256(txt.encode("utf-8")).hexdigest()
                outp = os.path.join(ROOT, "kb", "sources", "rto_scripts", "%s__%s__%s.py" % (name, variant, r[ix["name"]]))
                with open(outp, "w", encoding="utf-8") as f:
                    f.write("# app=%s variant=%s script=%s\n# sha256=%s\n\n" % (name, variant, r[ix["name"]], sha))
                    f.write(txt)
                scripts.append({"app": name, "variant": variant, "script_name": r[ix["name"]],
                                "description": r[ix["description"]], "sha256": sha,
                                "path": os.path.relpath(outp, ROOT).replace(os.sep, "/"),
                                "lines": txt.count("\n") + 1, "chars": len(txt)})
        p = os.path.join(ad, "off_task_config.csv")
        if os.path.exists(p):
            rows, _ = readcsv(p)
            rec["tasks"] = len(rows) - 1
        apps.setdefault(name, {"app": name, "family": family_of(name), "variants": []})
        apps[name]["variants"].append(d)

    # 写表
    def write_csv(path, header, rows):
        with open(path, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f)
            w.writerow(header)
            w.writerows(rows)

    write_csv(os.path.join(REG, "rto_apps.csv"),
              ["app", "family", "variants", "variant_count"],
              [[a["app"], a["family"], " | ".join(a["variants"]), len(a["variants"])] for a in apps.values()])
    write_csv(os.path.join(REG, "rto_variables.csv"),
              ["variable", "app_count", "apps"],
              [[v, len(s), " | ".join(sorted(s))] for v, s in sorted(var_matrix.items())])
    write_csv(os.path.join(REG, "rto_models.csv"),
              ["app", "variant", "model_name", "description", "inputs", "outputs", "original_file", "create_time"],
              [[m["app"], m["variant"], m["model_name"], m["description"], m["inputs"], m["outputs"],
                m["original_file"], m["create_time"]] for m in models])
    write_csv(os.path.join(REG, "rto_model_ports.csv"),
              ["app", "variant", "model_name", "port_name", "type", "unit", "range_min", "range_max", "nor_mean", "nor_std"],
              [[p["app"], p["variant"], p["model_name"], p["port_name"], p["type"], p["unit"],
                p["range_min"], p["range_max"], p["nor_mean"], p["nor_std"]] for p in ports])
    write_csv(os.path.join(REG, "rto_scripts.csv"),
              ["app", "variant", "script_name", "description", "lines", "chars", "sha256", "path"],
              [[s["app"], s["variant"], s["script_name"], s["description"], s["lines"], s["chars"], s["sha256"], s["path"]]
               for s in scripts])

    # 收资清单
    try:
        import openpyxl
        wb = openpyxl.load_workbook(os.path.join(ROOT, "raw", "extracted", "text", "收资清单.xlsx"), data_only=True)
        ws = wb.worksheets[0]
        rows = list(ws.iter_rows(values_only=True))
        out = []
        cur_section = ""
        for r in rows:
            vals = ["" if v is None else str(v).strip() for v in r]
            if len(vals) < 3:
                continue
            if re.match(r"^[一二三四五六七八九十]+[：:]", vals[0]):
                cur_section = vals[0]
                continue
            if not re.match(r"^\d+(\.\d+)?$", vals[0]):
                continue
            item = vals[1]
            out.append([cur_section, vals[0], item.lstrip("*"), "是" if item.startswith("*") else "否",
                        vals[7] if len(vals) > 7 else "", vals[8] if len(vals) > 8 else ""])
        write_csv(os.path.join(REG, "collection_checklist.csv"),
                  ["section", "item_no", "item", "required", "status_3", "status_12"], out)
        print("checklist rows", len(out))
    except Exception as e:
        print("checklist FAILED", e)

    # 数据集位号
    tags = {}
    for d in ("B2 RTO L数据", "B3 RTO L数据"):
        dd = os.path.join(ROOT, "热电0821", d)
        if not os.path.isdir(dd):
            continue
        for fn in sorted(os.listdir(dd)):
            if not fn.lower().endswith(".csv"):
                continue
            p = os.path.join(dd, fn)
            with open(p, "rb") as f:
                head = f.read(6000).decode("gbk", "replace")
            first = head.splitlines()[0]
            cols = [c.strip() for c in first.split(",")]
            ds = fn.split(" ")[0]
            for c in cols[1:]:
                if not c:
                    continue
                tags.setdefault(c, set()).add(ds)
    write_csv(os.path.join(REG, "tags.csv"), ["tag", "datasets"], [[t, " | ".join(sorted(s))] for t, s in sorted(tags.items())])

    summ = {"apps": len(apps), "variables": len(var_matrix), "models": len(models),
            "ports": len(ports), "scripts": len(scripts), "tags": len(tags),
            "apps_detail": {a["app"]: a["family"] for a in apps.values()}}
    print(json.dumps(summ, ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main()
