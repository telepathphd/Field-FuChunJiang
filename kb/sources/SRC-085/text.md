# 3号炉汽水系统.yaml

> 来源 SRC-085：raw/extracted/nested/3号炉汽水系统.yaml
> SHA256 61ce7dd801979eb07663d5eab3453ab043977b73ae1a9ff6092028b5a4b1c676（9556 B）
> 转换：用户把 DCS 监控画面做成结构化转写（YAML/JSON + Markdown 表）；数值是画面读数，未经 DCS 点表复核，断言一律 待核。
> 定位：章节标题（如 §2 核心设备与烟风参数）+ 原文行号。

system_meta:
  plant: "江苏富春江环保热电有限公司"
  unit: "3#高温高压锅炉"
  subsystem: "汽水系统 (Steam-Water System)"
  process_topology:
    - "给水母管 -> 主/旁路给水调节阀 -> 省煤器 -> 汽包"
    - "汽包 -> 连续排污(2路) / 紧急放水"
    - "汽包 -> 过热器前段(上下2路) -> 低温过热器 -> 一级减温器 -> 屏式/中温过热器 -> 二级减温器 -> 高温过热器 -> 主蒸汽集箱(带反冲洗) -> 主蒸汽出口"
    - "减温水取自给水调节阀前母管，分两路：下支路进一级减温器，上支路进二级减温器"
  units:
    temperature: "°C"
    pressure: "MPa"
    flow: "t/h"
    cumulative_flow: "t"
    level: "mm"
    valve_opening: "%"

snapshots:
  - id: "snap_01_load130"
    source_file: "给水200℃ 130负荷汽水png.jpg"
    dcs_theme: "dark_screenshot"
    timestamp: null
    active_alarm: null
    feedwater:
      flow: 131.9
      pressure: [11.2, 11.2]
      main_valve: { opening: 65.2, mode: null }
      bypass_valve: { opening: 0.3, mode: null }
      economizer_inlet_temp: 199.9
      economizer_outlet_upper_temps: [300.6, 296.4]
      economizer_outlet_lower_temps: [311.1, 304.4]
      cumulative_flow: null
    steam_drum:
      pressure: [9.9]
      water_levels: [50.7, 35.1, 49.6]
      wall_temps:
        left_col: [307.5, 309.7, 308.8, 308.0]
        right_col: [307.4, 308.8, 308.9, 309.6]
      continuous_blowdown_opening: [4.0, 4.4]
      emergency_drain_status: "closed"
    superheater_and_attemperator:
      drum_outlet_temps: { upper: 319.1, lower: 324.4 }
      low_temp_sh_outlet_temp: 385.3
      stage1_desuperheater:
        outlet_temp: 358.1
        spray_valve: { opening: 60.1, mode: null }
        spray_flow: 5.0
      mid_temp_sh_outlet_temp: 487.1
      stage2_desuperheater:
        outlet_temp: 455.4
        spray_valve: { opening: 50.3, mode: null }
        spray_flow: 4.2
    main_steam:
      header_pressure: [9.5, 9.4]
      header_temps: [543.9, 539.7]
      outlet_temp: 535.1
      outlet_pressure: 9.3
      outlet_flow: 130.2
      cumulative_flow: null

  - id: "snap_02_load150"
    source_file: "3#炉150 汽水.jpg"
    dcs_theme: "dark_screenshot"
    timestamp: null
    active_alarm: null
    feedwater:
      flow: 151.9
      pressure: [12.2, 12.2]
      main_valve: { opening: 60.2, mode: null }
      bypass_valve: { opening: 0.4, mode: null }
      economizer_inlet_temp: 207.9
      economizer_outlet_upper_temps: [312.6, 305.0]
      economizer_outlet_lower_temps: [312.4, 311.1]
      cumulative_flow: null
    steam_drum:
      pressure: [9.8]
      water_levels: [15.0, 2.0, 16.6]
      wall_temps:
        left_col: [309.6, 310.7, 309.6, 307.0]
        right_col: [309.2, 311.1, 308.1, 310.6]
      continuous_blowdown_opening: [5.2, 4.5]
      emergency_drain_status: "closed"
    superheater_and_attemperator:
      drum_outlet_temps: { upper: 319.0, lower: 323.7 }
      low_temp_sh_outlet_temp: 369.9
      stage1_desuperheater:
        outlet_temp: 356.9
        spray_valve: { opening: 4.8, mode: null }
        spray_flow: 1.6
      mid_temp_sh_outlet_temp: 487.6
      stage2_desuperheater:
        outlet_temp: 471.3
        spray_valve: { opening: 20.9, mode: null }
        spray_flow: 3.2
    main_steam:
      header_pressure: [9.3, 9.2]
      header_temps: [539.9, 537.5]
      outlet_temp: 534.9
      outlet_pressure: 9.1
      outlet_flow: 150.6
      cumulative_flow: null

  - id: "snap_03_20230812"
    source_file: "b7e09092692399c114cedfe8e803e32.jpg"
    dcs_theme: "light_screen_photo"
    timestamp: "2023-08-12 11:19:04"
    active_alarm:
      time: "2023-08-12 10:51:07"
      tag: "3#炉沸下温度后1"
      value: 907.54
      level: "HI"
    feedwater:
      flow: 154.5
      pressure: [12.0, 12.0]
      main_valve: { opening: 61.1, mode: "手动" }
      bypass_valve: { opening: 0.5, mode: "手动" }
      economizer_inlet_temp: 206.9
      economizer_outlet_upper_temps: [311.9, 308.2]
      economizer_outlet_lower_temps: [311.9, 310.6]
      cumulative_flow: 1775823
    steam_drum:
      pressure: [9.74, 9.75]
      water_levels: [22, 7, 31]
      wall_temps:
        left_col: [308.8, 311.3, 310.2, 309.8]
        right_col: [309.1, 310.7, 308.9, 311.5]
      continuous_blowdown_opening: [4.8, 5.0]
      emergency_drain_status: "closed"
    superheater_and_attemperator:
      drum_outlet_temps: { upper: 320.4, lower: 324.2 }
      low_temp_sh_outlet_temp: 369.6
      stage1_desuperheater:
        outlet_temp: 358.2
        spray_valve: { opening: 20.0, mode: "手动" }
        spray_flow: 2.4
      mid_temp_sh_outlet_temp: 482.8
      stage2_desuperheater:
        outlet_temp: 467.2
        spray_valve: { opening: 20.4, mode: "手动" }
        spray_flow: 3.1
    main_steam:
      header_pressure: [9.19, 9.17]
      header_temps: [536.1, 534.2]
      outlet_temp: 532.0
      outlet_pressure: 9.02
      outlet_flow: 149.3
      cumulative_flow: 1739297

  - id: "snap_04_20230827"
    source_file: "23.8.27（汽水）.jpg"
    dcs_theme: "light_screen_photo"
    timestamp: "2023-08-27 09:06:36"
    active_alarm:
      time: "2023-08-27 09:03:19"
      tag: "3#炉沸下温度前2"
      value: 904.08
      level: "HI"
    feedwater:
      flow: 151.8
      pressure: [12.5, 12.5]
      main_valve: { opening: 57.9, mode: "手动" }
      bypass_valve: { opening: 0.5, mode: "手动" }
      economizer_inlet_temp: 205.7
      economizer_outlet_upper_temps: [312.8, 309.0]
      economizer_outlet_lower_temps: [313.3, 311.8]
      cumulative_flow: 1820607
    steam_drum:
      pressure: [9.90, 9.90]
      water_levels: [26, 9, 26]
      wall_temps:
        left_col: [309.2, 311.5, 310.7, 310.1]
        right_col: [309.2, 311.0, 309.0, 311.6]
      continuous_blowdown_opening: [4.6, 4.9]
      emergency_drain_status: "closed"
    superheater_and_attemperator:
      drum_outlet_temps: { upper: 320.4, lower: 324.4 }
      low_temp_sh_outlet_temp: 372.4
      stage1_desuperheater:
        outlet_temp: 358.3
        spray_valve: { opening: 40.0, mode: "手动" }
        spray_flow: 3.2
      mid_temp_sh_outlet_temp: 481.9
      stage2_desuperheater:
        outlet_temp: 469.3
        spray_valve: { opening: 30.4, mode: "手动" }
        spray_flow: 2.5
    main_steam:
      header_pressure: [9.33, 9.31]
      header_temps: [542.6, 541.2]
      outlet_temp: 539.1
      outlet_pressure: 9.15
      outlet_flow: 152.3
      cumulative_flow: 1783287

  - id: "snap_05_20230901"
    source_file: "0590bbd18ed7ec5e6618b18082d50bf.jpg"
    dcs_theme: "light_screen_photo"
    timestamp: "2023-09-01 09:57:09"
    active_alarm:
      time: "2023-09-01 09:48:36"
      tag: "3#炉沸下温度前1"
      value: 911.28
      level: "HI"
    feedwater:
      flow: 162.6
      pressure: [12.4, 12.4]
      main_valve: { opening: 62.7, mode: "手动" }
      bypass_valve: { opening: 0.4, mode: "手动" }
      economizer_inlet_temp: 208.4
      economizer_outlet_upper_temps: [313.4, 305.3]
      economizer_outlet_lower_temps: [314.3, 312.9]
      cumulative_flow: 1837639
    steam_drum:
      pressure: [10.03, 10.04]
      water_levels: [3, -12, 7]
      wall_temps:
        left_col: [309.9, 312.4, 311.3, 310.7]
        right_col: [310.2, 312.0, 309.8, 312.5]
      continuous_blowdown_opening: [4.5, 4.8]
      emergency_drain_status: "closed"
    superheater_and_attemperator:
      drum_outlet_temps: { upper: 320.9, lower: 325.0 }
      low_temp_sh_outlet_temp: 372.3
      stage1_desuperheater:
        outlet_temp: 359.5
        spray_valve: { opening: 36.2, mode: "手动" }
        spray_flow: 3.0
      mid_temp_sh_outlet_temp: 484.3
      stage2_desuperheater:
        outlet_temp: 462.2
        spray_valve: { opening: 45.1, mode: "手动" }
        spray_flow: 4.3
    main_steam:
      header_pressure: [9.43, 9.41]
      header_temps: [540.0, 537.4]
      outlet_temp: 535.2
      outlet_pressure: 9.24
      outlet_flow: 159.6
      cumulative_flow: 1800050

  - id: "snap_06_20230913"
    source_file: "2f5f8c327ff6aae8776a27f704024dd.jpg"
    dcs_theme: "light_screen_photo"
    timestamp: "2023-09-13 14:37:38"
    active_alarm:
      time: "2023-09-13 14:15:05"
      tag: "3#炉沸下温度前1"
      value: 915.00
      level: "HI"
    feedwater:
      flow: 168.1
      pressure: [12.7, 12.7]
      main_valve: { opening: 62.1, mode: "手动" }
      bypass_valve: { opening: 0.4, mode: "手动" }
      economizer_inlet_temp: 202.6
      economizer_outlet_upper_temps: [313.4, 311.3]
      economizer_outlet_lower_temps: [314.5, 313.2]
      cumulative_flow: 1879620
    steam_drum:
      pressure: [10.08, 10.09]
      water_levels: [12, -1, 17]
      wall_temps:
        left_col: [309.5, 312.0, 310.6, 310.2]
        right_col: [309.5, 311.2, 309.3, 311.9]
      continuous_blowdown_opening: [4.7, 5.0]
      emergency_drain_status: "closed"
    superheater_and_attemperator:
      drum_outlet_temps: { upper: 320.2, lower: 324.5 }
      low_temp_sh_outlet_temp: 375.3
      stage1_desuperheater:
        outlet_temp: 360.9
        spray_valve: { opening: 30.0, mode: "手动" }
        spray_flow: 3.3
      mid_temp_sh_outlet_temp: 484.8
      stage2_desuperheater:
        outlet_temp: 463.6
        spray_valve: { opening: 34.9, mode: "手动" }
        spray_flow: 3.9
    main_steam:
      header_pressure: [9.44, 9.42]
      header_temps: [540.4, 536.8]
      outlet_temp: 535.6
      outlet_pressure: 9.24
      outlet_flow: 164.6
      cumulative_flow: 1841317