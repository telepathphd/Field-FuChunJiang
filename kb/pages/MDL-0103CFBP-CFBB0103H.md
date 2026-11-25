# CFBB0103H（MDL-0103CFBP-CFBB0103H）

> ROM 模型 · 状态 未知

qss

**别名**：CFBB0103H

## 结构属性

| 字段 | 值 |
|---|---|
| `original_file` | CFB并联_B01+B03_一次风自变量_氧量_CS环境温度 _ gainE_q_ss_no_amb.zip |
| `create_time` | 2026-07-30T09:55:37.058 |
| `inputs` | 12 |
| `outputs` | 16 |
| `variant` | 0103CFBP__实时优化应用工程20260920102310749 |

## 关系

- **app**：[RTO-0103CFBP](RTO-0103CFBP.md)

## 断言（3 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-000105` | `input_count` | 12 | 个 |  | 采用 | B | SRC-042 `off_model_basic_info.csv` |
| `CLM-000106` | `model_form` | ONNX 神经网络代理模型（ROM） |  |  | 采用 | C | SRC-042 `model/*.onnx` |
| `CLM-000107` | `output_count` | 16 | 个 |  | 采用 | B | SRC-042 `off_model_basic_info.csv` |

### 断言说明

- `CLM-000106`：导出目录 model/ 下为 ONNX 文件；配置只记路径，不记权重

