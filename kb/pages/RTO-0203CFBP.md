# 0203CFBP（RTO-0203CFBP）

> 实时优化应用 · 状态 运行

厂家实时优化应用工程导出（off_*.csv 配置 + ONNX 模型）。

**别名**：0203CFBP

## 结构属性

| 字段 | 值 |
|---|---|
| `family` | 优化 |
| `app_name` | 0203CFBP |
| `variants` | 0203CFBP__实时优化应用工程20260920102145709 | 0203CFBP__实时优化应用工程20260920102145709_online_adapt | 0203CFBP__实时优化应用工程20260920172748842 |

## 关系

- **boilers**：[BLR-02](BLR-02.md)、[BLR-03](BLR-03.md)
- **plant**：[PLT-FCJ](PLT-FCJ.md)
- **group**：[GRP-0203](GRP-0203.md)

## 断言（6 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-000089` | `family` | 优化 |  |  | 采用 | B | SRC-035 `off_object_basic_info.csv` |
| `CLM-000090` | `model_count` | 8 | 个 |  | 采用 | B | SRC-035 `off_model_basic_info.csv` |
| `CLM-000091` | `script_count` | 0 | 个 |  | 采用 | B | SRC-035 `off_calculation_script_info.csv` |
| `CLM-000092` | `task_count` | 1 | 个 |  | 采用 | B | SRC-035 `off_task_config.csv` |
| `CLM-000093` | `var_count` | 39 | 个 |  | 采用 | B | SRC-035 `off_variable_info.csv` |
| `CLM-000094` | `variant_count` | 3 | 个 |  | 采用 | C | SRC-035 `kb/registry/rto_apps.csv` |

### 断言说明

- `CLM-000089`：应用工程族别，按工程名后缀判定；命名含义待确认（docs/plan/05 Q1）
- `CLM-000090`：只数代表性导出 0203CFBP__实时优化应用工程20260920172748842 内的模型
- `CLM-000091`：代表性导出 0203CFBP__实时优化应用工程20260920172748842；脚本原文在 kb/sources/rto_scripts/
- `CLM-000092`：代表性导出 0203CFBP__实时优化应用工程20260920172748842
- `CLM-000093`：该对象全部导出变体的变量并集；代表性导出 0203CFBP__实时优化应用工程20260920172748842
- `CLM-000094`：同一对象在资料里的导出次数（含 _comm/_online_adapt 变体）

