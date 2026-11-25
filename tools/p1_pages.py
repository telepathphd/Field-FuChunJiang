# -*- coding: utf-8 -*-
"""P1.5 生成页面与索引：kb/pages/*.md、kb/INDEX.md。再跑会覆盖。"""
from __future__ import annotations
import os, sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from kb.ontology.schema import load
from kb.ontology.schema.ids import KIND_TITLE
from kb.ontology.schema.models import EntityKind

PAGES = ROOT / "kb" / "pages"
PAGES.mkdir(parents=True, exist_ok=True)
BT = chr(96)
KIND_ORDER = [EntityKind.plant, EntityKind.boiler, EntityKind.group,
              EntityKind.system, EntityKind.eqp, EntityKind.header,
              EntityKind.app, EntityKind.model, EntityKind.var, EntityKind.dataset,
              EntityKind.tag, EntityKind.task, EntityKind.mode, EntityKind.window]


def fmt(v) -> str:
    if isinstance(v, float):
        return "%.6g" % v
    return str(v)


def page(e, clms, ents) -> str:
    out = []
    out.append("# %s（%s）\n" % (e.name_cn, e.id))
    out.append("> %s · 状态 %s\n" % (KIND_TITLE.get(e.kind.value, e.kind.value), e.status))
    if e.note:
        out.append(e.note + "\n")
    if e.aliases:
        out.append("**别名**：%s\n" % "、".join(e.aliases))
    if e.props:
        out.append("## 结构属性\n")
        out.append("| 字段 | 值 |")
        out.append("|---|---|")
        for k, v in e.props.items():
            out.append("| %s%s%s | %s |" % (BT, k, BT, v))
        out.append("")
    if e.refs:
        out.append("## 关系\n")
        for k, vs in e.refs.items():
            links = "、".join("[%s](%s.md)" % (v, v) if v in ents else "%s%s%s" % (BT, v, BT) for v in vs)
            out.append("- **%s**：%s" % (k, links))
        out.append("")
    out.append("## 断言（%d 条）\n" % len(clms))
    if clms:
        out.append("| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |")
        out.append("|---|---|---|---|---|---|---|---|")
        for c in clms:
            out.append("| %s%s%s | %s%s%s | %s | %s | %s | %s | %s | %s %s%s%s |" % (
                BT, c.id, BT, BT, c.predicate, BT, fmt(c.value), c.unit, c.mode or "",
                c.status.value, c.confidence.value, c.source, BT, c.locator, BT))
        out.append("")
        notes = [c for c in clms if c.note]
        if notes:
            out.append("### 断言说明\n")
            for c in notes:
                out.append("- %s%s%s：%s" % (BT, c.id, BT, c.note))
            out.append("")
        pairs = [c for c in clms if c.conflicts_with]
        if pairs:
            out.append("### 冲突对\n")
            for c in pairs:
                for other in c.conflicts_with:
                    if c.id < other:
                        out.append("- %s%s%s（%s）↔ %s%s%s（%s）" % (
                            BT, c.id, BT, c.status.value, BT, other, BT,
                            next((x.status.value for x in clms if x.id == other), "跨页")))
            out.append("")
    else:
        out.append("本实体无量值断言；结构事实在上面的属性与关系里。\n")
    return "\n".join(out) + "\n"


def main():
    ents = load.entities()
    clms = load.claims()
    by_subject = defaultdict(list)
    for c in clms:
        by_subject[c.subject].append(c)
    written = 0
    for ident, e in ents.items():
        (PAGES / (ident + ".md")).write_text(page(e, by_subject.get(ident, []), ents), encoding="utf-8")
        written += 1
    for fp in PAGES.glob("*.md"):
        if fp.stem not in ents and fp.stem != "tags":
            fp.unlink()

    tags = sorted([e for e in ents.values() if e.kind == EntityKind.tag], key=lambda x: x.name_cn)
    lines = ["# 位号目录\n", "> 真源 kb/registry/tags.csv；一行一个位号。\n",
             "| 位号（DCS 原名） | 数据集 | 页面 |", "|---|---|---|"]
    for t in tags:
        dss = ", ".join(t.refs.get("datasets", []))
        lines.append("| %s | %s | [%s](%s.md) |" % (t.name_cn, dss, t.id, t.id))
    (PAGES / "tags.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    stat = Counter(c.status.value for c in clms)
    conf = Counter(c.confidence.value for c in clms)
    L = ["# 知识库索引\n",
         "> 由 python tools/p1_pages.py 生成，再跑会覆盖；改数字请改断言后重跑。\n",
         "## 怎么查\n",
         "1. 用下面的实体表或别名表找到编号，打开 kb/pages/{编号}.md。",
         "2. 页里每一行量值都带 CLM- 编号、状态、置信度和 SRC-编号#定位。",
         "3. 来源与哈希在 kb/registry/sources.yaml；RTO 配置的规整表在 kb/registry/*.csv。",
         "4. 词义不明先读 [术语表](glossary.md)。CFBP/CFBPC/BC 控制器、MV/CV/DV、床压差、q_ss 都在那里。",
         "5. 位号先查 [位号目录](pages/tags.md)。",
         "6. 设备/部件、子系统、集箱看 EQP-/SYS-/HDR- 页；流向草图在 kb/ontology/topology_piping.yaml（只表达谁接谁，不是断言）。",
         "7. 待现场确认的问题在 docs/plan/05_待现场确认问题清单.md。\n",
         "## 规模\n",
         "| 指标 | 数量 |", "|---|---:|"]
    L.append("| 实体 | %d |" % len(ents))
    L.append("| 断言 | %d |" % len(clms))
    L.append("| 来源（已登记并哈希） | %d |" % len(load.registry().sources))
    for k, v in stat.most_common():
        L.append("| 断言·%s | %d |" % (k, v))
    for k in sorted(conf):
        L.append("| 置信度 %s | %d |" % (k, conf[k]))
    L.append("")
    L.append("## 别名\n")
    L.append("| 叫法 | 去向 |")
    L.append("|---|---|")
    alias_rows = []
    for e in ents.values():
        for a in e.aliases:
            if a and a != e.name_cn:
                alias_rows.append((a, e.id))
    seen = set()
    for a, ident in sorted(alias_rows):
        if (a, ident) in seen:
            continue
        seen.add((a, ident))
        L.append("| %s | [%s](pages/%s.md) |" % (a, ident, ident))
    L.append("")
    for kind in KIND_ORDER:
        group = sorted([e for e in ents.values() if e.kind == kind], key=lambda x: x.id)
        if not group:
            continue
        L.append("## %s（%d）\n" % (KIND_TITLE.get(kind.value, kind.value), len(group)))
        L.append("| 编号 | 名称 | 断言数 |")
        L.append("|---|---|---:|")
        for e in group:
            L.append("| [%s](pages/%s.md) | %s | %d |" % (e.id, e.id, e.name_cn, len(by_subject.get(e.id, []))))
        L.append("")
    (ROOT / "kb" / "INDEX.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("pages", written, "index ok")


if __name__ == "__main__":
    main()
