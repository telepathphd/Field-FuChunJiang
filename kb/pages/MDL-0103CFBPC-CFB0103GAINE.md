# CFB0103gainE（MDL-0103CFBPC-CFB0103GAINE）

> ROM 模型 · 状态 未知

gainE_q_ss

**别名**：CFB0103gainE

## 结构属性

| 字段 | 值 |
|---|---|
| `original_file` | CFB并联_B01+B03_一次风自变量_氧量_CS环境温度 _ gainE_q_ss_no_amb + placeholder_mv.zip |
| `create_time` | 2026-07-30T17:37:19.224 |
| `inputs` | 13 |
| `outputs` | 16 |
| `variant` | 0103CFBPC__实时优化应用工程20260920102354829 |

## 关系

- **app**：[RTO-0103CFBPC](RTO-0103CFBPC.md)

## 断言（3 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-000132` | `input_count` | 13 | 个 |  | 采用 | B | SRC-043 `off_model_basic_info.csv` |
| `CLM-000133` | `model_form` | ONNX 神经网络代理模型（ROM） |  |  | 采用 | C | SRC-043 `model/*.onnx` |
| `CLM-000134` | `output_count` | 16 | 个 |  | 采用 | B | SRC-043 `off_model_basic_info.csv` |

### 断言说明

- `CLM-000133`：导出目录 model/ 下为 ONNX 文件；配置只记路径，不记权重

