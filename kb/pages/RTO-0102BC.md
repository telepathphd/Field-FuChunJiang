# 0102BC控制器（RTO-0102BC）

> 实时优化应用 · 状态 运行

厂家实时优化应用工程导出（off_*.csv 配置 + ONNX 模型）。

**别名**：0102BC控制器

## 结构属性

| 字段 | 值 |
|---|---|
| `family` | 控制器(BC) |
| `app_name` | 0102BC控制器 |
| `variants` | 0102BC控制器__实时优化应用工程20260919205716253 |

## 关系

- **boilers**：[BLR-01](BLR-01.md)、[BLR-02](BLR-02.md)
- **plant**：[PLT-FCJ](PLT-FCJ.md)
- **group**：[GRP-0102](GRP-0102.md)

## 断言（6 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-000211` | `family` | 控制器(BC) |  |  | 采用 | B | SRC-053 `off_object_basic_info.csv` |
| `CLM-000212` | `model_count` | 1 | 个 |  | 采用 | B | SRC-053 `off_model_basic_info.csv` |
| `CLM-000213` | `script_count` | 0 | 个 |  | 采用 | B | SRC-053 `off_calculation_script_info.csv` |
| `CLM-000214` | `task_count` | 1 | 个 |  | 采用 | B | SRC-053 `off_task_config.csv` |
| `CLM-000215` | `var_count` | 7 | 个 |  | 采用 | B | SRC-053 `off_variable_info.csv` |
| `CLM-000216` | `variant_count` | 1 | 个 |  | 采用 | C | SRC-053 `kb/registry/rto_apps.csv` |

### 断言说明

- `CLM-000211`：应用工程族别，按工程名后缀判定；命名含义待确认（docs/plan/05 Q1）
- `CLM-000212`：只数代表性导出 0102BC控制器__实时优化应用工程20260919205716253 内的模型
- `CLM-000213`：代表性导出 0102BC控制器__实时优化应用工程20260919205716253；脚本原文在 kb/sources/rto_scripts/
- `CLM-000214`：代表性导出 0102BC控制器__实时优化应用工程20260919205716253
- `CLM-000215`：该对象全部导出变体的变量并集；代表性导出 0102BC控制器__实时优化应用工程20260919205716253
- `CLM-000216`：同一对象在资料里的导出次数（含 _comm/_online_adapt 变体）

