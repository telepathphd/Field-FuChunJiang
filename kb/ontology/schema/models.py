# -*- coding: utf-8 -*-
"""本体模型（知识库真源）。改这里就是改 schema，必须同时改 docs/plan/02。

设计取舍：
- 结构关系（属于哪个炉组合、引用哪些实体）用普通字段，值必须是已存在的实体 ID。
- 一切数量/量值都走 Claim：数值、单位、来源定位、置信度、状态都在断言里。
  实体里不写字面数字，避免“同一个数字两处不一致”。
- 冲突不覆盖：并列多条断言，指定采用值的那条 status=采用，其余 status=冲突。
"""
from __future__ import annotations

from datetime import datetime
from enum import Enum
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator

SCHEMA_VERSION = 1


class EntityKind(str, Enum):
    plant = "plant"
    boiler = "boiler"
    group = "group"
    app = "app"
    model = "model"
    var = "var"
    task = "task"
    dataset = "dataset"
    tag = "tag"
    mode = "mode"
    window = "window"
    eqp = "eqp"
    header = "header"
    system = "system"


class ClaimStatus(str, Enum):
    pending = "待核"
    adopted = "采用"
    rejected = "弃用"
    conflict = "冲突"


class Confidence(str, Enum):
    """A 实测或铭牌；B 设计文件或配置导出；C 平衡/推算；D 估计。"""
    A = "A"
    B = "B"
    C = "C"
    D = "D"


class Role(str, Enum):
    """RTO 变量的角色。"""
    mv = "操纵变量"
    cv = "被控变量"
    dv = "扰动变量"
    objective = "目标相关"
    indicator = "指标/监视"
    placeholder = "占位"
    unknown = "未知"


# 谓词白名单：单位约束。None = 该谓词有自己的值类型（文本/复合），不按单位校验。
PREDICATE_UNITS: dict[str, set[str] | None] = {
    # 通用计数
    "boiler_count": {"台"},
    "var_count": {"个"},
    "model_count": {"个"},
    "task_count": {"个"},
    "script_count": {"个"},
    "variant_count": {"个"},
    "port_count": {"个"},
    "input_count": {"个"},
    "output_count": {"个"},
    "tag_count": {"个"},
    "row_count": {"行"},
    "column_count": {"列"},
    "app_count": {"个"},
    # 数据集
    "sample_interval_s": {"s"},
    "span_days": {"天"},
    "file_bytes": {"B"},
    # 对象属性
    "family": None,
    "objective": None,
    "constraint": None,
    "model_form": None,
    "note_text": None,
    # 工艺量（来自锅炉说明书与运行规程，2026-11-25 数字化）
    "max_continuous_steam_tph": {"t/h"},
    "rated_steam_T_C": {"℃"},
    "rated_steam_P_MPag": {"MPag"},
    "feedwater_T_C": {"℃"},
    "drum_P_MPag": {"MPag"},
    "design_eff_calc_pct": {"%"},
    "design_eff_guar_pct": {"%"},
    "blowdown_pct": {"%"},
    "flyash_share_pct": {"%"},
    "circulation_ratio": {"~", "1"},
    "air_flow_ratio": {"%", "1"},
    "air_preheater_inlet_T_C": {"℃"},
    "exhaust_gas_T_C": {"℃"},
    "primary_hot_air_T_C": {"℃"},
    "secondary_hot_air_T_C": {"℃"},
    "fuel_consumption_tph": {"t/h"},
    "boiler_water_volume_m3": {"m3"},
    "drum_water_volume_m3": {"m3"},
    "drum_centerline_m": {"m"},
    "mft_bed_temp_C": {"℃"},
    "drum_level_highhigh_mm": {"mm"},
    "drum_level_lowlow_mm": {"mm"},
    "overpressure_test_MPag": {"MPag"},
    "spray_max_tph": {"t/h"},
    "load_range_pct": {"%"},
    "windbox_P": {"Pa", "kPa"},
    "excess_air_alpha": {"1"},
    "desulf_pct": {"%"},
    "limestone_consumption_kgph": {"kg/h"},
    "boiler_model": None,
    "manufacturer": None,
    "manufacture_year": None,
    "furnace_section": None,
    "furnace_height_m": {"m"},
    "design_coal_qnet": None,
    "cyclone_spec": None,
    "drum_spec": None,
    "ash_ratio": None,
    "slag_cooler_tph": {"t/h"},
    "rated_steam_tph": {"t/h"},
    # 图纸转写（系统图/总图，2026-11-25 用户友好化后入料）
    "pipe_spec": None,
    "valve_spec": None,
    "thermocouple_count": {"个"},
    "unit_count": {"台"},
    "branch_count": {"个"},
    "valve_count": {"个"},
    "pressure_kpa": {"kPa"},
    "flow_nm3h": {"Nm3/h"},
    "resistance_pa": {"Pa"},
    "inlet_T_C": {"℃"},
    "outlet_T_C": {"℃"},
    "air_share_pct": {"%"},
    "total_width_mm": {"mm"},
    "furnace_span_mm": {"mm"},
    "cyclone_span_mm": {"mm"},
    "tail_span_mm": {"mm"},
    "top_elevation_mm": {"mm"},
    "drum_center_elevation_mm": {"mm"},
    "operating_floor_mm": {"mm"},
    "drawing_ref": None,
    "redundancy": None,
    "medium": None,
    "design_P_MPag": {"MPag"},
    "design_T_C": {"℃"},
    "fuel": None,
    "equipment_status": None,
    "name_cn": None,
    "load_range_tph": {"t/h"},
    "capacity_tph": {"t/h"},
    "unit": None,
    "meaning_cn": None,
    "role": None,
    "range": None,
    "normalization": None,
    # DCS 点表导出（raw/B03.xlsx，SRC-155，2026-11-26 入库，见 tools/p42_dcs_points.py）
    "dcs_desc": None,
    "dcs_point_type": None,
    "dcs_station": None,
    "dcs_point_count": {"个"},
    # 109J/81J96 图册（1#、2# 炉，DWG 矢量文本直读，2026-11-26 入库，见 tools/p7_dwg_109j.py）
    "boiler_series": None,
    "drawing_no": None,
    "fan_flow_m3h": {"m3/h"},
    "idf_flow_m3h": {"m3/h"},
    "coal_feed_tph": {"t/h"},
    "slag_output_tph": {"t/h"},
    "slag_inlet_T_C": {"℃"},
    "slag_outlet_T_C": {"℃"},
    "slag_cooler_type": None,
    "safety_valve_set_P_MPag": {"MPag"},
    "oil_P_MPag": {"MPag"},
    "oil_flow_kgph": {"kg/h"},
    "oil_flow_Lph": {"L/h"},
    "ignition_air_flow_m3h": {"m3/h"},
    "alarm_T_C": {"℃"},
    "measurement_point": None,
    "test_sleeve_count": {"个"},
    # 脱硝工艺图纸（1#/2#，2014 年浙江浩普设计，2026-11-26 入库，见 tools/p10_denox.py）
    "equipment_model": None,
    "motor_kw": {"kW"},
    "oil_pump_P_MPag": {"MPag"},
    "tube_diameter_mm": {"mm"},
    "cooling_water_ratio": None,
    "capacity_m3": {"m3"},
    "pump_flow_m3h": {"m3/h"},
    "pump_head_m": {"m"},
    "set_count": {"套"},
    # DCS 画面转写（2026-11-25 用户视觉模型转写，见 tools/p1_dcs_screens.py）
    "observed_load_tph": {"t/h"},
    "observed_steam_flow_tph": {"t/h"},
    "observed_steam_T_C": {"℃"},
    "observed_steam_P_MPa": {"MPa"},
    "observed_drum_P_MPa": {"MPa"},
    "observed_drum_level_mm": {"mm"},
    "observed_feedwater_T_C": {"℃"},
    "observed_spray_flow_tph": {"t/h"},
    "observed_spray_valve_pct": {"%"},
    "observed_coal_flow_tph": {"t/h"},
    "observed_bed_temp_C": {"℃"},
    "observed_windbox_P_kPa": {"kPa"},
    "observed_PA_flow_m3h": {"m3/h"},
    "observed_SA_flow_m3h": {"m3/h"},
    "observed_fan_current_A": {"A"},
    "observed_fan_freq_Hz": {"Hz"},
    "observed_IDF_P_kPa": {"kPa"},
    "observed_O2_pct": {"%"},
    "observed_NOx_raw_mg_m3": {"mg/m3"},
    "observed_NOx_conv_mg_Nm3": {"mg/Nm3"},
    "observed_NH3_slip_ppm": {"ppm"},
    "observed_NH3_flow_L_h": {"L/h"},
    "observed_NH3_valve_pct": {"%"},
    "observed_dilution_flow_L_h": {"L/h"},
    "observed_SCR_inlet_T_C": {"℃"},
    "observed_SCR_outlet_T_C": {"℃"},
    "observed_SCR_dP_Pa": {"Pa"},
    "observed_cyclone_T_C": {"℃"},
    "gun_count": {"支"},
    "tank_count": {"台"},
    "pump_count": {"台"},
    "blower_count": {"台"},
    "screen_count": {"张"},
    "snapshot_count": {"个"},
    "unit_anomaly": None,
    "process_type": None,
}

TEXT_PREDICATES = {k for k, v in PREDICATE_UNITS.items() if v is None}


class Entity(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str
    kind: EntityKind
    name_cn: str
    aliases: list[str] = Field(default_factory=list)
    status: Literal["运行", "备用", "停用", "未知"] = "未知"
    note: str = ""
    # 结构关系：值必须是 kb/ontology/entities 里存在的实体 ID
    refs: dict[str, list[str]] = Field(default_factory=dict)
    # 非数值属性（型号、文件路径、脚本名等）
    props: dict[str, str] = Field(default_factory=dict)

    @field_validator("id")
    @classmethod
    def _id_shape(cls, v: str) -> str:
        if not v or v != v.strip():
            raise ValueError("实体 ID 不能为空或带空白")
        return v


class Claim(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str
    subject: str
    predicate: str
    value: str | int | float
    unit: str = ""
    mode: str | None = None
    source: str                      # SRC-xxx
    locator: str                     # 文件内定位，如 off_variable_info.csv 或 #p12
    confidence: Confidence
    status: ClaimStatus = ClaimStatus.pending
    extracted_by: Literal["人工", "脚本", "LLM"] = "脚本"
    note: str = ""
    conflicts_with: list[str] = Field(default_factory=list)

    @field_validator("predicate")
    @classmethod
    def _pred(cls, v: str) -> str:
        if v not in PREDICATE_UNITS:
            raise ValueError("未登记的谓词：%s（先在 models.py 的 PREDICATE_UNITS 加）" % v)
        return v

    @field_validator("value")
    @classmethod
    def _val(cls, v):
        if v is None or (isinstance(v, str) and not v.strip()):
            raise ValueError("断言值不能为空")
        return v


class ClaimFile(BaseModel):
    model_config = ConfigDict(extra="forbid")
    source: str
    claims: list[Claim]


class SourceEntry(BaseModel):
    model_config = ConfigDict(extra="forbid")
    id: str
    path: str
    kind: str
    bytes: int
    sha256: str
    note: str = ""
    files: int | None = None
    locator: str = "#file"


class SourceRegistry(BaseModel):
    model_config = ConfigDict(extra="forbid")
    generated_by: str
    generated_at: str
    scan_roots: list[str]
    sources: list[SourceEntry]
