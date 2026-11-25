# CFB0203_BPC6（MDL-0203CFBPC-CFB0203-BPC6）

> ROM 模型 · 状态 未知

**别名**：CFB0203_BPC6

## 结构属性

| 字段 | 值 |
|---|---|
| `original_file` | 0203CFBP_0918_2.zip |
| `create_time` | 2026-09-18T14:33:44.982 |
| `inputs` | 5 |
| `outputs` | 3 |
| `variant` | 0203CFBPC__实时优化应用工程20260920172821195 |

## 关系

- **app**：[RTO-0203CFBPC](RTO-0203CFBPC.md)

## 断言（3 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-000056` | `input_count` | 5 | 个 |  | 采用 | B | SRC-032 `off_model_basic_info.csv` |
| `CLM-000057` | `model_form` | ONNX 神经网络代理模型（ROM） |  |  | 采用 | C | SRC-032 `model/*.onnx` |
| `CLM-000058` | `output_count` | 3 | 个 |  | 采用 | B | SRC-032 `off_model_basic_info.csv` |

### 断言说明

- `CLM-000057`：导出目录 model/ 下为 ONNX 文件；配置只记路径，不记权重

