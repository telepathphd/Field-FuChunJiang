# 0203CFBPC（RTO-0203CFBPC）

> 实时优化应用 · 状态 运行

厂家实时优化应用工程导出（off_*.csv 配置 + ONNX 模型）。

**别名**：0203CFBPC

## 结构属性

| 字段 | 值 |
|---|---|
| `family` | 优化+控制 |
| `app_name` | 0203CFBPC |
| `variants` | 0203CFBPC__实时优化应用工程20260920172821195 |

## 关系

- **boilers**：[BLR-02](BLR-02.md)、[BLR-03](BLR-03.md)
- **plant**：[PLT-FCJ](PLT-FCJ.md)
- **group**：[GRP-0203](GRP-0203.md)

## 断言（7 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-990003` | `note_text` | RTO_0203CFBPC：9036 个快照（中位间隔 30 s/条），覆盖 2026-09-18、2026-09-19、2026-09-20；事件 53 条（组合段 1、单炉在运 2、低负荷 8、氧量越限 40、二次风卡边 0、中断 1） |  |  | 采用 | A | SRC-002 `rto_runlog_events.csv#rto_name=RTO_0203CFBPC` |
| `CLM-000062` | `family` | 优化+控制 |  |  | 采用 | B | SRC-032 `off_object_basic_info.csv` |
| `CLM-000063` | `model_count` | 8 | 个 |  | 采用 | B | SRC-032 `off_model_basic_info.csv` |
| `CLM-000064` | `script_count` | 0 | 个 |  | 采用 | B | SRC-032 `off_calculation_script_info.csv` |
| `CLM-000065` | `task_count` | 1 | 个 |  | 采用 | B | SRC-032 `off_task_config.csv` |
| `CLM-000066` | `var_count` | 29 | 个 |  | 采用 | B | SRC-032 `off_variable_info.csv` |
| `CLM-000067` | `variant_count` | 1 | 个 |  | 采用 | C | SRC-032 `kb/registry/rto_apps.csv` |

### 断言说明

- `CLM-000062`：应用工程族别，按工程名后缀判定；命名含义待确认（docs/plan/05 Q1）
- `CLM-000063`：只数代表性导出 0203CFBPC__实时优化应用工程20260920172821195 内的模型
- `CLM-000064`：代表性导出 0203CFBPC__实时优化应用工程20260920172821195；脚本原文在 kb/sources/rto_scripts/
- `CLM-000065`：代表性导出 0203CFBPC__实时优化应用工程20260920172821195
- `CLM-000066`：该对象全部导出变体的变量并集；代表性导出 0203CFBPC__实时优化应用工程20260920172821195
- `CLM-000067`：同一对象在资料里的导出次数（含 _comm/_online_adapt 变体）

