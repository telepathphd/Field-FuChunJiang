# 3号炉脱硝系统.yaml

> 来源 SRC-087：raw/extracted/nested/3号炉脱硝系统.yaml
> SHA256 536ae049ee45beae7cf16d672587684457485af60fef4d641a3f4113a0d182ce（6379 B）
> 转换：用户把 DCS 监控画面做成结构化转写（YAML/JSON + Markdown 表）；数值是画面读数，未经 DCS 点表复核，断言一律 待核。
> 定位：章节标题（如 §2 核心设备与烟风参数）+ 原文行号。

schema_version: "1.0"
system_context:
  project_name: "江苏富春江环保热电有限公司脱硝项目"
  target_unit: "3#炉 (Boiler 3)"
  process_type: "SNCR + SCR 联合脱硝公用系统"
  data_notes:
    - "旧版组态画面(snapshot_1至4)中3#炉氨水瞬时流量单位误标为't/h'、累积量误标为't'，根据新版画面(snapshot_5)核实实际单位应为'L/h'与'L'，本YAML已统一按实际物理单位记录。"
    - "压缩空气支路(#3)对应去往1#-8#喷枪；最下方稀释水支路对应3#炉SNCR。"
    - "数值为 null 表示原图画面被裁切或未显示。"

snapshots:
  - snapshot_id: "snapshot_1"
    source_file: "给水200℃ 130负荷脱销png.jpg"
    timestamp: null
    operating_condition: "给水200℃，130 T/H 负荷工况"
    boiler_3_metrics:
      load_t_h: 130.34
      o2_pct: 4.46
      nox_raw_mg_nm3: 21.38
      nox_converted_mg_nm3: 19.39
      ammonia_slip_ppm: 0.39
      cyclone_temp_c: 830.17
      id_fan_current_a: 42.19
    scr_reactor:
      inlet_temp_c: [348.4, 348.4]
      outlet_temp_c: 337.5
      diff_pressure_pa: 109.7
      inlet_o2_pct: 8.9
      inlet_nox_raw_mg_m3: 70.7
      inlet_nox_converted_mg_m3: 19.4
    ammonia_injection:
      pressure_mpa: 0.50
      flow_l_h: 289.47
      valve_opening_pct: 99.96
      leak_concentration_ppm: 0.05
      cumulative_flow_l: 402767.0
    dilution_water_sncr:
      pressure_mpa: 0.43
      flow_l_h: -0.93
      valve_opening_pct: 13.81
    compressed_air:
      pressure_mpa: 0.43
    common_flue_gas:
      so2_converted_mg_nm3: 7.72
      no_converted_mg_nm3: 33.03
      o2_pct: 4.76
      humidity_pct: 10.75
      temp_c: 46.46
      pressure_pa: -61.58
      velocity_m_s: 12.03
      dust_mg_m3: 0.29

  - snapshot_id: "snapshot_2"
    source_file: "3#炉150 脱硝.jpg"
    timestamp: null
    operating_condition: "150 T/H 负荷工况"
    boiler_3_metrics:
      load_t_h: 150.12
      o2_pct: 4.10
      nox_raw_mg_nm3: 20.58
      nox_converted_mg_nm3: 18.72
      ammonia_slip_ppm: 0.56
      cyclone_temp_c: 883.52
      id_fan_current_a: 53.08
    scr_reactor:
      inlet_temp_c: [361.7, 361.7]
      outlet_temp_c: 372.6
      diff_pressure_pa: 125.7
      inlet_o2_pct: 3.4
      inlet_nox_raw_mg_m3: 10.6
      inlet_nox_converted_mg_m3: 9.0
    ammonia_injection:
      pressure_mpa: 0.33
      flow_l_h: 183.83
      valve_opening_pct: 69.97
      leak_concentration_ppm: 0.03
      cumulative_flow_l: 1254212.0
    dilution_water_sncr:
      pressure_mpa: 0.29
      flow_l_h: 61.22
      valve_opening_pct: 0.82
    compressed_air:
      pressure_mpa: 0.28
    common_flue_gas:
      so2_converted_mg_nm3: 12.74
      no_converted_mg_nm3: 14.12
      o2_pct: 5.36
      humidity_pct: 18.10
      temp_c: 48.19
      pressure_pa: 207.15
      velocity_m_s: 12.47
      dust_mg_m3: 1.76

  - snapshot_id: "snapshot_3"
    source_file: "23.8.27（脱硝 SCR 进口温度386 350）.jpg"
    timestamp: "2023-08-27"
    operating_condition: "153 T/H 负荷工况，SCR入口温度约350℃"
    boiler_3_metrics:
      load_t_h: 153.49
      o2_pct: 4.25
      nox_raw_mg_nm3: 23.50
      nox_converted_mg_nm3: 21.05
      ammonia_slip_ppm: 0.40
      cyclone_temp_c: 893.97
      id_fan_current_a: 54.73
    scr_reactor:
      inlet_temp_c: [349.9, 349.9]
      outlet_temp_c: 376.4
      diff_pressure_pa: 125.7
      inlet_o2_pct: 3.0
      inlet_nox_raw_mg_m3: 12.8
      inlet_nox_converted_mg_m3: 10.7
    ammonia_injection:
      pressure_mpa: 0.69
      flow_l_h: 195.73
      valve_opening_pct: 45.04
      leak_concentration_ppm: 0.01
      cumulative_flow_l: 1281281.0
    dilution_water_sncr:
      pressure_mpa: 0.28
      flow_l_h: 159.97
      valve_opening_pct: 14.79
    compressed_air:
      pressure_mpa: 0.28
    common_flue_gas:
      so2_converted_mg_nm3: 19.57
      no_converted_mg_nm3: 21.91
      o2_pct: 5.35
      humidity_pct: 16.75
      temp_c: 49.09
      pressure_pa: 81.15
      velocity_m_s: 10.91
      dust_mg_m3: 1.15

  - snapshot_id: "snapshot_4"
    source_file: "0f7e4bc617eafc2f7964cee6b8833a7.jpg"
    timestamp: "2023-09-01 09:48:51"
    operating_condition: "158.8 T/H 负荷工况（新版DCS界面）"
    boiler_3_metrics:
      load_t_h: 158.8
      o2_pct: 3.10
      nox_raw_mg_nm3: 0.00
      nox_converted_mg_nm3: 20.80
      ammonia_slip_ppm: 0.52
      cyclone_temp_c: 896.6
      id_fan_current_a: 56.7
    scr_reactor:
      inlet_temp_c: [347.0, 380.5]
      outlet_temp_c: 369.4
      diff_pressure_pa: 124.3
      inlet_o2_pct: 3.2
      inlet_nox_raw_mg_m3: 16.4
      inlet_nox_converted_mg_m3: 21.2
    ammonia_injection:
      pressure_mpa: 0.33
      flow_l_h: 266.0
      valve_opening_pct: 89.9
      leak_concentration_ppm: 0.02
      cumulative_flow_l: 1300091.0
    dilution_water_sncr:
      pressure_mpa: 0.28
      flow_l_h: 130.0
      flow_setpoint_or_limit_l_h: 300.0
      valve_opening_pct: 9.8
    compressed_air:
      pressure_mpa: 0.26
    common_flue_gas:
      so2_converted_mg_nm3: 3.6
      nox_converted_mg_nm3: 25.7
      o2_pct: 6.3
      humidity_pct: 14.2
      no2_mg_m3: -2.5
      temp_c: 48.5
      pressure_pa: 5.0
      velocity_m_s: 11.5
      dust_converted_mg_m3: 2.9

  - snapshot_id: "snapshot_5"
    source_file: "0a0f6bb988852e8109bb74bab49d44c.jpg"
    timestamp: "2023-09-1x"
    operating_condition: "160.5 T/H 高负荷工况，高氨水量与较高氨逃逸"
    boiler_3_metrics:
      load_t_h: 160.55
      o2_pct: 3.92
      nox_raw_mg_nm3: 9.21
      nox_converted_mg_nm3: 8.12
      ammonia_slip_ppm: 1.34
      cyclone_temp_c: 916.07
      id_fan_current_a: 60.45
    scr_reactor:
      inlet_temp_c: null
      outlet_temp_c: null
      diff_pressure_pa: 133.2
      inlet_o2_pct: 2.2
      inlet_nox_raw_mg_m3: 89.4
      inlet_nox_converted_mg_m3: 71.2
    ammonia_injection:
      pressure_mpa: 0.81
      flow_l_h: 348.49
      valve_opening_pct: 74.96
      leak_concentration_ppm: 0.03
      cumulative_flow_l: 1353691.0
    dilution_water_sncr:
      pressure_mpa: 0.49
      flow_l_h: 113.22
      valve_opening_pct: 4.78
    compressed_air:
      pressure_mpa: 0.49
    common_flue_gas:
      so2_converted_mg_nm3: 25.73
      no_converted_mg_nm3: 28.69
      o2_pct: 4.72
      humidity_pct: 15.57
      temp_c: 48.73
      pressure_pa: -86.11
      velocity_m_s: 15.10
      dust_mg_m3: 1.62