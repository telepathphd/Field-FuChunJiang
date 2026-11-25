# DCS 画面截图集（3#/2# 炉）（DS-DCS-SCREENS）

> 数据集 · 状态 未知

现场按负荷档截取的 DCS 画面：3# 炉 10.21/10.22/10.24/10.26/10.30/11.2/24.1.3 系列、3# 炉 130T/150T/160T/165T 系列、2# 炉 78~140 t/h 系列。已转写部分见 dcs_snapshots.csv。

## 结构属性

| 字段 | 值 |
|---|---|
| `source` | 现场截图包 SRC-082/083/084 |

## 关系

- **plant**：[PLT-FCJ](PLT-FCJ.md)

## 断言（7 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-940120` | `screen_count` | 42 | 张 |  | 待核 | B | SRC-082 `zip 内截图张数` |
| `CLM-940121` | `screen_count` | 12 | 张 |  | 待核 | B | SRC-083 `zip 内截图张数` |
| `CLM-940122` | `screen_count` | 25 | 张 |  | 待核 | B | SRC-084 `zip 内截图张数` |
| `CLM-940123` | `snapshot_count` | 6 | 个 |  | 待核 | B | SRC-085 `transcribed snapshots` |
| `CLM-940124` | `snapshot_count` | 5 | 个 |  | 待核 | B | SRC-086 `transcribed snapshots` |
| `CLM-940125` | `snapshot_count` | 5 | 个 |  | 待核 | B | SRC-087 `transcribed snapshots` |
| `CLM-940126` | `snapshot_count` | 9 | 个 |  | 待核 | B | SRC-090 `transcribed snapshots` |

### 断言说明

- `CLM-940120`：10.21 运行参数.zip
- `CLM-940121`：2#炉.zip
- `CLM-940122`：3#炉参数.zip
- `CLM-940123`：3号炉汽水系统.yaml 已转写工况
- `CLM-940124`：3号炉燃烧系统.yaml 已转写工况
- `CLM-940125`：3号炉脱硝系统.yaml 已转写工况
- `CLM-940126`：2#炉-图片信息转写.txt 已转写工况

