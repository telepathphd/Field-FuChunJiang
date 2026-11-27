# primary_air_flow（VAR-PRIMARY-AIR-FLOW）

> RTO 变量 · 状态 未知

语义按厂家变量命名推定；中文含义与单位待现场确认（docs/plan/05）。

**别名**：B01_primary_air_flow、B02_primary_air_flow、B03_primary_air_flow

## 结构属性

| 字段 | 值 |
|---|---|
| `symbols` | B01_primary_air_flow, B02_primary_air_flow, B03_primary_air_flow |

## 断言（4 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-990016` | `range` | 实测 53.1874~64.7118（主实例 RTO_2_3CFB，n=107649 个 30 s 周期，20.2% 重复值） |  |  | 采用 | A | SRC-012 `rto_runlog_varstats.csv#rto_name=RTO_2_3CFB,var=B02_primary_air_flow` |
| `CLM-990025` | `range` | 实测 51.8897~62.5097（主实例 RTO_2_3CFB，n=107649 个 30 s 周期，15.2% 重复值） |  |  | 采用 | A | SRC-012 `rto_runlog_varstats.csv#rto_name=RTO_2_3CFB,var=B03_primary_air_flow` |
| `CLM-000128` | `app_count` | 6 | 个 |  | 采用 | B | SRC-042 `off_variable_info.csv` |
| `CLM-990009` | `meaning_cn` | 一次风量 |  |  | 采用 | A | SRC-145 `rto_runlog_vars.csv#var=B01_primary_air_flow` |

### 断言说明

- `CLM-990016`：p05=55.9689，均值=57.1219，p95=58.4197；优化有效范围 OptValidLower=40.0、OptValidUpper=70.0
- `CLM-990025`：p05=53.4963，均值=54.8788，p95=56.6723；优化有效范围 OptValidLower=40.0、OptValidUpper=70.0
- `CLM-000128`：出现在这些应用里：0103CFBP, 0103CFBPC, 0203CFBC, 0203CFBP, 0203CFBPC, 热电0821
- `CLM-990009`：RTO 变量自带的 Description 原文：1#锅炉_一次风量；单位字段是枚举码 Unit=0、物理类型码 PhysicalType=0，码表待现场确认

