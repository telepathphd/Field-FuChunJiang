# 152J-10(Q)锅炉燃烧系统图.yaml

> 来源 SRC-079：raw/extracted/model_dev_list/模型开发清单收集/智慧电厂收集资料/3#炉/3#炉系统图/152J-10(Q)锅炉燃烧系统图.yaml
> SHA256 40190b8fb1f6cacba0ddf4dd37abc40f74b9a8ebef0c968f7264726f075f5503（3414 B）
> 转换：用户把系统图做成结构化转写（Markdown/YAML + Mermaid）；数值来自图纸 OCR，标 [待核对] 处需回原图。
> 定位：章节标题（如 §2 核心设备与烟风参数）+ 原文行号。

metadata:
  document_title: "锅炉燃烧系统图"
  drawing_number: "152J-10(Q)"
  boiler_model: "UG-110/9.8-"
  manufacturer: "无锡华光锅炉股份有限公司（无锡锅炉厂）"
  boiler_type: "循环流化床锅炉 (CFB)"
```[cite: 1]

## 1. 系统拓扑与工艺流程 (System Topology)

```mermaid
graph LR
    %% 燃料与排渣系统
    Coal[煤] --> Bunker[煤仓]
    Bunker --> Feeder[给煤机 x3]
    Feeder --> Furnace[锅炉炉膛]
    Furnace -->|900℃底渣| SlagCooler[水冷滚筒冷渣器 x3]
    SlagCooler -->|150℃| BottomAsh[炉膛底渣]

    %% 物料循环系统
    Furnace --> Cyclone[旋风分离器]
    Cyclone -->|分离物料| LoopSeal[返料器]
    LoopSeal --> Furnace
    FluidFan[流化风机 x3/1备] -->|流化风| LoopSeal

    %% 供风系统
    PAFan[一次风机] --> APH_PA[空气预热器-一次风侧]
    APH_PA -->|一次风| Furnace
    APH_PA -->|播煤/密封风| Feeder

    SAFan[二次风机] --> APH_SA[空气预热器-二次风侧]
    APH_SA -->|二次风| Furnace

    %% 烟气与除尘系统
    Cyclone -->|高温烟气| TailFlue[尾部烟道/空预器]
    TailFlue -->|底部落灰| FlyAsh1[飞灰]
    TailFlue --> DustCollector[除尘器]
    DustCollector -->|底部排灰| FlyAsh2[飞灰]
    DustCollector --> IDFan[引风机]
    IDFan --> Chimney[烟囱]
```[cite: 1]

## 2. 核心设备与烟风参数 (Parameters)

```yaml
equipment_and_streams:
  coal_feeder:
    name: "给煤机"
    capacity_per_unit: "12 t/h"
    quantity: 3
    operation_redundancy: "2台工作即可满足锅炉满负荷运行"

  slag_cooling_and_discharge:
    name: "冷却及排渣系统"
    type: "水冷滚筒冷渣器"
    capacity_per_unit: "3 t/h"
    inlet_temp_c: 900
    outlet_temp_c: 150
    quantity: 3
    operation_redundancy: "1台工作即可满足锅炉满负荷运行"

  fluidizing_fan:
    name: "流化风机"
    flow_rate_per_unit: "600 Nm³/h"
    pressure: "45 kPa"
    quantity_total: 3
    quantity_standby: 1

  primary_air:
    name: "一次风"
    flow_design_coal: "65000 Nm³/h"
    flow_check_coal: "66500 Nm³/h"
    resistance: "10000 Pa"
    measurement_point: "空预器进口压力"

  secondary_air:
    name: "二次风"
    flow_design_coal: "65000 Nm³/h"
    flow_check_coal: "66500 Nm³/h"
    resistance: "8000 Pa"
    measurement_point: "空预器进口压力"

  flue_gas:
    name: "烟气"
    total_flow_design_coal: "146000 Nm³/h"
    total_flow_check_coal: "149000 Nm³/h"
    resistance: "3800 Pa"
    resistance_exclusion: "不含SCR阻力"
    measurement_point: "空预器出口压力"
```[cite: 1]

## 3. 设计边界条件与约束规则 (Constraints & Notes)

* **储备系数**：图中所有烟风量及阻力参数**均未考虑储备系数**，Agent 在进行风机选型计算时需额外乘以工程余量系数。
* **阻力测点定义**：风侧阻力指**空预器进口压力**；烟侧阻力指**空预器出口压力**（且不含 SCR 脱硝装置阻力）。
* **排渣温降要求**：锅炉本体排渣温度为 `900℃`，经水冷滚筒冷渣器冷却后必须降至 `150℃`。
* **满负荷配置逻辑**：按 `2台给煤机`（24 t/h）运行、`1台冷渣器`（3 t/h）运行即可保证锅炉满负荷运行。
* **待定项**：鼓风机（一次/二次风机）与引风机的具体配置数量不由锅炉厂确定，需由**设计院**最终确定[cite: 1]。