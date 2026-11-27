# B03_NDL_AS_PV.AV_14#（TAG-B03-NDL-AS-PV-AV-14）

> 位号 · 状态 未知

位号含义按缩写推定，待现场确认（docs/plan/05）。

## 结构属性

| 字段 | 值 |
|---|---|
| `dcs_name` | B03_NDL_AS_PV.AV_14# |

## 关系

- **datasets**：[DS-B3R1L](DS-B3R1L.md)

## 断言（4 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-995032` | `meaning_cn` | 主蒸汽温度 |  |  | 采用 | B | SRC-154 `kb/registry/tag_mapping.csv#tag=B03_NDL_AS_PV.AV_14#` |
| `CLM-968035` | `unit` | ℃ |  |  | 采用 | B | SRC-171 `kb/registry/dcs_points.csv#pn=B03_NDL_AS_PV` |
| `CLM-968036` | `range` | 0~1200 | ℃ |  | 采用 | B | SRC-171 `kb/registry/tag_dcs_ranges.csv#tag=B03_NDL_AS_PV.AV_14#` |
| `CLM-968037` | `dcs_desc` | 3#炉_二级减温_主调_测量值处理后 |  |  | 采用 | B | SRC-171 `kb/registry/dcs_points.csv#pn=B03_NDL_AS_PV` |

### 断言说明

- `CLM-995032`：训练时序工作表第 2 行的中文含义（训练时序/B01+B02+B03）；单位推定 ℃（rom meta 关键词规则）；对应 RTO 变量 B01_main_steam_temp | B02_main_steam_temp | B03_main_steam_temp（单位码 0，优化上限 539.7755555555555/542.7133333333334/544.2066666666666/554.2677777777777）
- `CLM-968035`：DCS 组态，点描述：3#炉_二级减温_主调_测量值处理后（站号 23，模拟量输入）；与 rom meta 关键词提示 ℃ 一致
- `CLM-968036`：DCS 组态，点描述：3#炉_二级减温_主调_测量值处理后（站号 23，模拟量输入）；量程为组态值，表压/绝压口径未确认，不换算
- `CLM-968037`：DCS 组态，点描述：3#炉_二级减温_主调_测量值处理后（站号 23，模拟量输入）

