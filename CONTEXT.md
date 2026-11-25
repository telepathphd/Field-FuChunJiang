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
| 脱硝图纸（1#/2# SNCR，14 张 DWG + 设备清单） | `kb/sources/SRC-113~141/text.md`；原图 `raw/extracted/nested/脱硝工艺图纸/` |
| 位号/管道代号规则（PW/AMW/GW/PA…） | `CLM-960003`（SRC-134 图例说明） |
| DCS 画面转写（3#/2# 共 28 个工况点） | `kb/sources/SRC-085~087`、`SRC-090` 的 `text.md`；数值全量在 `kb/registry/dcs_snapshots.csv`（1833 行） |
| 脱硝（SNCR+SCR）子系统 | [`SYS-DENOX`](kb/pages/SYS-DENOX.md)、[`EQP-SCR`](kb/pages/EQP-SCR.md)、[`EQP-SNCR-GUN`](kb/pages/EQP-SNCR-GUN.md)，原文在 `kb/sources/SRC-087`、`SRC-090` |
| 设备/子系统与流向 | `kb/ontology/topology_piping.yaml`（22 条边）+ `kb/pages/EQP-*.md` |

## 五条硬规则

1. **不要手改生成物**：`kb/pages/`、`kb/INDEX.md`、`kb/registry/*.csv`、`kb/ontology/{entities,claims}` 中除 `SRC-001.yaml` 外都是生成物。改事实请改生成逻辑或写人工文件（首行不是生成标记即视为人工，生成器不覆盖）。
2. **数字必须落到断言**：在 Markdown 里写数字等于埋雷；写 `CLM-` 编号。
3. **冲突不覆盖**：并列两条断言，一条 `采用`、一条 `冲突` 并互指 `conflicts_with`。
4. **置信度**：A 实测/原始数据直算；B 设计文件或厂家配置导出；C 推算/命名推定；D 估计。
5. **未确认就标未确认**：`docs/plan/05` 里的问题没答复前，不要把自己的猜测升级成 `采用`。

## 已知坑

- 原始 zip 内文件名是 **GBK**，用 `utf-8` 解压会乱码（`tools/inv_archives.py` 已处理）。
- 历史数据 CSV 是 **GBK + 20 s 采样**，首列"时间段"格式 `26/08/26 14:00:00`（两位年）。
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
- DCS 画面类事实（CLM-940001 起）全部“待核”：B = 画面主显示区直读，C = 汇总小表面板（转写自标低置信）/单位推定/异常判断。画面读数不是设计值，也不是趋势数据。
- 3# 炉氨水瞬时流量组态标 `t/h`、累积量标 `t`，按 1#/2# 支路与阀开度判断实际应为 `L/h` 与 `L`（组态单位错，见 `CLM-940034`，Q11）。
- SCR 布置位置未确认：进口温度 320~381℃ 高于排烟温度 130~140℃，差压画面无单位（Q11）。1# 炉在 78/88/132 t/h 三张脱硝画面中为停炉/热备用。
- 拓扑草图 `topology_piping.yaml` 只表达“谁接谁”，不是断言；查数值仍要回到 claims。
- 日志是 UTF-8 BOM，单文件可达 100 MB，按行流式处理。
