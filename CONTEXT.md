# CONTEXT · 给下一个 agent 的接手说明

## 这是什么

富春江热电（江苏）三台循环流化床锅炉的**实时优化（RTO）现场工程**。厂家（和利时系
`rto-gen-online-algorithm`）按"炉组合"部署了多个优化应用，每个应用是一份
`实时优化应用工程*.zip`，里面是 `off_*.csv` 配置 + ONNX 代理模型（ROM）。

## 真源在哪

| 想知道 | 去看 |
|---|---|
| 某个数从哪来 | `kb/ontology/claims/*.yaml` → `source`+`locator` → `kb/registry/sources.yaml` |
| 有哪些对象 | `kb/INDEX.md` |
| RTO 变量矩阵 | `kb/registry/rto_variables.csv` |
| 模型端口与量程 | `kb/registry/rto_model_ports.csv` |
| 计算脚本原文 | `kb/sources/rto_scripts/` |
| 收资清单逐项状态 | `kb/registry/collection_checklist.csv` |
| 锅炉铭牌与运行限值 | `kb/ontology/claims/SRC-067.yaml`（1#2# 说明书）、`SRC-070.yaml`（3# 说明书）、`SRC-073.yaml`（运行规程） |
| 工程文档原文（docx 抽取） | `kb/sources/SRC-063~073/text.md` |
| 系统图转写（3# 炉） | `kb/sources/SRC-078~081/text.md`（原文件在 `raw/.../3#炉系统图/`） |
| 1#/2# 图册转写（109J/81J96，11 张 DWG→矢量文本） | `kb/sources/SRC-091~112/text.md`；原图 `raw/extracted/nested/锅炉系统图/*.dwg` |
| 1#/2# 测点明细（39 点：名称/数量/介质/运行范围） | `kb/ontology/claims/SRC-110.yaml`（`measurement_point`）；表在 `kb/registry/measurement_points_109j.csv` |
| RTO 运行日志（连续测量值/优化周期） | `kb/registry/rto_runlog_series.csv.gz`（长表）、`rto_runlog_wide.csv.gz`（宽表，14 个有效变量）、`rto_runlog_hourly.csv.gz`（小时聚合）、`rto_runlog_varstats.csv`（实测区间）、`rto_runlog_state.csv`（周期状态）；断言在 `kb/ontology/claims/SRC-002.yaml`（`CLM-99xxxx`） |
| RTO 变量中文含义（厂家 Description） | `kb/registry/rto_runlog_vars.csv` → `VAR-*` 实体的 `meaning_cn` 断言 |
| 45 个 DCS 位号的含义/单位/RTO 对应 | `kb/registry/tag_mapping.csv` → `TAG-*` 实体的 `meaning_cn` 断言（45/45 含义、43/45 单位、16/45 对上 RTO 变量） |
| DCS 历史（17 天、1 s 原始 / 20 s 规整、166 点） | `kb/registry/dcs_hist_20s.csv.gz`（`DS-DCS-HIST`，`SRC-172`，外部路径 `D:/DCS_Hist/FuChunJiang_ReDian`）；取数清单 `dcs_hist_need.csv`、统计 `dcs_hist_varstats.csv`、每天覆盖 `dcs_hist_inventory.csv`；断言在 `SRC-172.yaml`（`CLM-969001` 起） |
| DCS 点表（1672 点：点名/描述/单位/量程/报警限/IO 站号） | `kb/registry/dcs_points.csv`（实体 `DS-DCS-POINTS`，`SRC-171`，`tools/p42_dcs_points.py`）；位号↔点表比对 `tag_dcs_ranges.csv`；组态异常见 `kb/ontology/claims/SRC-171.yaml` 的 `unit_anomaly`（7 条待核） |
| 训练时序（2025-12-09 起，4 种组合） | `热电8月前/训练时序_20251209/汇总运行数据.zip`（`SRC-154`）；清单位号/行数/时间窗在 `kb/registry/training_series_inventory.csv` |
| 1# 炉历史曲线 | `热电8月前/B01+B03数据.zip`（`SRC-143`）+ `B1 RTO L数据/*.csv`（`SRC-146~148`），2026-06-25~07-24 |
| 运行事件与并联组合 | `kb/registry/rto_runlog_events.csv`（COMB/COMBP/INST/RUN/STOP/LOW/O2HI/GAP）、`rto_runlog_combo_coverage.csv`（四种炉组合的日志覆盖） |
| 脱硝图纸（1#/2# SNCR，14 张 DWG + 设备清单） | `kb/sources/SRC-113~141/text.md`；原图 `raw/extracted/nested/脱硝工艺图纸/` |
| 位号/管道代号规则（PW/AMW/GW/PA…） | `CLM-960003`（SRC-134 图例说明） |
| DCS 画面转写（1#～3# 炉，共 39 个快照编号） | `kb/sources/SRC-082`、`SRC-084~087`、`SRC-090` 的 `text.md`；全部 2215 条读数见 `kb/registry/dcs_snapshots.csv` |
| 脱硝（SNCR+SCR）子系统 | [`SYS-DENOX`](kb/pages/SYS-DENOX.md)、[`EQP-SCR`](kb/pages/EQP-SCR.md)、[`EQP-SNCR-GUN`](kb/pages/EQP-SNCR-GUN.md)，原文在 `kb/sources/SRC-087`、`SRC-090` |
| 设备/子系统与流向 | `kb/ontology/topology_piping.yaml`（22 条边）+ `kb/pages/EQP-*.md` |
| 三炉（1#/2#/3#）gPROMS 模型 | `models/cfb_plant/`（README、`boilers/*.json`、`parity/three_boiler_parity.csv`），方法见 `docs/plan/07_三炉建模与并联接口.md` |
| 单炉（2#）冻结基准 | `models/cfb110/baseline_v1.0/`（v1.0，三个锚点，`verify_manifest.py` 校验） |
| 三炉稳态工况点（15 min 窗） | `kb/registry/boiler_steady_points.csv`（按 10 t/h 档）、`boiler_steady_windows.csv`（逐窗），由 `tools/p41_boiler_steady.py` 从 9 个训练 xlsx 生成 |

## 五条硬规则

1. **不要手改生成物**：`kb/pages/`、`kb/INDEX.md`、`kb/registry/*.csv`、`kb/ontology/{entities,claims}` 中除 `SRC-001.yaml` 外都是生成物。改事实请改生成逻辑或写人工文件（首行不是生成标记即视为人工，生成器不覆盖）。
2. **数字必须落到断言**：在 Markdown 里写数字等于埋雷；写 `CLM-` 编号。
3. **冲突不覆盖**：并列两条断言，一条 `采用`、一条 `冲突` 并互指 `conflicts_with`。
4. **置信度**：A 实测/原始数据直算；B 设计文件或厂家配置导出；C 推算/命名推定；D 估计。
5. **未确认就标未确认**：`docs/plan/05`（资料/口径）与 `docs/plan/06`（gPROMS 建模输入/标定）里的问题没答复前，不要把自己的猜测升级成 `采用`。

## 已知坑

- 原始 zip 内文件名是 **GBK**，用 `utf-8` 解压会乱码（`tools/inv_archives.py` 已处理）。
- 历史数据 CSV 是 **GBK + 20 s 采样**，首列"时间段"格式 `26/08/26 14:00:00`（两位年）。8 月前的 1#、3# 曲线和 7 月 30 日日志在 `热电8月前/`；更早的训练原件（2025-12-09 起，Excel 第 2 行是位号含义）在 `热电8月前/训练时序_20251209/`。都还没登记进 `sources.yaml`。
- `.doc` 是老 WPS/Word 二进制，Word COM 打不开（报"文档可能已损坏"），要 OCR 或换源文件。
- 应用命名 `CFBP/CFBPC/BC控制器/B控制器` 的含义**尚未确认**，不要写进结论。
- `tools/p1_claims_manual.py` 重跑会重写 `SRC-067/070/073` 里 `CLM-910001~919999` 的断言；要改铭牌数字请改这个脚本里的表，不要直接改 YAML（改了会被覆盖）。
- 风室压力有两条口径：说明书设计值 12000 Pa 与运行规程低床压改造后 6.0~7.5 kPa，按冲突并存、采用运行值处理，不要只留一条。
- 系统图类事实（CLM-930001 起）全部是“待核”/置信度 C：来源是图纸 OCR 转写，标 `[待核对]` 处不要当设计值引用，尤其阀门型号/数量与热电偶点数。
- 1#/2# 图册类事实（CLM-950001 起）是 DXF 矢量文本直读，给 B/采用；但 `m³/h` 的 ³ 在 DXF 里丢了（转写为 `83000m/h`），单位是推定值，断言已标 `待核`，不要当标态 Nm³/h 用。
- `accoreconsole.exe` 打不开中文路径（静默失败、返回码 0、不出 DXF）：DWG→DXF 必须先把文件复制到纯 ASCII 目录，再转。
- 109J-10 的“总风量 238000 m³/h”落在引风机列，与 83000+68000=151000 不闭合，已按引风机烟气体积流量入账并标 `待核`。
- 1#、2# 炉脱硝是 **SNCR（炉内喷氨水，14 套喷枪，无 SCR 反应器）**；SCR 相关问题只属于 3# 炉。`SYS-DENOX` 的 note 原来写成“SNCR+SCR 公用”，已在断言里限定适用范围。
- 脱硝包里的 `设计说明.doc` 仍是老式 WPS 二进制，打不开、未入库；公用系统平面/立面布置图未随包。
- **收资夹里混着异厂模板资料**：`1#、2#炉/锅炉一二次风机…技术协议`（SRC-066）与 `溧阳昆仑给煤机技术协议`（SRC-065）其实是溧阳市昆仑热电 3×150t/h 项目的，风机/给煤机参数不可当本厂 1#/2# 用（见 `CLM-980015/980016`、docs/plan/01 §9）。
- 3# 炉安全阀计算书（SRC-068）写额定蒸发量 150 t/h，与铭牌 110 t/h 冲突，已并列两条断言（`CLM-970001` vs `CLM-910072`），待厂家确认。
- 运行日志里 **29 个变量有 15 个恒值**（RTO 没更新它们，含效率/NOx/主汽温度/料层差压），做数据分析先按 `rto_runlog_varstats.csv` 的 `pct_duplicated=100` 剔除；`placeholder_mv` 是厂家明说的占位输入。
- 日志块是**多行 JSON**（`push_attributes: {` 后面 4000+ 行），解析必须按花括号配对，不能按行读；同一份日志在多个目录重复，按 `(rto_name, LastRunTime)` 去重。
- 日志里还有一个未登记实例 `RTO_2_3CFB`（被控量恒 0），不在 `rto_apps.csv` 的 14 个应用对象里。
- 日志里实测到两种并联组合：**08-19~08-21 是 1#+3#（GRP-0103，实例 `0103CFBP`）、09-10~09-20 是 2#+3#（GRP-0203）**；切换发生在 08-21~09-10 的无日志区间，只能定位到区间。GRP-0102/0123 仍无日志（见 docs/plan/01 §10.1）。
- 8 个日志归档（`SRC-005/009/013~018`，12.4 GB）已解到 `raw/extracted/logs_extra/`（`tools/p29_extract_logs.py`），`p20` 会自动一起扫；不解包会漏掉 1# 组合的全部数据。
- 组合标签是**按各炉蒸汽流量逐周期算**的（≥25 t/h 在运），改名换号不影响；不要按应用名推断组合。
- **训练时序目录名（B01+B02 等）不是运行状态**：`B01+B02` 与 `B01+B02+B03` 的时间窗重叠（2026-01-07~01-18），四组是按训练哪个模型切的。统计组合切换只能用运行日志。
- 训练包 Excel 没有单位：单位来自 `scripts/rom_impl/cfb_variable_meta.py`，不是现场点表；3# 二次风量位号早期 `B03_SAF_P2_PV`、后期 `B03_SAF_P3_PV`，拼长序列要先映射。
- Excel 不逐行读：用 `<dimension>` + 前 3 行 + 行数×20 s 反算跨度（与文件名区间对齐校验），210 MB 用分钟级完成。
- 单位**不是**现场点表给的：来自本机 ROM 训练脚本 `ROM_Model_Builder/scripts/rom_impl/cfb_variable_meta.py`（一次/二次风量 km3/h、料层差压 kPa…）。这也是 3# 二次风 79.9999 的来源——量程上限 80 km3/h。
- **DCS 点表（`SRC-171`）只覆盖 3# 炉本体 + 母管/汽机/双减**：B03 1174 点、CHS 166、CCS 120、AIBG 113；2# 炉本体只有 15 点（`B02_OPT_COM_*` 的描述还写成“3#炉”），1# 炉 13 点。2# 炉 20 个位号的量程仍缺。
- **组态量程不等于物理正确**：`B03_MSF_AS_PV`（主汽流量·处理后）量程 0~16 t/h 而实测 82~160 t/h；`_AS_PV` 与 `_AS_PV1` 有 6 组量程不一致（主汽流量 0~16 vs 0~250、炉膛负压 ±3000 vs ±1000、汽包压力 0~100 vs 0~16）。做 4–20 mA 换算前先看 `tag_dcs_ranges.csv` 的 `range_covers_measured`。
- **点表自身的单位抄错**：`B02_MSF_AS_PV`（主汽流量）标 `%`、`B03_BY11_AS_AM17`（吨煤产汽）标 `t`、`B03_NOX_AS_PV1/2` 用 −3000~3000 表达 0~3000。`B03_SAF_PT_PV1`（二次风压）标 `Kpa`，反证 rom meta 关键词规则把二次风压错挂成 `km3/h`——规则顺序已在 `tools/p40_unit_hints.py` 修正。
- **DCS 历史只有 3# 炉本体**：2026-11-10~11-26 的 17 天里，1# 炉主汽流量恒 10.16 t/h（停运），2# 炉 70~128 t/h、3# 炉 84~155 t/h → 这段是 **2#+3#（GRP-0203）**，把该组合的观测期从 9 月延到 11 月。1#/2# 炉本体点不在本 DCS（只有主汽流量与优化效率计算点）。
- **二次风量硬封顶 40000 m3/h/支路、总 80000**：两个支路点分别有 5.06% / 1.51% 的采样正好等于 40000，总风量 1.52% 正好 80000，而组态量程是 500000/1000000 → 不是量程截断。这就是 RTO 里 `B03_secondary_air_flow` 恒 79.9999 的来源（79.9999 km3/h = 80000 m3/h）。
- **DCS 里的一批死点（整段窗口唯一值=1）**：NOx 入口/出口、锅炉效率/煤耗日平均、SCR 烟温与差压、氨水管压力与累计量、氨区液位、煤质化验全部恒 0 或常数 → 环保/效率/脱硝数据不能从 DCS 历史取，只能用 RTO 日志与 DCS 画面（`SRC-085~087`）。
- **一次风两种口径**：「测量值处理后」= 左右热风量之和（PV1+PV2），不含「出口风量」PV3（比处理值大 8 左右）；二次风总风量 = PV1+PV2。别混用。
- **3# 二次风量 DCS 里有点、训练表里没有**：点表与历史库里都有 `B03_SAF_FT_PV1/2`（支路风量 m3/h，0~500000）和 `B03_SAF_FT_PV3`（总风量 0~1000000）；训练时序用的是调节量 `B03_SAF_P2_PV`（与氧量列逐值相同）。二次风量要从 DCS 历史取，不能从训练表取。
- 45 个位号的常见坑：`FWP_AS_PV1`/`FWT_AS_PV1` 这类带尾号的与训练表 `..._PV` 同名不同尾号；`B03_SAF_P3_PV` 在训练表里叫 `B03_SAF_P2_PV`（README 已注明改名）。
- DCS 画面类事实（CLM-940001 起）全部“待核”：B = 画面主显示区直读，C = 汇总小表面板（转写自标低置信）/单位推定/异常判断。画面读数不是设计值，也不是趋势数据。
- 3# 炉氨水瞬时流量组态标 `t/h`、累积量标 `t`，按 1#/2# 支路与阀开度判断实际应为 `L/h` 与 `L`（组态单位错，见 `CLM-940034`，Q11）。
- SCR 布置位置未确认：进口温度 320~381℃ 高于排烟温度 130~140℃，差压画面无单位（Q11）。1# 炉在 78/88/132 t/h 三张脱硝画面中为停炉/热备用。
- 拓扑草图 `topology_piping.yaml` 只表达“谁接谁”，不是断言；查数值仍要回到 claims。
- 日志是 UTF-8 BOM，单文件可达 100 MB，按行流式处理。
- 三炉族模型：1#/2# 同构（族 A），3# 是族 B（三段过热器 + SCR + 上下两组省煤器）。**3# 铭牌 110 t/h 与 19.7 t/h 煤耗、现场 130~155 t/h 运行不自洽**，按 150 t/h 建（MCR 165），110 只作冲突记录。
- 3# 现场二次风位号 `B03_SAF_P2_PV` 与氧量列逐值相同（DCS 组态错），20 s 时序里**没有独立二次风量**；3# 的一二次风比只能用 DCS 画面（59.6:40.4）。
- 3# 给水温度现场 201~209 ℃（设计 215 ℃）；3# 的 RTO 效率列按 158 ℃ 给水的 Δh 算，**不能当 3# 效率用**（系统性偏高 ~3 pp）。
- 现场给煤/蒸汽/煤热值三路互不自洽（2# 反算 η 98~110 %）；三炉模型一律「蒸汽量取现场、给煤按铭牌 η 反算」，不直接吃现场给煤读数。
