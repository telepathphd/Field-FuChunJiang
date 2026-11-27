# B03_BY11_AS_AM17.AV_14#（TAG-B03-BY11-AS-AM17-AV-14）

> 位号 · 状态 未知

位号含义按缩写推定，待现场确认（docs/plan/05）。

## 结构属性

| 字段 | 值 |
|---|---|
| `dcs_name` | B03_BY11_AS_AM17.AV_14# |

## 关系

- **datasets**：[DS-B3R3L](DS-B3R3L.md)

## 断言（5 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-995025` | `meaning_cn` | 吨煤产汽 |  |  | 采用 | B | SRC-154 `kb/registry/tag_mapping.csv#tag=B03_BY11_AS_AM17.AV_14#` |
| `CLM-968016` | `unit` | t |  |  | 采用 | B | SRC-171 `kb/registry/dcs_points.csv#pn=B03_BY11_AS_AM17` |
| `CLM-968017` | `range` | 0~100 | t |  | 采用 | B | SRC-171 `kb/registry/tag_dcs_ranges.csv#tag=B03_BY11_AS_AM17.AV_14#` |
| `CLM-968018` | `dcs_desc` | 3#炉_给煤_煤耗_吨煤产汽 |  |  | 采用 | B | SRC-171 `kb/registry/dcs_points.csv#pn=B03_BY11_AS_AM17` |
| `CLM-968081` | `unit_anomaly` | B03_BY11_AS_AM17（3#炉_给煤_煤耗_吨煤产汽）组态单位写 t，但该物理量是吨煤产汽（rom meta 语义单位 t/t）；训练表按 t/t 取值，换算与量程请按语义单位，勿按组态单位 |  |  | 待核 | B | SRC-171 `kb/registry/tag_dcs_ranges.csv` |

### 断言说明

- `CLM-995025`：训练时序工作表第 2 行的中文含义（训练时序/B01+B02+B03）；单位推定 t/t（rom meta 关键词规则）；未在 RTO 变量表里找到同名中文，可能该量未进优化
- `CLM-968016`：DCS 组态，点描述：3#炉_给煤_煤耗_吨煤产汽（站号 13，模拟量输入）；与 rom meta 关键词提示 t/t 不一致
- `CLM-968017`：DCS 组态，点描述：3#炉_给煤_煤耗_吨煤产汽（站号 13，模拟量输入）；量程为组态值，表压/绝压口径未确认，不换算
- `CLM-968018`：DCS 组态，点描述：3#炉_给煤_煤耗_吨煤产汽（站号 13，模拟量输入）
- `CLM-968081`：DCS 组态与 rom meta 语义单位的冲突，待厂家确认真值

