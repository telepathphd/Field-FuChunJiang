# CFB0103gainE1（MDL-0103CFBPC-CFB0103GAINE1）

> ROM 模型 · 状态 未知

**别名**：CFB0103gainE1

## 结构属性

| 字段 | 值 |
|---|---|
| `original_file` | Model_CFBB0103_20260919.zip |
| `create_time` | 2026-09-20T08:58:01.360 |
| `inputs` | 5 |
| `outputs` | 3 |
| `variant` | 0103CFBPC__实时优化应用工程20260920102354829 |

## 关系

- **app**：[RTO-0103CFBPC](RTO-0103CFBPC.md)

## 断言（3 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-000135` | `input_count` | 5 | 个 |  | 采用 | B | SRC-043 `off_model_basic_info.csv` |
| `CLM-000136` | `model_form` | ONNX 神经网络代理模型（ROM） |  |  | 采用 | C | SRC-043 `model/*.onnx` |
| `CLM-000137` | `output_count` | 3 | 个 |  | 采用 | B | SRC-043 `off_model_basic_info.csv` |

### 断言说明

- `CLM-000136`：导出目录 model/ 下为 ONNX 文件；配置只记路径，不记权重

