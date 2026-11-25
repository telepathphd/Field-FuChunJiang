# CFBP0102（MDL-0102CFBP-CFBP0102）

> ROM 模型 · 状态 未知

**别名**：CFBP0102

## 结构属性

| 字段 | 值 |
|---|---|
| `original_file` | Model_CFBB0102_20260919.zip |
| `create_time` | 2026-09-19T11:14:44.947 |
| `inputs` | 5 |
| `outputs` | 2 |
| `variant` | 0102CFBP__实时优化应用工程20260920100444277_comm |

## 关系

- **app**：[RTO-0102CFBP](RTO-0102CFBP.md)

## 断言（3 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-000195` | `input_count` | 5 | 个 |  | 采用 | B | SRC-052 `off_model_basic_info.csv` |
| `CLM-000196` | `model_form` | ONNX 神经网络代理模型（ROM） |  |  | 采用 | C | SRC-052 `model/*.onnx` |
| `CLM-000197` | `output_count` | 2 | 个 |  | 采用 | B | SRC-052 `off_model_basic_info.csv` |

### 断言说明

- `CLM-000196`：导出目录 model/ 下为 ONNX 文件；配置只记路径，不记权重

