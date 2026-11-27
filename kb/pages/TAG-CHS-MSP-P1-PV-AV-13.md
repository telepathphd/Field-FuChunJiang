# CHS_MSP_P1_PV.AV_13#（TAG-CHS-MSP-P1-PV-AV-13）

> 位号 · 状态 未知

位号含义按缩写推定，待现场确认（docs/plan/05）。

## 结构属性

| 字段 | 值 |
|---|---|
| `dcs_name` | CHS_MSP_P1_PV.AV_13# |

## 关系

- **datasets**：[DS-B2R3L](DS-B2R3L.md)

## 断言（4 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-995044` | `meaning_cn` | 母管压力 |  |  | 采用 | B | SRC-154 `kb/registry/tag_mapping.csv#tag=CHS_MSP_P1_PV.AV_13#` |
| `CLM-968065` | `unit` | MPa |  |  | 采用 | B | SRC-171 `kb/registry/dcs_points.csv#pn=CHS_MSP_P1_PV` |
| `CLM-968066` | `range` | 0~16 | MPa |  | 采用 | B | SRC-171 `kb/registry/tag_dcs_ranges.csv#tag=CHS_MSP_P1_PV.AV_13#` |
| `CLM-968067` | `dcs_desc` | 母管_蒸汽压力_回路_测量值处理后 |  |  | 采用 | B | SRC-171 `kb/registry/dcs_points.csv#pn=CHS_MSP_P1_PV` |

### 断言说明

- `CLM-995044`：训练时序工作表第 2 行的中文含义（训练时序/B01+B02）；单位推定 MPa（rom meta 关键词规则）；未在 RTO 变量表里找到同名中文，可能该量未进优化
- `CLM-968065`：DCS 组态，点描述：母管_蒸汽压力_回路_测量值处理后（站号 10，模拟量输入）；与 rom meta 关键词提示 MPa 一致
- `CLM-968066`：DCS 组态，点描述：母管_蒸汽压力_回路_测量值处理后（站号 10，模拟量输入）；量程为组态值，表压/绝压口径未确认，不换算
- `CLM-968067`：DCS 组态，点描述：母管_蒸汽压力_回路_测量值处理后（站号 10，模拟量输入）

