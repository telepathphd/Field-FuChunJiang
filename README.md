# 江苏富春江环保热电 · 实时优化（RTO）现场工程知识库

本目录把一个现场工程的散乱资料（RTO 应用工程导出、历史数据、运行日志、锅炉说明书/图纸）
整理成**可检索、可校验、可复现**的知识库。做法与同目录下其他现场工程
（`大为制氨蒸汽平衡`、`大庆油田RTO`、`XinYangFeng_Gasifier`）一致：

- **原始资料只读**：`热电0821/`、`热电8月前/` 与 `模型开发清单收集2.zip` 不动，登记与 SHA256 在 `kb/registry/sources.yaml`。`热电8月前/` 尚未登记。
- **一切数字都是断言**：每个数值都带 `CLM-` 编号、单位、置信度、状态和 `SRC-编号#定位`。
- **一实体一页**：`kb/pages/{编号}.md` 由生成器写出，人能读、Agent 能引。
- **入口是索引**：从 [`kb/INDEX.md`](kb/INDEX.md) 进，词义查 [`kb/glossary.md`](kb/glossary.md)。

## 现状（2026-11-25）

| 指标 | 数量 |
|---|---:|
| 已登记来源（含 SHA256） | 172 个文件 / 目录，26.70 GB（含仓库外 DCS 历史库 17 天 / 17.9 GB，按目录清单哈希登记）（15 份说明书/规程 docx + 4 份 3# 炉系统图转写 + 11 张 1#/2# 炉 DWG + 14 张脱硝 DWG 及其转写 + 4 份 DCS 画面转写 + 1 份 DCS 点表导出 + 5 个截图/图纸包 + 17 张运行参数截图） |
| 实体 | 182（全厂 1、锅炉 3、炉组合 4、子系统 7、设备 28、集箱 2、优化应用 14、ROM 模型 31、变量 37、数据集 10、位号 45） |
| 断言 | 946（采用 732、待核 208、冲突 3、弃用 3；A 75 / B 774 / C 97） |
| DCS 画面读数 | 2215 条 / 39 个快照编号（`kb/registry/dcs_snapshots.csv`） |
| DCS 点表 | 1672 点（模拟量 1244 / 开关量 428，IO 站 10/13/23/40；`kb/registry/dcs_points.csv`）；25 个训练位号拿到组态单位/量程（`tag_dcs_ranges.csv`），7 条组态异常断言 |
| DCS 历史数据 | 17 天（2026-11-10~11-26）、原始 1 s、规整 20 s：72,120 行 × 154 模拟量 + 12 数字量（`kb/registry/dcs_hist_20s.csv.gz`、`dcs_hist_varstats.csv`、`dcs_hist_inventory.csv`、`dcs_hist_need.csv`） |
| RTO 配置 | 14 个应用对象、31 份导出、87 个变量、2622 条模型端口、91 个计算脚本 |
| 1#/2# 图册转写 | 11 张 DWG（109J/81J96）→ 矢量文本，158 条断言（`CLM-950001~950158`）；39 个测点同时落表 `kb/registry/measurement_points_109j.csv` |
| 8 月前补充资料 | `热电8月前/` 13 个来源（`SRC-142~154`）：训练时序 9 个 xlsx（4 种组合、2025-12-09~2026-06-06、20 s、八张表合计 1,356,492 行）、1# 炉历史曲线（6-25~7-24）、7 月 30 日 `0103CFBP` 日志、工程备份；清单在 `kb/registry/training_series_inventory.csv` |
| 运行日志解析 | 16.9 GB / 209 个 `rto_*.log`（含 8 个归档补解 + 0730日志）→ 174,331 个快照、117,312 个运行快照（各实例 5~30 s）、3,400,973 个变量取值点、3 个实例；派生 9 张表 + 事件表（107 条：全厂组合段/实例上下线/低负荷/越限/中断） |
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
python tools/p42_dcs_points.py   # DCS 点表导出 → 点表/分组/站号/位号比对（CLM-968001 起，异常一律待核）
python tools/p43_dcs_hist_need.py  # DCS 历史取数清单（--tags 直接喂 dcsdat）
python tools/p44_dcs_hist_series.py # parquet → 20 s 表 + 变量统计 + 清单（CLM-969001 起）
python tools/p45_dcs_hist_claims.py # DCS 历史断言（规模/口径/死点/封顶）
python tools/p46_dcs_load_bands.py # DCS 20 s → 负荷带/稳态点（给机理模型标定用）
python tools/p1_pages.py         # 生成 kb/pages/*.md 与 kb/INDEX.md
python -m kb.ontology.schema.validate   # 质量门：ID/来源/单位/引用闭合
```

## 目录

| 路径 | 内容 |
|---|---|
| `热电8月前/` | 2026-06-25~07-30 的原始曲线与日志，以及 2025-12-09 起的训练时序原件（`训练时序_20251209/`，Excel 第 2 行带位号含义）。已登记（`SRC-144~154`），清单见 `kb/registry/training_series_inventory.csv` |
| `raw/` | 解包出来的 RTO 配置（`raw/rto/`）、文档（`raw/extracted/`）；原始 zip 仍在 `热电0821/` |
| `kb/registry/` | 来源登记、RTO 配置规整表、位号表、收资清单、单位约定、DCS 画面快照表 |
| `kb/ontology/` | schema（pydantic 真源）、实体 YAML、断言 YAML |
| `kb/pages/` | 每个实体一页（生成物） |
| `docs/plan/` | 00 总体计划、01 资料盘点与缺口、02 知识库与本体设计、05 待现场确认问题、06 gPROMS 建模现场问答清单、07 三炉建模与并联接口、08 三炉现场收资清单 |
| `models/cfb110/` | 2# 炉单炉 gPROMS Process 机理模型（v1.0 基准冻结在 `baseline_v1.0/`） |
| `models/cfb_plant/` | 三炉（1#/2#/3#）模型族：每炉一个 JSON 参数集 + 一套生成器；对拍表在 `parity/` |
| `tools/` | 上述生成器与校验器 |

## 已知缺口（详见 `docs/plan/01`）

1. 锅炉铭牌与限值（8 份 docx，`SRC-063~073`）、3# 炉系统图（4 份转写，`SRC-078~081`）、1#/2# 炉 109J/81J96 图册（11 张 DWG → 矢量文本，`SRC-091~112`）、DCS 画面（4 份转写，`SRC-085~087`/`SRC-090`，28 个工况点）已入库；**热力计算书、水循环/汽水阻力计算书仍缺**。3# 炉系统图数值来自图纸 OCR（待核/C），1#/2# 图册为矢量文本直读（采用/B，仅单位推定与标注归属待核），画面读数为画面显示值（待核/B~C）。
2. RTO 变量的中文含义已由厂家 `Description` 兜底（`kb/registry/rto_runlog_vars.csv`）；`Unit`/`PhysicalType` 仍是枚举码，码表与量程待现场给（`docs/plan/05` Q2）。
3. 45 个 DCS 位号的**含义与单位已解决**（`kb/registry/tag_mapping.csv`，训练时序每表第 2 行：45/45 含义、43/45 单位、16/45 对上 RTO 变量），**组态量程也已拿到 25 个**（`kb/registry/tag_dcs_ranges.csv`，DCS 点表 `SRC-171`）；仍缺 2# 炉 20 个位号的量程、压力**表压/绝压**口径与 DCS 点表地址（`docs/plan/05` Q2、`docs/plan/06` GQ-04/GQ-07）。
4. 运行日志（4.35 GB）已登记但尚未做事件抽取（投运/切除、约束触发、优化周期）。
