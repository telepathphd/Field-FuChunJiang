# -*- coding: utf-8 -*-
"""P1.3 生成实体：从 kb/registry 的 RTO 配置表派生 kb/ontology/entities/*.yaml。

规则：
- 实体只写结构性事实（属于谁、引用谁、型号/文件），数字一律留给断言。
- 生成的实体若已存在且带 # hand 标记则跳过，避免覆盖人工内容。
"""
from __future__ import annotations
import csv, os, re, sys
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, "kb", "registry")
OUT = os.path.join(ROOT, "kb", "ontology", "entities")
os.makedirs(OUT, exist_ok=True)

HEADER = "# 由 tools/p1_entities.py 生成；手工内容放 props/note。首行改成其他文字即视为人工文件，生成器不再覆盖。\n"
GEN_TAG = "# 由 tools/p1_entities.py 生成"

def read_csv(name):
    p = os.path.join(REG, name)
    with open(p, encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

BOILERS = {"01": "BLR-01", "02": "BLR-02", "03": "BLR-03"}
GROUP_BOILERS = {"0102": ["BLR-01", "BLR-02"], "0103": ["BLR-01", "BLR-03"],
                 "0123": ["BLR-01", "BLR-02", "BLR-03"], "0203": ["BLR-02", "BLR-03"]}
GROUPS = {"0102": "GRP-0102", "0103": "GRP-0103", "0123": "GRP-0123", "0203": "GRP-0203"}

def boilers_of(app: str) -> list[str]:
    m = re.match(r"^(\d{4})", app)
    if not m:
        return ["BLR-01", "BLR-02", "BLR-03"]
    code = m.group(1)
    if code in GROUP_BOILERS:
        return GROUP_BOILERS[code]
    return ["BLR-01", "BLR-02", "BLR-03"]

def app_id(app: str) -> str:
    if app == "热电0821":
        return "RTO-FCJ-LEGACY"
    return "RTO-" + re.sub(r"控制器$", "", app)

def write(e: dict):
    p = os.path.join(OUT, e["id"] + ".yaml")
    if os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            if not f.readline().startswith(GEN_TAG):
                return False
    body = yaml.safe_dump(e, allow_unicode=True, sort_keys=False, default_flow_style=False)
    with open(p, "w", encoding="utf-8") as f:
        f.write(HEADER)
        f.write(body)
    return True

def main():
    # 清理上次生成的实体（保留人工文件：首行带 # hand）
    for fn in os.listdir(OUT):
        if not fn.endswith(".yaml"):
            continue
        p = os.path.join(OUT, fn)
        with open(p, encoding="utf-8") as f:
            first = f.readline()
        if first.startswith(GEN_TAG):
            os.remove(p)
    n = 0
    # 全厂
    n += write({"id": "PLT-FCJ", "kind": "plant", "name_cn": "江苏富春江环保热电",
                "aliases": ["富春江热电", "热电0821"], "status": "运行",
                "note": "现场工程主体。三台循环流化床锅炉，RTO 按炉组合部署。",
                "refs": {"boilers": ["BLR-01", "BLR-02", "BLR-03"]}, "props": {"site": "江苏"}})
    # 锅炉
    for num, bid in BOILERS.items():
        n += write({"id": bid, "kind": "boiler", "name_cn": "%s#循环流化床锅炉" % num.lstrip("0"),
                    "aliases": [], "status": "运行",
                    "note": "铭牌与运行限值来自说明书 docx / 运行规程（2026-11-25）；109J、81J96 图册 11 张 DWG 已于 2026-11-26 转矢量文本并数字化（SRC-091~112）；热力计算书、水循环/阻力计算书仍缺。",
                    "refs": {"plant": ["PLT-FCJ"]}, "props": {"type": "CFB"}})
    # 炉组合
    for code, gid in GROUPS.items():
        bs = GROUP_BOILERS[code]
        n += write({"id": gid, "kind": "group",
                    "name_cn": "+".join(b.replace("BLR-0", "") + "#" for b in bs) + " 炉组合",
                    "aliases": [code], "status": "运行",
                    "note": "RTO 优化应用按炉组合部署，组合内的炉共用一次优化任务。",
                    "refs": {"boilers": bs, "plant": ["PLT-FCJ"]},
                    "props": {"code": code}})
    # 应用
    apps = read_csv("rto_apps.csv")
    for a in apps:
        aid = app_id(a["app"])
        bs = boilers_of(a["app"])
        refs = {"boilers": bs, "plant": ["PLT-FCJ"]}
        m = re.match(r"^(\d{4})", a["app"])
        if m and m.group(1) in GROUPS:
            refs["group"] = [GROUPS[m.group(1)]]
        n += write({"id": aid, "kind": "app", "name_cn": a["app"],
                    "aliases": [a["app"]], "status": "运行",
                    "note": "厂家实时优化应用工程导出（off_*.csv 配置 + ONNX 模型）。",
                    "refs": refs,
                    "props": {"family": a["family"], "app_name": a["app"],
                              "variants": a["variants"]}})
    # 模型（每个应用只收最新变体里的模型，最多 3 个，避免版本快照淹没知识库）
    models = read_csv("rto_models.csv")
    by_app = {}
    for m in models:
        by_app.setdefault(m["app"], []).append(m)
    for app, rows in by_app.items():
        latest = {}
        for m in rows:
            latest[m["model_name"]] = m  # 后出现的覆盖先出现的
        picked = sorted(latest.values(), key=lambda m: m["create_time"], reverse=True)[:3]
        for m in picked:
            mid = "MDL-" + re.sub(r"[^A-Z0-9]+", "-", (app + "-" + m["model_name"]).upper()).strip("-")
            n += write({"id": mid, "kind": "model", "name_cn": m["model_name"],
                        "aliases": [m["model_name"]], "status": "未知",
                        "note": m["description"] or "",
                        "refs": {"app": [app_id(app)]},
                        "props": {"original_file": m["original_file"], "create_time": m["create_time"],
                                  "inputs": m["inputs"], "outputs": m["outputs"],
                                  "variant": m["variant"]}})
    # 变量（按语义归并，去掉历史 COM_*）
    vars_ = read_csv("rto_variables.csv")
    semantics = {}
    for v in vars_:
        name = v["variable"]
        if re.match(r"^B0\d_COM_(IN|OUT)\d+$", name):
            continue
        suffix = re.sub(r"^B0\d_", "", name)
        semantics.setdefault(suffix, []).append(name)
    for sem, syms in sorted(semantics.items()):
        vid = "VAR-" + sem.upper().replace("_", "-")
        n += write({"id": vid, "kind": "var", "name_cn": sem,
                    "aliases": syms, "status": "未知",
                    "note": "语义按厂家变量命名推定；中文含义与单位待现场确认（docs/plan/05）。",
                    "refs": {}, "props": {"symbols": ", ".join(syms)}})
    # 数据集
    datasets = [("B2R1L", "热电0821/B2 RTO L数据/B2R1L 2026.08.26.14.00.00-2026.09.16.14.00.00.csv", "BLR-02"),
                ("B2R2L", "热电0821/B2 RTO L数据/B2R2L 2026.08.26.14.00.00-2026.09.16.14.00.00.csv", "BLR-02"),
                ("B2R3L", "热电0821/B2 RTO L数据/B2R3L 2026.08.26.14.00.00-2026.09.16.14.00.00.csv", "BLR-02"),
                ("B3R1L", "热电0821/B3 RTO L数据/B3R1L 2026.08.26.14.00.00-2026.09.16.14.00.00.csv", "BLR-03"),
                ("B3R2L", "热电0821/B3 RTO L数据/B3R2L 2026.08.26.14.00.00-2026.09.16.14.00.00.csv", "BLR-03"),
                ("B3R3L", "热电0821/B3 RTO L数据/B3R3L 2026.08.26.14.00.00-2026.09.16.14.00.00.csv", "BLR-03")]
    for ds, path, boiler in datasets:
        n += write({"id": "DS-" + ds, "kind": "dataset", "name_cn": "%s 历史数据" % ds,
                    "aliases": [ds], "status": "运行",
                    "note": "DCS 历史导出，GBK 编码，20 s 采样；列名为 DCS 位号。",
                    "refs": {"boilers": [boiler], "plant": ["PLT-FCJ"]}, "props": {"path": path}})
    # 位号
    for t in read_csv("tags.csv"):
        dcs = t["tag"]
        tid = "TAG-" + re.sub(r"[^A-Z0-9]+", "-", dcs.upper()).strip("-")
        dss = [x.strip() for x in t["datasets"].split("|") if x.strip()]
        n += write({"id": tid, "kind": "tag", "name_cn": dcs, "aliases": [], "status": "未知",
                    "note": "位号含义按缩写推定，待现场确认（docs/plan/05）。",
                    "refs": {"datasets": ["DS-" + d for d in dss]}, "props": {"dcs_name": dcs}})
    print("entities written:", n)

if __name__ == "__main__":
    main()
