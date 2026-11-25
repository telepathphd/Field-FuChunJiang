# CFB0203_B8（MDL-0203CFBP-CFB0203-B8）

> ROM 模型 · 状态 未知

原点分段蒸汽；截距/斜率/拐点(a0,a1,k2等)为在线系数输入

**别名**：CFB0203_B8

## 结构属性

| 字段 | 值 |
|---|---|
| `original_file` | Model_CFBB0203_在线自适应_原点分段.zip |
| `create_time` | 2026-09-20T17:37:30.674 |
| `inputs` | 15 |
| `outputs` | 3 |
| `variant` | 0203CFBP__实时优化应用工程20260920102145709_online_adapt |

## 关系

- **app**：[RTO-0203CFBP](RTO-0203CFBP.md)

## 断言（3 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-000025` | `input_count` | 15 | 个 |  | 采用 | B | SRC-030 `off_model_basic_info.csv` |
| `CLM-000026` | `model_form` | ONNX 神经网络代理模型（ROM） |  |  | 采用 | C | SRC-030 `model/*.onnx` |
| `CLM-000027` | `output_count` | 3 | 个 |  | 采用 | B | SRC-030 `off_model_basic_info.csv` |

### 断言说明

- `CLM-000026`：导出目录 model/ 下为 ONNX 文件；配置只记路径，不记权重

