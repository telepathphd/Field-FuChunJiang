# 3号炉燃烧系统.yaml

> 来源 SRC-086：raw/extracted/nested/3号炉燃烧系统.yaml
> SHA256 7a0a418249305f73090a3bc61dd41068beef7100b78b5365acfa416fb9e21d0a（11879 B）
> 转换：用户把 DCS 监控画面做成结构化转写（YAML/JSON + Markdown 表）；数值是画面读数，未经 DCS 点表复核，断言一律 待核。
> 定位：章节标题（如 §2 核心设备与烟风参数）+ 原文行号。

system_info:
  plant: "江苏富春江环保热电有限公司"
  unit: "3#高温高压锅炉"
  system: "燃烧系统 (CFB循环流化床)"
  schema_notes:
    units:
      _t_h: "吨/小时 (t/h)"
      _mpa: "兆帕 (MPa)"
      _kpa: "千帕 (kPa)"
      _mm: "毫米 (mm)"
      _c: "摄氏度 (°C)"
      _m3_h: "立方米/小时 (m³/h)"
      _hz: "赫兹 (Hz)"
      _a: "安培 (A)"
      _pct: "百分比 (%)"
      _mg_m3: "毫克/立方米 (mg/m³)"

snapshots:
  # ==========================================
  # 工况 1: 130 负荷 (给水200℃)
  # ==========================================
  - id: "case_1_load_130"
    source_file: "给水200℃ 130负荷燃烧.jpg"
    timestamp: null
    load_tag: "130t/h负荷"
    active_alarm: null

    steam_water:
      drum_pressure_mpa: 9.6
      header_pressure_mpa: 9.4
      steam_cylinder_pressure_mpa: null
      drum_levels_mm: [49.1, 34.9, 47.9]
      feedwater_flow_t_h: 132.4
      main_steam_flow_t_h: 129.8
      main_steam_temp_c: 539.6
      platen_sh_outlet_temp_c: 467.2
      feedwater_pressure_mpa: 11.2
      main_steam_pressure_mpa: 9.4
      desuperheater_stage1_pct: 0.8
      desuperheater_stage1_t_h: 0.0
      desuperheater_stage2_pct: 0.9
      desuperheater_stage2_t_h: 0.0

    coal_feeding:
      total_coal_flow_t_h: 17.55
      feeders:
        - { id: 1, flow_t_h: 6.1, freq_hz: 17.8, temp_c: 11.7 }
        - { id: 2, flow_t_h: 6.0, freq_hz: 17.1, temp_c: 11.6 }
        - { id: 3, flow_t_h: 5.5, freq_hz: 20.6, temp_c: 11.5 }
      seal_air_kpa: [1.7, 2.2, 1.9]

    furnace:
      upper_temp_c: [894.9, 894.4]
      mid_temp_c: [816.2, 813.7, 799.5, 798.4]
      bed_temp_upper_c: [857.0, 848.7, 882.0, 876.1, 903.5, 896.1]
      bed_temp_lower_c: [881.7, 894.7, 878.1, 894.9]
      windbox_pressure_kpa: [7.2, 7.2]
      primary_air_to_bed_temp_c: [157.9, 174.7]
      primary_air_flow_m3_h: { north: 26489.8, south: 24731.8, total: 51290.96 }

    cyclone_separator:
      outlet_temp_c: [841.3, 844.0]
      body_temp_c: [319.8, 324.5]
      return_leg_temp_c: [890.8, 894.6, 906.0, 902.3]

    flue_gas_pass:
      o2_pct: [2.4, 2.4]
      stages_temp_c:
        - [758.5, 756.2]
        - [623.2, 606.9]
        - [523.1, 500.2]
        - [360.6, 349.4]
        - [232.5, 225.2]
        - [186.1, 199.6]
        - [147.8, 167.3]
        - [90.9, 148.5]

    fans:
      primary_air: { flow_m3_h: 57561.2, pressure_kpa: 8.6, current_a: 18.1, freq_hz: 39.6, damper_pct: 69.0 }
      secondary_air: { flow_m3_h: 34781.8, pressure_kpa: 5.0, current_a: 13.0, freq_hz: 32.5, damper_pct: 90.4 }
      induced_draft: { temp_c: 125.1, pressure_kpa: -3.9, current_a: 42.4, freq_hz: 35.5, damper_pct: 100.2 }

    emissions:
      dust_mg_m3: null
      so2_mg_m3: null
      nox_mg_m3: null

  # ==========================================
  # 工况 2: 155 负荷
  # ==========================================
  - id: "case_2_load_155"
    source_file: "155.jpg"
    timestamp: null
    load_tag: "155t/h负荷"
    active_alarm: null

    steam_water:
      drum_pressure_mpa: 10.0
      header_pressure_mpa: 9.4
      steam_cylinder_pressure_mpa: null
      drum_levels_mm: [-6.9, -22.2, -2.2]
      feedwater_flow_t_h: null
      main_steam_flow_t_h: 154.4
      main_steam_temp_c: null
      platen_sh_outlet_temp_c: null
      feedwater_pressure_mpa: null
      main_steam_pressure_mpa: null
      desuperheater_stage1_pct: 0.6
      desuperheater_stage1_t_h: 0.1
      desuperheater_stage2_pct: 0.7
      desuperheater_stage2_t_h: 0.0

    coal_feeding:
      total_coal_flow_t_h: 18.29
      feeders:
        - { id: 1, flow_t_h: 6.3, freq_hz: 28.8, temp_c: 31.8 }
        - { id: 2, flow_t_h: 6.0, freq_hz: 18.1, temp_c: 35.0 }
        - { id: 3, flow_t_h: 6.0, freq_hz: 26.3, temp_c: 31.6 }
      seal_air_kpa: [2.2, 2.6, 2.4]

    furnace:
      upper_temp_c: [908.9, 922.3]
      mid_temp_c: [841.7, 846.2, 827.9, 833.8]
      bed_temp_upper_c: [867.7, 866.3, 895.3, 895.8, 896.7, 905.2]
      bed_temp_lower_c: [905.1, 913.1, 895.0, 905.3]
      windbox_pressure_kpa: [7.3, 7.3]
      primary_air_to_bed_temp_c: [199.2, 200.4]
      primary_air_flow_m3_h: { north: 28068.8, south: 27768.0, total: 56132.86 }

    cyclone_separator:
      outlet_temp_c: [888.7, 891.3]
      body_temp_c: [320.7, 325.0]
      return_leg_temp_c: [909.6, 913.1, 917.9, 921.7]

    flue_gas_pass:
      o2_pct: [2.5, 2.2]
      stages_temp_c:
        - [808.0, 800.9]
        - [687.4, 656.6]
        - [594.5, 558.1]
        - [410.0, 384.9]
        - [243.3, 238.5]
        - [208.0, 211.0]
        - [182.9, 177.2]
        - [153.9, 149.3]

    fans:
      primary_air: { flow_m3_h: 61265.7, pressure_kpa: 8.7, current_a: 19.8, freq_hz: 42.0, damper_pct: 79.8 }
      secondary_air: { flow_m3_h: 40000.0, pressure_kpa: 5.9, current_a: 15.2, freq_hz: 38.9, damper_pct: 98.1 }
      induced_draft: { temp_c: 132.8, pressure_kpa: -5.5, current_a: 55.6, freq_hz: 42.9, damper_pct: 100.3 }

    emissions:
      dust_mg_m3: null
      so2_mg_m3: null
      nox_mg_m3: null

  # ==========================================
  # 工况 3: 150 负荷
  # ==========================================
  - id: "case_3_load_150"
    source_file: "3#炉150燃烧.jpg"
    timestamp: null
    load_tag: "150t/h负荷"
    active_alarm: null

    steam_water:
      drum_pressure_mpa: 9.8
      header_pressure_mpa: 9.2
      steam_cylinder_pressure_mpa: null
      drum_levels_mm: [15.8, 2.2, 14.5]
      feedwater_flow_t_h: null
      main_steam_flow_t_h: 150.4
      main_steam_temp_c: null
      platen_sh_outlet_temp_c: null
      feedwater_pressure_mpa: null
      main_steam_pressure_mpa: null
      desuperheater_stage1_pct: 0.6
      desuperheater_stage1_t_h: 0.1
      desuperheater_stage2_pct: 0.4
      desuperheater_stage2_t_h: 0.0

    coal_feeding:
      total_coal_flow_t_h: 18.98
      feeders:
        - { id: 1, flow_t_h: 6.6, freq_hz: 28.9, temp_c: 29.6 }
        - { id: 2, flow_t_h: 6.5, freq_hz: 19.1, temp_c: 29.9 }
        - { id: 3, flow_t_h: 6.0, freq_hz: 28.2, temp_c: 29.5 }
      seal_air_kpa: [2.2, 2.6, 2.4]

    furnace:
      upper_temp_c: [904.3, 915.2]
      mid_temp_c: [834.5, 839.3, 820.6, 828.4]
      bed_temp_upper_c: [863.1, 861.0, 887.2, 891.8, 888.3, 901.5]
      bed_temp_lower_c: [898.7, 905.7, 886.1, 899.4]
      windbox_pressure_kpa: [7.2, 7.3]
      primary_air_to_bed_temp_c: [198.3, 199.1]
      primary_air_flow_m3_h: { north: 28144.8, south: 27230.6, total: 55363.58 }

    cyclone_separator:
      outlet_temp_c: [879.2, 882.1]
      body_temp_c: [319.4, 323.8]
      return_leg_temp_c: [904.0, 907.6, 910.0, 914.3]

    flue_gas_pass:
      o2_pct: [2.5, 1.9]
      stages_temp_c:
        - [801.2, 794.9]
        - [681.4, 653.9]
        - [584.4, 550.1]
        - [404.9, 381.3]
        - [241.2, 238.7]
        - [207.0, 210.1]
        - [176.4, 175.6]
        - [152.2, 146.3]

    fans:
      primary_air: { flow_m3_h: 61264.2, pressure_kpa: 8.7, current_a: 19.6, freq_hz: 41.8, damper_pct: 79.8 }
      secondary_air: { flow_m3_h: 40000.0, pressure_kpa: 5.8, current_a: 14.8, freq_hz: 38.4, damper_pct: 98.2 }
      induced_draft: { temp_c: 129.2, pressure_kpa: -5.2, current_a: 53.7, freq_hz: 42.0, damper_pct: 100.3 }

    emissions:
      dust_mg_m3: null
      so2_mg_m3: null
      nox_mg_m3: null

  # ==========================================
  # 工况 4: 2023-08-12 实拍 (149.3t/h)
  # ==========================================
  - id: "case_4_20230812"
    source_file: "c90085ba2e977df30da5fd4261e008e.jpg"
    timestamp: "2023-08-12 11:18:52"
    load_tag: "150t/h负荷"
    active_alarm: "10:51:07 3#炉沸下温度后1 907.01 HI"

    steam_water:
      drum_pressure_mpa: 9.74
      header_pressure_mpa: 9.17
      steam_cylinder_pressure_mpa: 0.74
      drum_levels_mm: [24, 5, 29]
      feedwater_flow_t_h: 154.63
      main_steam_flow_t_h: 149.33
      main_steam_temp_c: 531.99
      platen_sh_outlet_temp_c: 483.1
      feedwater_pressure_mpa: 12.035
      main_steam_pressure_mpa: 9.022
      desuperheater_stage1_pct: 20.0
      desuperheater_stage1_t_h: 2.4
      desuperheater_stage2_pct: 20.5
      desuperheater_stage2_t_h: 3.1

    coal_feeding:
      total_coal_flow_t_h: 19.9
      feeders:
        - { id: 1, flow_t_h: 6.5, freq_hz: 28.9, temp_c: 39.0 }
        - { id: 2, flow_t_h: 6.5, freq_hz: 21.1, temp_c: 39.6 }
        - { id: 3, flow_t_h: 6.9, freq_hz: 29.6, temp_c: 40.2 }
      seal_air_kpa: [2.1, 2.3, 2.1]

    furnace:
      upper_temp_c: [909, 921]
      mid_temp_c: [833, 849, 823, 834]
      bed_temp_upper_c: [894, 908, 870, 870, 894, 885]
      bed_temp_lower_c: [899, 912, 890, 907]
      windbox_pressure_kpa: [7.115, 7.125]
      primary_air_to_bed_temp_c: [199, 200]
      primary_air_flow_m3_h: { north: 28280, south: 27310, total: 55590 }

    cyclone_separator:
      outlet_temp_c: [884, 893]
      body_temp_c: [320, 324]
      return_leg_temp_c: [913, 916, 920, 923]

    flue_gas_pass:
      o2_pct: [2.6, 1.9]
      stages_temp_c:
        - [806, 805]
        - [684, 659]
        - [591, 561]
        - [410, 386]
        - [245, 240]
        - [208, 210]
        - [173, 181]
        - [157, 159]

    fans:
      primary_air: { flow_m3_h: 61679, pressure_kpa: 8.4, current_a: 19.9, freq_hz: 42.5, damper_pct: 79.1 }
      secondary_air: { flow_m3_h: 77937, pressure_kpa: 5.3, current_a: 14.7, freq_hz: 38.9, damper_pct: 97.9 }
      induced_draft: { temp_c: 143, pressure_kpa: -5.22, current_a: 51.5, freq_hz: 41.5, damper_pct: 100.3 }

    emissions:
      dust_mg_m3: 5.6
      so2_mg_m3: 0.0
      nox_mg_m3: 25.1

  # ==========================================
  # 工况 5: 2023-08-27 实拍 (152.3t/h)
  # ==========================================
  - id: "case_5_20230827"
    source_file: "23.8.27.jpg"
    timestamp: "2023-08-27 09:08:28"
    load_tag: "152t/h负荷"
    active_alarm: "09:03:19 3#炉沸下温度前2 904.00 HI"

    steam_water:
      drum_pressure_mpa: 9.89
      header_pressure_mpa: 9.30
      steam_cylinder_pressure_mpa: 0.734
      drum_levels_mm: [27, 12, 26]
      feedwater_flow_t_h: 151.99
      main_steam_flow_t_h: 152.26
      main_steam_temp_c: 539.20
      platen_sh_outlet_temp_c: 481.9
      feedwater_pressure_mpa: 12.519
      main_steam_pressure_mpa: 9.152
      desuperheater_stage1_pct: 40.0
      desuperheater_stage1_t_h: 3.2
      desuperheater_stage2_pct: 30.3
      desuperheater_stage2_t_h: 2.5

    coal_feeding:
      total_coal_flow_t_h: 20.0
      feeders:
        - { id: 1, flow_t_h: 6.5, freq_hz: 27.7, temp_c: 33.6 }
        - { id: 2, flow_t_h: 7.0, freq_hz: 20.1, temp_c: 33.7 }
        - { id: 3, flow_t_h: 6.5, freq_hz: 28.6, temp_c: 33.2 }
      seal_air_kpa: [2.0, 2.4, 2.2]

    furnace:
      upper_temp_c: [910, 924]
      mid_temp_c: [832, 851, 823, 832]
      bed_temp_upper_c: [900, 909, 866, 872, 892, 889]
      bed_temp_lower_c: [904, 914, 891, 908]
      windbox_pressure_kpa: [7.100, 7.104]
      primary_air_to_bed_temp_c: [199, 200]
      primary_air_flow_m3_h: { north: 28433, south: 27635, total: 55957 }

    cyclone_separator:
      outlet_temp_c: [886, 894]
      body_temp_c: [321, 325]
      return_leg_temp_c: [913, 917, 923, 927]

    flue_gas_pass:
      o2_pct: [2.7, 2.2]
      stages_temp_c:
        - [807, 802]
        - [687, 656]
        - [593, 550]
        - [409, 378]
        - [241, 235]
        - [209, 209]
        - [174, 180]
        - [155, 151]

    fans:
      primary_air: { flow_m3_h: 62197, pressure_kpa: 8.5, current_a: 19.8, freq_hz: 42.0, damper_pct: 79.8 }
      secondary_air: { flow_m3_h: 79836, pressure_kpa: 6.0, current_a: 16.1, freq_hz: 40.0, damper_pct: 98.1 }
      induced_draft: { temp_c: 134, pressure_kpa: -5.38, current_a: 54.7, freq_hz: 42.5, damper_pct: 100.3 }

    emissions:
      dust_mg_m3: 3.2
      so2_mg_m3: 0.7
      nox_mg_m3: 11.4