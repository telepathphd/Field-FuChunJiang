# steam_flow（VAR-STEAM-FLOW）

> RTO 变量 · 状态 未知

语义按厂家变量命名推定；中文含义与单位待现场确认（docs/plan/05）。

**别名**：B01_steam_flow、B02_steam_flow、B03_steam_flow

## 结构属性

| 字段 | 值 |
|---|---|
| `symbols` | B01_steam_flow, B02_steam_flow, B03_steam_flow |

## 断言（1 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-000220` | `app_count` | 14 | 个 |  | 采用 | B | SRC-053 `off_variable_info.csv` |

### 断言说明

- `CLM-000220`：出现在这些应用里：0102BC控制器, 0102B控制器, 0102CFBP, 0102CFBPC, 0103CFBP, 0103CFBPC, 0123BC控制器, 0123B控制器, 0123CFBP, 0123CFBPC, 0203CFBC, 0203CFBP, 0203CFBPC, 热电0821

