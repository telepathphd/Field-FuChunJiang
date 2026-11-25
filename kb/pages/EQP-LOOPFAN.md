# 流化风机（罗茨风机，含备用）（EQP-LOOPFAN）

> 设备/部件 · 状态 未知

为返料箱提供返料风与松动风。

## 结构属性

| 字段 | 值 |
|---|---|
| `drawing` | 152J-10(Q) |

## 关系

- **system**：[SYS-AIR](SYS-AIR.md)、[SYS-COMBUST](SYS-COMBUST.md)
- **downstream**：[EQP-LOOPSEAL](EQP-LOOPSEAL.md)

## 断言（3 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-930027` | `flow_nm3h` | 600 | Nm3/h |  | 待核 | C | SRC-079 `§2 核心设备与烟风参数（YAML）` |
| `CLM-930028` | `pressure_kpa` | 45 | kPa |  | 待核 | C | SRC-079 `§2 核心设备与烟风参数（YAML）` |
| `CLM-930029` | `unit_count` | 3 | 台 |  | 待核 | C | SRC-079 `§2 核心设备与烟风参数（YAML）` |

### 断言说明

- `CLM-930027`：单台风量
- `CLM-930029`：共 3 台，其中 1 台备用

