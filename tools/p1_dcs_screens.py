# -*- coding: utf-8 -*-
"""P1.7 DCS 画面转写入库：把用户做的 DCS 监控画面转写（YAML / JSON / Markdown 表）变成
快照数据表、脱硝子系统实体与工况断言。

来源（用户 2026-11-25 提供，均在 raw/extracted/nested/）：
  SRC-085 3号炉汽水系统.yaml        6 个工况（约 132~168 t/h）
  SRC-086 3号炉燃烧系统.yaml        5 个工况（130~168 t/h）
  SRC-087 3号炉脱硝系统.yaml        5 个工况（130~161 t/h）
  SRC-090 2#炉-图片信息转写.txt     2# 燃烧 1 张 + 脱硝公用 3 工况 + 6 工况遥测 + 8 工况矩阵
  SRC-082/084 截图包                低温省煤器和脱硫，逐图转写见 kb/sources
  SRC-083 截图包                    统计张数

口径：
- 画面读数是实测显示值，但转写未经 DCS 点表/报表复核 → 断言一律 status=待核。
- 置信度 B：画面主显示区直读；C：汇总小表面板（转写自称低置信）、单位推定、异常判断。
- 数值不进正文，一律进 kb/registry/dcs_snapshots.csv（全量）或断言（代表性工况点）。
"""
from __future__ import annotations
import csv, json, os, re, sys, zipfile
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, "kb", "registry")
ENT = os.path.join(ROOT, "kb", "ontology", "entities")
CLM = os.path.join(ROOT, "kb", "ontology", "claims")
CSV_OUT = os.path.join(REG, "dcs_snapshots.csv")
HEADER = "# 由 tools/p1_dcs_screens.py 生成（DCS 画面转写入库）；手工内容放 props/note，改首行即视为人工文件。\n"
GEN_TAG = "# 由 tools/p1_dcs_screens.py 生成"
BASE_ID = 940001

SUFFIX_UNIT = [
    ("_mg_nm3", "mg/Nm3"), ("_mg_m3", "mg/m3"), ("_m3_h", "m3/h"), ("_nm3_h", "Nm3/h"),
    ("_l_h", "L/h"), ("_t_h", "t/h"), ("_mpa", "MPa"), ("_kpa", "kPa"), ("_pa", "Pa"),
    ("_pct", "%"), ("_ppm", "ppm"), ("_hz", "Hz"), ("_rpm", "rpm"), ("_mm", "mm"),
    ("_m_s", "m/s"), ("_c", "℃"), ("_a", "A"), ("_t", "t"), ("_l", "L"),
]


def load_sources():
    txt = open(os.path.join(REG, "sources.yaml"), encoding="utf-8").read()
    return json.loads(txt.split("\n", 2)[2])["sources"]


def src_of(sources, suffix):
    hit = [s["id"] for s in sources if s["path"].endswith(suffix)]
    if not hit:
        raise SystemExit("找不到来源：" + suffix)
    return hit[0]


def E(ident, kind, name_cn, refs=None, props=None, note="", aliases=None):
    return {"id": ident, "kind": kind, "name_cn": name_cn, "aliases": aliases or [],
            "status": "未知", "note": note, "refs": refs or {}, "props": props or {}}


def flat(obj, pre=""):
    """展开成 (路径, 标量) 列表；列表按下标展开。"""
    out = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            out.extend(flat(v, pre + "." + str(k) if pre else str(k)))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            out.extend(flat(v, "%s[%d]" % (pre, i)))
    elif obj is not None:
        out.append((pre, obj))
    return out


def get_path(obj, path):
    cur = obj
    for part in path.split("."):
        m = re.match(r"^([^\[]+)((?:\[\d+\])*)$", part)
        if not m:
            return None
        key, idxs = m.group(1), re.findall(r"\[(\d+)\]", m.group(2))
        if not isinstance(cur, dict) or key not in cur:
            return None
        cur = cur[key]
        for i in idxs:
            i = int(i)
            if not isinstance(cur, list) or i >= len(cur):
                return None
            cur = cur[i]
    return cur


def unit_of(path):
    low = re.sub(r"\[\d+\]$", "", path).lower()
    for suf, unit in SUFFIX_UNIT:
        if low.endswith(suf):
            return unit
    if "_m3_h" in low or "_nm3_h" in low:
        return "Nm3/h" if "_nm3_h" in low else "m3/h"
    if "temp" in low:
        return "℃"
    if "cumulative" in low:
        return ""
    if "pressure" in low or "press" in low:
        return "MPa"
    if "opening" in low:
        return "%"
    if "level" in low:
        return "mm"
    if "flow" in low:
        return "t/h"
    return ""


def case_leaves(obj, pre=""):
    """找出形如 {case_78: v, case_88: v} 的叶子字典，返回 (路径, 字典)。"""
    out = []
    if isinstance(obj, dict):
        if obj and all(str(k).startswith("case_") for k in obj):
            out.append((pre, obj))
        else:
            for k, v in obj.items():
                out.extend(case_leaves(v, pre + "." + str(k) if pre else str(k)))
    return out


def num(v):
    if isinstance(v, bool):
        return None
    if isinstance(v, (int, float)):
        return v
    return None


def main():
    sources = load_sources()
    by_path = {s["path"]: s for s in sources}
    S = {
        "shui": src_of(sources, "3号炉汽水系统.yaml"),
        "comb": src_of(sources, "3号炉燃烧系统.yaml"),
        "denox": src_of(sources, "3号炉脱硝系统.yaml"),
        "tx2": src_of(sources, "2#炉-图片信息转写.txt"),
        "z21": src_of(sources, "10.21 运行参数.zip"),
        "z2": src_of(sources, "2#炉.zip"),
        "z3": src_of(sources, "3#炉参数.zip"),
    }
    nested = os.path.join(ROOT, "raw", "extracted", "nested")
    rows = []      # CSV 行
    claims = []    # 断言

    def add(subject, predicate, value, unit, source, locator, note="", conf="B", status="待核", mode=None):
        claims.append({"subject": subject, "predicate": predicate, "value": value, "unit": unit,
                       "mode": mode, "source": source, "locator": locator,
                       "confidence": conf, "status": status, "extracted_by": "LLM",
                       "note": note, "conflicts_with": []})

    def put(src, boiler, screen, sid, source_file, ts, load, data):
        for path, val in flat(data):
            v = num(val)
            if v is None:
                continue
            rows.append({"src": src, "boiler": boiler, "screen": screen, "snapshot": sid,
                         "source_file": source_file or "", "timestamp": ts or "",
                         "load_tph": "" if load is None else load,
                         "metric": path, "value": v, "unit": unit_of(path)})

    def label_from_flow(flow):
        return "约 %.0f t/h" % flow if flow else "工况"

    # ---------- 1) 3# 汽水（SRC-085） ----------
    shui = yaml.safe_load(open(os.path.join(nested, "3号炉汽水系统.yaml"), encoding="utf-8"))
    for s in shui.get("snapshots") or []:
        sid = s.get("id")
        flow = get_path(s, "feedwater.flow")
        mode = label_from_flow(flow) + ("（给水 200℃）" if "给水200" in (s.get("source_file") or "") else "")
        ts = s.get("timestamp")
        put(S["shui"], "BLR-03", "汽水", sid, s.get("source_file"), ts, flow, s)
        loc = "%s（%s）" % (sid, s.get("source_file") or "")
        for path, pred, unit in [
            ("main_steam.outlet_flow", "observed_steam_flow_tph", "t/h"),
            ("main_steam.outlet_temp", "observed_steam_T_C", "℃"),
            ("steam_drum.pressure[0]", "observed_drum_P_MPa", "MPa"),
        ]:
            v = get_path(s, path)
            if num(v) is None:
                continue
            nte = "画面读数（%s），未与点表复核" % path
            if "P_MPa" in pred:
                nte += "；压力表压/绝压未标（Q6）"
            add("BLR-03", pred, num(v), unit, S["shui"], loc, mode=mode, note=nte)

    # ---------- 2) 3# 燃烧（SRC-086） ----------
    comb = yaml.safe_load(open(os.path.join(nested, "3号炉燃烧系统.yaml"), encoding="utf-8"))
    for s in comb.get("snapshots") or []:
        sid = s.get("id")
        mode = s.get("load_tag") or "工况"
        put(S["comb"], "BLR-03", "燃烧", sid, s.get("source_file"), s.get("timestamp"),
            get_path(s, "steam_water.main_steam_flow_t_h"), s)
        loc = "%s（%s）" % (sid, s.get("source_file") or "")
        for path, pred, unit in [
            ("coal_feeding.total_coal_flow_t_h", "observed_coal_flow_tph", "t/h"),
            ("furnace.primary_air_flow_m3_h.total", "observed_PA_flow_m3h", "m3/h"),
            ("furnace.windbox_pressure_kpa[0]", "observed_windbox_P_kPa", "kPa"),
        ]:
            v = get_path(s, path)
            if num(v) is None:
                continue
            add("BLR-03", pred, num(v), unit, S["comb"], loc, mode=mode,
                note="画面读数（%s），未与点表复核" % path)

    # ---------- 3) 3# 脱硝（SRC-087） ----------
    denox = yaml.safe_load(open(os.path.join(nested, "3号炉脱硝系统.yaml"), encoding="utf-8"))
    for i, note in enumerate((denox.get("system_context") or {}).get("data_notes") or [], 1):
        if not any(k in note for k in ("单位", "误标", "支路")):
            continue
        add("SYS-DENOX", "unit_anomaly", note.strip(), "", S["denox"],
            "system_context.data_notes[%d]" % i, conf="C",
            note="转写自述的组态单位/支路对应问题，需点表确认")
    for s in denox.get("snapshots") or []:
        sid = s.get("snapshot_id")
        mode = s.get("operating_condition") or "工况"
        put(S["denox"], "BLR-03", "脱硝", sid, s.get("source_file"), s.get("timestamp"),
            get_path(s, "boiler_3_metrics.load_t_h"), s)
        loc = "%s（%s）" % (sid, s.get("source_file") or "")
        for path, pred, unit, nte in [
            ("boiler_3_metrics.nox_converted_mg_nm3", "observed_NOx_conv_mg_Nm3", "mg/Nm3",
             "画面读数（折算基准按 DCS 折算值，基准氧量待确认）"),
            ("boiler_3_metrics.ammonia_slip_ppm", "observed_NH3_slip_ppm", "ppm",
             "画面读数（氨逃逸）"),
            ("ammonia_injection.flow_l_h", "observed_NH3_flow_L_h", "L/h",
             "画面读数；旧版组态标 t/h，按 L/h 口径记录（见 unit_anomaly）"),
        ]:
            v = get_path(s, path)
            if num(v) is None:
                continue
            add("BLR-03", pred, num(v), unit, S["denox"], loc, mode=mode, note=nte)

    # ---------- 4) 2# 转写 txt（SRC-090） ----------
    txt = open(os.path.join(nested, "2#炉-图片信息转写.txt"), encoding="utf-8").read()
    B = chr(96) * 3
    fenced = []
    for m in re.finditer(B + r"(json|yaml)\s*\n(.*?)" + B, txt, re.S):
        try:
            fenced.append((m.group(1), yaml.safe_load(m.group(2))))
        except Exception:
            fenced.append((m.group(1), None))
    jsons = [o for k, o in fenced if k == "json" and isinstance(o, dict)]
    yamls = [o for k, o in fenced if k == "yaml" and isinstance(o, dict)]
    # 4a) 2# 燃烧单张画面（2022-11-23）
    j1 = jsons[0] if jsons else None
    if isinstance(j1, dict):
        ts = (j1.get("metadata") or {}).get("timestamp")
        put(S["tx2"], "BLR-02", "燃烧", "2#-20221123", "10e724c8a470e889f3242c616c1245c.jpg", ts,
            get_path(j1, "main_parameters.main_steam_flow_t_h"), j1)
        loc = "2#锅炉燃烧系统图（10e724c8...jpg，%s）" % ts
        for path, pred, unit in [
            ("main_parameters.main_steam_flow_t_h", "observed_steam_flow_tph", "t/h"),
            ("main_parameters.main_steam_temp_C", "observed_steam_T_C", "℃"),
            ("coal_feeding_system.instantaneous_total_coal_flow_t_h", "observed_coal_flow_tph", "t/h"),
            ("main_parameters.drum_pressure_MPa", "observed_drum_P_MPa", "MPa"),
        ]:
            v = get_path(j1, path)
            if num(v) is None:
                continue
            nte = "画面读数（%s）" % path
            if "P_MPa" in pred:
                nte += "；压力表压/绝压未标（Q6）"
            add("BLR-02", pred, num(v), unit, S["tx2"], loc, note=nte)

    # 4b) 脱硝公用系统 三工况（S1 78 / S2 88 / S3 132 t/h，2# 炉）
    PUB = [
        ("S1", "2022 3.2 78脱销（2#炉）", 78.88, {"BLR-01": 0.39, "BLR-02": 78.88, "BLR-03": 126.64},
         {"o2": 5.09, "nox_conv": 12.49, "slip": 18.78, "nh3": 85.72},
         {"scr_in": 346.4, "scr_out": 337.6, "scr_dp": 96.5}),
        ("S2", "2022 3.3 88脱销（2#炉）", 88.36, {"BLR-01": 0.47, "BLR-02": 88.36, "BLR-03": 123.38},
         {"o2": 5.0, "nox_conv": 21.56, "slip": 7.79, "nh3": 68.73},
         {"scr_in": 320.2, "scr_out": 311.0, "scr_dp": 85.7}),
        ("S3", "132脱硝", 132.41, {"BLR-01": 0.46, "BLR-02": 132.41, "BLR-03": 126.98},
         {"o2": 3.85, "nox_conv": 43.99, "slip": 1.13, "nh3": 154.91},
         {"scr_in": 380.7, "scr_out": 362.5, "scr_dp": 104.3}),
    ]
    for sid, fname, load, loads, vals, scr in PUB:
        loc = "§2 三工况结构化快照（%s，%s）" % (sid, fname)
        mode = "约 %.0f t/h（2# 炉）" % load
        for boiler, v in loads.items():
            add(boiler, "observed_load_tph", v, "t/h", S["tx2"], loc, mode=mode,
                note="§2.3 分炉运行数据（1#/2#/3# 同一画面）")
        add("BLR-02", "observed_NOx_conv_mg_Nm3", vals["nox_conv"], "mg/Nm3", S["tx2"], loc,
            mode=mode, note="§2.3 NOx 浓度折算")
        add("BLR-02", "observed_NH3_slip_ppm", vals["slip"], "ppm", S["tx2"], loc,
            mode=mode, note="§2.3 氨逃逸浓度")
        add("BLR-02", "observed_NH3_flow_L_h", vals["nh3"], "L/h", S["tx2"], loc,
            mode=mode, note="§2.2 #2 支路氨水流量")
        add("EQP-SCR", "observed_SCR_inlet_T_C", scr["scr_in"], "℃", S["tx2"], loc,
            mode=mode, note="§2.4 SCR 入口温度（双测点同值）")
        add("EQP-SCR", "observed_SCR_dP_Pa", scr["scr_dp"], "Pa", S["tx2"], loc,
            mode=mode, note="§2.4 SCR 差压变送器（画面未标单位，按 Pa 记）")

    # 4c) 2# 燃烧 6 工况遥测（case_78~case_140；主汽流量为低置信汇总面板）
    j2 = next((o for o in yamls if "telemetry" in o), None)
    if isinstance(j2, dict):
        tele = j2.get("telemetry") or {}
        cases = [k for k in (get_path(tele, "coal_feeding.total_coal_flow_th") or {}) if k.startswith("case_")]
        for case in sorted(cases, key=lambda x: int(re.sub(r"[^0-9]", "", x) or 0)):
            load = int(re.sub(r"[^0-9]", "", case) or 0)
            data = {}
            for path, vals in case_leaves(tele):
                if case in vals:
                    data[path] = vals[case]
            put(S["tx2"], "BLR-02", "燃烧", "2#-" + case, "§1 新增 6 组工况（case 矩阵）", None,
                load, dict(data.items()))
            loc = "§1 工况遥测 %s（约 %d t/h）" % (case, load)
            mode = "约 %d t/h（2# 炉）" % load
            for path, pred, unit, conf in [
                ("coal_feeding.total_coal_flow_th", "observed_coal_flow_tph", "t/h", "B"),
                ("fans_and_air.primary_air_fan.flow_m3h", "observed_PA_flow_m3h", "m3/h", "B"),
                ("fans_and_air.secondary_air_fan.flow_m3h", "observed_SA_flow_m3h", "m3/h", "B"),
            ]:
                v = get_path(tele, path)
                if isinstance(v, dict) and num(v.get(case)) is not None:
                    add("BLR-02", pred, num(v[case]), unit, S["tx2"], loc, mode=mode, conf=conf,
                        note="画面读数（%s）" % path)

    # 4d) 8 工况矩阵里的 case_135 / case_138（只在这张表里出现）
    MATRIX = {"case_135": (135.2, 18.8, 59798, 49092), "case_138": (138.4, 19.3, 60886, 51468)}
    for case, (steam, coal, pa, sa) in MATRIX.items():
        load = int(re.sub(r"[^0-9]", "", case))
        loc = "§2 全负荷段核心特征演进表（%s）" % case
        mode = "约 %d t/h（2# 炉）" % load
        add("BLR-02", "observed_steam_flow_tph", steam, "t/h", S["tx2"], loc, mode=mode, conf="C",
            note="汇总小表面板，转写自标 low confidence")
        add("BLR-02", "observed_coal_flow_tph", coal, "t/h", S["tx2"], loc, mode=mode,
            note="总给煤量")
        add("BLR-02", "observed_PA_flow_m3h", pa, "m3/h", S["tx2"], loc, mode=mode,
            note="一次风量")
        add("BLR-02", "observed_SA_flow_m3h", sa, "m3/h", S["tx2"], loc, mode=mode,
            note="二次风量")

    # ---------- 5) 低温省煤器、脱硫原图转写 ----------
    for src in (S["z21"], S["z3"]):
        path = os.path.join(ROOT, "kb", "sources", src, "dcs_snapshots.yaml")
        with open(path, encoding="utf-8") as f:
            transcription = yaml.safe_load(f)
        for block in transcription["blocks"]:
            for metric, _label, unit, readings in block["metrics"]:
                for snapshot, value in zip(block["snapshots"], readings, strict=True):
                    if value is None:
                        continue
                    sid, source_file, ts, load = snapshot
                    rows.append({"src": src, "boiler": transcription["boiler"],
                                 "screen": block["screen"], "snapshot": sid,
                                 "source_file": source_file, "timestamp": ts, "load_tph": load,
                                 "metric": metric, "value": value, "unit": unit})

    # ---------- 6) 子系统与设备实体 ----------
    ents = [
        E("SYS-DENOX", "system", "脱硝系统（SNCR+SCR 公用）",
          {"plant": ["PLT-FCJ"], "boiler": ["BLR-01", "BLR-02", "BLR-03"]},
          {"source": "DCS 画面转写", "medium": "氨水/稀释水/压缩空气",
           "drawing": "SRC-088 江苏富春江图纸-工艺.zip（脱硝工艺流程图/喷枪图/氨区与喷淋管路布置图）"},
          "1#~3# 炉公用：氨水卸载与储存→输送泵→三路支路（#1/#2 去 1#-6# 喷枪，#3 去 1#-8# 喷枪与 SCR）；"
          "稀释水由除盐水罐经 1#/2# 稀释水泵分三路与氨水混合；压缩空气由母管分三路伴喷。"),
        E("EQP-NH3-TANK", "eqp", "氨水溶液储罐（1#/2#）",
          {"system": ["SYS-DENOX"]}, {"source": "DCS 画面转写"},
          "两台并联，出口汇入氨水输送泵母管；画面有液位/压力/温度与氨泄漏浓度。"),
        E("EQP-NH3-UNLOAD", "eqp", "氨水卸载泵（1#/2#）",
          {"system": ["SYS-DENOX"], "downstream": ["EQP-NH3-TANK"]}, {"source": "DCS 画面转写"},
          "并联，把槽车氨水卸入储罐。"),
        E("EQP-NH3-PUMP", "eqp", "氨水输送泵（1#/2#）",
          {"system": ["SYS-DENOX"], "upstream": ["EQP-NH3-TANK"], "downstream": ["EQP-SNCR-GUN"]},
          {"source": "DCS 画面转写"}, "两台并联，向三路喷氨支路供氨水。"),
        E("EQP-DILWATER", "eqp", "稀释水系统（除盐水罐 + 1#/2# 稀释水泵）",
          {"system": ["SYS-DENOX"], "downstream": ["EQP-SNCR-GUN"]}, {"source": "DCS 画面转写"},
          "除盐水罐→1#/2# 稀释水泵（并联）→分三路与对应炉氨水支路混合后进喷枪。"),
        E("EQP-SNCR-GUN", "eqp", "SNCR 喷枪（含压缩空气伴喷）",
          {"system": ["SYS-DENOX"], "upstream": ["EQP-NH3-PUMP", "EQP-DILWATER"],
           "downstream": ["EQP-FURNACE"]}, {"source": "DCS 画面转写"},
          "1#、2# 炉各 1#-6# 喷枪，3# 炉 1#-8# 喷枪；压缩空气分三路伴喷。喷枪布置位置待核对。"),
        E("EQP-SCR", "eqp", "SCR 反应器",
          {"system": ["SYS-DENOX"], "upstream": ["EQP-LTSH"]}, {"source": "DCS 画面转写"},
          "有进出口温度、差压、入口 O2 与入口 NOx 测点；进口温度 320~381℃，高于排烟温度，"
          "疑位于尾部烟道高温段与低温省煤器之间，位置待核对。"),
        E("DS-DCS-SCREENS", "dataset", "DCS 画面截图集（1#～3# 炉）",
          {"plant": ["PLT-FCJ"]}, {"source": "现场截图包 SRC-082/083/084"},
          "现场 DCS 画面包括 10.21 运行参数系列（含 1# 炉低温省煤器）、"
          "2# 炉 78~140 t/h 系列、3# 炉 130T/150T/160T/165T 系列（含脱硫）。已转写部分见 dcs_snapshots.csv。"),
    ]
    for e in ents:
        p = os.path.join(ENT, e["id"] + ".yaml")
        if os.path.exists(p):
            with open(p, encoding="utf-8") as f:
                if not f.readline().startswith(GEN_TAG):
                    continue
        with open(p, "w", encoding="utf-8") as f:
            f.write(HEADER)
            yaml.safe_dump(e, f, allow_unicode=True, sort_keys=False)

    # ---------- 7) 结构与覆盖度断言 ----------
    add("SYS-DENOX", "note_text",
        "工艺：氨水卸载泵→1#/2# 储罐→输送泵→三路支路（#1 去 1#-6# 喷枪、#2 去 1#-6# 喷枪、"
        "#3 去 1#-8# 喷枪与 SCR）；稀释水：除盐水罐→1#/2# 稀释水泵→分三路与氨水混合；"
        "压缩空气由母管分三路伴喷", "", S["tx2"], "§1 静态工艺拓扑（SNCR/SCR 联合脱硝）",
        note="公用系统，覆盖 1#~3# 炉")
    add("SYS-DENOX", "process_type", "SNCR + SCR 联合脱硝（1#~3# 炉公用）", "", S["tx2"],
        "§1 静态工艺拓扑")
    add("SYS-DENOX", "branch_count", 3, "个", S["tx2"], "§1 ammonia_injection.branches",
        note="三路喷氨支路：#1/#2/#3")
    add("EQP-NH3-TANK", "tank_count", 2, "台", S["tx2"], "§1 ammonia_storage.nodes",
        note="1#/2# 氨水溶液储罐")
    add("EQP-NH3-UNLOAD", "pump_count", 2, "台", S["tx2"], "§1 ammonia_storage.nodes",
        note="1#/2# 氨水卸载泵，并联")
    add("EQP-NH3-PUMP", "pump_count", 2, "台", S["tx2"], "§1 ammonia_injection.nodes",
        note="1#/2# 氨水输送泵，并联")
    add("EQP-DILWATER", "pump_count", 2, "台", S["tx2"], "§1 dilution_water.nodes",
        note="1#/2# 稀释水泵，并联")
    add("EQP-SNCR-GUN", "gun_count", 6, "支", S["tx2"], "§1 ammonia_injection.branches#1",
        note="1# 炉 1#-6# 喷枪")
    add("EQP-SNCR-GUN", "gun_count", 6, "支", S["tx2"], "§1 ammonia_injection.branches#2",
        note="2# 炉 1#-6# 喷枪")
    add("EQP-SNCR-GUN", "gun_count", 8, "支", S["tx2"], "§1 ammonia_injection.branches#3",
        note="3# 炉 1#-8# 喷枪")
    add("EQP-SCR", "note_text",
        "SCR 进出口温度、差压、入口 O2 与入口 NOx 均有测点；画面无喷氨格栅分区数据", "",
        S["tx2"], "§2.4 SCR 监测与总在线烟气数据")
    add("BLR-01", "note_text",
        "三张脱硝画面（78/88/132 t/h）中 1# 炉负荷 0.39~0.47 t/h、O2 12.2~18.45%、"
        "压缩空气关闭、氨水与稀释水流量为小幅负值（零漂）、旋风筒温度由 509.88℃ 降至 16.43℃，"
        "判定为停炉/热备用", "", S["tx2"], "§3 Agent 防呆与数据质量提示",
        conf="C", note="转写的推断结论，建模时应剔除 1# 炉")
    add("BLR-02", "note_text",
        "2# 炉 78→140 t/h 配风策略：一次风量基本刚性（5.33 万→6.06 万 m³/h），负荷调节主要靠二次风"
        "（1.11 万→4.96 万 m³/h）；138/140 t/h 工况引风机升至 48 Hz 以上，炉膛顶部负压骤降至 "
        "-620~-800 Pa，左侧氧量跳升至 4.8%", "", S["tx2"], "§3 关键异常与规律标注",
        conf="C", note="转写的规律归纳；具体数值见 dcs_snapshots.csv")
    add("BLR-02", "note_text",
        "case_101 旋风分离器出口温度 426.0/463.5℃ 与上游炉膛（约 930℃）及尾部烟道一层（约 810℃）"
        "矛盾，判定为热电偶/测点异常而非真实烟温", "", S["tx2"], "§3 测点异常标记",
        conf="C", note="转写的异常判断")
    add("EQP-SCR", "unit_anomaly",
        "SCR 差压画面未标单位，转写按 Pa 记录；SCR 进口温度 320~381℃ 高于排烟温度（130~140℃），"
        "布置位置待核对", "", S["tx2"], "§2.4 + 3#脱硝 snapshot 数据",
        conf="C", note="位置与差压量程待现场确认")
    zips = [("z21", "10.21 运行参数.zip"), ("z2", "2#炉.zip"), ("z3", "3#炉参数.zip")]
    for key, name in zips:
        zp = os.path.join(nested, name)
        cnt = 0
        if os.path.exists(zp):
            with zipfile.ZipFile(zp) as zf:
                cnt = sum(1 for i in zf.infolist() if not i.is_dir())
        add("DS-DCS-SCREENS", "screen_count", cnt, "张", S[key], "zip 内截图张数",
            note=name)
    for src, cnt, name in [(S["shui"], 6, "3号炉汽水系统.yaml"), (S["comb"], 5, "3号炉燃烧系统.yaml"),
                           (S["denox"], 5, "3号炉脱硝系统.yaml"), (S["tx2"], 9, "2#炉-图片信息转写.txt")]:
        add("DS-DCS-SCREENS", "snapshot_count", cnt, "个", src, "transcribed snapshots",
            note=name + " 已转写工况")

    # ---------- 8) 落盘 ----------
    n = BASE_ID
    by_src = {}
    for c in claims:
        c["id"] = "CLM-%06d" % n
        n += 1
        by_src.setdefault(c["source"], []).append(c)
    for src, rs in by_src.items():
        payload = {"source": src, "claims": [
            {k: c[k] for k in ("id", "subject", "predicate", "value", "unit", "mode", "source",
                               "locator", "confidence", "status", "extracted_by", "note",
                               "conflicts_with")} for c in rs]}
        with open(os.path.join(CLM, src + ".yaml"), "w", encoding="utf-8") as f:
            f.write("# 由 tools/p1_dcs_screens.py 生成（DCS 画面转写；所有读数 待核）\n")
            yaml.safe_dump(payload, f, allow_unicode=True, sort_keys=False)

    os.makedirs(os.path.dirname(CSV_OUT), exist_ok=True)
    with open(CSV_OUT, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["src", "boiler", "screen", "snapshot", "source_file",
                                          "timestamp", "load_tph", "metric", "value", "unit"])
        w.writeheader()
        for r in rows:
            w.writerow(r)

    print(json.dumps({"entities": len(ents), "claims": len(claims), "csv_rows": len(rows),
                      "sources": S, "claim_srcs": {k: len(v) for k, v in by_src.items()}},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
