# 0103CFBPC（RTO-0103CFBPC）

> 实时优化应用 · 状态 运行

厂家实时优化应用工程导出（off_*.csv 配置 + ONNX 模型）。

**别名**：0103CFBPC

## 结构属性

| 字段 | 值 |
|---|---|
| `family` | 优化+控制 |
| `app_name` | 0103CFBPC |
| `variants` | 0103CFBPC__实时优化应用工程20260920102354829 |

## 关系

- **boilers**：[BLR-01](BLR-01.md)、[BLR-03](BLR-03.md)
- **plant**：[PLT-FCJ](PLT-FCJ.md)
- **group**：[GRP-0103](GRP-0103.md)

## 断言（6 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-000138` | `family` | 优化+控制 |  |  | 采用 | B | SRC-043 `off_object_basic_info.csv` |
| `CLM-000139` | `model_count` | 2 | 个 |  | 采用 | B | SRC-043 `off_model_basic_info.csv` |
| `CLM-000140` | `script_count` | 0 | 个 |  | 采用 | B | SRC-043 `off_calculation_script_info.csv` |
| `CLM-000141` | `task_count` | 1 | 个 |  | 采用 | B | SRC-043 `off_task_config.csv` |
| `CLM-000142` | `var_count` | 29 | 个 |  | 采用 | B | SRC-043 `off_variable_info.csv` |
| `CLM-000143` | `variant_count` | 1 | 个 |  | 采用 | C | SRC-043 `kb/registry/rto_apps.csv` |

### 断言说明

- `CLM-000138`：应用工程族别，按工程名后缀判定；命名含义待确认（docs/plan/05 Q1）
- `CLM-000139`：只数代表性导出 0103CFBPC__实时优化应用工程20260920102354829 内的模型
- `CLM-000140`：代表性导出 0103CFBPC__实时优化应用工程20260920102354829；脚本原文在 kb/sources/rto_scripts/
- `CLM-000141`：代表性导出 0103CFBPC__实时优化应用工程20260920102354829
- `CLM-000142`：该对象全部导出变体的变量并集；代表性导出 0103CFBPC__实时优化应用工程20260920102354829
- `CLM-000143`：同一对象在资料里的导出次数（含 _comm/_online_adapt 变体）

