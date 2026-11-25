# 称重给煤机（EQP-COALFEEDER）

> 设备/部件 · 状态 未知

3 台；送煤风、播煤风、密封风取自一次风侧。

## 结构属性

| 字段 | 值 |
|---|---|
| `drawing` | 152J-10(Q) |

## 关系

- **system**：[SYS-COMBUST](SYS-COMBUST.md)
- **boiler**：[BLR-03](BLR-03.md)
- **downstream**：[EQP-FURNACE](EQP-FURNACE.md)

## 断言（3 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-930019` | `capacity_tph` | 12 | t/h |  | 待核 | C | SRC-079 `§2 核心设备与烟风参数（YAML）` |
| `CLM-930020` | `unit_count` | 3 | 台 |  | 待核 | C | SRC-079 `§2 核心设备与烟风参数（YAML）` |
| `CLM-930021` | `redundancy` | 2 台运行（24 t/h）即可满足满负荷 |  |  | 待核 | C | SRC-079 `§2 核心设备与烟风参数（YAML）` |

### 断言说明

- `CLM-930019`：单台出力

