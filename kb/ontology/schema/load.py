# -*- coding: utf-8 -*-
"""读知识库：实体、断言、来源。不做校验，校验在 validate.py。"""
from __future__ import annotations

import json
import os
from pathlib import Path

from kb.ontology.schema.models import Claim, ClaimFile, Entity, SourceRegistry

ROOT = Path(__file__).resolve().parents[3]


def registry() -> SourceRegistry:
    p = ROOT / "kb" / "registry" / "sources.yaml"
    txt = p.read_text(encoding="utf-8")
    body = txt.split("\n", 2)[2]
    return SourceRegistry.model_validate(json.loads(body))


def entities() -> dict[str, Entity]:
    out: dict[str, Entity] = {}
    d = ROOT / "kb" / "ontology" / "entities"
    for fp in sorted(d.glob("*.yaml")):
        e = Entity.model_validate(_yaml(fp))
        if e.id in out:
            raise SystemExit("实体 ID 重复：%s（%s）" % (e.id, fp.name))
        out[e.id] = e
    return out


def claims() -> list[Claim]:
    out: list[Claim] = []
    d = ROOT / "kb" / "ontology" / "claims"
    for fp in sorted(d.glob("*.yaml")):
        cf = ClaimFile.model_validate(_yaml(fp))
        for c in cf.claims:
            out.append(c)
    return out


def _yaml(fp: Path):
    """最小 YAML 读取：统一走 pyyaml；没有就报错，不静默降级。"""
    import yaml
    return yaml.safe_load(fp.read_text(encoding="utf-8"))
