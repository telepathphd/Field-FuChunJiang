# main_steam_pressure（VAR-MAIN-STEAM-PRESSURE）

> RTO 变量 · 状态 未知

语义按厂家变量命名推定；中文含义与单位待现场确认（docs/plan/05）。

**别名**：B01_main_steam_pressure、B02_main_steam_pressure、B03_main_steam_pressure

## 结构属性

| 字段 | 值 |
|---|---|
| `symbols` | B01_main_steam_pressure, B02_main_steam_pressure, B03_main_steam_pressure |

## 断言（4 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-990014` | `range` | 实测 8.8427~9.5015（主实例 RTO_2_3CFB，n=107649 个 30 s 周期，72.3% 重复值） |  |  | 采用 | A | SRC-012 `rto_runlog_varstats.csv#rto_name=RTO_2_3CFB,var=B02_main_steam_pressure` |
| `CLM-990023` | `range` | 实测 8.9148~9.4995（主实例 RTO_2_3CFB，n=107649 个 30 s 周期，68.9% 重复值） |  |  | 采用 | A | SRC-012 `rto_runlog_varstats.csv#rto_name=RTO_2_3CFB,var=B03_main_steam_pressure` |
| `CLM-000218` | `app_count` | 14 | 个 |  | 采用 | B | SRC-053 `off_variable_info.csv` |
| `CLM-990007` | `meaning_cn` | 主蒸汽压力 |  |  | 采用 | A | SRC-145 `rto_runlog_vars.csv#var=B01_main_steam_pressure` |

### 断言说明

- `CLM-990014`：p05=9.1802，均值=9.312，p95=9.4178；优化有效范围 OptValidLower=8.6、OptValidUpper=9.5
- `CLM-990023`：p05=9.1278，均值=9.2752，p95=9.4027；优化有效范围 OptValidLower=8.6、OptValidUpper=9.5
- `CLM-000218`：出现在这些应用里：0102BC控制器, 0102B控制器, 0102CFBP, 0102CFBPC, 0103CFBP, 0103CFBPC, 0123BC控制器, 0123B控制器, 0123CFBP, 0123CFBPC, 0203CFBC, 0203CFBP, 0203CFBPC, 热电0821
- `CLM-990007`：RTO 变量自带的 Description 原文：1#锅炉_主蒸汽压力；单位字段是枚举码 Unit=0、物理类型码 PhysicalType=0，码表待现场确认

