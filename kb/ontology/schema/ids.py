# -*- coding: utf-8 -*-
"""标识符语法（知识库真源）。改这里就等于改编号规则，必须同时改 docs/plan/02。

前缀：
  SRC-  来源文件（kb/registry/sources.yaml）；SRC-001，子来源 SRC-001-01
  CLM-  事实断言（kb/ontology/claims/*.yaml）
  PLT-  全厂
  BLR-  锅炉（01..03）
  GRP-  锅炉组合（RTO 的“炉组合”分组）
  RTO-  实时优化应用工程对象
  MDL-  ROM 模型（ONNX）
  VAR-  RTO 标准变量（跨对象复用的语义，如 COAL-FEED）
  TSK-  优化任务
  DS-   数据集（B2/B3 RTO L 数据等）
  TAG-  DCS 位号
  MODE- 工况（负荷档/运行方式）
  WIN-  稳态时间窗
"""
from __future__ import annotations

import re

ID_PATTERNS: dict[str, re.Pattern[str]] = {
    "plant": re.compile(r"^PLT-[A-Z][A-Z0-9]{1,16}$"),
    "boiler": re.compile(r"^BLR-0[1-9]$"),
    "group": re.compile(r"^GRP-\d{4}$"),
    "app": re.compile(r"^RTO-[A-Z0-9]+(?:-[A-Z0-9]+)*$"),
    "model": re.compile(r"^MDL-[A-Z0-9]+(?:-[A-Z0-9]+)*$"),
    "var": re.compile(r"^VAR-[A-Z0-9]+(?:-[A-Z0-9]+)*$"),
    "task": re.compile(r"^TSK-[A-Z0-9]+(?:-[A-Z0-9]+)*$"),
    "dataset": re.compile(r"^DS-[A-Z0-9]+(?:-[A-Z0-9]+)*$"),
    "eqp": re.compile(r"^EQP-[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)*$"),
    "header": re.compile(r"^HDR-[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)*$"),
    "system": re.compile(r"^SYS-[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)*$"),
    "tag": re.compile(r"^TAG-[A-Z0-9]+(?:[._\-][A-Z0-9#]+)*$"),
    "mode": re.compile(r"^MODE-[A-Z0-9]+(?:-[A-Z0-9]+)*$"),
    "window": re.compile(r"^WIN-\d{8}T\d{4}-\d+m$"),
    "claim": re.compile(r"^CLM-\d{6}$"),
    "source": re.compile(r"^SRC-\d{3}(?:-\d{2})?$"),
}

KIND_TITLE = {
    "plant": "全厂", "boiler": "锅炉", "group": "炉组合", "app": "实时优化应用",
    "model": "ROM 模型", "var": "RTO 变量", "task": "优化任务", "dataset": "数据集",
    "tag": "位号", "mode": "工况", "window": "稳态窗口",
    "eqp": "设备/部件", "header": "集箱/母管", "system": "子系统",
}

ENTITY_KINDS = ("plant", "boiler", "group", "app", "model", "var", "task", "dataset", "tag",
                "mode", "window", "eqp", "header", "system")


def classify(ident: str) -> str | None:
    for kind in ENTITY_KINDS + ("claim", "source"):
        if ID_PATTERNS[kind].match(ident):
            return kind
    return None


def check(ident: str) -> bool:
    return classify(ident) is not None
