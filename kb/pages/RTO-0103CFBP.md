# 0103CFBP（RTO-0103CFBP）

> 实时优化应用 · 状态 运行

厂家实时优化应用工程导出（off_*.csv 配置 + ONNX 模型）。

**别名**：0103CFBP

## 结构属性

| 字段 | 值 |
|---|---|
| `family` | 优化 |
| `app_name` | 0103CFBP |
| `variants` | 0103CFBP__实时优化应用工程20260920102310749 |

## 关系

- **boilers**：[BLR-01](BLR-01.md)、[BLR-03](BLR-03.md)
- **plant**：[PLT-FCJ](PLT-FCJ.md)
- **group**：[GRP-0103](GRP-0103.md)

## 断言（11 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-990001` | `note_text` | 运行日志全量解析：211 个日志文件（含 8 个未解包归档内 148 个）→ 174331 个 push_attributes 快照，按 (rto_name, LastRunTime) 去重后 117312 个快照（各实例中位间隔 0103CFBP 10s、RTO_0203CFBPC 30s、RTO_2_3CFB 5s）、3400973 个变量取值点；共 3 个 RTO 实例：0103CFBP、RTO_0203CFBPC、RTO_2_3CFB |  |  | 采用 | A | SRC-002 `kb/registry/rto_runlog_state.csv` |
| `CLM-000114` | `family` | 优化 |  |  | 采用 | B | SRC-042 `off_object_basic_info.csv` |
| `CLM-000115` | `model_count` | 3 | 个 |  | 采用 | B | SRC-042 `off_model_basic_info.csv` |
| `CLM-000116` | `script_count` | 0 | 个 |  | 采用 | B | SRC-042 `off_calculation_script_info.csv` |
| `CLM-000117` | `task_count` | 1 | 个 |  | 采用 | B | SRC-042 `off_task_config.csv` |
| `CLM-000118` | `var_count` | 29 | 个 |  | 采用 | B | SRC-042 `off_variable_info.csv` |
| `CLM-000119` | `variant_count` | 1 | 个 |  | 采用 | C | SRC-042 `kb/registry/rto_apps.csv` |
| `CLM-990002` | `note_text` | 0103CFBP：627 个快照（中位间隔 10 s/条），覆盖 2026-07-30、2026-08-19、2026-08-20、2026-08-21；事件 9 条（组合段 1、单炉在运 2、低负荷 0、氧量越限 0、二次风卡边 0、中断 5） |  |  | 采用 | A | SRC-145 `rto_runlog_events.csv#rto_name=0103CFBP` |
| `CLM-990034` | `note_text` | 采集中断：2026-07-30 11:00:27 ~ 2026-07-30 15:51:52 无快照（291.4 min，正常 30 s/周期），中断前后组合 1#+3# |  |  | 采用 | A | SRC-145 `rto_runlog_events.csv#type=GAP` |
| `CLM-990035` | `note_text` | 采集中断：2026-07-30 16:25:39 ~ 2026-08-19 16:32:07 无快照（28806.5 min，正常 30 s/周期），中断前后组合 1#+3# |  |  | 采用 | A | SRC-145 `rto_runlog_events.csv#type=GAP` |
| `CLM-990036` | `note_text` | 采集中断：2026-08-19 17:30:38 ~ 2026-08-20 16:32:10 无快照（1381.5 min，正常 30 s/周期），中断前后组合 1#+3# |  |  | 采用 | A | SRC-145 `rto_runlog_events.csv#type=GAP` |

### 断言说明

- `CLM-990001`：同一份日志在多个目录/归档重复，按周期时间去重；来源目录见 rto_runlog_state.csv 的 src 列
- `CLM-000114`：应用工程族别，按工程名后缀判定；命名含义待确认（docs/plan/05 Q1）
- `CLM-000115`：只数代表性导出 0103CFBP__实时优化应用工程20260920102310749 内的模型
- `CLM-000116`：代表性导出 0103CFBP__实时优化应用工程20260920102310749；脚本原文在 kb/sources/rto_scripts/
- `CLM-000117`：代表性导出 0103CFBP__实时优化应用工程20260920102310749
- `CLM-000118`：该对象全部导出变体的变量并集；代表性导出 0103CFBP__实时优化应用工程20260920102310749
- `CLM-000119`：同一对象在资料里的导出次数（含 _comm/_online_adapt 变体）
- `CLM-990034`：建稳态窗口时要把中断两侧切开，不能跨中断求平均
- `CLM-990035`：建稳态窗口时要把中断两侧切开，不能跨中断求平均
- `CLM-990036`：建稳态窗口时要把中断两侧切开，不能跨中断求平均

