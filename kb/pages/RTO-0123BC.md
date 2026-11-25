# 0123BC控制器（RTO-0123BC）

> 实时优化应用 · 状态 运行

厂家实时优化应用工程导出（off_*.csv 配置 + ONNX 模型）。

**别名**：0123BC控制器

## 结构属性

| 字段 | 值 |
|---|---|
| `family` | 控制器(BC) |
| `app_name` | 0123BC控制器 |
| `variants` | 0123BC控制器__实时优化应用工程20260919210454493 |

## 关系

- **boilers**：[BLR-01](BLR-01.md)、[BLR-02](BLR-02.md)、[BLR-03](BLR-03.md)
- **plant**：[PLT-FCJ](PLT-FCJ.md)
- **group**：[GRP-0123](GRP-0123.md)

## 断言（6 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-000189` | `family` | 控制器(BC) |  |  | 采用 | B | SRC-050 `off_object_basic_info.csv` |
| `CLM-000190` | `model_count` | 1 | 个 |  | 采用 | B | SRC-050 `off_model_basic_info.csv` |
| `CLM-000191` | `script_count` | 0 | 个 |  | 采用 | B | SRC-050 `off_calculation_script_info.csv` |
| `CLM-000192` | `task_count` | 1 | 个 |  | 采用 | B | SRC-050 `off_task_config.csv` |
| `CLM-000193` | `var_count` | 9 | 个 |  | 采用 | B | SRC-050 `off_variable_info.csv` |
| `CLM-000194` | `variant_count` | 1 | 个 |  | 采用 | C | SRC-050 `kb/registry/rto_apps.csv` |

### 断言说明

- `CLM-000189`：应用工程族别，按工程名后缀判定；命名含义待确认（docs/plan/05 Q1）
- `CLM-000190`：只数代表性导出 0123BC控制器__实时优化应用工程20260919210454493 内的模型
- `CLM-000191`：代表性导出 0123BC控制器__实时优化应用工程20260919210454493；脚本原文在 kb/sources/rto_scripts/
- `CLM-000192`：代表性导出 0123BC控制器__实时优化应用工程20260919210454493
- `CLM-000193`：该对象全部导出变体的变量并集；代表性导出 0123BC控制器__实时优化应用工程20260919210454493
- `CLM-000194`：同一对象在资料里的导出次数（含 _comm/_online_adapt 变体）

