# SNCR 喷枪（含压缩空气伴喷）（EQP-SNCR-GUN）

> 设备/部件 · 状态 未知

1#、2# 炉各 1#-6# 喷枪，3# 炉 1#-8# 喷枪；压缩空气分三路伴喷。喷枪布置位置待核对。

## 结构属性

| 字段 | 值 |
|---|---|
| `source` | DCS 画面转写 |

## 关系

- **system**：[SYS-DENOX](SYS-DENOX.md)
- **upstream**：[EQP-NH3-PUMP](EQP-NH3-PUMP.md)、[EQP-DILWATER](EQP-DILWATER.md)
- **downstream**：[EQP-FURNACE](EQP-FURNACE.md)

## 断言（5 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-940112` | `gun_count` | 6 | 支 |  | 待核 | B | SRC-090 `§1 ammonia_injection.branches#1` |
| `CLM-940113` | `gun_count` | 6 | 支 |  | 待核 | B | SRC-090 `§1 ammonia_injection.branches#2` |
| `CLM-940114` | `gun_count` | 8 | 支 |  | 待核 | B | SRC-090 `§1 ammonia_injection.branches#3` |
| `CLM-960016` | `note_text` | 喷射系统：喷枪 14 套（含备品）+ 计量模块柜 2 套；喷枪安装图与分离器开孔图给出开孔位置（图纸 TX14002S-J0105/J0104） |  |  | 采用 | B | SRC-116 `喷枪图 / 设备一览表 序号3.1~3.2` |
| `CLM-960015` | `set_count` | 14 | 套 |  | 待核 | B | SRC-141 `设备一览表 TX14002S-J0102 序号3.1 喷枪` |

### 断言说明

- `CLM-940112`：1# 炉 1#-6# 喷枪
- `CLM-940113`：2# 炉 1#-6# 喷枪
- `CLM-940114`：3# 炉 1#-8# 喷枪
- `CLM-960015`：设备表写“14 套，两套，含备品备件”；DCS 画面为 1#/2# 各 1#-6# 喷枪（12 支）+ 3# 1#-8#，14 套中在役 12 支 + 备品 2 支的对应关系待现场核对

