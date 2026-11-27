# B03_MFW_P2_PV.AV_14#（TAG-B03-MFW-P2-PV-AV-14）

> 位号 · 状态 未知

位号含义按缩写推定，待现场确认（docs/plan/05）。

## 结构属性

| 字段 | 值 |
|---|---|
| `dcs_name` | B03_MFW_P2_PV.AV_14# |

## 关系

- **datasets**：[DS-B3R1L](DS-B3R1L.md)

## 断言（3 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-995029` | `meaning_cn` | 给水流量 |  |  | 采用 | B | SRC-154 `kb/registry/tag_mapping.csv#tag=B03_MFW_P2_PV.AV_14#` |
| `CLM-968027` | `range` | 0~100 |  |  | 采用 | B | SRC-171 `kb/registry/tag_dcs_ranges.csv#tag=B03_MFW_P2_PV.AV_14#` |
| `CLM-968028` | `dcs_desc` | 3#炉_主给水调节_调节P2_调节量 |  |  | 采用 | B | SRC-171 `kb/registry/dcs_points.csv#pn=B03_MFW_P2_PV` |

### 断言说明

- `CLM-995029`：训练时序工作表第 2 行的中文含义（训练时序/B01+B02+B03）；单位推定 t/h（rom meta 关键词规则）；未在 RTO 变量表里找到同名中文，可能该量未进优化
- `CLM-968027`：DCS 组态，点描述：3#炉_主给水调节_调节P2_调节量（站号 23，模拟量设定/内部）；量程为组态值，表压/绝压口径未确认，不换算
- `CLM-968028`：DCS 组态，点描述：3#炉_主给水调节_调节P2_调节量（站号 23，模拟量设定/内部）

