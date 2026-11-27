# B03_OPT_PC_DK.AV_14#（TAG-B03-OPT-PC-DK-AV-14）

> 位号 · 状态 未知

位号含义按缩写推定，待现场确认（docs/plan/05）。

## 结构属性

| 字段 | 值 |
|---|---|
| `dcs_name` | B03_OPT_PC_DK.AV_14# |

## 关系

- **datasets**：[DS-B3R2L](DS-B3R2L.md)

## 断言（3 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-995035` | `meaning_cn` | 煤热值 |  |  | 采用 | B | SRC-154 `kb/registry/tag_mapping.csv#tag=B03_OPT_PC_DK.AV_14#` |
| `CLM-968041` | `range` | 0~100 |  |  | 采用 | B | SRC-171 `kb/registry/tag_dcs_ranges.csv#tag=B03_OPT_PC_DK.AV_14#` |
| `CLM-968042` | `dcs_desc` | 3#炉_能耗_燃料基低位发热量 |  |  | 采用 | B | SRC-171 `kb/registry/dcs_points.csv#pn=B03_OPT_PC_DK` |

### 断言说明

- `CLM-995035`：训练时序工作表第 2 行的中文含义（训练时序/B01+B02+B03）；未在 RTO 变量表里找到同名中文，可能该量未进优化
- `CLM-968041`：DCS 组态，点描述：3#炉_能耗_燃料基低位发热量（站号 13，模拟量设定/内部）；量程为组态值，表压/绝压口径未确认，不换算
- `CLM-968042`：DCS 组态，点描述：3#炉_能耗_燃料基低位发热量（站号 13，模拟量设定/内部）

