# B03_SAF_P3_PV.AV_14#（TAG-B03-SAF-P3-PV-AV-14）

> 位号 · 状态 未知

位号含义按缩写推定，待现场确认（docs/plan/05）。

## 结构属性

| 字段 | 值 |
|---|---|
| `dcs_name` | B03_SAF_P3_PV.AV_14# |

## 关系

- **datasets**：[DS-B3R1L](DS-B3R1L.md)

## 断言（3 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-995038` | `meaning_cn` | 二次风 |  |  | 采用 | B | SRC-154 `kb/registry/tag_mapping.csv#tag=B03_SAF_P3_PV.AV_14#` |
| `CLM-968048` | `range` | 0~100 |  |  | 采用 | B | SRC-171 `kb/registry/tag_dcs_ranges.csv#tag=B03_SAF_P3_PV.AV_14#` |
| `CLM-968049` | `dcs_desc` | 3#炉_二次风调节_调节P3_调节量 |  |  | 采用 | B | SRC-171 `kb/registry/dcs_points.csv#pn=B03_SAF_P3_PV` |

### 断言说明

- `CLM-995038`：训练时序工作表第 2 行的中文含义（训练时序/）；单位推定 km3/h（rom meta 关键词规则）；对应 RTO 变量 B01_secondary_air_flow | B02_secondary_air_flow | B03_secondary_air_flow（单位码 0，优化上限 44.07888888888888/67.57777777777778/68.0/83.0）
- `CLM-968048`：DCS 组态，点描述：3#炉_二次风调节_调节P3_调节量（站号 13，模拟量设定/内部）；量程为组态值，表压/绝压口径未确认，不换算
- `CLM-968049`：DCS 组态，点描述：3#炉_二次风调节_调节P3_调节量（站号 13，模拟量设定/内部）

