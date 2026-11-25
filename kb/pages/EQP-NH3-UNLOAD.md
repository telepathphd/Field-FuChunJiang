# 氨水卸载泵（1#/2#）（EQP-NH3-UNLOAD）

> 设备/部件 · 状态 未知

并联，把槽车氨水卸入储罐。

## 结构属性

| 字段 | 值 |
|---|---|
| `source` | DCS 画面转写 |

## 关系

- **system**：[SYS-DENOX](SYS-DENOX.md)
- **downstream**：[EQP-NH3-TANK](EQP-NH3-TANK.md)

## 断言（1 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-940109` | `pump_count` | 2 | 台 |  | 待核 | B | SRC-090 `§1 ammonia_storage.nodes` |

### 断言说明

- `CLM-940109`：1#/2# 氨水卸载泵，并联

