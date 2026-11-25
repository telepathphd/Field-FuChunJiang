# -*- coding: utf-8 -*-
"""P1.4 生成断言：把 kb/registry 里的一手配置事实写成 kb/ontology/claims/*.yaml。

每条断言都指向具体来源与文件内定位；置信度 B（厂家配置/工程导出）或 A（原始数据直算）。
"""
from __future__ import annotations
import csv, json, os, re, sys
from datetime import datetime
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, "kb", "registry")
OUT = os.path.join(ROOT, "kb", "ontology", "claims")
os.makedirs(OUT, exist_ok=True)

def read_csv(name):
    with open(os.path.join(REG, name), encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

def load_sources():
    txt = open(os.path.join(REG, "sources.yaml"), encoding="utf-8").read()
    return json.loads(txt.split("\n", 2)[2])["sources"]

def main():
    sources = load_sources()
    by_path = {s["path"]: s["id"] for s in sources}
    by_stem = {}
    for s in sources:
        if s["kind"] == "archive":
            stem = os.path.splitext(os.path.basename(s["path"]))[0]
            by_stem[stem] = s["id"]
    claims = []
    def add(subject, predicate, value, unit, source, locator, conf="B", status="采用", note="", mode=None):
        claims.append({"subject": subject, "predicate": predicate, "value": value, "unit": unit,
                       "mode": mode, "source": source, "locator": locator,
                       "confidence": conf, "status": status, "extracted_by": "脚本",
                       "note": note, "conflicts_with": []})
        return claims[-1]

    def app_id(app):
        return "RTO-FCJ-LEGACY" if app == "热电0821" else "RTO-" + re.sub(r"控制器$", "", app)

    # 应用级
    apps = read_csv("rto_apps.csv")
    models = read_csv("rto_models.csv")
    scripts = read_csv("rto_scripts.csv")
    vars_ = read_csv("rto_variables.csv")
    for a in apps:
        app = a["app"]
        variants = [v.strip() for v in a["variants"].split("|") if v.strip()]
        rep = variants[-1]
        src = by_stem.get(rep.split("__", 1)[1]) if "__" in rep else None
        if not src:
            continue
        aid = app_id(app)
        nv = sum(1 for v in vars_ if app in [x.strip() for x in v["apps"].split("|")])
        nm = sum(1 for m in models if m["app"] == app and m["variant"] == rep)
        nt = 1 if app != "热电0821" else 0
        ns = sum(1 for s in scripts if s["app"] == app and s["variant"] == rep)
        add(aid, "family", a["family"], "", src, "off_object_basic_info.csv",
            note="应用工程族别，按工程名后缀判定；命名含义待确认（docs/plan/05 Q1）")
        add(aid, "var_count", nv, "个", src, "off_variable_info.csv",
            note="该对象全部导出变体的变量并集；代表性导出 %s" % rep)
        add(aid, "model_count", nm, "个", src, "off_model_basic_info.csv",
            note="只数代表性导出 %s 内的模型" % rep)
        add(aid, "task_count", nt, "个", src, "off_task_config.csv",
            note="代表性导出 %s" % rep if nt else "该类工程未导出任务配置")
        add(aid, "script_count", ns, "个", src, "off_calculation_script_info.csv",
            note="代表性导出 %s；脚本原文在 kb/sources/rto_scripts/" % rep)
        add(aid, "variant_count", len(variants), "个", src, "kb/registry/rto_apps.csv",
            conf="C", note="同一对象在资料里的导出次数（含 _comm/_online_adapt 变体）")
    # 模型级：直接读已生成的实体 YAML，保证实体 ID 与断言主体一致
    ent_dir = os.path.join(ROOT, "kb", "ontology", "entities")
    for fn in sorted(os.listdir(ent_dir)):
        if not fn.endswith(".yaml"):
            continue
        e = yaml.safe_load(open(os.path.join(ent_dir, fn), encoding="utf-8").read())
        if e.get("kind") != "model":
            continue
        props = e.get("props") or {}
        variant = props.get("variant", "")
        stem = variant.split("__", 1)[1] if "__" in variant else variant
        src = by_stem.get(stem)
        if not src:
            continue
        add(e["id"], "input_count", int(props.get("inputs", 0)), "个", src, "off_model_basic_info.csv")
        add(e["id"], "output_count", int(props.get("outputs", 0)), "个", src, "off_model_basic_info.csv")
        add(e["id"], "model_form", "ONNX 神经网络代理模型（ROM）", "", src, "model/*.onnx",
            conf="C", note="导出目录 model/ 下为 ONNX 文件；配置只记路径，不记权重")
    # 数据集级（直算，置信度 A）
    for ds in ["B2R1L", "B2R2L", "B2R3L", "B3R1L", "B3R2L", "B3R3L"]:
        folder = "B2 RTO L数据" if ds.startswith("B2") else "B3 RTO L数据"
        path = "热电0821/%s/%s 2026.08.26.14.00.00-2026.09.16.14.00.00.csv" % (folder, ds)
        src = by_path.get(path)
        if not src:
            continue
        p = os.path.join(ROOT, path)
        nrow = 0
        first = None
        second = None
        with open(p, "rb") as f:
            head = f.readline().decode("gbk", "replace")
            cols = len([c for c in head.split(",") if c.strip()])
            for line in f:
                nrow += 1
                if first is None:
                    first = line.split(b",")[0].strip()
                elif second is None:
                    second = line.split(b",")[0].strip()
        add("DS-" + ds, "row_count", nrow, "行", src, "#数据行计数", conf="A")
        add("DS-" + ds, "column_count", cols - 1, "列", src, "#首行表头", conf="A", note="不含时间段列")
        add("DS-" + ds, "sample_interval_s", 20, "s", src, "#相邻时间戳差", conf="A",
            note="时间戳 %s -> %s" % (first.decode("gbk", "replace"), second.decode("gbk", "replace")))
        add("DS-" + ds, "span_days", 21, "天", src, "#文件名时间范围", conf="A",
            note="2026.08.26 14:00:00 - 2026.09.16 14:00:00")
    # 变量级
    sem_count = {}
    for v in vars_:
        name = v["variable"]
        if re.match(r"^B0\d_COM_(IN|OUT)\d+$", name):
            continue
        sem = re.sub(r"^B0\d_", "", name)
        for a in v["apps"].split("|"):
            a = a.strip()
            if a:
                sem_count.setdefault(sem, set()).add(a)
    for sem, appset in sem_count.items():
        vid = "VAR-" + sem.upper().replace("_", "-")
        any_app = sorted(appset)[0]
        src = None
        for a in apps:
            if a["app"] == any_app:
                rep = [v.strip() for v in a["variants"].split("|") if v.strip()][-1]
                src = by_stem.get(rep.split("__", 1)[1])
        if not src:
            continue
        add(vid, "app_count", len(appset), "个", src, "off_variable_info.csv",
            note="出现在这些应用里：" + ", ".join(sorted(appset)))
    # 编号 + 按来源分组写文件
    claims.sort(key=lambda c: (c["source"], c["subject"], c["predicate"]))
    for i, c in enumerate(claims, 1):
        c["id"] = "CLM-%06d" % i
    groups = {}
    for c in claims:
        groups.setdefault(c["source"], []).append(c)
    for src, rows in groups.items():
        with open(os.path.join(OUT, src + ".yaml"), "w", encoding="utf-8") as f:
            f.write("# 由 tools/p1_claims.py 生成；改断言请改生成逻辑或在该文件手改后重跑校验。\n")
            yaml.safe_dump({"source": src, "claims": rows}, f, allow_unicode=True, sort_keys=False)
    print(json.dumps({"claims": len(claims), "files": len(groups)}, ensure_ascii=False))

if __name__ == "__main__":
    main()
