# models/cfb110 — 单台 CFB 锅炉 gPROMS Process 机理模型

2# 炉（BLR-02，UG-110/9.8-M2，110 t/h / 9.8 MPag / 540 ℃）稳态机理模型，gPROMS Process 2022.1 标准库单元搭建。

## 工程

| 文件 | 说明 | 状态 |
|---|---|---|
| **CFB110_final.gPJ-PB** | 烟气侧主工程（24 单元，两级燃烧+旋风分离+压力网络） | **已跑通** |
| WaterTest.gPJ-PB | 汽水侧 IAPWS-95 单侧验证（114 bar 158 ℃ → 540 ℃） | **已跑通**（verified） |
| CFB110_steam_side.gPJ-PB | 汽水侧 5 段流程（省煤器/蒸发/屏过/尾过，定热负荷） | 求解完成（0.38 s），导出未落盘 |
| CFB110_steam_iapws.gPJ-PB | 双物料耦合工程（30 单元：烟气 CFB_Package + 汽水 WATER_Package，HRSG 单元耦合） | 结构良定、两物性包均初始化成功；初始化 partition 8 失败 |

生成器：`build_cfb8.py`（烟气侧）、`build_cfb9.py`（耦合）、`build_watertest.py`（汽水侧验证）；
`cfbmaterial.py`（PR 烟气包）、`cfbwater.py`（IAPWS-95 汽水包）、`cfbprofiles.py`（单元规格模板）、`templates/`。

## 结果

- `results/CFB110_final_design_Results.csv`：烟气侧设计点全变量
- `results/IAPWS_water_test_Results.csv`：IAPWS 汽水侧验证（158 ℃/114 bar → 540 ℃，VF=1）
- `docs/cfb110_design_note.md`：设计说明书（第 0 节含 v0.4 的 IAPWS 换装说明与状态）

## 汽水侧 IAPWS 换装要点

1. IAPWS-95（Wagner & Pruss 2002）替换 Peng-Robinson 算水，11 MPa 液相 flash 不再失败。
2. 双物性包：烟气 `CFB_Package`（PR + 7 组分）+ 汽水 `WATER_Package`（纯水 IAPWS-95）。
3. 耦合单元用 gML Power 库 `Economiser_HRSG_gML` / `Evaporator_HRSG_gML` / `Superheater_HRSG_gML`；
   另需挂 `gML Control`、`gML Signal`、`gML Power Basics` 三个库工程。
4. 汽水回路：143 t/h、158 ℃、114 bar → 省煤器 300 ℃ → 蒸发器（饱和汽）→ 屏过 420 ℃ → 尾过 540 ℃ → 99 bar 主汽。

## 待办

- 耦合初始化：HRSG 单元两侧用不同物性包时 partition 8 不收敛（block 108）。二选一：① 建一个含水+烟气组分的单一物料（水走 IAPWS 子模型）；② 拆两个 flowsheet 用外迭代对齐热负荷。
