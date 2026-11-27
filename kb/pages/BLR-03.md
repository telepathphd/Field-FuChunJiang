# 3#循环流化床锅炉（BLR-03）

> 锅炉 · 状态 运行

铭牌与运行限值来自说明书 docx / 运行规程（2026-11-25）；109J、81J96 图册 11 张 DWG 已于 2026-11-26 转矢量文本并数字化（SRC-091~112）；热力计算书、水循环/阻力计算书仍缺。

## 结构属性

| 字段 | 值 |
|---|---|
| `type` | CFB |

## 关系

- **plant**：[PLT-FCJ](PLT-FCJ.md)

## 断言（117 条）

| 断言 | 谓词 | 值 | 单位 | 工况 | 状态 | 置信度 | 来源·定位 |
|---|---|---|---|---|---|---|---|
| `CLM-900007` | `equipment_status` | 运行 |  |  | 采用 | B | SRC-001 `模型开发清单收集/智慧电厂收集资料/3#炉/152J-SM1(Q)锅炉说明书.doc` |
| `CLM-900008` | `fuel` | 煤（循环流化床，称重给煤机给煤） |  |  | 采用 | B | SRC-001 `模型开发清单收集/模型开发收资清单(2).xls#3.5 给煤机说明书` |
| `CLM-900009` | `note_text` | 说明书待数字化（152J-SM1 锅炉说明书、152J-7 汽水系统图、152J-10 燃烧系统图、4.3 配风系统图） |  |  | 弃用 | B | SRC-001 `模型开发清单收集/智慧电厂收集资料/3#炉/` |
| `CLM-970001` | `rated_steam_tph` | 150 | t/h |  | 冲突 | B | SRC-068 `安全阀计算书 计算书页 序号1 锅炉额定蒸发量 D=150000 kg/h` |
| `CLM-970002` | `max_continuous_steam_tph` | 165 | t/h |  | 采用 | B | SRC-068 `安全阀计算书 计算书页 序号2 最大连续蒸发量 D=165000 kg/h` |
| `CLM-970003` | `drum_P_MPag` | 10.75 | MPag |  | 采用 | B | SRC-068 `安全阀计算书 计算书页 序号4 锅筒工作压力 Pg2=10.75 MPa` |
| `CLM-970004` | `safety_valve_set_P_MPag` | 10.29 | MPag |  | 采用 | B | SRC-068 `安全阀计算书 计算书页 序号5 汇汽集箱安全阀整定压力 P1=1.08×Pg1` |
| `CLM-970005` | `safety_valve_set_P_MPag` | 11.64 | MPag |  | 采用 | B | SRC-068 `安全阀计算书 计算书页 序号6 锅筒安全阀整定压力 P2=1.08×Pg2` |
| `CLM-970006` | `valve_spec` | 汇汽集箱安全阀 P54110V DN65（1 只）；汽包安全阀 PN200 DN80（1 只） |  |  | 采用 | B | SRC-068 `安全阀计算书 计算书页 序号9~10 安全阀型式` |
| `CLM-970007` | `note_text` | 安全阀排汽量：汇汽集箱 68689 kg/h + 汽包 119400 kg/h = 188089 kg/h，大于最大连续蒸发量 165000 kg/h，计算书判定“满足”（序号13~14） |  |  | 采用 | B | SRC-068 `安全阀计算书 计算书页 序号11~14` |
| `CLM-970008` | `note_text` | 安全阀整定压力规则按工作压力的 1.08 倍取（Pg1 汇汽集箱 9.8→10.29 实际取 1.05 档；Pg2 锅筒 10.75→11.64）。用同一规则反算 1#/2# 炉（109J）：锅筒工作压力 10.9 → 1.08×10.9≈11.77，与 109J-7 图纸的 11.78 MPa 吻合；汇汽集箱 9.8 → 1.05~1.08 档 ≈ 10.29~10.58，与图纸的 10.29/10.58 两只吻合 |  |  | 采用 | B | SRC-068 `安全阀计算书 计算书页 序号5~6 + 109J-7 对照` |
| `CLM-910069` | `boiler_model` | UG-110/9.8-M（152J-SM1(Q)），单锅筒横置式、自然循环、全悬吊 π 型 |  |  | 采用 | B | SRC-070 `§封面` |
| `CLM-910070` | `manufacturer` | 无锡华光锅炉股份有限公司（无锡锅炉厂） |  |  | 采用 | B | SRC-070 `§封面` |
| `CLM-910071` | `manufacture_year` | 2019 |  |  | 采用 | B | SRC-070 `§封面` |
| `CLM-910072` | `rated_steam_tph` | 110 | t/h |  | 采用 | B | SRC-070 `§二/1、主要工作参数 铭牌蒸发量` |
| `CLM-910075` | `rated_steam_T_C` | 540 | ℃ |  | 采用 | B | SRC-070 `§二/1、主要工作参数 额定蒸汽温度` |
| `CLM-910076` | `rated_steam_P_MPag` | 9.8 | MPag |  | 采用 | B | SRC-070 `§二/1、主要工作参数 额定蒸汽压力（表压）` |
| `CLM-910078` | `feedwater_T_C` | 215 | ℃ |  | 采用 | B | SRC-070 `§二/1、主要工作参数 给水温度` |
| `CLM-910079` | `exhaust_gas_T_C` | 140 | ℃ |  | 采用 | B | SRC-070 `§二/1、主要工作参数 锅炉排烟温度（～140）` |
| `CLM-910080` | `blowdown_pct` | 1 | % |  | 采用 | B | SRC-070 `§二/1、主要工作参数 排污率 ≤1` |
| `CLM-910081` | `air_preheater_inlet_T_C` | 35 | ℃ |  | 采用 | B | SRC-070 `§二/1、主要工作参数 空预器进风温度` |
| `CLM-910082` | `design_eff_calc_pct` | 92.4 | % |  | 采用 | B | SRC-070 `§二/1、主要工作参数 锅炉计算热效率` |
| `CLM-910083` | `design_eff_guar_pct` | 92 | % |  | 采用 | B | SRC-070 `§二/1、主要工作参数 锅炉保证热效率` |
| `CLM-910084` | `fuel_consumption_tph` | 19.7 | t/h |  | 采用 | B | SRC-070 `§二/1、主要工作参数 燃料消耗量（设计煤种）` |
| `CLM-910085` | `primary_hot_air_T_C` | 159 | ℃ |  | 采用 | B | SRC-070 `§二/1、主要工作参数 一次热风温度` |
| `CLM-910086` | `secondary_hot_air_T_C` | 164 | ℃ |  | 采用 | B | SRC-070 `§二/1、主要工作参数 二次热风温度` |
| `CLM-910087` | `air_flow_ratio` | 50：50 | % |  | 采用 | B | SRC-070 `§二/1、主要工作参数 一、二次风量比` |
| `CLM-910088` | `circulation_ratio` | 20～25 | ~ |  | 采用 | B | SRC-070 `§二/1、主要工作参数 循环倍率` |
| `CLM-910089` | `ash_ratio` | 灰 6 : 渣 4；排灰 1.7 t/h、排渣 1.1 t/h（设计煤种） |  |  | 采用 | B | SRC-070 `§二/1、主要工作参数 灰渣比/排灰量/排渣量` |
| `CLM-910090` | `design_coal_qnet` | 4994 kcal/kg（收到基低位，蒙煤，设计煤种） |  |  | 采用 | B | SRC-070 `§二/2、设计燃料 蒙煤指标` |
| `CLM-970009` | `note_text` | 点火系统由 DHK-II 就地点火控制柜、JGD-20 高能点火装置、JDTZ-300 电动推进装置、JHJ-Ⅰ-2 火焰检测装置、机械雾化油枪 JJYQ-600 组成（江阴创捷电气）；为 DCS 提供无源触点动作信号 |  |  | 采用 | B | SRC-072 `第 3 页 一、系统组成` |
| `CLM-970010` | `note_text` | 点火控制三种方式：就地手操、远方盘面点动、远方 DCS 程控；可实现就地/远方切换、火焰监视与运行工况指示 |  |  | 采用 | B | SRC-072 `第 3 页 二、系统主要控制逻辑` |
| `CLM-970011` | `note_text` | 点火系统工作条件：控制/油阀/点火 AC220V，推进器电机 AC380V，额定功率 1.5 kW；就地控制柜环境温度 ≤50℃、点火器与推进器 ≤80℃，海拔 ≤1000 m |  |  | 采用 | B | SRC-072 `第 3 页 三、工作条件` |
| `CLM-970012` | `note_text` | 点火操作时序：吹扫点火管路 2~3 min → 进点火枪 → 开油阀并点火 → 火检亮后伴烧 10 s → 退点火枪；油枪停投后必须吹扫；温度超 850℃ 需报警（后者见 109J-3 注5） |  |  | 采用 | B | SRC-072 `第 4 页 五、操作过程` |
| `CLM-970013` | `note_text` | 就地控制柜外形 1400×650×400 mm（防尘防水柜式），防爆/仪控接口详见说明书附图（原理图与端子连接图） |  |  | 采用 | B | SRC-072 `第 5 页 六、安装` |
| `CLM-910073` | `rated_steam_tph` | 110 | t/h |  | 采用 | B | SRC-073 `§第二章 一、锅炉主要设计参数（表 序号1-20） 序号1` |
| `CLM-910074` | `max_continuous_steam_tph` | 165 | t/h |  | 采用 | B | SRC-073 `§第二章 一、锅炉主要设计参数（表 序号1-20） 序号2 最大连续运行蒸发量` |
| `CLM-910077` | `drum_P_MPag` | 10.8 | MPag |  | 采用 | B | SRC-073 `§第二章 一、锅炉主要设计参数（表 序号1-20） 序号2 汽包工作压力` |
| `CLM-910091` | `flyash_share_pct` | 60 | % |  | 采用 | B | SRC-073 `§第二章 一、锅炉主要设计参数（表 序号1-20） 序号12 锅炉飞灰份额` |
| `CLM-910092` | `drum_centerline_m` | 38 | m |  | 采用 | B | SRC-073 `§第二章 一、锅炉主要设计参数（表 序号1-20） 序号20 汽包中心线高度` |
| `CLM-910093` | `boiler_water_volume_m3` | 67 | m3 |  | 采用 | B | SRC-073 `§15. 3#锅炉本体水容积 运行时约 67 m3` |
| `CLM-910094` | `drum_water_volume_m3` | 20 | m3 |  | 采用 | B | SRC-073 `§第二章 一、锅炉主要设计参数（表 序号1-20） 序号19 汽包水容积 ~20` |
| `CLM-910097` | `mft_bed_temp_C` | 1050 | ℃ |  | 采用 | B | SRC-073 `§MFT 跳闸条件第3条：床温高于1050℃` |
| `CLM-910100` | `drum_level_highhigh_mm` | 250 | mm |  | 采用 | B | SRC-073 `§MFT 跳闸条件：汽包水位高高值（高出正常水位+250mm，三取二）` |
| `CLM-910103` | `drum_level_lowlow_mm` | -200 | mm |  | 采用 | B | SRC-073 `§MFT 跳闸条件：汽包水位低低值（低出正常水位-200mm，三取二）` |
| `CLM-910106` | `spray_max_tph` | 12 | t/h |  | 采用 | B | SRC-073 `§超温调节：设计最大喷水量可达 12 t/h` |
| `CLM-910109` | `load_range_pct` | 30～100 | % |  | 采用 | B | SRC-073 `§燃用设计煤种时可在 30～100% 额定负荷稳定燃烧` |
| `CLM-910112` | `excess_air_alpha` | 1.2 | 1 |  | 采用 | B | SRC-073 `§额定负荷时 α=1.2` |
| `CLM-910115` | `overpressure_test_MPag` | 13.5 | MPag |  | 采用 | B | SRC-073 `§水压试验：3# 炉超压压力 13.5 MPa` |
| `CLM-910116` | `note_text` | 锅炉本体汽水阻力：汽侧总阻力 0.95 MPa，水侧总阻力 0.35 MPa |  |  | 采用 | B | SRC-073 `§14. 3#锅炉本体汽水阻力` |
| `CLM-910121` | `windbox_P` | 5500～7500 | Pa |  | 采用 | B | SRC-073 `§第一章 出渣量：3# 炉通常运行时风室压力 5500~7500Pa` |
| `CLM-930038` | `total_width_mm` | 21100 | mm |  | 待核 | C | SRC-078 `§2 关键标高与尺寸数据表` |
| `CLM-930039` | `furnace_span_mm` | 9400 | mm |  | 待核 | C | SRC-078 `§2 关键标高与尺寸数据表` |
| `CLM-930040` | `cyclone_span_mm` | 6100 | mm |  | 待核 | C | SRC-078 `§2 关键标高与尺寸数据表` |
| `CLM-930041` | `tail_span_mm` | 5600 | mm |  | 待核 | C | SRC-078 `§2 关键标高与尺寸数据表` |
| `CLM-930042` | `top_elevation_mm` | 42600 | mm |  | 待核 | C | SRC-078 `§2 关键标高与尺寸数据表` |
| `CLM-930043` | `drum_center_elevation_mm` | 38000 | mm |  | 待核 | C | SRC-078 `§2 关键标高与尺寸数据表` |
| `CLM-930044` | `operating_floor_mm` | 8000 | mm |  | 待核 | C | SRC-078 `§2 关键标高与尺寸数据表` |
| `CLM-940001` | `observed_steam_flow_tph` | 130.2 | t/h | 约 132 t/h（给水 200℃） | 待核 | B | SRC-085 `snap_01_load130（给水200℃ 130负荷汽水png.jpg）` |
| `CLM-940002` | `observed_steam_T_C` | 535.1 | ℃ | 约 132 t/h（给水 200℃） | 待核 | B | SRC-085 `snap_01_load130（给水200℃ 130负荷汽水png.jpg）` |
| `CLM-940003` | `observed_drum_P_MPa` | 9.9 | MPa | 约 132 t/h（给水 200℃） | 待核 | B | SRC-085 `snap_01_load130（给水200℃ 130负荷汽水png.jpg）` |
| `CLM-940004` | `observed_steam_flow_tph` | 150.6 | t/h | 约 152 t/h | 待核 | B | SRC-085 `snap_02_load150（3#炉150 汽水.jpg）` |
| `CLM-940005` | `observed_steam_T_C` | 534.9 | ℃ | 约 152 t/h | 待核 | B | SRC-085 `snap_02_load150（3#炉150 汽水.jpg）` |
| `CLM-940006` | `observed_drum_P_MPa` | 9.8 | MPa | 约 152 t/h | 待核 | B | SRC-085 `snap_02_load150（3#炉150 汽水.jpg）` |
| `CLM-940007` | `observed_steam_flow_tph` | 149.3 | t/h | 约 154 t/h | 待核 | B | SRC-085 `snap_03_20230812（b7e09092692399c114cedfe8e803e32.jpg）` |
| `CLM-940008` | `observed_steam_T_C` | 532 | ℃ | 约 154 t/h | 待核 | B | SRC-085 `snap_03_20230812（b7e09092692399c114cedfe8e803e32.jpg）` |
| `CLM-940009` | `observed_drum_P_MPa` | 9.74 | MPa | 约 154 t/h | 待核 | B | SRC-085 `snap_03_20230812（b7e09092692399c114cedfe8e803e32.jpg）` |
| `CLM-940010` | `observed_steam_flow_tph` | 152.3 | t/h | 约 152 t/h | 待核 | B | SRC-085 `snap_04_20230827（23.8.27（汽水）.jpg）` |
| `CLM-940011` | `observed_steam_T_C` | 539.1 | ℃ | 约 152 t/h | 待核 | B | SRC-085 `snap_04_20230827（23.8.27（汽水）.jpg）` |
| `CLM-940012` | `observed_drum_P_MPa` | 9.9 | MPa | 约 152 t/h | 待核 | B | SRC-085 `snap_04_20230827（23.8.27（汽水）.jpg）` |
| `CLM-940013` | `observed_steam_flow_tph` | 159.6 | t/h | 约 163 t/h | 待核 | B | SRC-085 `snap_05_20230901（0590bbd18ed7ec5e6618b18082d50bf.jpg）` |
| `CLM-940014` | `observed_steam_T_C` | 535.2 | ℃ | 约 163 t/h | 待核 | B | SRC-085 `snap_05_20230901（0590bbd18ed7ec5e6618b18082d50bf.jpg）` |
| `CLM-940015` | `observed_drum_P_MPa` | 10.03 | MPa | 约 163 t/h | 待核 | B | SRC-085 `snap_05_20230901（0590bbd18ed7ec5e6618b18082d50bf.jpg）` |
| `CLM-940016` | `observed_steam_flow_tph` | 164.6 | t/h | 约 168 t/h | 待核 | B | SRC-085 `snap_06_20230913（2f5f8c327ff6aae8776a27f704024dd.jpg）` |
| `CLM-940017` | `observed_steam_T_C` | 535.6 | ℃ | 约 168 t/h | 待核 | B | SRC-085 `snap_06_20230913（2f5f8c327ff6aae8776a27f704024dd.jpg）` |
| `CLM-940018` | `observed_drum_P_MPa` | 10.08 | MPa | 约 168 t/h | 待核 | B | SRC-085 `snap_06_20230913（2f5f8c327ff6aae8776a27f704024dd.jpg）` |
| `CLM-940019` | `observed_coal_flow_tph` | 17.55 | t/h | 130t/h负荷 | 待核 | B | SRC-086 `case_1_load_130（给水200℃ 130负荷燃烧.jpg）` |
| `CLM-940020` | `observed_PA_flow_m3h` | 51291 | m3/h | 130t/h负荷 | 待核 | B | SRC-086 `case_1_load_130（给水200℃ 130负荷燃烧.jpg）` |
| `CLM-940021` | `observed_windbox_P_kPa` | 7.2 | kPa | 130t/h负荷 | 待核 | B | SRC-086 `case_1_load_130（给水200℃ 130负荷燃烧.jpg）` |
| `CLM-940022` | `observed_coal_flow_tph` | 18.29 | t/h | 155t/h负荷 | 待核 | B | SRC-086 `case_2_load_155（155.jpg）` |
| `CLM-940023` | `observed_PA_flow_m3h` | 56132.9 | m3/h | 155t/h负荷 | 待核 | B | SRC-086 `case_2_load_155（155.jpg）` |
| `CLM-940024` | `observed_windbox_P_kPa` | 7.3 | kPa | 155t/h负荷 | 待核 | B | SRC-086 `case_2_load_155（155.jpg）` |
| `CLM-940025` | `observed_coal_flow_tph` | 18.98 | t/h | 150t/h负荷 | 待核 | B | SRC-086 `case_3_load_150（3#炉150燃烧.jpg）` |
| `CLM-940026` | `observed_PA_flow_m3h` | 55363.6 | m3/h | 150t/h负荷 | 待核 | B | SRC-086 `case_3_load_150（3#炉150燃烧.jpg）` |
| `CLM-940027` | `observed_windbox_P_kPa` | 7.2 | kPa | 150t/h负荷 | 待核 | B | SRC-086 `case_3_load_150（3#炉150燃烧.jpg）` |
| `CLM-940028` | `observed_coal_flow_tph` | 19.9 | t/h | 150t/h负荷 | 待核 | B | SRC-086 `case_4_20230812（c90085ba2e977df30da5fd4261e008e.jpg）` |
| `CLM-940029` | `observed_PA_flow_m3h` | 55590 | m3/h | 150t/h负荷 | 待核 | B | SRC-086 `case_4_20230812（c90085ba2e977df30da5fd4261e008e.jpg）` |
| `CLM-940030` | `observed_windbox_P_kPa` | 7.115 | kPa | 150t/h负荷 | 待核 | B | SRC-086 `case_4_20230812（c90085ba2e977df30da5fd4261e008e.jpg）` |
| `CLM-940031` | `observed_coal_flow_tph` | 20 | t/h | 152t/h负荷 | 待核 | B | SRC-086 `case_5_20230827（23.8.27.jpg）` |
| `CLM-940032` | `observed_PA_flow_m3h` | 55957 | m3/h | 152t/h负荷 | 待核 | B | SRC-086 `case_5_20230827（23.8.27.jpg）` |
| `CLM-940033` | `observed_windbox_P_kPa` | 7.1 | kPa | 152t/h负荷 | 待核 | B | SRC-086 `case_5_20230827（23.8.27.jpg）` |
| `CLM-940036` | `observed_NOx_conv_mg_Nm3` | 19.39 | mg/Nm3 | 给水200℃，130 T/H 负荷工况 | 待核 | B | SRC-087 `snapshot_1（给水200℃ 130负荷脱销png.jpg）` |
| `CLM-940037` | `observed_NH3_slip_ppm` | 0.39 | ppm | 给水200℃，130 T/H 负荷工况 | 待核 | B | SRC-087 `snapshot_1（给水200℃ 130负荷脱销png.jpg）` |
| `CLM-940038` | `observed_NH3_flow_L_h` | 289.47 | L/h | 给水200℃，130 T/H 负荷工况 | 待核 | B | SRC-087 `snapshot_1（给水200℃ 130负荷脱销png.jpg）` |
| `CLM-940039` | `observed_NOx_conv_mg_Nm3` | 18.72 | mg/Nm3 | 150 T/H 负荷工况 | 待核 | B | SRC-087 `snapshot_2（3#炉150 脱硝.jpg）` |
| `CLM-940040` | `observed_NH3_slip_ppm` | 0.56 | ppm | 150 T/H 负荷工况 | 待核 | B | SRC-087 `snapshot_2（3#炉150 脱硝.jpg）` |
| `CLM-940041` | `observed_NH3_flow_L_h` | 183.83 | L/h | 150 T/H 负荷工况 | 待核 | B | SRC-087 `snapshot_2（3#炉150 脱硝.jpg）` |
| `CLM-940042` | `observed_NOx_conv_mg_Nm3` | 21.05 | mg/Nm3 | 153 T/H 负荷工况，SCR入口温度约350℃ | 待核 | B | SRC-087 `snapshot_3（23.8.27（脱硝 SCR 进口温度386 350）.jpg）` |
| `CLM-940043` | `observed_NH3_slip_ppm` | 0.4 | ppm | 153 T/H 负荷工况，SCR入口温度约350℃ | 待核 | B | SRC-087 `snapshot_3（23.8.27（脱硝 SCR 进口温度386 350）.jpg）` |
| `CLM-940044` | `observed_NH3_flow_L_h` | 195.73 | L/h | 153 T/H 负荷工况，SCR入口温度约350℃ | 待核 | B | SRC-087 `snapshot_3（23.8.27（脱硝 SCR 进口温度386 350）.jpg）` |
| `CLM-940045` | `observed_NOx_conv_mg_Nm3` | 20.8 | mg/Nm3 | 158.8 T/H 负荷工况（新版DCS界面） | 待核 | B | SRC-087 `snapshot_4（0f7e4bc617eafc2f7964cee6b8833a7.jpg）` |
| `CLM-940046` | `observed_NH3_slip_ppm` | 0.52 | ppm | 158.8 T/H 负荷工况（新版DCS界面） | 待核 | B | SRC-087 `snapshot_4（0f7e4bc617eafc2f7964cee6b8833a7.jpg）` |
| `CLM-940047` | `observed_NH3_flow_L_h` | 266 | L/h | 158.8 T/H 负荷工况（新版DCS界面） | 待核 | B | SRC-087 `snapshot_4（0f7e4bc617eafc2f7964cee6b8833a7.jpg）` |
| `CLM-940048` | `observed_NOx_conv_mg_Nm3` | 8.12 | mg/Nm3 | 160.5 T/H 高负荷工况，高氨水量与较高氨逃逸 | 待核 | B | SRC-087 `snapshot_5（0a0f6bb988852e8109bb74bab49d44c.jpg）` |
| `CLM-940049` | `observed_NH3_slip_ppm` | 1.34 | ppm | 160.5 T/H 高负荷工况，高氨水量与较高氨逃逸 | 待核 | B | SRC-087 `snapshot_5（0a0f6bb988852e8109bb74bab49d44c.jpg）` |
| `CLM-940050` | `observed_NH3_flow_L_h` | 348.49 | L/h | 160.5 T/H 高负荷工况，高氨水量与较高氨逃逸 | 待核 | B | SRC-087 `snapshot_5（0a0f6bb988852e8109bb74bab49d44c.jpg）` |
| `CLM-940057` | `observed_load_tph` | 126.64 | t/h | 约 79 t/h（2# 炉） | 待核 | B | SRC-090 `§2 三工况结构化快照（S1，2022 3.2 78脱销（2#炉））` |
| `CLM-940065` | `observed_load_tph` | 123.38 | t/h | 约 88 t/h（2# 炉） | 待核 | B | SRC-090 `§2 三工况结构化快照（S2，2022 3.3 88脱销（2#炉））` |
| `CLM-940073` | `observed_load_tph` | 126.98 | t/h | 约 132 t/h（2# 炉） | 待核 | B | SRC-090 `§2 三工况结构化快照（S3，132脱硝）` |
| `CLM-955007` | `note_text` | 3# 炉二次风量位号在不同期导出里换过名：早期 B03_SAF_P2_PV、8 月下旬后 B03_SAF_P3_PV；拼长序列前必须先做位号映射，否则会缺列 |  |  | 采用 | B | SRC-144 `热电8月前/README.md §历史曲线` |
| `CLM-969007` | `unit_anomaly` | 二次风风量在支路 40000 m3/h 处硬封顶（总风量正好 80000，= 80 km3/h）：两个支路点各 5.06 与 1.51% 的采样正好等于 40000，总风量 1.52% 的采样正好等于 80000。点表组态量程是支路 0~500000、总 0~1000000，所以不是量程截断，而是变送器上限/计算限幅——这正是 RTO 里 3# 二次风量恒在 79.9999 的来源。 |  |  | 待核 | B | SRC-172 `kb/registry/dcs_hist_20s.csv.gz#B03_SAF_FT_PV1/2/3` |
| `CLM-969009` | `unit_anomaly` | DCS 里的 NOx 入口/出口（B03_NOX_AS_PV1/PV2）、锅炉效率与煤耗日平均（B03_OPT_EFF_DAY/ YMH_DAY/ BMH_DAY）在整段窗口恒 0；煤质低位发热量 B03_CF_AS_QET 恒 5000、炉渣含碳 B03_CF_AS_CS 恒 0。即 DCS 侧没有可用的环保与效率数据，效率对拍只能用 RTO 日志的效率列（且该列按 158℃ 给水算，偏高约 3 pp） |  |  | 待核 | B | SRC-172 `kb/registry/dcs_hist_varstats.csv` |
| `CLM-969010` | `note_text` | 风量口径已由数据钉死：一次风「测量值处理后」= 左右热风量之和（PV1+PV2，均值差 0.00 km3/h，相关 0.87），不含 PV3「出口风量」（62~69 km3/h，比处理后值大 8 左右）；二次风总风量 PV3 = PV1+PV2（差 <0.2%）。取数时不要混用「处理后」与「出口/支路」两套口径。 |  |  | 采用 | A | SRC-172 `kb/registry/dcs_hist_20s.csv.gz` |
| `CLM-969012` | `note_text` | 3# 炉 17 天实测区间（20 s，72120 个样本）：主汽压力 8.80~9.38 MPa、主汽温度 514.5~549.3 ℃、给水温度 194.9~203.4 ℃、给水流量 83.95~159.1 t/h、床温 782.1~922.9 ℃、氧量 0.68~4.81 % 、炉膛负压 -839.8~68.13 Pa、风室压力 6.53~8.10 kPa、排烟温度 112.6~141.3 ℃、汽包水位 -29.49~25.68 mm。 |  |  | 采用 | A | SRC-172 `kb/registry/dcs_hist_varstats.csv` |
| `CLM-969013` | `note_text` | 3# 一二次风比不是常数：一次风量恒在 ~58.15 km3/h（流化风），二次风随负荷从 41.068 涨到 80.0 km3/h，所以 PA 占比 105.119 t/h 时 0.586、134.171 t/h 时 0.453、150.91 t/h 时 0.424。铭牌 50:50、规程 55:45、画面 59.6:40.4 三套常数都不对——画面那组对应的其实相当于 110 t/h 左右的负荷。机理模型对拍已改用实测值（parity_cases.json 的 B3_nov_105/134/151）。 |  |  | 采用 | A | SRC-172 `kb/registry/dcs_load_bands.csv` |
| `CLM-969014` | `note_text` | 排烟温度有两个口径：DCS 点 B03_SET_AS_PV1 实测 112.6~141.3 ℃（随负荷升），而 DCS 画面 stage7 是 151~158 ℃，差 25~30 K 应对应低省（Q-3#-01 未确认）。机理模型的 exhaust_T 必须注明是哪一口径；旧对拍 case 用 140 ℃，新 case 用 122/130/134 ℃。 |  |  | 待核 | A | SRC-172 `kb/registry/dcs_load_bands.csv#exh` |
| `CLM-969015` | `note_text` | 模型煤量与实测煤量的差（口径校验）：150-160 t/h 段（蒸汽 150.9 t/h）实测总煤量中位 20.9 t/h，即 t/t=0.139；模型按铭牌 η=92.4% 反算只要 19.96 t/h（t/t=0.132）。若相信实测煤量，反算 η≈88.1%，比铭牌低 6~8 个百分点——即 CONTEXT 里「现场给煤/蒸汽/煤热值三者互不自洽」在 2026-11 这段同样成立，模型仍应「蒸汽量取现场、给煤按铭牌 η 反算」。 |  |  | 采用 | A | SRC-172 `kb/registry/dcs_load_bands.csv#coal` |

### 断言说明

- `CLM-900007`：3# 炉型号 152J 系列；B3 RTO L 数据覆盖 2026-08-26~09-16
- `CLM-900008`：3# 炉对应耐压称重给煤机技术协议
- `CLM-900009`：2026-11-25 现场另存 docx（SRC-070）后已数字化，本条被 CLM-910069 起的铭牌断言取代
- `CLM-970001`：计算书以 150 t/h 为额定蒸发量、165 t/h 为最大连续蒸发量；与铭牌 110 t/h（CLM-910072，SRC-070）差 40 t/h。150/165 的比例（1.1）比 110/165（1.5）更符合常规，怀疑铭牌蒸发量抄录或口径有误，向厂家确认（Q3）。本条按冲突并列，不覆盖铭牌值
- `CLM-970002`：与运行规程 SRC-073 的 165 t/h 一致，互为印证
- `CLM-970003`：计算书口径为锅筒工作压力（含汽水阻力 10.75）；运行规程汽包压力 10.8（CLM-910?，SRC-073），两者相差 0.05 MPa，属工作压力与运行压力不同口径，不按冲突处理
- `CLM-970004`：1.08×9.8=10.58，计算书取 10.29（另一口径 1.05×9.8）；本值以计算书为准
- `CLM-970005`：1.08×10.75=11.61，计算书取 11.64；对应锅筒安全阀
- `CLM-970006`：每处各 1 只，共 2 只；与 1#/2# 109J 图册的 4 只（各 2 只）不同
- `CLM-970007`：这是 Q3 待补的“安全门起座/回座压力与流量”的流量半边
- `CLM-970008`：跨机型交叉核实：1#/2# 图纸的 4 个整定压力由此解释
- `CLM-910069`：无锡华光锅炉股份有限公司，2019 年 12 月
- `CLM-910076`：原文明确为表压
- `CLM-910080`：上限值
- `CLM-970009`：与 109J-3（1#/2#）的床下点火测点表互为对照：1#/2# 油枪为机械雾化、油压 2.0~2.5MPa
- `CLM-910097`：1#、2# 炉六取四，3# 炉四取二；信号来自燃烧控制系统
- `CLM-910121`：按要求根据入炉煤粒度调整
- `CLM-930038`：三跨合计（9400+6100+5600）
- `CLM-930039`：左跨：炉膛与燃烧室
- `CLM-930040`：中跨：旋风分离器与返料器
- `CLM-930041`：右跨：尾部对流烟道
- `CLM-930042`：锅炉钢架顶板
- `CLM-930043`：汽包区域标高（另一标注 39300）
- `CLM-930044`：主运转层
- `CLM-940001`：画面读数（main_steam.outlet_flow），未与点表复核
- `CLM-940002`：画面读数（main_steam.outlet_temp），未与点表复核
- `CLM-940003`：画面读数（steam_drum.pressure[0]），未与点表复核；压力表压/绝压未标（Q6）
- `CLM-940004`：画面读数（main_steam.outlet_flow），未与点表复核
- `CLM-940005`：画面读数（main_steam.outlet_temp），未与点表复核
- `CLM-940006`：画面读数（steam_drum.pressure[0]），未与点表复核；压力表压/绝压未标（Q6）
- `CLM-940007`：画面读数（main_steam.outlet_flow），未与点表复核
- `CLM-940008`：画面读数（main_steam.outlet_temp），未与点表复核
- `CLM-940009`：画面读数（steam_drum.pressure[0]），未与点表复核；压力表压/绝压未标（Q6）
- `CLM-940010`：画面读数（main_steam.outlet_flow），未与点表复核
- `CLM-940011`：画面读数（main_steam.outlet_temp），未与点表复核
- `CLM-940012`：画面读数（steam_drum.pressure[0]），未与点表复核；压力表压/绝压未标（Q6）
- `CLM-940013`：画面读数（main_steam.outlet_flow），未与点表复核
- `CLM-940014`：画面读数（main_steam.outlet_temp），未与点表复核
- `CLM-940015`：画面读数（steam_drum.pressure[0]），未与点表复核；压力表压/绝压未标（Q6）
- `CLM-940016`：画面读数（main_steam.outlet_flow），未与点表复核
- `CLM-940017`：画面读数（main_steam.outlet_temp），未与点表复核
- `CLM-940018`：画面读数（steam_drum.pressure[0]），未与点表复核；压力表压/绝压未标（Q6）
- `CLM-940019`：画面读数（coal_feeding.total_coal_flow_t_h），未与点表复核
- `CLM-940020`：画面读数（furnace.primary_air_flow_m3_h.total），未与点表复核
- `CLM-940021`：画面读数（furnace.windbox_pressure_kpa[0]），未与点表复核
- `CLM-940022`：画面读数（coal_feeding.total_coal_flow_t_h），未与点表复核
- `CLM-940023`：画面读数（furnace.primary_air_flow_m3_h.total），未与点表复核
- `CLM-940024`：画面读数（furnace.windbox_pressure_kpa[0]），未与点表复核
- `CLM-940025`：画面读数（coal_feeding.total_coal_flow_t_h），未与点表复核
- `CLM-940026`：画面读数（furnace.primary_air_flow_m3_h.total），未与点表复核
- `CLM-940027`：画面读数（furnace.windbox_pressure_kpa[0]），未与点表复核
- `CLM-940028`：画面读数（coal_feeding.total_coal_flow_t_h），未与点表复核
- `CLM-940029`：画面读数（furnace.primary_air_flow_m3_h.total），未与点表复核
- `CLM-940030`：画面读数（furnace.windbox_pressure_kpa[0]），未与点表复核
- `CLM-940031`：画面读数（coal_feeding.total_coal_flow_t_h），未与点表复核
- `CLM-940032`：画面读数（furnace.primary_air_flow_m3_h.total），未与点表复核
- `CLM-940033`：画面读数（furnace.windbox_pressure_kpa[0]），未与点表复核
- `CLM-940036`：画面读数（折算基准按 DCS 折算值，基准氧量待确认）
- `CLM-940037`：画面读数（氨逃逸）
- `CLM-940038`：画面读数；旧版组态标 t/h，按 L/h 口径记录（见 unit_anomaly）
- `CLM-940039`：画面读数（折算基准按 DCS 折算值，基准氧量待确认）
- `CLM-940040`：画面读数（氨逃逸）
- `CLM-940041`：画面读数；旧版组态标 t/h，按 L/h 口径记录（见 unit_anomaly）
- `CLM-940042`：画面读数（折算基准按 DCS 折算值，基准氧量待确认）
- `CLM-940043`：画面读数（氨逃逸）
- `CLM-940044`：画面读数；旧版组态标 t/h，按 L/h 口径记录（见 unit_anomaly）
- `CLM-940045`：画面读数（折算基准按 DCS 折算值，基准氧量待确认）
- `CLM-940046`：画面读数（氨逃逸）
- `CLM-940047`：画面读数；旧版组态标 t/h，按 L/h 口径记录（见 unit_anomaly）
- `CLM-940048`：画面读数（折算基准按 DCS 折算值，基准氧量待确认）
- `CLM-940049`：画面读数（氨逃逸）
- `CLM-940050`：画面读数；旧版组态标 t/h，按 L/h 口径记录（见 unit_anomaly）
- `CLM-940057`：§2.3 分炉运行数据（1#/2#/3# 同一画面）
- `CLM-940065`：§2.3 分炉运行数据（1#/2#/3# 同一画面）
- `CLM-940073`：§2.3 分炉运行数据（1#/2#/3# 同一画面）
- `CLM-955007`：引自 README，本轮未逐文件比对列名；做长序列拼接前应核对
- `CLM-969007`：数值上钉死了「79.9999 = 80 km3/h 封顶」；成因待现场确认（变送器 0~40000 m3/h 还是 DCS 内部限幅）
- `CLM-969009`：与 CONTEXT「RTO 29 个变量里 15 个恒值」是同一类问题：组态有、数据没接
- `CLM-969010`：B03_PAF_FT_PV 54.9~63.9 km3/h、B03_PAF_FT_PV1 27.2~32.2、PV2 27.3~32.0、PV3 62.1~68.9 m3/h
- `CLM-969012`：给水温度 195~203℃ 低于设计 215℃，与 CONTEXT「3# 给水 201~209℃」同向；风室压力 6.5~8.1 kPa 落在运行规程低床压改造后的 6.0~7.5 kPa 附近（略高）
- `CLM-969013`：二次风封顶时（B03_SAF_FT_PV3>=80000）的风比不计入；150-160 段仍有 3.1% 样本被封顶剔除，所以高负荷段的 PA 占比只能算上界
- `CLM-969014`：低省的存在与温降可由两个口径的差值反推，但低省是否投运、旁路开度未确认
- `CLM-969015`：煤量取 150-160 段中位 21.8 t/h；Δh 按 540℃ 出口、199℃ 给水的 2555 kJ/kg

### 冲突对


