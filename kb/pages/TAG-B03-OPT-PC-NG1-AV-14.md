# B03_OPT_PC_NG1.AV_14#（TAG-B03-OPT-PC-NG1-AV-14）

> 位号 · 状态 未知

位号含义按缩写推定，待现场确认（docs/plan/05）。

## 结构属性

| 字段 | 值 |
|---|---|
| `dcs_name` | B03_OPT_PC_NG1.AV_14# |

## 关系

- **datasets**：[DS-B3R3L](DS-B3R3L.md)

## 断言（3 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-995036` | `meaning_cn` | 效率 |  |  | 采用 | B | SRC-154 `kb/registry/tag_mapping.csv#tag=B03_OPT_PC_NG1.AV_14#` |
| `CLM-968043` | `range` | 0~100 |  |  | 采用 | B | SRC-171 `kb/registry/tag_dcs_ranges.csv#tag=B03_OPT_PC_NG1.AV_14#` |
| `CLM-968044` | `dcs_desc` | 3#炉_能耗_正平衡效率% |  |  | 采用 | B | SRC-171 `kb/registry/dcs_points.csv#pn=B03_OPT_PC_NG1` |

### 断言说明

- `CLM-995036`：训练时序工作表第 2 行的中文含义（训练时序/B01+B02+B03）；单位推定 %（rom meta 关键词规则）；未在 RTO 变量表里找到同名中文，可能该量未进优化
- `CLM-968043`：DCS 组态，点描述：3#炉_能耗_正平衡效率%（站号 13，模拟量设定/内部）；量程为组态值，表压/绝压口径未确认，不换算
- `CLM-968044`：DCS 组态，点描述：3#炉_能耗_正平衡效率%（站号 13，模拟量设定/内部）

