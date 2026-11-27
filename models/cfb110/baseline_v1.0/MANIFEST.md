# CFB110 v1.0 基准（冻结于 2026-11-26）

闭环（CYCLONE -> 回料密封 7 kPa -> MIX_FUEL）、无撕裂单元、U = U_d*(m/m_d)^0.78、
CR 由旋风分离效率 r=0.985 决定（= 22.1）。

| 文件 | 蒸汽 t/h | 给煤 t/h | U_bed / U_tail | 床温 C (DCS) | 主汽 C | 汽侧 MW |
|---|---|---|---|---|---|---|
| CFB110_v1.0_78tph.gPJ-PB | 79.3 | 13.10 | 25.0 | 898.9 | 547.4 | 62.21 |
| CFB110_v1.0_101tph.gPJ-PB | 99.5 | 16.44 | 29.8 | 921.0 | 539.8 | 77.55 |
| CFB110_v1.0_142tph.gPJ-PB | 142.2 | 23.50 | 39.7 | 952.0 | 527.3 | 109.56 |

## 校验

    cd models/cfb110/baseline_v1.0
    python verify_manifest.py

该脚本重算三个 .gPJ-PB 的 SHA-256 并与 manifest.json 比对。

完整参数与对拍见 docs/cfb110_design_note.md 0.18-0.20。