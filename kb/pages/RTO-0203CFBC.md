# 0203CFBC（RTO-0203CFBC）

> 实时优化应用 · 状态 运行

厂家实时优化应用工程导出（off_*.csv 配置 + ONNX 模型）。

**别名**：0203CFBC

## 结构属性

| 字段 | 值 |
|---|---|
| `family` | 优化(含BC) |
| `app_name` | 0203CFBC |
| `variants` | 0203CFBC__实时优化应用工程20260920102233797 |

## 关系

- **boilers**：[BLR-02](BLR-02.md)、[BLR-03](BLR-03.md)
- **plant**：[PLT-FCJ](PLT-FCJ.md)
- **group**：[GRP-0203](GRP-0203.md)

## 断言（6 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-000077` | `family` | 优化(含BC) |  |  | 采用 | B | SRC-033 `off_object_basic_info.csv` |
| `CLM-000078` | `model_count` | 8 | 个 |  | 采用 | B | SRC-033 `off_model_basic_info.csv` |
| `CLM-000079` | `script_count` | 0 | 个 |  | 采用 | B | SRC-033 `off_calculation_script_info.csv` |
| `CLM-000080` | `task_count` | 1 | 个 |  | 采用 | B | SRC-033 `off_task_config.csv` |
| `CLM-000081` | `var_count` | 29 | 个 |  | 采用 | B | SRC-033 `off_variable_info.csv` |
| `CLM-000082` | `variant_count` | 1 | 个 |  | 采用 | C | SRC-033 `kb/registry/rto_apps.csv` |

### 断言说明

- `CLM-000077`：应用工程族别，按工程名后缀判定；命名含义待确认（docs/plan/05 Q1）
- `CLM-000078`：只数代表性导出 0203CFBC__实时优化应用工程20260920102233797 内的模型
- `CLM-000079`：代表性导出 0203CFBC__实时优化应用工程20260920102233797；脚本原文在 kb/sources/rto_scripts/
- `CLM-000080`：代表性导出 0203CFBC__实时优化应用工程20260920102233797
- `CLM-000081`：该对象全部导出变体的变量并集；代表性导出 0203CFBC__实时优化应用工程20260920102233797
- `CLM-000082`：同一对象在资料里的导出次数（含 _comm/_online_adapt 变体）

