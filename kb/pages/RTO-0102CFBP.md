# 0102CFBP（RTO-0102CFBP）

> 实时优化应用 · 状态 运行

厂家实时优化应用工程导出（off_*.csv 配置 + ONNX 模型）。

**别名**：0102CFBP

## 结构属性

| 字段 | 值 |
|---|---|
| `family` | 优化 |
| `app_name` | 0102CFBP |
| `variants` | 0102CFBP__实时优化应用工程20260920100444277 | 0102CFBP__实时优化应用工程20260920100444277_comm |

## 关系

- **boilers**：[BLR-01](BLR-01.md)、[BLR-02](BLR-02.md)
- **plant**：[PLT-FCJ](PLT-FCJ.md)
- **group**：[GRP-0102](GRP-0102.md)

## 断言（6 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-000201` | `family` | 优化 |  |  | 采用 | B | SRC-052 `off_object_basic_info.csv` |
| `CLM-000202` | `model_count` | 2 | 个 |  | 采用 | B | SRC-052 `off_model_basic_info.csv` |
| `CLM-000203` | `script_count` | 0 | 个 |  | 采用 | B | SRC-052 `off_calculation_script_info.csv` |
| `CLM-000204` | `task_count` | 1 | 个 |  | 采用 | B | SRC-052 `off_task_config.csv` |
| `CLM-000205` | `var_count` | 8 | 个 |  | 采用 | B | SRC-052 `off_variable_info.csv` |
| `CLM-000206` | `variant_count` | 2 | 个 |  | 采用 | C | SRC-052 `kb/registry/rto_apps.csv` |

### 断言说明

- `CLM-000201`：应用工程族别，按工程名后缀判定；命名含义待确认（docs/plan/05 Q1）
- `CLM-000202`：只数代表性导出 0102CFBP__实时优化应用工程20260920100444277_comm 内的模型
- `CLM-000203`：代表性导出 0102CFBP__实时优化应用工程20260920100444277_comm；脚本原文在 kb/sources/rto_scripts/
- `CLM-000204`：代表性导出 0102CFBP__实时优化应用工程20260920100444277_comm
- `CLM-000205`：该对象全部导出变体的变量并集；代表性导出 0102CFBP__实时优化应用工程20260920100444277_comm
- `CLM-000206`：同一对象在资料里的导出次数（含 _comm/_online_adapt 变体）

