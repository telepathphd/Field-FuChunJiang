# steam_flow（VAR-STEAM-FLOW）

> RTO 变量 · 状态 未知

语义按厂家变量命名推定；中文含义与单位待现场确认（docs/plan/05）。

**别名**：B01_steam_flow、B02_steam_flow、B03_steam_flow

## 结构属性

| 字段 | 值 |
|---|---|
| `symbols` | B01_steam_flow, B02_steam_flow, B03_steam_flow |

## 断言（4 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-990020` | `range` | 实测 44.2791~132.0903（主实例 RTO_2_3CFB，n=107649 个 30 s 周期，2.1% 重复值） |  |  | 采用 | A | SRC-012 `rto_runlog_varstats.csv#rto_name=RTO_2_3CFB,var=B02_steam_flow` |
| `CLM-990028` | `range` | 实测 88.7138~159.5883（主实例 RTO_2_3CFB，n=107649 个 30 s 周期，1.5% 重复值） |  |  | 采用 | A | SRC-012 `rto_runlog_varstats.csv#rto_name=RTO_2_3CFB,var=B03_steam_flow` |
| `CLM-000220` | `app_count` | 14 | 个 |  | 采用 | B | SRC-053 `off_variable_info.csv` |
| `CLM-990011` | `meaning_cn` | 蒸汽流量 |  |  | 采用 | A | SRC-145 `rto_runlog_vars.csv#var=B01_steam_flow` |

### 断言说明

- `CLM-990020`：p05=84.7017，均值=96.7237，p95=109.6385；优化有效范围 OptValidLower=57.39888888888889、OptValidUpper=138.18
- `CLM-990028`：p05=104.2886，均值=124.4131，p95=143.5907；优化有效范围 OptValidLower=78.72333333333333、OptValidUpper=163.73555555555555
- `CLM-000220`：出现在这些应用里：0102BC控制器, 0102B控制器, 0102CFBP, 0102CFBPC, 0103CFBP, 0103CFBPC, 0123BC控制器, 0123B控制器, 0123CFBP, 0123CFBPC, 0203CFBC, 0203CFBP, 0203CFBPC, 热电0821
- `CLM-990011`：RTO 变量自带的 Description 原文：1#锅炉_蒸汽流量；单位字段是枚举码 Unit=0、物理类型码 PhysicalType=0，码表待现场确认

