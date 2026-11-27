# 知识库索引

> 由 python tools/p1_pages.py 生成，再跑会覆盖；改数字请改断言后重跑。

## 怎么查

1. 用下面的实体表或别名表找到编号，打开 kb/pages/{编号}.md。
2. 页里每一行量值都带 CLM- 编号、状态、置信度和 SRC-编号#定位。
3. 来源与哈希在 kb/registry/sources.yaml；RTO 配置的规整表在 kb/registry/*.csv。
4. 词义不明先读 [术语表](glossary.md)。CFBP/CFBPC/BC 控制器、MV/CV/DV、床压差、q_ss 都在那里。
5. 位号先查 [位号目录](pages/tags.md)。
6. 设备/部件、子系统、集箱看 EQP-/SYS-/HDR- 页；流向草图在 kb/ontology/topology_piping.yaml（只表达谁接谁，不是断言）。
7. 待现场确认的问题在 docs/plan/05_待现场确认问题清单.md。

## 规模

| 指标 | 数量 |
|---|---:|
| 实体 | 182 |
| 断言 | 949 |
| 来源（已登记并哈希） | 172 |
| 断言·采用 | 734 |
| 断言·待核 | 209 |
| 断言·弃用 | 3 |
| 断言·冲突 | 3 |
| 置信度 A | 78 |
| 置信度 B | 774 |
| 置信度 C | 97 |

## 别名

| 叫法 | 去向 |
|---|---|
| 0102 | [GRP-0102](pages/GRP-0102.md) |
| 0103 | [GRP-0103](pages/GRP-0103.md) |
| 0123 | [GRP-0123](pages/GRP-0123.md) |
| 0203 | [GRP-0203](pages/GRP-0203.md) |
| B01_bed_dp | [VAR-BED-DP](pages/VAR-BED-DP.md) |
| B01_bed_pressure_diff | [VAR-BED-PRESSURE-DIFF](pages/VAR-BED-PRESSURE-DIFF.md) |
| B01_bed_temp | [VAR-BED-TEMP](pages/VAR-BED-TEMP.md) |
| B01_boiler_efficiency | [VAR-BOILER-EFFICIENCY](pages/VAR-BOILER-EFFICIENCY.md) |
| B01_coal_feed | [VAR-COAL-FEED](pages/VAR-COAL-FEED.md) |
| B01_feedwater_temp | [VAR-FEEDWATER-TEMP](pages/VAR-FEEDWATER-TEMP.md) |
| B01_fg_t | [VAR-FG-T](pages/VAR-FG-T.md) |
| B01_fg_t_mean | [VAR-FG-T-MEAN](pages/VAR-FG-T-MEAN.md) |
| B01_main_steam_pressure | [VAR-MAIN-STEAM-PRESSURE](pages/VAR-MAIN-STEAM-PRESSURE.md) |
| B01_main_steam_temp | [VAR-MAIN-STEAM-TEMP](pages/VAR-MAIN-STEAM-TEMP.md) |
| B01_nox_concentration | [VAR-NOX-CONCENTRATION](pages/VAR-NOX-CONCENTRATION.md) |
| B01_oxygen | [VAR-OXYGEN](pages/VAR-OXYGEN.md) |
| B01_primary_air_flow | [VAR-PRIMARY-AIR-FLOW](pages/VAR-PRIMARY-AIR-FLOW.md) |
| B01_q_ss | [VAR-Q-SS](pages/VAR-Q-SS.md) |
| B01_secondary_air_flow | [VAR-SECONDARY-AIR-FLOW](pages/VAR-SECONDARY-AIR-FLOW.md) |
| B01_steam_flow | [VAR-STEAM-FLOW](pages/VAR-STEAM-FLOW.md) |
| B02_bed_dp | [VAR-BED-DP](pages/VAR-BED-DP.md) |
| B02_bed_pressure_diff | [VAR-BED-PRESSURE-DIFF](pages/VAR-BED-PRESSURE-DIFF.md) |
| B02_bed_temp | [VAR-BED-TEMP](pages/VAR-BED-TEMP.md) |
| B02_boiler_efficiency | [VAR-BOILER-EFFICIENCY](pages/VAR-BOILER-EFFICIENCY.md) |
| B02_coal_feed | [VAR-COAL-FEED](pages/VAR-COAL-FEED.md) |
| B02_feedwater_temp | [VAR-FEEDWATER-TEMP](pages/VAR-FEEDWATER-TEMP.md) |
| B02_fg_t | [VAR-FG-T](pages/VAR-FG-T.md) |
| B02_fg_t_mean | [VAR-FG-T-MEAN](pages/VAR-FG-T-MEAN.md) |
| B02_main_steam_pressure | [VAR-MAIN-STEAM-PRESSURE](pages/VAR-MAIN-STEAM-PRESSURE.md) |
| B02_main_steam_temp | [VAR-MAIN-STEAM-TEMP](pages/VAR-MAIN-STEAM-TEMP.md) |
| B02_nox_concentration | [VAR-NOX-CONCENTRATION](pages/VAR-NOX-CONCENTRATION.md) |
| B02_oxygen | [VAR-OXYGEN](pages/VAR-OXYGEN.md) |
| B02_primary_air_flow | [VAR-PRIMARY-AIR-FLOW](pages/VAR-PRIMARY-AIR-FLOW.md) |
| B02_q_ss | [VAR-Q-SS](pages/VAR-Q-SS.md) |
| B02_secondary_air_flow | [VAR-SECONDARY-AIR-FLOW](pages/VAR-SECONDARY-AIR-FLOW.md) |
| B02_steam_flow | [VAR-STEAM-FLOW](pages/VAR-STEAM-FLOW.md) |
| B03.xlsx 点表 | [DS-DCS-POINTS](pages/DS-DCS-POINTS.md) |
| B03_bed_dp | [VAR-BED-DP](pages/VAR-BED-DP.md) |
| B03_bed_pressure_diff | [VAR-BED-PRESSURE-DIFF](pages/VAR-BED-PRESSURE-DIFF.md) |
| B03_boiler_efficiency | [VAR-BOILER-EFFICIENCY](pages/VAR-BOILER-EFFICIENCY.md) |
| B03_coal_feed | [VAR-COAL-FEED](pages/VAR-COAL-FEED.md) |
| B03_feedwater_temp | [VAR-FEEDWATER-TEMP](pages/VAR-FEEDWATER-TEMP.md) |
| B03_main_steam_pressure | [VAR-MAIN-STEAM-PRESSURE](pages/VAR-MAIN-STEAM-PRESSURE.md) |
| B03_main_steam_temp | [VAR-MAIN-STEAM-TEMP](pages/VAR-MAIN-STEAM-TEMP.md) |
| B03_nox_concentration | [VAR-NOX-CONCENTRATION](pages/VAR-NOX-CONCENTRATION.md) |
| B03_oxygen | [VAR-OXYGEN](pages/VAR-OXYGEN.md) |
| B03_primary_air_flow | [VAR-PRIMARY-AIR-FLOW](pages/VAR-PRIMARY-AIR-FLOW.md) |
| B03_q_ss | [VAR-Q-SS](pages/VAR-Q-SS.md) |
| B03_secondary_air_flow | [VAR-SECONDARY-AIR-FLOW](pages/VAR-SECONDARY-AIR-FLOW.md) |
| B03_spray1 | [VAR-SPRAY1](pages/VAR-SPRAY1.md) |
| B03_spray2 | [VAR-SPRAY2](pages/VAR-SPRAY2.md) |
| B03_steam_flow | [VAR-STEAM-FLOW](pages/VAR-STEAM-FLOW.md) |
| B2R1L | [DS-B2R1L](pages/DS-B2R1L.md) |
| B2R2L | [DS-B2R2L](pages/DS-B2R2L.md) |
| B2R3L | [DS-B2R3L](pages/DS-B2R3L.md) |
| B3R1L | [DS-B3R1L](pages/DS-B3R1L.md) |
| B3R2L | [DS-B3R2L](pages/DS-B3R2L.md) |
| B3R3L | [DS-B3R3L](pages/DS-B3R3L.md) |
| D:/DCS_Hist/FuChunJiang_ReDian | [DS-DCS-HIST](pages/DS-DCS-HIST.md) |
| 富春江热电 | [PLT-FCJ](pages/PLT-FCJ.md) |
| 汇总运行数据 | [DS-TRAIN-2025](pages/DS-TRAIN-2025.md) |
| 热电0821 | [PLT-FCJ](pages/PLT-FCJ.md) |
| 训练时序_20251209 | [DS-TRAIN-2025](pages/DS-TRAIN-2025.md) |

## 全厂（1）

| 编号 | 名称 | 断言数 |
|---|---|---:|
| [PLT-FCJ](pages/PLT-FCJ.md) | 江苏富春江环保热电 | 21 |

## 锅炉（3）

| 编号 | 名称 | 断言数 |
|---|---|---:|
| [BLR-01](pages/BLR-01.md) | 1#循环流化床锅炉 | 167 |
| [BLR-02](pages/BLR-02.md) | 2#循环流化床锅炉 | 161 |
| [BLR-03](pages/BLR-03.md) | 3#循环流化床锅炉 | 117 |

## 炉组合（4）

| 编号 | 名称 | 断言数 |
|---|---|---:|
| [GRP-0102](pages/GRP-0102.md) | 1#+2# 炉组合 | 0 |
| [GRP-0103](pages/GRP-0103.md) | 1#+3# 炉组合 | 0 |
| [GRP-0123](pages/GRP-0123.md) | 1#+2#+3# 炉组合 | 0 |
| [GRP-0203](pages/GRP-0203.md) | 2#+3# 炉组合 | 0 |

## 子系统（7）

| 编号 | 名称 | 断言数 |
|---|---|---:|
| [SYS-AIR](pages/SYS-AIR.md) | 配风系统 | 1 |
| [SYS-BLOWDOWN](pages/SYS-BLOWDOWN.md) | 定期排污系统 | 2 |
| [SYS-COMBUST](pages/SYS-COMBUST.md) | 燃烧系统 | 1 |
| [SYS-DENOX](pages/SYS-DENOX.md) | 脱硝系统（SNCR+SCR 公用） | 12 |
| [SYS-SAMPLING](pages/SYS-SAMPLING.md) | 汽水取样系统 | 0 |
| [SYS-SPRAY](pages/SYS-SPRAY.md) | 喷水减温系统 | 1 |
| [SYS-STEAMWATER](pages/SYS-STEAMWATER.md) | 汽水系统 | 1 |

## 设备/部件（28）

| 编号 | 名称 | 断言数 |
|---|---|---:|
| [EQP-APH-PA](pages/EQP-APH-PA.md) | 一次风空气预热器 | 2 |
| [EQP-APH-SA](pages/EQP-APH-SA.md) | 二次风空气预热器 | 2 |
| [EQP-COALFEEDER](pages/EQP-COALFEEDER.md) | 称重给煤机 | 3 |
| [EQP-CYCLONE](pages/EQP-CYCLONE.md) | 旋风分离器 | 0 |
| [EQP-DESH1](pages/EQP-DESH1.md) | 一级喷水减温器（Ø273） | 2 |
| [EQP-DESH2](pages/EQP-DESH2.md) | 二级喷水减温器（Ø273） | 2 |
| [EQP-DILWATER](pages/EQP-DILWATER.md) | 稀释水系统（除盐水罐 + 1#/2# 稀释水泵） | 5 |
| [EQP-DISTRIB](pages/EQP-DISTRIB.md) | 布风板（含水冷风室） | 0 |
| [EQP-DRUM](pages/EQP-DRUM.md) | 汽包（锅筒） | 2 |
| [EQP-DUST](pages/EQP-DUST.md) | 除尘器 | 0 |
| [EQP-ECO](pages/EQP-ECO.md) | 省煤器 | 1 |
| [EQP-FURNACE](pages/EQP-FURNACE.md) | 炉膛（燃烧室） | 0 |
| [EQP-HTSH](pages/EQP-HTSH.md) | 高温过热器 | 1 |
| [EQP-IDF](pages/EQP-IDF.md) | 引风机 | 2 |
| [EQP-LOOPFAN](pages/EQP-LOOPFAN.md) | 流化风机（罗茨风机，含备用） | 3 |
| [EQP-LOOPSEAL](pages/EQP-LOOPSEAL.md) | 返料器（回料阀） | 0 |
| [EQP-LTSH](pages/EQP-LTSH.md) | 低温过热器 | 0 |
| [EQP-NH3-PUMP](pages/EQP-NH3-PUMP.md) | 氨水输送泵（1#/2#） | 5 |
| [EQP-NH3-TANK](pages/EQP-NH3-TANK.md) | 氨水溶液储罐（1#/2#） | 3 |
| [EQP-NH3-UNLOAD](pages/EQP-NH3-UNLOAD.md) | 氨水卸载泵（1#/2#） | 1 |
| [EQP-PAF](pages/EQP-PAF.md) | 一次风机 | 1 |
| [EQP-SAF](pages/EQP-SAF.md) | 二次风机 | 1 |
| [EQP-SCR](pages/EQP-SCR.md) | SCR 反应器 | 8 |
| [EQP-SLAGCOOLER](pages/EQP-SLAGCOOLER.md) | 水冷滚筒冷渣器 | 5 |
| [EQP-SNCR-GUN](pages/EQP-SNCR-GUN.md) | SNCR 喷枪（含压缩空气伴喷） | 5 |
| [EQP-STACK](pages/EQP-STACK.md) | 烟囱 | 0 |
| [EQP-WALLSH](pages/EQP-WALLSH.md) | 包墙/过渡受热面 | 1 |
| [EQP-WINDBOX](pages/EQP-WINDBOX.md) | 风室 | 0 |

## 集箱/母管（2）

| 编号 | 名称 | 断言数 |
|---|---|---:|
| [HDR-BLOWDOWN](pages/HDR-BLOWDOWN.md) | 定期排污汇总母管 | 0 |
| [HDR-MAIN](pages/HDR-MAIN.md) | 汇汽集箱（Ø273） | 3 |

## 实时优化应用（14）

| 编号 | 名称 | 断言数 |
|---|---|---:|
| [RTO-0102B](pages/RTO-0102B.md) | 0102B控制器 | 6 |
| [RTO-0102BC](pages/RTO-0102BC.md) | 0102BC控制器 | 6 |
| [RTO-0102CFBP](pages/RTO-0102CFBP.md) | 0102CFBP | 6 |
| [RTO-0102CFBPC](pages/RTO-0102CFBPC.md) | 0102CFBPC | 6 |
| [RTO-0103CFBP](pages/RTO-0103CFBP.md) | 0103CFBP | 11 |
| [RTO-0103CFBPC](pages/RTO-0103CFBPC.md) | 0103CFBPC | 6 |
| [RTO-0123B](pages/RTO-0123B.md) | 0123B控制器 | 6 |
| [RTO-0123BC](pages/RTO-0123BC.md) | 0123BC控制器 | 6 |
| [RTO-0123CFBP](pages/RTO-0123CFBP.md) | 0123CFBP | 6 |
| [RTO-0123CFBPC](pages/RTO-0123CFBPC.md) | 0123CFBPC | 6 |
| [RTO-0203CFBC](pages/RTO-0203CFBC.md) | 0203CFBC | 6 |
| [RTO-0203CFBP](pages/RTO-0203CFBP.md) | 0203CFBP | 6 |
| [RTO-0203CFBPC](pages/RTO-0203CFBPC.md) | 0203CFBPC | 7 |
| [RTO-FCJ-LEGACY](pages/RTO-FCJ-LEGACY.md) | 热电0821 | 6 |

## ROM 模型（31）

| 编号 | 名称 | 断言数 |
|---|---|---:|
| [MDL-0102B-CFBP0102](pages/MDL-0102B-CFBP0102.md) | CFBP0102 | 3 |
| [MDL-0102BC-CFBPC-0102](pages/MDL-0102BC-CFBPC-0102.md) | CFBPC_0102 | 3 |
| [MDL-0102CFBP-CFBP0102](pages/MDL-0102CFBP-CFBP0102.md) | CFBP0102 | 3 |
| [MDL-0102CFBP-CFBP0102-1](pages/MDL-0102CFBP-CFBP0102-1.md) | CFBP0102_1 | 3 |
| [MDL-0102CFBPC-CFBPC-0102](pages/MDL-0102CFBPC-CFBPC-0102.md) | CFBPC_0102 | 3 |
| [MDL-0102CFBPC-CFBPC-0102-1](pages/MDL-0102CFBPC-CFBPC-0102-1.md) | CFBPC_0102_1 | 3 |
| [MDL-0103CFBP-CFBB0103H](pages/MDL-0103CFBP-CFBB0103H.md) | CFBB0103H | 3 |
| [MDL-0103CFBP-CFBB0103H1](pages/MDL-0103CFBP-CFBB0103H1.md) | CFBB0103H1 | 3 |
| [MDL-0103CFBP-CFBB0103H2](pages/MDL-0103CFBP-CFBB0103H2.md) | CFBB0103H2 | 3 |
| [MDL-0103CFBPC-CFB0103GAINE](pages/MDL-0103CFBPC-CFB0103GAINE.md) | CFB0103gainE | 3 |
| [MDL-0103CFBPC-CFB0103GAINE1](pages/MDL-0103CFBPC-CFB0103GAINE1.md) | CFB0103gainE1 | 3 |
| [MDL-0123B-CFB0123-1](pages/MDL-0123B-CFB0123-1.md) | CFB0123_1 | 3 |
| [MDL-0123BC-CFB-0123-1](pages/MDL-0123BC-CFB-0123-1.md) | CFB_0123_1 | 3 |
| [MDL-0123CFBP-CFB0123-1](pages/MDL-0123CFBP-CFB0123-1.md) | CFB0123_1 | 3 |
| [MDL-0123CFBP-CFB0123-2](pages/MDL-0123CFBP-CFB0123-2.md) | CFB0123_2 | 3 |
| [MDL-0123CFBP-CFB0123-3](pages/MDL-0123CFBP-CFB0123-3.md) | CFB0123_3 | 3 |
| [MDL-0123CFBPC-CFB-0123-1](pages/MDL-0123CFBPC-CFB-0123-1.md) | CFB_0123_1 | 3 |
| [MDL-0123CFBPC-CFB-0123-2](pages/MDL-0123CFBPC-CFB-0123-2.md) | CFB_0123_2 | 3 |
| [MDL-0123CFBPC-CFB-0123-3](pages/MDL-0123CFBPC-CFB-0123-3.md) | CFB_0123_3 | 3 |
| [MDL-0203CFBC-CFB0203-BPC5](pages/MDL-0203CFBC-CFB0203-BPC5.md) | CFB0203_BPC5 | 3 |
| [MDL-0203CFBC-CFB0203-BPC6](pages/MDL-0203CFBC-CFB0203-BPC6.md) | CFB0203_BPC6 | 3 |
| [MDL-0203CFBC-CFB0203-BPC7](pages/MDL-0203CFBC-CFB0203-BPC7.md) | CFB0203_BPC7 | 3 |
| [MDL-0203CFBP-CFB0203-B6](pages/MDL-0203CFBP-CFB0203-B6.md) | CFB0203_B6 | 3 |
| [MDL-0203CFBP-CFB0203-B7](pages/MDL-0203CFBP-CFB0203-B7.md) | CFB0203_B7 | 3 |
| [MDL-0203CFBP-CFB0203-B8](pages/MDL-0203CFBP-CFB0203-B8.md) | CFB0203_B8 | 3 |
| [MDL-0203CFBPC-CFB0203-BPC5](pages/MDL-0203CFBPC-CFB0203-BPC5.md) | CFB0203_BPC5 | 3 |
| [MDL-0203CFBPC-CFB0203-BPC6](pages/MDL-0203CFBPC-CFB0203-BPC6.md) | CFB0203_BPC6 | 3 |
| [MDL-0203CFBPC-CFB0203-BPC7](pages/MDL-0203CFBPC-CFB0203-BPC7.md) | CFB0203_BPC7 | 3 |
| [MDL-0821-CFB0203-B7](pages/MDL-0821-CFB0203-B7.md) | CFB0203_B7 | 3 |
| [MDL-0821-CFB0203-B8](pages/MDL-0821-CFB0203-B8.md) | CFB0203_B8 | 3 |
| [MDL-0821-CFB0203-BPC7](pages/MDL-0821-CFB0203-BPC7.md) | CFB0203_BPC7 | 3 |

## RTO 变量（37）

| 编号 | 名称 | 断言数 |
|---|---|---:|
| [VAR-A0](pages/VAR-A0.md) | a0 | 1 |
| [VAR-A1](pages/VAR-A1.md) | a1 | 1 |
| [VAR-A2](pages/VAR-A2.md) | a2 | 1 |
| [VAR-A3](pages/VAR-A3.md) | a3 | 1 |
| [VAR-B0](pages/VAR-B0.md) | b0 | 1 |
| [VAR-B1](pages/VAR-B1.md) | b1 | 1 |
| [VAR-B2](pages/VAR-B2.md) | b2 | 1 |
| [VAR-B3](pages/VAR-B3.md) | b3 | 1 |
| [VAR-BED-DP](pages/VAR-BED-DP.md) | bed_dp | 1 |
| [VAR-BED-PRESSURE-DIFF](pages/VAR-BED-PRESSURE-DIFF.md) | bed_pressure_diff | 1 |
| [VAR-BED-TEMP](pages/VAR-BED-TEMP.md) | bed_temp | 1 |
| [VAR-BOILER-EFFICIENCY](pages/VAR-BOILER-EFFICIENCY.md) | boiler_efficiency | 1 |
| [VAR-COAL-FEED](pages/VAR-COAL-FEED.md) | coal_feed | 4 |
| [VAR-FEEDWATER-TEMP](pages/VAR-FEEDWATER-TEMP.md) | feedwater_temp | 4 |
| [VAR-FG-T](pages/VAR-FG-T.md) | fg_t | 1 |
| [VAR-FG-T-MEAN](pages/VAR-FG-T-MEAN.md) | fg_t_mean | 1 |
| [VAR-K2](pages/VAR-K2.md) | k2 | 1 |
| [VAR-K3](pages/VAR-K3.md) | k3 | 1 |
| [VAR-MAIN-STEAM-PRESSURE](pages/VAR-MAIN-STEAM-PRESSURE.md) | main_steam_pressure | 4 |
| [VAR-MAIN-STEAM-TEMP](pages/VAR-MAIN-STEAM-TEMP.md) | main_steam_temp | 1 |
| [VAR-MSF-TOTAL](pages/VAR-MSF-TOTAL.md) | MSF_TOTAL | 1 |
| [VAR-NOX-CONCENTRATION](pages/VAR-NOX-CONCENTRATION.md) | nox_concentration | 1 |
| [VAR-OXYGEN](pages/VAR-OXYGEN.md) | oxygen | 4 |
| [VAR-PLACEHOLDER-MV](pages/VAR-PLACEHOLDER-MV.md) | placeholder_mv | 1 |
| [VAR-PLANT-BOILER-EFFICIENCY](pages/VAR-PLANT-BOILER-EFFICIENCY.md) | plant_boiler_efficiency | 1 |
| [VAR-PLANT-NOX-CONCENTRATION](pages/VAR-PLANT-NOX-CONCENTRATION.md) | plant_nox_concentration | 1 |
| [VAR-PRIMARY-AIR-FLOW](pages/VAR-PRIMARY-AIR-FLOW.md) | primary_air_flow | 4 |
| [VAR-Q-SS](pages/VAR-Q-SS.md) | q_ss | 4 |
| [VAR-SECONDARY-AIR-FLOW](pages/VAR-SECONDARY-AIR-FLOW.md) | secondary_air_flow | 4 |
| [VAR-SPRAY1](pages/VAR-SPRAY1.md) | spray1 | 1 |
| [VAR-SPRAY2](pages/VAR-SPRAY2.md) | spray2 | 1 |
| [VAR-STEAM-FLOW](pages/VAR-STEAM-FLOW.md) | steam_flow | 4 |
| [VAR-STEAM-HEADER-MAIN-STEAM-FLOW](pages/VAR-STEAM-HEADER-MAIN-STEAM-FLOW.md) | steam_header_main_steam_flow | 1 |
| [VAR-T01-MSF](pages/VAR-T01-MSF.md) | T01_MSF | 1 |
| [VAR-T01-MSF-AS](pages/VAR-T01-MSF-AS.md) | T01_MSF_AS | 1 |
| [VAR-T02-MSF-AS](pages/VAR-T02-MSF-AS.md) | T02_MSF_AS | 1 |
| [VAR-TOTAL-STEAM-FLOW](pages/VAR-TOTAL-STEAM-FLOW.md) | total_steam_flow | 1 |

## 数据集（10）

| 编号 | 名称 | 断言数 |
|---|---|---:|
| [DS-B2R1L](pages/DS-B2R1L.md) | B2R1L 历史数据 | 4 |
| [DS-B2R2L](pages/DS-B2R2L.md) | B2R2L 历史数据 | 4 |
| [DS-B2R3L](pages/DS-B2R3L.md) | B2R3L 历史数据 | 4 |
| [DS-B3R1L](pages/DS-B3R1L.md) | B3R1L 历史数据 | 4 |
| [DS-B3R2L](pages/DS-B3R2L.md) | B3R2L 历史数据 | 4 |
| [DS-B3R3L](pages/DS-B3R3L.md) | B3R3L 历史数据 | 4 |
| [DS-DCS-HIST](pages/DS-DCS-HIST.md) | DCS 历史数据（17 天，1 s 原始 / 20 s 规整） | 6 |
| [DS-DCS-POINTS](pages/DS-DCS-POINTS.md) | DCS 点表导出（和利时 MACS，全厂） | 3 |
| [DS-DCS-SCREENS](pages/DS-DCS-SCREENS.md) | DCS 画面截图集（1#～3# 炉） | 7 |
| [DS-TRAIN-2025](pages/DS-TRAIN-2025.md) | 训练用长周期时序（2025-12-09 起，汇总运行数据.zip） | 5 |

## 位号（45）

| 编号 | 名称 | 断言数 |
|---|---|---:|
| [TAG-B02-BBT-AS-PV-AV-13](pages/TAG-B02-BBT-AS-PV-AV-13.md) | B02_BBT_AS_PV.AV_13# | 1 |
| [TAG-B02-BFP-AS-PV-AV-13](pages/TAG-B02-BFP-AS-PV-AV-13.md) | B02_BFP_AS_PV.AV_13# | 1 |
| [TAG-B02-BOC-AS-PV-AV-13](pages/TAG-B02-BOC-AS-PV-AV-13.md) | B02_BOC_AS_PV.AV_13# | 1 |
| [TAG-B02-CF-MH-YCQ-AV-13](pages/TAG-B02-CF-MH-YCQ-AV-13.md) | B02_CF_MH_YCQ.AV_13# | 1 |
| [TAG-B02-CF-P3-PV-AV-13](pages/TAG-B02-CF-P3-PV-AV-13.md) | B02_CF_P3_PV.AV_13# | 1 |
| [TAG-B02-FWP-AS-PV1-AV-13](pages/TAG-B02-FWP-AS-PV1-AV-13.md) | B02_FWP_AS_PV1.AV_13# | 1 |
| [TAG-B02-FWT-AS-PV1-AV-13](pages/TAG-B02-FWT-AS-PV1-AV-13.md) | B02_FWT_AS_PV1.AV_13# | 1 |
| [TAG-B02-MFW-P2-PV-AV-13](pages/TAG-B02-MFW-P2-PV-AV-13.md) | B02_MFW_P2_PV.AV_13# | 1 |
| [TAG-B02-MSF-AS-PV-AV-13](pages/TAG-B02-MSF-AS-PV-AV-13.md) | B02_MSF_AS_PV.AV_13# | 5 |
| [TAG-B02-MSP-AS-PV-AV-13](pages/TAG-B02-MSP-AS-PV-AV-13.md) | B02_MSP_AS_PV.AV_13# | 1 |
| [TAG-B02-NDL-AS-PV-AV-13](pages/TAG-B02-NDL-AS-PV-AV-13.md) | B02_NDL_AS_PV.AV_13# | 1 |
| [TAG-B02-NDL-FT-PV1-AV-13](pages/TAG-B02-NDL-FT-PV1-AV-13.md) | B02_NDL_FT_PV1.AV_13# | 1 |
| [TAG-B02-NOX-AS-PV-AV-11](pages/TAG-B02-NOX-AS-PV-AV-11.md) | B02_NOX_AS_PV.AV_11# | 1 |
| [TAG-B02-OPT-PC-DK-AV-13](pages/TAG-B02-OPT-PC-DK-AV-13.md) | B02_OPT_PC_DK.AV_13# | 1 |
| [TAG-B02-OPT-PC-NG1-AV-13](pages/TAG-B02-OPT-PC-NG1-AV-13.md) | B02_OPT_PC_NG1.AV_13# | 4 |
| [TAG-B02-PAF-FT-PV-AV-13](pages/TAG-B02-PAF-FT-PV-AV-13.md) | B02_PAF_FT_PV.AV_13# | 1 |
| [TAG-B02-SAF-P3-PV-AV-13](pages/TAG-B02-SAF-P3-PV-AV-13.md) | B02_SAF_P3_PV.AV_13# | 1 |
| [TAG-B02-SAF-PT-PV1-AV-13](pages/TAG-B02-SAF-PT-PV1-AV-13.md) | B02_SAF_PT_PV1.AV_13# | 1 |
| [TAG-B02-SCM-DPT-PV-AV-13](pages/TAG-B02-SCM-DPT-PV-AV-13.md) | B02_SCM_DPT_PV.AV_13# | 1 |
| [TAG-B02-SET-AS-PV1-AV-13](pages/TAG-B02-SET-AS-PV1-AV-13.md) | B02_SET_AS_PV1.AV_13# | 1 |
| [TAG-B02-STL-FT-PV1-AV-13](pages/TAG-B02-STL-FT-PV1-AV-13.md) | B02_STL_FT_PV1.AV_13# | 1 |
| [TAG-B03-BBT-AS-PV-AV-14](pages/TAG-B03-BBT-AS-PV-AV-14.md) | B03_BBT_AS_PV.AV_14# | 4 |
| [TAG-B03-BFP-AS-PV-AV-14](pages/TAG-B03-BFP-AS-PV-AV-14.md) | B03_BFP_AS_PV.AV_14# | 4 |
| [TAG-B03-BOC-AS-PV-AV-14](pages/TAG-B03-BOC-AS-PV-AV-14.md) | B03_BOC_AS_PV.AV_14# | 4 |
| [TAG-B03-BY11-AS-AM17-AV-14](pages/TAG-B03-BY11-AS-AM17-AV-14.md) | B03_BY11_AS_AM17.AV_14# | 5 |
| [TAG-B03-CF-P3-PV-AV-14](pages/TAG-B03-CF-P3-PV-AV-14.md) | B03_CF_P3_PV.AV_14# | 3 |
| [TAG-B03-FWP-AS-PV1-AV-14](pages/TAG-B03-FWP-AS-PV1-AV-14.md) | B03_FWP_AS_PV1.AV_14# | 4 |
| [TAG-B03-FWT-AS-PV1-AV-14](pages/TAG-B03-FWT-AS-PV1-AV-14.md) | B03_FWT_AS_PV1.AV_14# | 4 |
| [TAG-B03-MFW-P2-PV-AV-14](pages/TAG-B03-MFW-P2-PV-AV-14.md) | B03_MFW_P2_PV.AV_14# | 3 |
| [TAG-B03-MSF-AS-PV-AV-14](pages/TAG-B03-MSF-AS-PV-AV-14.md) | B03_MSF_AS_PV.AV_14# | 5 |
| [TAG-B03-MSP-AS-PV-AV-14](pages/TAG-B03-MSP-AS-PV-AV-14.md) | B03_MSP_AS_PV.AV_14# | 4 |
| [TAG-B03-NDL-AS-PV-AV-14](pages/TAG-B03-NDL-AS-PV-AV-14.md) | B03_NDL_AS_PV.AV_14# | 4 |
| [TAG-B03-NDL-FT-PV1-AV-14](pages/TAG-B03-NDL-FT-PV1-AV-14.md) | B03_NDL_FT_PV1.AV_14# | 4 |
| [TAG-B03-NOX-AS-PV-AV-11](pages/TAG-B03-NOX-AS-PV-AV-11.md) | B03_NOX_AS_PV.AV_11# | 1 |
| [TAG-B03-OPT-PC-DK-AV-14](pages/TAG-B03-OPT-PC-DK-AV-14.md) | B03_OPT_PC_DK.AV_14# | 3 |
| [TAG-B03-OPT-PC-NG1-AV-14](pages/TAG-B03-OPT-PC-NG1-AV-14.md) | B03_OPT_PC_NG1.AV_14# | 3 |
| [TAG-B03-PAF-FT-PV-AV-14](pages/TAG-B03-PAF-FT-PV-AV-14.md) | B03_PAF_FT_PV.AV_14# | 4 |
| [TAG-B03-SAF-P3-PV-AV-14](pages/TAG-B03-SAF-P3-PV-AV-14.md) | B03_SAF_P3_PV.AV_14# | 3 |
| [TAG-B03-SAF-PT-PV1-AV-14](pages/TAG-B03-SAF-PT-PV1-AV-14.md) | B03_SAF_PT_PV1.AV_14# | 4 |
| [TAG-B03-SCM-DPT-PV-AV-14](pages/TAG-B03-SCM-DPT-PV-AV-14.md) | B03_SCM_DPT_PV.AV_14# | 4 |
| [TAG-B03-SCM-PT-PV-AV-14](pages/TAG-B03-SCM-PT-PV-AV-14.md) | B03_SCM_PT_PV.AV_14# | 4 |
| [TAG-B03-SET-AS-PV1-AV-14](pages/TAG-B03-SET-AS-PV1-AV-14.md) | B03_SET_AS_PV1.AV_14# | 4 |
| [TAG-B03-STL-FT-PV1-AV-14](pages/TAG-B03-STL-FT-PV1-AV-14.md) | B03_STL_FT_PV1.AV_14# | 4 |
| [TAG-CHS-MSP-P1-PV-AV-13](pages/TAG-CHS-MSP-P1-PV-AV-13.md) | CHS_MSP_P1_PV.AV_13# | 4 |
| [TAG-CHS-MSP-P1-PV-AV-14](pages/TAG-CHS-MSP-P1-PV-AV-14.md) | CHS_MSP_P1_PV.AV_14# | 4 |

