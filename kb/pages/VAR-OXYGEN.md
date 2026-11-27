# oxygen（VAR-OXYGEN）

> RTO 变量 · 状态 未知

语义按厂家变量命名推定；中文含义与单位待现场确认（docs/plan/05）。

**别名**：B01_oxygen、B02_oxygen、B03_oxygen

## 结构属性

| 字段 | 值 |
|---|---|
| `symbols` | B01_oxygen, B02_oxygen, B03_oxygen |

## 断言（4 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-990015` | `range` | 实测 2.1213~7.9839（主实例 RTO_2_3CFB，n=107649 个 30 s 周期，42.9% 重复值） |  |  | 采用 | A | SRC-012 `rto_runlog_varstats.csv#rto_name=RTO_2_3CFB,var=B02_oxygen` |
| `CLM-990024` | `range` | 实测 1.7833~4.8609（主实例 RTO_2_3CFB，n=107649 个 30 s 周期，47.1% 重复值） |  |  | 采用 | A | SRC-012 `rto_runlog_varstats.csv#rto_name=RTO_2_3CFB,var=B03_oxygen` |
| `CLM-000125` | `app_count` | 6 | 个 |  | 采用 | B | SRC-042 `off_variable_info.csv` |
| `CLM-990008` | `meaning_cn` | 氧量 |  |  | 采用 | A | SRC-145 `rto_runlog_vars.csv#var=B01_oxygen` |

### 断言说明

- `CLM-990015`：p05=2.8286，均值=3.2112，p95=3.6636；优化有效范围 OptValidLower=2.4922222222222223、OptValidUpper=6.874444444444444
- `CLM-990024`：p05=2.8246，均值=3.196，p95=3.5101；优化有效范围 OptValidLower=2.1422222222222222、OptValidUpper=4.5344444444444445
- `CLM-000125`：出现在这些应用里：0103CFBP, 0103CFBPC, 0203CFBC, 0203CFBP, 0203CFBPC, 热电0821
- `CLM-990008`：RTO 变量自带的 Description 原文：1#锅炉_氧量；单位字段是枚举码 Unit=0、物理类型码 PhysicalType=0，码表待现场确认

