# B03_FWT_AS_PV1.AV_14#（TAG-B03-FWT-AS-PV1-AV-14）

> 位号 · 状态 未知

位号含义按缩写推定，待现场确认（docs/plan/05）。

## 结构属性

| 字段 | 值 |
|---|---|
| `dcs_name` | B03_FWT_AS_PV1.AV_14# |

## 关系

- **datasets**：[DS-B3R1L](DS-B3R1L.md)

## 断言（4 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-995028` | `meaning_cn` | 给水温度 |  |  | 采用 | B | SRC-154 `kb/registry/tag_mapping.csv#tag=B03_FWT_AS_PV1.AV_14#` |
| `CLM-968024` | `unit` | ℃ |  |  | 采用 | B | SRC-171 `kb/registry/dcs_points.csv#pn=B03_FWT_AS_PV1` |
| `CLM-968025` | `range` | 0~400 | ℃ |  | 采用 | B | SRC-171 `kb/registry/tag_dcs_ranges.csv#tag=B03_FWT_AS_PV1.AV_14#` |
| `CLM-968026` | `dcs_desc` | 3#炉_给水_温度_测量值1 |  |  | 采用 | B | SRC-171 `kb/registry/dcs_points.csv#pn=B03_FWT_AS_PV1` |

### 断言说明

- `CLM-995028`：训练时序工作表第 2 行的中文含义（训练时序/B01+B02+B03）；单位推定 ℃（rom meta 关键词规则）；对应 RTO 变量 B01_feedwater_temp | B02_feedwater_temp | B03_feedwater_temp（单位码 0，优化上限 161.99444444444444/180.0/200.0/208.28777777777776/215.53）
- `CLM-968024`：DCS 组态，点描述：3#炉_给水_温度_测量值1（站号 23，模拟量输入）；与 rom meta 关键词提示 ℃ 一致
- `CLM-968025`：DCS 组态，点描述：3#炉_给水_温度_测量值1（站号 23，模拟量输入）；量程为组态值，表压/绝压口径未确认，不换算
- `CLM-968026`：DCS 组态，点描述：3#炉_给水_温度_测量值1（站号 23，模拟量输入）

