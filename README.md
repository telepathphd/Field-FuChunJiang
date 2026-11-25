# 江苏富春江环保热电 · 实时优化（RTO）现场工程知识库

本目录把一个现场工程的散乱资料（RTO 应用工程导出、历史数据、运行日志、锅炉说明书/图纸）
整理成**可检索、可校验、可复现**的知识库。做法与同目录下其他现场工程
（`大为制氨蒸汽平衡`、`大庆油田RTO`、`XinYangFeng_Gasifier`）一致：

- **原始资料只读**：`热电0821/` 与 `模型开发清单收集2.zip` 不动，登记与 SHA256 在 `kb/registry/sources.yaml`。
- **一切数字都是断言**：每个数值都带 `CLM-` 编号、单位、置信度、状态和 `SRC-编号#定位`。
- **一实体一页**：`kb/pages/{编号}.md` 由生成器写出，人能读、Agent 能引。
- **入口是索引**：从 [`kb/INDEX.md`](kb/INDEX.md) 进，词义查 [`kb/glossary.md`](kb/glossary.md)。

## 现状（2026-11-25）

| 指标 | 数量 |
|---|---:|
| 已登记来源（含 SHA256） | 141 个文件 / 目录，6.98 GB（15 份说明书/规程 docx + 4 份 3# 炉系统图转写 + 11 张 1#/2# 炉 DWG + 14 张脱硝 DWG 及其转写 + 4 份 DCS 画面转写 + 5 个截图/图纸包） |
| 实体 | 179（全厂 1、锅炉 3、炉组合 4、子系统 7、设备 28、集箱 2、优化应用 14、ROM 模型 31、变量 37、数据集 7、位号 45） |
| 断言 | 757（采用 557、待核 194、冲突 3、弃用 3；A 24 / B 636 / C 97） |
| DCS 画面读数 | 1833 条 / 28 个工况点（`kb/registry/dcs_snapshots.csv`） |
| RTO 配置 | 14 个应用对象、31 份导出、87 个变量、2622 条模型端口、91 个计算脚本 |
| 1#/2# 图册转写 | 11 张 DWG（109J/81J96）→ 矢量文本，158 条断言（`CLM-950001~950158`）；39 个测点同时落表 `kb/registry/measurement_points_109j.csv` |
| 脱硝图纸转写 | 14 张 DWG（1#/2# SNCR，2014 浙江浩普）+ 设备清单 xls → 矢量文本，18 条断言（`CLM-960001~960018`） |
| 设备协议与计算书 | 冷渣机/床下点火协议 28 条（`CLM-980001~980014`）、安全阀计算书 8 条（`CLM-970001~970008`）、燃油点火说明书 5 条、异厂模板订正 2 条 |

## 常用命令

```bash
python tools/p1_registry.py      # 扫描 raw，登记来源与哈希
python tools/p1_rto.py           # 解析 raw/rto 的 off_*.csv → kb/registry/*.csv
python tools/p1_entities.py      # 生成实体 YAML
python tools/p1_claims.py        # 生成断言 YAML（按来源分文件）
python tools/p1_sources_text.py  # 把 docx 文本落到 kb/sources/SRC-xxx/text.md
python tools/p1_claims_manual.py # 锅炉铭牌与运行限值的人工断言（CLM-910001 起）
python tools/p1_diagrams.py      # 3#炉系统图转写 → 设备/子系统实体 + 拓扑草图（CLM-930001 起，OCR 一律待核）
python tools/p1_dcs_screens.py   # DCS 画面转写 → 快照表 + 脱硝实体/工况断言（CLM-940001 起，读数一律待核）
python tools/p1_pages.py         # 生成 kb/pages/*.md 与 kb/INDEX.md
python -m kb.ontology.schema.validate   # 质量门：ID/来源/单位/引用闭合
```

## 目录

| 路径 | 内容 |
|---|---|
| `raw/` | 解包出来的 RTO 配置（`raw/rto/`）、文档（`raw/extracted/`）；原始 zip 仍在 `热电0821/` |
| `kb/registry/` | 来源登记、RTO 配置规整表、位号表、收资清单、单位约定、DCS 画面快照表 |
| `kb/ontology/` | schema（pydantic 真源）、实体 YAML、断言 YAML |
| `kb/pages/` | 每个实体一页（生成物） |
| `docs/plan/` | 00 总体计划、01 资料盘点与缺口、02 知识库与本体设计、05 待现场确认问题 |
| `tools/` | 上述生成器与校验器 |

## 已知缺口（详见 `docs/plan/01`）

1. 锅炉铭牌与限值（8 份 docx，`SRC-063~073`）、3# 炉系统图（4 份转写，`SRC-078~081`）、1#/2# 炉 109J/81J96 图册（11 张 DWG → 矢量文本，`SRC-091~112`）、DCS 画面（4 份转写，`SRC-085~087`/`SRC-090`，28 个工况点）已入库；**热力计算书、水循环/汽水阻力计算书仍缺**。3# 炉系统图数值来自图纸 OCR（待核/C），1#/2# 图册为矢量文本直读（采用/B，仅单位推定与标注归属待核），画面读数为画面显示值（待核/B~C）。
2. RTO 变量只按命名推定语义，**中文含义、单位、量程未经现场确认**（`docs/plan/05` Q2）。
3. 45 个 DCS 位号的缩写含义未确认；历史数据单位缺列。
4. 运行日志（4.35 GB）已登记但尚未做事件抽取（投运/切除、约束触发、优化周期）。
