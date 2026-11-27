# coal_feed（VAR-COAL-FEED）

> RTO 变量 · 状态 未知

语义按厂家变量命名推定；中文含义与单位待现场确认（docs/plan/05）。

**别名**：B01_coal_feed、B02_coal_feed、B03_coal_feed

## 结构属性

| 字段 | 值 |
|---|---|
| `symbols` | B01_coal_feed, B02_coal_feed, B03_coal_feed |

## 断言（4 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-990012` | `range` | 实测 4.9547~21.2978（主实例 RTO_2_3CFB，n=107649 个 30 s 周期，10.6% 重复值） |  |  | 采用 | A | SRC-012 `rto_runlog_varstats.csv#rto_name=RTO_2_3CFB,var=B02_coal_feed` |
| `CLM-990021` | `range` | 实测 11.0612~25.121（主实例 RTO_2_3CFB，n=107649 个 30 s 周期，11.7% 重复值） |  |  | 采用 | A | SRC-012 `rto_runlog_varstats.csv#rto_name=RTO_2_3CFB,var=B03_coal_feed` |
| `CLM-000217` | `app_count` | 14 | 个 |  | 采用 | B | SRC-053 `off_variable_info.csv` |
| `CLM-990005` | `meaning_cn` | 煤量 |  |  | 采用 | A | SRC-145 `rto_runlog_vars.csv#var=B01_coal_feed` |

### 断言说明

- `CLM-990012`：p05=13.4207，均值=15.4379，p95=17.5711；优化有效范围 OptValidLower=8.71、OptValidUpper=21.70111111111111
- `CLM-990021`：p05=13.5666，均值=16.7754，p95=19.8262；优化有效范围 OptValidLower=10.112222222222222、OptValidUpper=24.704444444444444
- `CLM-000217`：出现在这些应用里：0102BC控制器, 0102B控制器, 0102CFBP, 0102CFBPC, 0103CFBP, 0103CFBPC, 0123BC控制器, 0123B控制器, 0123CFBP, 0123CFBPC, 0203CFBC, 0203CFBP, 0203CFBPC, 热电0821
- `CLM-990005`：RTO 变量自带的 Description 原文：1#锅炉_煤量；单位字段是枚举码 Unit=0、物理类型码 PhysicalType=0，码表待现场确认

