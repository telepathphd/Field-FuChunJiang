# B03_MSP_AS_PV.AV_14#（TAG-B03-MSP-AS-PV-AV-14）

> 位号 · 状态 未知

位号含义按缩写推定，待现场确认（docs/plan/05）。

## 结构属性

| 字段 | 值 |
|---|---|
| `dcs_name` | B03_MSP_AS_PV.AV_14# |

## 关系

- **datasets**：[DS-B3R2L](DS-B3R2L.md)

## 断言（4 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-995031` | `meaning_cn` | 主蒸汽压力 |  |  | 采用 | B | SRC-154 `kb/registry/tag_mapping.csv#tag=B03_MSP_AS_PV.AV_14#` |
| `CLM-968032` | `unit` | MPa |  |  | 采用 | B | SRC-171 `kb/registry/dcs_points.csv#pn=B03_MSP_AS_PV` |
| `CLM-968033` | `range` | 0~16 | MPa |  | 采用 | B | SRC-171 `kb/registry/tag_dcs_ranges.csv#tag=B03_MSP_AS_PV.AV_14#` |
| `CLM-968034` | `dcs_desc` | 3#炉_主汽压力_辅助_测量值处理后 |  |  | 采用 | B | SRC-171 `kb/registry/dcs_points.csv#pn=B03_MSP_AS_PV` |

### 断言说明

- `CLM-995031`：训练时序工作表第 2 行的中文含义（训练时序/B01+B02+B03）；单位推定 MPa（rom meta 关键词规则）；对应 RTO 变量 B01_main_steam_pressure | B02_main_steam_pressure | B03_main_steam_pressure（单位码 0/5，优化上限 9.462222222222222/9.467777777777778/9.5/9.55）
- `CLM-968032`：DCS 组态，点描述：3#炉_主汽压力_辅助_测量值处理后（站号 13，模拟量输入）；与 rom meta 关键词提示 MPa 一致
- `CLM-968033`：DCS 组态，点描述：3#炉_主汽压力_辅助_测量值处理后（站号 13，模拟量输入）；量程为组态值，表压/绝压口径未确认，不换算
- `CLM-968034`：DCS 组态，点描述：3#炉_主汽压力_辅助_测量值处理后（站号 13，模拟量输入）

