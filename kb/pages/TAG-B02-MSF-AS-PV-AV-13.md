# B02_MSF_AS_PV.AV_13#（TAG-B02-MSF-AS-PV-AV-13）

> 位号 · 状态 未知

位号含义按缩写推定，待现场确认（docs/plan/05）。

## 结构属性

| 字段 | 值 |
|---|---|
| `dcs_name` | B02_MSF_AS_PV.AV_13# |

## 关系

- **datasets**：[DS-B2R1L](DS-B2R1L.md)

## 断言（5 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-995009` | `meaning_cn` | 主蒸汽流量 |  |  | 采用 | B | SRC-154 `kb/registry/tag_mapping.csv#tag=B02_MSF_AS_PV.AV_13#` |
| `CLM-968001` | `unit` | % |  |  | 采用 | B | SRC-171 `kb/registry/dcs_points.csv#pn=B02_MSF_AS_PV` |
| `CLM-968002` | `range` | 0~200 | % |  | 采用 | B | SRC-171 `kb/registry/tag_dcs_ranges.csv#tag=B02_MSF_AS_PV.AV_13#` |
| `CLM-968003` | `dcs_desc` | 2#炉_主汽流量_辅助_测量值处理后 |  |  | 采用 | B | SRC-171 `kb/registry/dcs_points.csv#pn=B02_MSF_AS_PV` |
| `CLM-968080` | `unit_anomaly` | B02_MSF_AS_PV（2#炉_主汽流量_辅助_测量值处理后）组态单位写 %，但该物理量是主蒸汽流量（rom meta 语义单位 t/h）；训练表按 t/h 取值，换算与量程请按语义单位，勿按组态单位 |  |  | 待核 | B | SRC-171 `kb/registry/tag_dcs_ranges.csv` |

### 断言说明

- `CLM-995009`：训练时序工作表第 2 行的中文含义（训练时序/B01+B02）；单位推定 t/h（rom meta 关键词规则）；对应 RTO 变量 B01_steam_flow | B02_steam_flow | B03_steam_flow（单位码 0，优化上限 128.68444444444447/138.18/154.57/163.73555555555555）
- `CLM-968001`：DCS 组态，点描述：2#炉_主汽流量_辅助_测量值处理后（站号 10，模拟量输入）；与 rom meta 关键词提示 t/h 不一致
- `CLM-968002`：DCS 组态，点描述：2#炉_主汽流量_辅助_测量值处理后（站号 10，模拟量输入）；量程为组态值，表压/绝压口径未确认，不换算
- `CLM-968003`：DCS 组态，点描述：2#炉_主汽流量_辅助_测量值处理后（站号 10，模拟量输入）
- `CLM-968080`：DCS 组态与 rom meta 语义单位的冲突，待厂家确认真值

