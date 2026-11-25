# CFBP0102_1（MDL-0102CFBP-CFBP0102-1）

> ROM 模型 · 状态 未知

**别名**：CFBP0102_1

## 结构属性

| 字段 | 值 |
|---|---|
| `original_file` | Model_CFBB0102_20260919.zip |
| `create_time` | 2026-09-20T09:04:01.085 |
| `inputs` | 5 |
| `outputs` | 3 |
| `variant` | 0102CFBP__实时优化应用工程20260920100444277_comm |

## 关系

- **app**：[RTO-0102CFBP](RTO-0102CFBP.md)

## 断言（3 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-000198` | `input_count` | 5 | 个 |  | 采用 | B | SRC-052 `off_model_basic_info.csv` |
| `CLM-000199` | `model_form` | ONNX 神经网络代理模型（ROM） |  |  | 采用 | C | SRC-052 `model/*.onnx` |
| `CLM-000200` | `output_count` | 3 | 个 |  | 采用 | B | SRC-052 `off_model_basic_info.csv` |

### 断言说明

- `CLM-000199`：导出目录 model/ 下为 ONNX 文件；配置只记路径，不记权重

