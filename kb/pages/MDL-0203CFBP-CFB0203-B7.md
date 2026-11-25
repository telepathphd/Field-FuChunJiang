# CFB0203_B7（MDL-0203CFBP-CFB0203-B7）

> ROM 模型 · 状态 未知

**别名**：CFB0203_B7

## 结构属性

| 字段 | 值 |
|---|---|
| `original_file` | Model_CFBB0203_原点分段_20260919.zip |
| `create_time` | 2026-09-20T09:01:02.080 |
| `inputs` | 5 |
| `outputs` | 3 |
| `variant` | 0203CFBP__实时优化应用工程20260920172748842 |

## 关系

- **app**：[RTO-0203CFBP](RTO-0203CFBP.md)

## 断言（3 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-000086` | `input_count` | 5 | 个 |  | 采用 | B | SRC-035 `off_model_basic_info.csv` |
| `CLM-000087` | `model_form` | ONNX 神经网络代理模型（ROM） |  |  | 采用 | C | SRC-035 `model/*.onnx` |
| `CLM-000088` | `output_count` | 3 | 个 |  | 采用 | B | SRC-035 `off_model_basic_info.csv` |

### 断言说明

- `CLM-000087`：导出目录 model/ 下为 ONNX 文件；配置只记路径，不记权重

