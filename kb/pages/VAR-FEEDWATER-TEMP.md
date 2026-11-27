# feedwater_temp（VAR-FEEDWATER-TEMP）

> RTO 变量 · 状态 未知

语义按厂家变量命名推定；中文含义与单位待现场确认（docs/plan/05）。

**别名**：B01_feedwater_temp、B02_feedwater_temp、B03_feedwater_temp

## 结构属性

| 字段 | 值 |
|---|---|
| `symbols` | B01_feedwater_temp, B02_feedwater_temp, B03_feedwater_temp |

## 断言（4 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-990013` | `range` | 实测 160.1778~163.2824（主实例 RTO_2_3CFB，n=107649 个 30 s 周期，71.6% 重复值） |  |  | 采用 | A | SRC-012 `rto_runlog_varstats.csv#rto_name=RTO_2_3CFB,var=B02_feedwater_temp` |
| `CLM-990022` | `range` | 实测 186.7075~207.0595（主实例 RTO_2_3CFB，n=107649 个 30 s 周期，54.2% 重复值） |  |  | 采用 | A | SRC-012 `rto_runlog_varstats.csv#rto_name=RTO_2_3CFB,var=B03_feedwater_temp` |
| `CLM-000122` | `app_count` | 6 | 个 |  | 采用 | B | SRC-042 `off_variable_info.csv` |
| `CLM-990006` | `meaning_cn` | 给水温度 |  |  | 采用 | A | SRC-145 `rto_runlog_vars.csv#var=B01_feedwater_temp` |

### 断言说明

- `CLM-990013`：p05=161.4078，均值=161.99，p95=162.625；优化有效范围 OptValidLower=130.0、OptValidUpper=200.0
- `CLM-990022`：p05=198.9721，均值=201.4189，p95=204.0041；优化有效范围 OptValidLower=130.0、OptValidUpper=215.53
- `CLM-000122`：出现在这些应用里：0103CFBP, 0103CFBPC, 0203CFBC, 0203CFBP, 0203CFBPC, 热电0821
- `CLM-990006`：RTO 变量自带的 Description 原文：1#锅炉_给水温度；单位字段是枚举码 Unit=0、物理类型码 PhysicalType=0，码表待现场确认

