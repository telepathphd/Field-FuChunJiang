# B03_BFP_AS_PV.AV_14#（TAG-B03-BFP-AS-PV-AV-14）

> 位号 · 状态 未知

位号含义按缩写推定，待现场确认（docs/plan/05）。

## 结构属性

| 字段 | 值 |
|---|---|
| `dcs_name` | B03_BFP_AS_PV.AV_14# |

## 关系

- **datasets**：[DS-B3R2L](DS-B3R2L.md)

## 断言（4 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-995023` | `meaning_cn` | 炉膛负压 |  |  | 采用 | B | SRC-154 `kb/registry/tag_mapping.csv#tag=B03_BFP_AS_PV.AV_14#` |
| `CLM-968010` | `unit` | Pa |  |  | 采用 | B | SRC-171 `kb/registry/dcs_points.csv#pn=B03_BFP_AS_PV` |
| `CLM-968011` | `range` | -3000~3000 | Pa |  | 采用 | B | SRC-171 `kb/registry/tag_dcs_ranges.csv#tag=B03_BFP_AS_PV.AV_14#` |
| `CLM-968012` | `dcs_desc` | 3#炉_引风_炉膛负压_测量值处理后 |  |  | 采用 | B | SRC-171 `kb/registry/dcs_points.csv#pn=B03_BFP_AS_PV` |

### 断言说明

- `CLM-995023`：训练时序工作表第 2 行的中文含义（训练时序/B01+B02+B03）；单位推定 Pa（rom meta 关键词规则）；未在 RTO 变量表里找到同名中文，可能该量未进优化
- `CLM-968010`：DCS 组态，点描述：3#炉_引风_炉膛负压_测量值处理后（站号 13，模拟量输入）；与 rom meta 关键词提示 Pa 一致
- `CLM-968011`：DCS 组态，点描述：3#炉_引风_炉膛负压_测量值处理后（站号 13，模拟量输入）；量程为组态值，表压/绝压口径未确认，不换算
- `CLM-968012`：DCS 组态，点描述：3#炉_引风_炉膛负压_测量值处理后（站号 13，模拟量输入）

