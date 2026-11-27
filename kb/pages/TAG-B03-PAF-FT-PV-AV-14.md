# B03_PAF_FT_PV.AV_14#（TAG-B03-PAF-FT-PV-AV-14）

> 位号 · 状态 未知

位号含义按缩写推定，待现场确认（docs/plan/05）。

## 结构属性

| 字段 | 值 |
|---|---|
| `dcs_name` | B03_PAF_FT_PV.AV_14# |

## 关系

- **datasets**：[DS-B3R1L](DS-B3R1L.md)

## 断言（4 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-995037` | `meaning_cn` | 一次风 |  |  | 采用 | B | SRC-154 `kb/registry/tag_mapping.csv#tag=B03_PAF_FT_PV.AV_14#` |
| `CLM-968045` | `unit` | km3/h |  |  | 采用 | B | SRC-171 `kb/registry/dcs_points.csv#pn=B03_PAF_FT_PV` |
| `CLM-968046` | `range` | 0~500 | km3/h |  | 采用 | B | SRC-171 `kb/registry/tag_dcs_ranges.csv#tag=B03_PAF_FT_PV.AV_14#` |
| `CLM-968047` | `dcs_desc` | 3#炉_一次风_风量_测量值处理后 |  |  | 采用 | B | SRC-171 `kb/registry/dcs_points.csv#pn=B03_PAF_FT_PV` |

### 断言说明

- `CLM-995037`：训练时序工作表第 2 行的中文含义（训练时序/B01+B02+B03）；单位推定 km3/h（rom meta 关键词规则）；对应 RTO 变量 B01_primary_air_flow | B02_primary_air_flow | B03_primary_air_flow（单位码 0，优化上限 67.18333333333334/68.0/68.08/70.0/71.0911111111111）
- `CLM-968045`：DCS 组态，点描述：3#炉_一次风_风量_测量值处理后（站号 13，模拟量输入）；组态原样写 Km3/h，归一为 km3/h；与 rom meta 关键词提示 km3/h 一致
- `CLM-968046`：DCS 组态，点描述：3#炉_一次风_风量_测量值处理后（站号 13，模拟量输入）；量程为组态值，表压/绝压口径未确认，不换算
- `CLM-968047`：DCS 组态，点描述：3#炉_一次风_风量_测量值处理后（站号 13，模拟量输入）

