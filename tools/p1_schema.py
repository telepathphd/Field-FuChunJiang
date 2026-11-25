# -*- coding: utf-8 -*-
"""导出 JSON Schema（由 pydantic 模型生成）：kb/ontology/schema/jsonschema/*.json
校验：python tools/p1_schema.py --check
"""
from __future__ import annotations
import json, os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from kb.ontology.schema.models import Claim, ClaimFile, Entity, SourceEntry, SourceRegistry  # noqa: E402

OUT = ROOT / "kb" / "ontology" / "schema" / "jsonschema"
MODELS = {"entity": Entity, "claim": Claim, "claim_file": ClaimFile,
          "source": SourceEntry, "sources": SourceRegistry}


def render() -> dict[str, str]:
    out = {}
    for name, model in MODELS.items():
        out[name] = json.dumps(model.model_json_schema(), ensure_ascii=False, indent=1) + "\n"
    return out


def main() -> int:
    check = "--check" in sys.argv
    OUT.mkdir(parents=True, exist_ok=True)
    files = render()
    bad = 0
    for name, text in files.items():
        p = OUT / (name + ".schema.json")
        if check:
            if not p.exists() or p.read_text(encoding="utf-8") != text:
                print("过期：" + p.name)
                bad += 1
        else:
            p.write_text(text, encoding="utf-8")
    if check:
        print("JSON Schema %s" % ("一致" if not bad else "有 %d 个过期" % bad))
        return 0 if not bad else 1
    print("写出 %d 个 schema" % len(files))
    return 0


if __name__ == "__main__":
    sys.exit(main())
