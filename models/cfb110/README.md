# models/cfb110 — 单台 CFB 锅炉 gPROMS Process 机理模型

2# 炉（BLR-02，UG-110/9.8-M2，110 t/h / 9.8 MPag / 540 ℃）稳态机理模型，用 gPROMS Process 2022.1 标准库单元搭建。

## 主工程

| 文件 | 单元 | 状态 |
|---|---:|---|
| **CFB110_final.gPJ-PB** | 24 | **已跑通**（scheduled_stop / well_posed=original）：两级燃烧 + 旋风分离 + 尾部受热面 + 完整压力网络 |
| CFB110_tear2.gPJ-PB | 21 | 已跑通：旋风分离 + 分段过热器，无压力网络 |
| CFB110_gas_solved.gPJ-PB | 14 | 已跑通（第一版，循环灰走尾部烟道，排烟偏高） |
| CFB110_full_steam.gPJ-PB | 19 | 结构通过、未跑通（汽水侧 PR 液相水 flash 失败） |

生成器：`build_cfb8.py`（主工程）→ `python build_cfb8.py CFB110_final.gPJ-PB`；
`cfbprofiles.py`（从本机示例克隆的单元规格模板）、`cfbmaterial.py`（PR 物性包 + COAL/ASH 拟组分）、`templates/`（单元规格模板 JSON）。

## 结果与文档

- `results/CFB110_final_design_Results.csv` / `..._verification.json`：设计点全变量与验收
- `docs/cfb110_design_note.md`：设计说明书（第 0 节为状态、修订、设计点验证表）
- `signal_map.csv`：现场信号 ↔ 模型变量
- `plant_data.md`：2# 炉建模输入数据表（逐项 CLM）
- `nox_model.py`：NOx 机理估算（未标定）

## 设计点结果（摘要）

床温 870.5 ℃｜炉膛出口 892.7 ℃｜过热器后 762.7 ℃｜省煤器后 357.7 ℃｜排烟 229 ℃；
烟气 O₂ 3.31 %；炉膛出口 −0.6 kPa｜引风机前 −1.3 kPa｜风室 +7.1 kPa｜料层压差 7.0 kPa；
空气 50.7 kg/s（一次 27.9 / 二次 22.8，与风机铭牌 83 000 / 68 000 m³/h 偏差 <1 %）。

## 已知偏差

排烟温度 229 ℃ vs 设计 136~160 ℃：尾部受热面（空预器仅 7.8 MW、省煤器受饱和温度限制）不足以再吸 5~6 MW，需用 DCS 氧量与风量闭合核算后再定。
