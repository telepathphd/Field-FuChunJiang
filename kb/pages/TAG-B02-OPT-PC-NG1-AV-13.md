# B02_OPT_PC_NG1.AV_13#（TAG-B02-OPT-PC-NG1-AV-13）

> 位号 · 状态 未知

位号含义按缩写推定，待现场确认（docs/plan/05）。

## 结构属性

| 字段 | 值 |
|---|---|
| `dcs_name` | B02_OPT_PC_NG1.AV_13# |

## 关系

- **datasets**：[DS-B2R3L](DS-B2R3L.md)

## 断言（4 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-995015` | `meaning_cn` | 效率 |  |  | 采用 | B | SRC-154 `kb/registry/tag_mapping.csv#tag=B02_OPT_PC_NG1.AV_13#` |
| `CLM-968004` | `unit` | % |  |  | 采用 | B | SRC-171 `kb/registry/dcs_points.csv#pn=B02_OPT_PC_NG1` |
| `CLM-968005` | `range` | 0~100 | % |  | 采用 | B | SRC-171 `kb/registry/tag_dcs_ranges.csv#tag=B02_OPT_PC_NG1.AV_13#` |
| `CLM-968006` | `dcs_desc` | 2#炉_能耗_正平衡效率% |  |  | 采用 | B | SRC-171 `kb/registry/dcs_points.csv#pn=B02_OPT_PC_NG1` |

### 断言说明

- `CLM-995015`：训练时序工作表第 2 行的中文含义（训练时序/B01+B02）；单位推定 %（rom meta 关键词规则）；未在 RTO 变量表里找到同名中文，可能该量未进优化
- `CLM-968004`：DCS 组态，点描述：2#炉_能耗_正平衡效率%（站号 10，模拟量输入）；与 rom meta 关键词提示 % 一致
- `CLM-968005`：DCS 组态，点描述：2#炉_能耗_正平衡效率%（站号 10，模拟量输入）；量程为组态值，表压/绝压口径未确认，不换算
- `CLM-968006`：DCS 组态，点描述：2#炉_能耗_正平衡效率%（站号 10，模拟量输入）

