# CFB_0123_2（MDL-0123CFBPC-CFB-0123-2）

> ROM 模型 · 状态 未知

**别名**：CFB_0123_2

## 结构属性

| 字段 | 值 |
|---|---|
| `original_file` | Model_CFBB010203_20260919_02.zip |
| `create_time` | 2026-09-20T08:43:31.139 |
| `inputs` | 6 |
| `outputs` | 3 |
| `variant` | 0123CFBPC__实时优化应用工程20260920100718535_comm |

## 关系

- **app**：[RTO-0123CFBPC](RTO-0123CFBPC.md)

## 断言（3 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-000147` | `input_count` | 6 | 个 |  | 采用 | B | SRC-046 `off_model_basic_info.csv` |
| `CLM-000148` | `model_form` | ONNX 神经网络代理模型（ROM） |  |  | 采用 | C | SRC-046 `model/*.onnx` |
| `CLM-000149` | `output_count` | 3 | 个 |  | 采用 | B | SRC-046 `off_model_basic_info.csv` |

### 断言说明

- `CLM-000148`：导出目录 model/ 下为 ONNX 文件；配置只记路径，不记权重

