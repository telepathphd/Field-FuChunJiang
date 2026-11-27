# DCS 点表导出（和利时 MACS，全厂）（DS-DCS-POINTS）

> 数据集 · 状态 未知

用户 2026-11-26 提供的 DCS 组态点表导出，六张表：AMI 模拟量输入 824 点、AS 模拟量设定 420 点、DMI 开关量输入 380 点、DS 开关量设定 48 点，另有 MODULE/MODULE_NEW 的 IO 模块组态。单位/量程/报警限是组态值（B），不是设计值也不是实测值；2# 炉本体未导出。

**别名**：B03.xlsx 点表

## 结构属性

| 字段 | 值 |
|---|---|
| `source` | SRC-171 |
| `file` | raw/B03.xlsx |
| `sheets` | MODULE/MODULE_NEW/AMI/AS/DMI/DS |
| `rows` | 1672 |
| `tables` | kb/registry/dcs_points.csv、dcs_point_groups.csv、dcs_station_modules.csv、tag_dcs_ranges.csv |

## 关系

- **plant**：[PLT-FCJ](PLT-FCJ.md)
- **boilers**：[BLR-03](BLR-03.md)

## 断言（3 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-968077` | `unit_anomaly` | 处理前后同族点量程不一致 6 组：B03_BFP_AS_PV -3000~3000 vs B03_BFP_AS_PV1 -1000~1000；B03_MSF_AS_PV 0~16 vs B03_MSF_AS_PV1 0~250；B03_DPE_AS_PV 0~100 vs B03_DPE_AS_PV1 0~16；DS01_MSF_AS_PV 0~100 vs DS01_MSF_AS_PV1 0~250；DS02_MSF_AS_PV 0~100 vs DS02_MSF_AS_PV1 0~250；DS03_MSF_AS_PV 0~500 vs DS03_MSF_AS_PV1 0~250。处理后点（_AS_PV）的量程不能当原始点（_AS_PV1）用 |  |  | 待核 | B | SRC-171 `kb/registry/tag_dcs_ranges.csv` |
| `CLM-968078` | `unit_anomaly` | 对称负量程（正负同值）却用在物理上非负的量上 2 点：B03_NOX_AS_PV1（3#炉_NOX_入口_测量值，-3000~3000 mg/Nm3）；B03_NOX_AS_PV2（3#炉_NOX_出口_测量值，-3000~3000 mg/Nm3）；按 4-20mA 换算时须先确认零点 |  |  | 待核 | B | SRC-171 `kb/registry/tag_dcs_ranges.csv` |
| `CLM-968079` | `unit_anomaly` | 点名前缀机组与描述里的炉号不符 7 点：B02_OPT_COM_AI 是 2#炉，描述写 3#炉（3#炉_优化_通讯_计数器输入）；B02_OPT_COM_AO 是 2#炉，描述写 3#炉（3#炉_优化_通讯_计数器输出）；B03_BY40_AS_AM3 是 3#炉，描述写 1#炉（1与3并行1#炉软测量蒸汽流量）；B03_BY40_AS_AM5 是 3#炉，描述写 1#炉（1与2并行1#炉软测量蒸汽流量）；B03_BY40_AS_AM7 是 3#炉，描述写 2#炉（2与3并行2#炉软测量蒸汽流量）；B03_BY40_AS_AM9 是 3#炉，描述写 1#炉（1与2与3并行1#炉软测量蒸汽流量）；按描述归炉、按点名取数会串炉 |  |  | 待核 | B | SRC-171 `kb/registry/tag_dcs_ranges.csv` |

### 断言说明

- `CLM-968077`：同族点指 PN 相同的 _AS_PV 与 _AS_PV1；量程差异会直接改变显示与报警
- `CLM-968078`：典型：NOx 用 -3000~3000 mg/Nm3 表达 0~3000，负半区无物理意义
- `CLM-968079`：判据：点名 B0n_ 前缀的炉号必须出现在描述里；只写汽机/母管/内部量的点不算不符

