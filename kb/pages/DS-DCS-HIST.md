# DCS 历史数据（17 天，1 s 原始 / 20 s 规整）（DS-DCS-HIST）

> 数据集 · 状态 未知

仓库外的 DCS 历史库：每天 144 个 10 min 的 ANAHIST（2061 个模拟量点，period=2）、144 个 DIGHIST（1064 个数字量点）、144 个 STRHIST（dcsdat 不支持，不需要）。本库用 dcsdat 只取清单里的 166 个点、只留 period=2，聚合成 20 s 表。数据只读留在原盘，仓库里是派生表。

**别名**：D:/DCS_Hist/FuChunJiang_ReDian

## 结构属性

| 字段 | 值 |
|---|---|
| `source` | SRC-172 |
| `external_path` | D:/DCS_Hist/FuChunJiang_ReDian |
| `window_cst` | 20261110~20261126 ~ 16:59 |
| `tables` | kb/registry/dcs_hist_20s.csv.gz、dcs_hist_dig20s.csv.gz、dcs_hist_varstats.csv、dcs_hist_inventory.csv、dcs_hist_need.csv、dcs_load_bands.csv、dcs_steady_points.csv |
| `tool` | tools/p43_dcs_hist_need.py + dcsdat + tools/p44_dcs_hist_series.py |

## 关系

- **plant**：[PLT-FCJ](PLT-FCJ.md)
- **boilers**：[BLR-03](BLR-03.md)

## 断言（6 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-969001` | `row_count` | 72120 | 行 |  | 采用 | A | SRC-172 `kb/registry/dcs_hist_20s.csv.gz` |
| `CLM-969002` | `column_count` | 166 | 列 |  | 采用 | A | SRC-172 `kb/registry/dcs_hist_need.csv` |
| `CLM-969003` | `sample_interval_s` | 20 | s |  | 采用 | A | SRC-172 `kb/registry/dcs_hist_20s.csv.gz` |
| `CLM-969004` | `span_days` | 17 | 天 |  | 采用 | A | SRC-172 `kb/registry/dcs_hist_inventory.csv` |
| `CLM-969005` | `note_text` | 覆盖 2026-11-10 00:00 ~ 2026-11-26 16:59（北京时间）。.dat 文件头写的是 UTC，dcsdat 输出已换算；STRHIST（字符串历史，144 个/天）dcsdat 不支持、本身也不需要；DIGLONG（分钟级计数）未用。数据只读留在 D:/DCS_Hist，仓库里只放 20 s 表与统计表。 |  |  | 采用 | A | SRC-172 `kb/registry/dcs_hist_scope.csv` |
| `CLM-969006` | `note_text` | 154 个模拟量里有 40 个（26.0%）在整段窗口内是常数（唯一值=1），其中按物理量本该变化的是死点：AIBG_AI58031、AIBG_AI58041、AIBG_AI58074、AIBG_AN600101、AIBG_AN620101、AIBG_ASLJ_58、AIBG_TC58051、AIBG_TC58052、AIBG_TC58053、B01_MSF_AS_PV、B01_MSF_AS_SP、B01_OPT_PC_NG1、B01_OPT_PC_NG2、B03_BOC_AS_SP1。判死点只看数值，具体是停运、未投用还是坏质量待现场确认。 |  |  | 待核 | B | SRC-172 `kb/registry/dcs_hist_varstats.csv` |

### 断言说明

- `CLM-969001`：20 s 表（17 天，20261110~20261126），由 dcsdat 从每 10 min 的 ANAHIST 文件（1 s × 600 行）聚合而来；原始 1 s 行数约 1442400
- `CLM-969002`：取数清单 166 个点名（154 模拟量 + 12 数字量）；DCS 每个文件有 2061 个模拟量点，清单是按三炉模型/RTO/脱硝需要挑出来的子集
- `CLM-969003`：原始 period=2 是 1 s；20 s 桶内取均值，与训练时序 xlsx 的 20 s 对齐
- `CLM-969004`：每天 144 个 10 min 的 ANAHIST + 144 个 DIGHIST；每天补足 4320 行（=24 h ÷ 20 s），最后一天（20261126）只到 16:59，缺 440.0 分钟
- `CLM-969005`：复现命令：--only-period 2 --parquet --no-csv --workers 16（见 dcs_hist_scope.csv 的 command 行）
- `CLM-969006`：常数≠坏点：煤质化验值、效率日平均本来就可能长时间不变；NOx/SCR 这类随负荷变化的量恒 0 才是可疑

