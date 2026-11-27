# secondary_air_flow（VAR-SECONDARY-AIR-FLOW）

> RTO 变量 · 状态 未知

语义按厂家变量命名推定；中文含义与单位待现场确认（docs/plan/05）。

**别名**：B01_secondary_air_flow、B02_secondary_air_flow、B03_secondary_air_flow

## 结构属性

| 字段 | 值 |
|---|---|
| `symbols` | B01_secondary_air_flow, B02_secondary_air_flow, B03_secondary_air_flow |

## 断言（4 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-990019` | `range` | 实测 5.6428~65.9189（主实例 RTO_2_3CFB，n=107649 个 30 s 周期，2.6% 重复值） |  |  | 采用 | A | SRC-012 `rto_runlog_varstats.csv#rto_name=RTO_2_3CFB,var=B02_secondary_air_flow` |
| `CLM-990027` | `range` | 实测 17.7384~79.9999（主实例 RTO_2_3CFB，n=107649 个 30 s 周期，4.7% 重复值） |  |  | 采用 | A | SRC-012 `rto_runlog_varstats.csv#rto_name=RTO_2_3CFB,var=B03_secondary_air_flow` |
| `CLM-000130` | `app_count` | 6 | 个 |  | 采用 | B | SRC-042 `off_variable_info.csv` |
| `CLM-990010` | `meaning_cn` | 二次风量 |  |  | 采用 | A | SRC-145 `rto_runlog_vars.csv#var=B01_secondary_air_flow` |

### 断言说明

- `CLM-990019`：p05=22.1304，均值=33.1065，p95=43.6961；优化有效范围 OptValidLower=0.5144444444444445、OptValidUpper=67.57777777777778
- `CLM-990027`：p05=44.5425，均值=63.4362，p95=79.7357；优化有效范围 OptValidLower=13.805555555555555、OptValidUpper=83.0
- `CLM-000130`：出现在这些应用里：0103CFBP, 0103CFBPC, 0203CFBC, 0203CFBP, 0203CFBPC, 热电0821
- `CLM-990010`：RTO 变量自带的 Description 原文：1#锅炉_二次风量；单位字段是枚举码 Unit=0、物理类型码 PhysicalType=0，码表待现场确认

