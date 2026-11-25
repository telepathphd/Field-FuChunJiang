# CFBB0103H1（MDL-0103CFBP-CFBB0103H1）

> ROM 模型 · 状态 未知

**别名**：CFBB0103H1

## 结构属性

| 字段 | 值 |
|---|---|
| `original_file` | Model_CFBB0103_20260919.zip |
| `create_time` | 2026-09-19T10:50:39.067 |
| `inputs` | 5 |
| `outputs` | 2 |
| `variant` | 0103CFBP__实时优化应用工程20260920102310749 |

## 关系

- **app**：[RTO-0103CFBP](RTO-0103CFBP.md)

## 断言（3 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-000108` | `input_count` | 5 | 个 |  | 采用 | B | SRC-042 `off_model_basic_info.csv` |
| `CLM-000109` | `model_form` | ONNX 神经网络代理模型（ROM） |  |  | 采用 | C | SRC-042 `model/*.onnx` |
| `CLM-000110` | `output_count` | 2 | 个 |  | 采用 | B | SRC-042 `off_model_basic_info.csv` |

### 断言说明

- `CLM-000109`：导出目录 model/ 下为 ONNX 文件；配置只记路径，不记权重

