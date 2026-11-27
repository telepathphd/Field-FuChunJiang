# q_ss（VAR-Q-SS）

> RTO 变量 · 状态 未知

语义按厂家变量命名推定；中文含义与单位待现场确认（docs/plan/05）。

**别名**：B01_q_ss、B02_q_ss、B03_q_ss

## 结构属性

| 字段 | 值 |
|---|---|
| `symbols` | B01_q_ss, B02_q_ss, B03_q_ss |

## 断言（4 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-990017` | `meaning_cn` | 相对热值软测量(DCS代理,无环境温度,周OOF) |  |  | 采用 | A | SRC-012 `rto_runlog_vars.csv#var=B02_q_ss` |
| `CLM-990018` | `range` | 实测 1.0415~1.042（主实例 RTO_2_3CFB，n=107649 个 30 s 周期，100.0% 重复值） |  |  | 采用 | A | SRC-012 `rto_runlog_varstats.csv#rto_name=RTO_2_3CFB,var=B02_q_ss` |
| `CLM-990026` | `range` | 实测 1.1358~1.161（主实例 RTO_2_3CFB，n=107649 个 30 s 周期，98.7% 重复值） |  |  | 采用 | A | SRC-012 `rto_runlog_varstats.csv#rto_name=RTO_2_3CFB,var=B03_q_ss` |
| `CLM-000129` | `app_count` | 6 | 个 |  | 采用 | B | SRC-042 `off_variable_info.csv` |

### 断言说明

- `CLM-990017`：RTO 变量自带的 Description 原文：2#锅炉_相对热值软测量(DCS代理,无环境温度,周OOF)；单位字段是枚举码 Unit=0、物理类型码 PhysicalType=0，码表待现场确认
- `CLM-990018`：p05=1.0416，均值=1.0416，p95=1.0416；优化有效范围 OptValidLower=0.7803750562265088、OptValidUpper=1.098680599301205
- `CLM-990026`：p05=1.1455，均值=1.1502，p95=1.1524；优化有效范围 OptValidLower=0.8586413129463777、OptValidUpper=1.1742399489547637
- `CLM-000129`：出现在这些应用里：0103CFBP, 0103CFBPC, 0203CFBC, 0203CFBP, 0203CFBPC, 热电0821

