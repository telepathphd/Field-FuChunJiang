# 术语表

> 人工维护。术语与实体的对应关系写死在链接里；新增术语请同时加进 `kb/ontology/schema/models.py` 的谓词表（如涉及新属性）。

## 装置与对象

| 术语 | 含义 |
|---|---|
| **CFB 锅炉** | 循环流化床锅炉。本厂三台，见 [BLR-01](pages/BLR-01.md)、[BLR-02](pages/BLR-02.md)、[BLR-03](pages/BLR-03.md)。 |
| **炉组合** | RTO 优化按"哪几台炉一起优化"分组：0102=[GRP-0102](pages/GRP-0102.md)、0103=[GRP-0103](pages/GRP-0103.md)、0123=[GRP-0123](pages/GRP-0123.md)、0203=[GRP-0203](pages/GRP-0203.md)。 |
| **RTO 应用** | 厂家实时优化应用工程（`实时优化应用工程*.zip`）：`off_*.csv` 配置 + ONNX 模型 + 计算脚本 + 优化任务。 |
| **CFBP / CFBPC** | 工程名后缀。本库按"优化"与"优化+控制"区分，**确切含义待现场确认**（Q1）。 |
| **B / BC 控制器** | 工程名后缀（如 `0102B控制器`）。按变量看只含给煤与主汽压力/流量，疑为协调/控制器工程，**待确认**（Q1）。 |
| **ROM** | Reduced-Order Model，这里指厂家用历史数据训练的 ONNX 代理模型（13 进 16 出量级），替代机理模型做在线优化。 |

## RTO 变量

| 术语 | 含义 |
|---|---|
| **MV** | 操纵变量（Manipulated Variable），优化器可动的量，如给煤量 `B02_coal_feed`。见 [VAR-COAL-FEED](pages/VAR-COAL-FEED.md)。 |
| **CV** | 被控/受约束变量，如主汽压力、NOx 浓度。 |
| **DV** | 扰动变量，不可操纵但影响结果，如给水温度。 |
| **床压差** | `bed_pressure_diff`，流化床料层差压，反映床料量与流化状态。见 [VAR-BED-PRESSURE-DIFF](pages/VAR-BED-PRESSURE-DIFF.md)。 |
| **q_ss** | `B0x_q_ss`，配置里的稳态热量类变量，具体定义**待确认**（Q4）。见 [VAR-Q-SS](pages/VAR-Q-SS.md)。 |
| **placeholder_mv** | 占位操纵变量，模型输入维度对齐用；不是真实执行机构。见 [VAR-PLACEHOLDER-MV](pages/VAR-PLACEHOLDER-MV.md)。 |
| **省煤带** | 计算脚本 `B0203_JB2` 注释里的"省煤带 + 分炉 8h 偏置"，即按炉分摊经济负荷并加 8 小时慢偏置；量化口径**待确认**（Q5）。 |
| **一次风 / 二次风** | `primary_air_flow` / `secondary_air_flow`，流化风与燃烧风。 |

## 数据与证据

| 术语 | 含义 |
|---|---|
| **断言（Claim）** | 一条"主体—谓词—值—单位—来源—置信度—状态"的记录，编号 `CLM-000123`。所有数字都走断言。 |
| **置信度** | A 实测/原始数据直算；B 设计文件或厂家配置导出；C 推算/命名推定；D 估计。 |
| **定位（locator）** | 来源内的位置：`off_variable_info.csv`、`#p12`、`#dir`、`zip内路径#章节`。 |
| **清单哈希** | 目录型来源（每天的 RTO 日志）用 `sha256(排序后 name:size 行)` 作为身份，见 `kb/registry/sources.yaml`。 |
| **收资清单** | 厂家《模型开发收资清单》，46 项、其中 27 项必提供；逐项状态在 `kb/registry/collection_checklist.csv`。 |
| **稳态窗口** | 后续（P2）从历史数据切出的稳定运行时段，用于标定与对拍；编号预留 `WIN-YYYYMMDDThhmm-{分钟}m`。 |

## 3# 炉系统图与设备（2026-11-25 转写入库）

| 术语 | 含义 |
|---|---|
| **汽包（锅筒）** | 见 [EQP-DRUM](pages/EQP-DRUM.md)。饱和蒸汽经 3-Ø133×10 两路引至包墙。 |
| **省煤器** | 见 [EQP-ECO](pages/EQP-ECO.md)。给水加热后 8-Ø76×6 进汽包，另有 Ø76×6 再循环管。 |
| **包墙/过渡受热面** | 见 [EQP-WALLSH](pages/EQP-WALLSH.md)。汽包出来的蒸汽先经此再进低温过热器。 |
| **低温/高温过热器** | [EQP-LTSH](pages/EQP-LTSH.md)、[EQP-HTSH](pages/EQP-HTSH.md)，中间隔一级、二级喷水减温器。 |
| **喷水减温器** | [EQP-DESH1](pages/EQP-DESH1.md)、[EQP-DESH2](pages/EQP-DESH2.md)，Ø273，各布 2 个热电偶；减温水来自给水操作台。 |
| **汇汽集箱** | [HDR-MAIN](pages/HDR-MAIN.md)。Ø273，汇集 6-Ø159×12 高温过热器出口，经主汽阀 21（Z962YP-140）送出。 |
| **旋风分离器 / 返料器** | [EQP-CYCLONE](pages/EQP-CYCLONE.md)、[EQP-LOOPSEAL](pages/EQP-LOOPSEAL.md)，构成物料循环；返料风由罗茨风机供给。 |
| **布风板 / 风室** | [EQP-DISTRIB](pages/EQP-DISTRIB.md)、[EQP-WINDBOX](pages/EQP-WINDBOX.md)。风室压力是排渣控制依据（见 BLR-01 冲突对）。 |
| **水冷滚筒冷渣器** | [EQP-SLAGCOOLER](pages/EQP-SLAGCOOLER.md)，3 t/h×3，底渣 900 ℃ 冷到 150 ℃。 |
| **送煤风 / 播煤风 / 密封风** | 均取自一次风侧：送煤风 3×0.5%Q、播煤风 3×0.5%Q、密封风 1%Q。见 [SYS-AIR](pages/SYS-AIR.md)。 |
| **待核（图纸转写）** | 来源是图纸 OCR 转写，凡标“待核”的断言不要直接当设计值；`[待核对]` 处需回原图。 |
| **拓扑草图** | `kb/ontology/topology_piping.yaml`，只表达流向，不是断言。 |

## 脱硝系统（2026-11-25 DCS 画面转写入库）

| 术语 | 含义 |
|---|---|
| **SNCR** | 选择性非催化还原：炉内喷氨水（1#/2# 各 1#-6# 喷枪、3# 1#-8# 喷枪），在 800~900℃ 窗口反应。见 [EQP-SNCR-GUN](pages/EQP-SNCR-GUN.md)。 |
| **SCR** | 选择性催化还原：烟气经催化剂层脱硝，本厂有进出口温度、差压、入口 O2/NOx 测点。见 [EQP-SCR](pages/EQP-SCR.md)。 |
| **脱硝公用系统** | 1#~3# 炉共用氨水储存与计量：卸载泵→储罐→输送泵→三路支路。见 [SYS-DENOX](pages/SYS-DENOX.md)。 |
| **氨逃逸** | 出口氨浓度（ppm），过量喷氨的代价指标；画面 0.39~18.78 ppm。 |
| **稀释水** | 除盐水罐→1#/2# 稀释水泵→与氨水支路混合后进喷枪；3# 炉稀释水支路兼作 SNCR 减温水。 |
| **NOx 原始 / 折算** | 画面同时给实测浓度与折算浓度（折算基准氧量未确认，见 Q11）。 |
| **工况快照（snapshot）** | 一张 DCS 画面在某一负荷点的读数集合，落在 `kb/registry/dcs_snapshots.csv`，一行一个测点。 |
| **待核（画面转写）** | 来源是 DCS 画面转写，未与点表/报表核对；`CLM-94xxxx` 不要当设计值或考核值引用。 |
