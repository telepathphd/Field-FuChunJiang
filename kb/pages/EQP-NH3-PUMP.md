# 氨水输送泵（1#/2#）（EQP-NH3-PUMP）

> 设备/部件 · 状态 未知

两台并联，向三路喷氨支路供氨水。

## 结构属性

| 字段 | 值 |
|---|---|
| `source` | DCS 画面转写 |

## 关系

- **system**：[SYS-DENOX](SYS-DENOX.md)
- **upstream**：[EQP-NH3-TANK](EQP-NH3-TANK.md)
- **downstream**：[EQP-SNCR-GUN](EQP-SNCR-GUN.md)

## 断言（5 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-940110` | `pump_count` | 2 | 台 |  | 待核 | B | SRC-090 `§1 ammonia_injection.nodes` |
| `CLM-960007` | `pump_flow_m3h` | 1 | m3/h |  | 采用 | B | SRC-141 `设备一览表 TX14002S-J0102 序号1.3 氨水输送泵 AMWP003/004` |
| `CLM-960008` | `pump_head_m` | 150 | m |  | 采用 | B | SRC-141 `设备一览表 TX14002S-J0102 序号1.3` |
| `CLM-960009` | `unit_count` | 2 | 台 |  | 采用 | B | SRC-141 `设备一览表 TX14002S-J0102 序号1.3` |
| `CLM-960010` | `note_text` | 卸载泵 AMWP001/002：30 m³/h、H=20m、2 台；排污泵 AMWP005：15 m³/h、H=20m、1 台 |  |  | 采用 | B | SRC-141 `设备一览表 TX14002S-J0102 序号1.2 / 4.1` |

### 断言说明

- `CLM-940110`：1#/2# 氨水输送泵，并联
- `CLM-960007`：扬程 H=150m；2 台一用一备
- `CLM-960009`：一用一备
- `CLM-960010`：同一实体下并列记录三组泵，避免再拆实体

