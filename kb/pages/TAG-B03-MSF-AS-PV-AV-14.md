# B03_MSF_AS_PV.AV_14#（TAG-B03-MSF-AS-PV-AV-14）

> 位号 · 状态 未知

位号含义按缩写推定，待现场确认（docs/plan/05）。

## 结构属性

| 字段 | 值 |
|---|---|
| `dcs_name` | B03_MSF_AS_PV.AV_14# |

## 关系

- **datasets**：[DS-B3R1L](DS-B3R1L.md)

## 断言（5 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-995030` | `meaning_cn` | 主蒸汽流量 |  |  | 采用 | B | SRC-154 `kb/registry/tag_mapping.csv#tag=B03_MSF_AS_PV.AV_14#` |
| `CLM-968029` | `unit` | t/h |  |  | 采用 | B | SRC-171 `kb/registry/dcs_points.csv#pn=B03_MSF_AS_PV` |
| `CLM-968030` | `range` | 0~16 | t/h |  | 采用 | B | SRC-171 `kb/registry/tag_dcs_ranges.csv#tag=B03_MSF_AS_PV.AV_14#` |
| `CLM-968031` | `dcs_desc` | 3#炉_主汽流量_辅助_测量值处理后 |  |  | 采用 | B | SRC-171 `kb/registry/dcs_points.csv#pn=B03_MSF_AS_PV` |
| `CLM-968076` | `unit_anomaly` | B03_MSF_AS_PV 组态量程 0~16 t/h 不覆盖实测 82.0691~160.093（rto_runlog_varstats.csv），疑似组态上限抄错；以 PV1 类原始点为准，勿用该点的百分比换算 |  |  | 待核 | B | SRC-171 `kb/registry/tag_dcs_ranges.csv` |

### 断言说明

- `CLM-995030`：训练时序工作表第 2 行的中文含义（训练时序/B01+B02+B03）；单位推定 t/h（rom meta 关键词规则）；对应 RTO 变量 B01_steam_flow | B02_steam_flow | B03_steam_flow（单位码 0，优化上限 128.68444444444447/138.18/154.57/163.73555555555555）
- `CLM-968029`：DCS 组态，点描述：3#炉_主汽流量_辅助_测量值处理后（站号 13，模拟量输入）；与 rom meta 关键词提示 t/h 一致
- `CLM-968030`：DCS 组态，点描述：3#炉_主汽流量_辅助_测量值处理后（站号 13，模拟量输入）；量程为组态值，表压/绝压口径未确认，不换算；该量程不覆盖实测 82.0691~160.093，见同名 unit_anomaly
- `CLM-968031`：DCS 组态，点描述：3#炉_主汽流量_辅助_测量值处理后（站号 13，模拟量输入）
- `CLM-968076`：实测区间来自 kb/registry/rto_runlog_varstats.csv（运行日志，已剔除 100% 重复值变量）

