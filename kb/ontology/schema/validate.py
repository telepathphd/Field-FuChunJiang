# -*- coding: utf-8 -*-
"""质量门 kb_validate.py：ID 语法、来源存在、断言主体存在、单位合规、引用闭合。"""
from __future__ import annotations

import re
import sys
from collections import Counter

from kb.ontology.schema import load
from kb.ontology.schema.ids import ID_PATTERNS, ENTITY_KINDS
from kb.ontology.schema.models import PREDICATE_UNITS


def main() -> int:
    errs: list[str] = []
    warns: list[str] = []
    reg = load.registry()
    src_ids = {s.id for s in reg.sources}
    ents = load.entities()
    clms = load.claims()

    # 1) 实体 ID 语法
    for ident, e in ents.items():
        pat = ID_PATTERNS.get(e.kind.value)
        if pat is None:
            errs.append("未知实体类别 %s（%s）" % (e.kind, ident))
        elif not pat.match(ident):
            errs.append("实体 ID 不合语法：%s（kind=%s）" % (ident, e.kind.value))
        if ident != e.id:
            errs.append("文件名与 ID 不一致：%s vs %s" % (ident, e.id))

    # 2) 引用闭合
    for ident, e in ents.items():
        for field, vals in e.refs.items():
            for v in vals:
                if v not in ents:
                    errs.append("引用不存在：%s.%s -> %s" % (ident, field, v))

    # 3) 断言
    by_id = {c.id: c for c in clms}
    seen = set()
    for c in clms:
        if c.id in seen:
            errs.append("断言 ID 重复：%s" % c.id)
        seen.add(c.id)
        if not ID_PATTERNS["claim"].match(c.id):
            errs.append("断言 ID 不合语法：%s" % c.id)
        if not ID_PATTERNS["source"].match(c.source):
            errs.append("断言来源不合语法：%s" % c.id)
        elif c.source not in src_ids:
            errs.append("断言来源不存在：%s -> %s" % (c.id, c.source))
        if c.subject not in ents:
            errs.append("断言主体不存在：%s -> %s" % (c.id, c.subject))
        units = PREDICATE_UNITS.get(c.predicate, "MISSING")
        if units == "MISSING":
            errs.append("未登记谓词：%s（%s）" % (c.predicate, c.id))
        elif units and c.unit not in units:
            errs.append("单位不合规：%s %s=%s（允许 %s）" % (c.id, c.predicate, c.unit, sorted(units)))
        if c.status.value == "冲突" and not c.conflicts_with:
            warns.append("冲突断言没写 conflicts_with：%s" % c.id)
        for other in c.conflicts_with:
            if other == c.id:
                errs.append("断言自指为冲突：%s" % c.id)
            elif other not in by_id:
                errs.append("conflicts_with 指向不存在的断言：%s -> %s" % (c.id, other))
            elif by_id[other].subject != c.subject:
                warns.append("冲突双方主体不同：%s(%s) vs %s(%s)" % (c.id, c.subject, other, by_id[other].subject))
        if c.locator.strip() in ("", "#file") and c.confidence.value in ("A", "B"):
            warns.append("A/B 级断言定位太粗：%s %s" % (c.id, c.locator))

    # 4) 覆盖度：每个实体至少一条断言，或显式标 unresolved
    no_claim = [i for i in ents if i.startswith(("BLR-", "RTO-", "MDL-", "VAR-", "DS-"))]
    have = {c.subject for c in clms}
    for i in no_claim:
        if i not in have:
            warns.append("实体没有断言：%s（若确实无数值事实，在实体 note 里写明）" % i)

    # 5) 统计
    stat = Counter(c.status.value for c in clms)
    conf = Counter(c.confidence.value for c in clms)
    print("实体 %d，断言 %d，来源 %d" % (len(ents), len(clms), len(src_ids)))
    print("断言状态：%s" % dict(stat))
    print("置信度：%s" % dict(conf))
    for w in warns[:40]:
        print("[WARN] " + w)
    if len(warns) > 40:
        print("[WARN] ... 另有 %d 条" % (len(warns) - 40))
    for e in errs:
        print("[ERR ] " + e)
    print("结果：%s" % ("通过" if not errs else "失败 %d 条" % len(errs)))
    return 0 if not errs else 1


if __name__ == "__main__":
    sys.exit(main())
