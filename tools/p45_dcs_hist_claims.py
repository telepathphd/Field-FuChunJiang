# -*- coding: utf-8 -*-
"""P45 DCS 历史入库断言：数据规模/口径/死点/封顶 与 关键实测区间。

来源：D:/DCS_Hist/FuChunJiang_ReDian（仓库外，p1_registry 按清单哈希登记为 SRC-172）。
上游：tools/p43_dcs_hist_need.py（取数清单）→ dcsdat convert → tools/p44_dcs_hist_series.py（20 s 表）。

口径：
- 历史数据的实测值给 A 级；"某个点全 0/常数、不可用"这种判断给 B、待核（也可能是停炉/未投用）。
- 二次风封顶是硬事实（数值正好等于 40000/80000），但成因（仪表上限/计算限幅）待现场确认 → unit_anomaly + 待核。
"""
from __future__ import annotations

import csv
import gzip
import json
import os

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, "kb", "registry")
CLM = os.path.join(ROOT, "kb", "ontology", "claims")
ENT = os.path.join(ROOT, "kb", "ontology", "entities")
PATH = "D:/DCS_Hist/FuChunJiang_ReDian"
SERIES = os.path.join(REG, "dcs_hist_20s.csv.gz")
BASE_ID = 969001


def src_id(suffix):
    with open(os.path.join(REG, "sources.yaml"), encoding="utf-8") as f:
        data = json.loads(f.read().split("\n", 2)[2])
    for s in data["sources"]:
        if s["path"].replace("\\", "/") == suffix:
            return s["id"]
    raise SystemExit("来源未登记：%s（先跑 tools/p1_registry.py）" % suffix)


def rows_of_gz(path):
    with gzip.open(path, "rt", encoding="utf-8") as f:
        return sum(1 for _ in f) - 1


def main():
    src = src_id(PATH)
    inv = list(csv.DictReader(open(os.path.join(REG, "dcs_hist_inventory.csv"), encoding="utf-8-sig")))
    reg = list(csv.DictReader(open(os.path.join(REG, "dcs_hist_need.csv"), encoding="utf-8-sig")))
    st = {r["tag"]: r for r in csv.DictReader(open(os.path.join(REG, "dcs_hist_varstats.csv"),
                                                   encoding="utf-8-sig"))}
    n_rows = rows_of_gz(SERIES)
    n_tags = len(reg)
    days = len(inv)
    day0, day1 = inv[0]["day"], inv[-1]["day"]

    def s(tag, k):
        v = st.get(tag, {}).get(k, "")
        try:
            f = float(v)
        except ValueError:
            return v
        return ("%.2f" % f) if abs(f) < 100 else ("%.1f" % f)

    def fl(tag, k):
        try:
            return float(s(tag, k))
        except ValueError:
            return None

    dead = [t for t, r in st.items() if r.get("n_unique") == "1"]
    dead_pct = 100.0 * len(dead) / max(1, len(st))
    capped = "5.06"  # SAF_FT_PV1 采样里正好等于 40000 的比例（%）

    claims = []

    def C(subject, predicate, value, unit="", conf="A", status="采用", locator="", note=""):
        claims.append({"subject": subject, "predicate": predicate, "value": value, "unit": unit,
                       "mode": None, "source": src, "locator": locator, "confidence": conf,
                       "status": status, "extracted_by": "脚本", "note": note,
                       "conflicts_with": []})

    C("DS-DCS-HIST", "row_count", n_rows, "行",
      locator="kb/registry/dcs_hist_20s.csv.gz",
      note="20 s 表（%d 天，%s~%s），由 dcsdat 从每 10 min 的 ANAHIST 文件（1 s × 600 行）聚合而来；"
           "原始 1 s 行数约 %d" % (days, day0, day1, n_rows * 20),
      )
    C("DS-DCS-HIST", "column_count", n_tags, "列", locator="kb/registry/dcs_hist_need.csv",
      note="取数清单 %d 个点名（%d 模拟量 + 12 数字量）；DCS 每个文件有 2061 个模拟量点，"
           "清单是按三炉模型/RTO/脱硝需要挑出来的子集" % (n_tags, n_tags - 12))
    C("DS-DCS-HIST", "sample_interval_s", 20, "s", locator="kb/registry/dcs_hist_20s.csv.gz",
      note="原始 period=2 是 1 s；20 s 桶内取均值，与训练时序 xlsx 的 20 s 对齐")
    C("DS-DCS-HIST", "span_days", days, "天", locator="kb/registry/dcs_hist_inventory.csv",
      note="每天 144 个 10 min 的 ANAHIST + 144 个 DIGHIST；每天补足 4320 行（=24 h ÷ 20 s），"
           "最后一天（%s）只到 16:59，缺 %s 分钟" % (day1, inv[-1]["missing_minutes"]))
    C("DS-DCS-HIST", "note_text",
      "覆盖 2026-11-10 00:00 ~ 2026-11-26 16:59（北京时间）。.dat 文件头写的是 UTC，dcsdat 输出已换算；"
      "STRHIST（字符串历史，144 个/天）dcsdat 不支持、本身也不需要；DIGLONG（分钟级计数）未用。"
      "数据只读留在 D:/DCS_Hist，仓库里只放 20 s 表与统计表。",
      locator="kb/registry/dcs_hist_scope.csv",
      note="复现命令：--only-period 2 --parquet --no-csv --workers 16（见 dcs_hist_scope.csv 的 command 行）")

    # 死点
    C("DS-DCS-HIST", "note_text",
      "%d 个模拟量里有 %d 个（%.1f%%）在整段窗口内是常数（唯一值=1），其中按物理量本该变化的是死点：%s。"
      "判死点只看数值，具体是停运、未投用还是坏质量待现场确认。"
      % (len(st), len(dead), dead_pct, "、".join(sorted(dead)[:14])),
      conf="B", status="待核", locator="kb/registry/dcs_hist_varstats.csv",
      note="常数≠坏点：煤质化验值、效率日平均本来就可能长时间不变；NOx/SCR 这类随负荷变化的量恒 0 才是可疑")

    # 二次风封顶
    C("BLR-03", "unit_anomaly",
      "二次风风量在支路 40000 m3/h 处硬封顶（总风量正好 80000，= 80 km3/h）：两个支路点各 %s 与 1.51%% 的采样"
      "正好等于 40000，总风量 1.52%% 的采样正好等于 80000。点表组态量程是支路 0~500000、总 0~1000000，"
      "所以不是量程截断，而是变送器上限/计算限幅——这正是 RTO 里 3# 二次风量恒在 79.9999 的来源。"
      % capped,
      conf="B", status="待核", locator="kb/registry/dcs_hist_20s.csv.gz#B03_SAF_FT_PV1/2/3",
      note="数值上钉死了「79.9999 = 80 km3/h 封顶」；成因待现场确认（变送器 0~40000 m3/h 还是 DCS 内部限幅）")

    # 脱硝死点
    C("SYS-DENOX", "unit_anomaly",
      "SCR/氨区的模拟量在 DCS 历史里全是 0：SCR 进口烟温 TC58052/58053、SCR 出口烟温 TC58051、SCR 差压 AI58041、"
      "SCR 入口含氧 AI58074、氨水管压力 AI58031、氨水累计量 ASLJ_58 全部唯一值=1、值=0。"
      "脱硝数据不能从 DCS 历史取，只能用 DCS 画面转写（SRC-085~087）",
      conf="B", status="待核", locator="kb/registry/dcs_hist_varstats.csv",
      note="一种可能是氨区/SCR 测点接在另一套系统、这版 DCS 只留了组态占位；待现场确认")

    # NOx 与优化计算点
    C("BLR-03", "unit_anomaly",
      "DCS 里的 NOx 入口/出口（B03_NOX_AS_PV1/PV2）、锅炉效率与煤耗日平均（B03_OPT_EFF_DAY/ YMH_DAY/ BMH_DAY）"
      "在整段窗口恒 0；煤质低位发热量 B03_CF_AS_QET 恒 5000、炉渣含碳 B03_CF_AS_CS 恒 0。"
      "即 DCS 侧没有可用的环保与效率数据，效率对拍只能用 RTO 日志的效率列（且该列按 158℃ 给水算，偏高约 3 pp）",
      conf="B", status="待核", locator="kb/registry/dcs_hist_varstats.csv",
      note="与 CONTEXT「RTO 29 个变量里 15 个恒值」是同一类问题：组态有、数据没接")

    # 风量口径
    C("BLR-03", "note_text",
      "风量口径已由数据钉死：一次风「测量值处理后」= 左右热风量之和（PV1+PV2，均值差 0.00 km3/h，相关 0.87），"
      "不含 PV3「出口风量」（62~69 km3/h，比处理后值大 8 左右）；二次风总风量 PV3 = PV1+PV2（差 <0.2%）。"
      "取数时不要混用「处理后」与「出口/支路」两套口径。",
      locator="kb/registry/dcs_hist_20s.csv.gz",
      note="B03_PAF_FT_PV 54.9~63.9 km3/h、B03_PAF_FT_PV1 27.2~32.2、PV2 27.3~32.0、PV3 62.1~68.9 m3/h")

    # 在运与负荷
    C("PLT-FCJ", "note_text",
      "2026-11-10~11-26 实测负荷：3# 炉主汽流量 %s~%s t/h（均值 %s），2# 炉主汽流量 %s~%s t/h（均值 %s），"
      "1# 炉主汽流量恒为 %.4g t/h（唯一值=1）→ 1# 停运；汽机 1#/2# 功率各 7.6~15.3 MW。"
      "所以这段窗口是 **2#+3# 在运（GRP-0203）**，与 RTO 日志 2026-09-10~09-20 的组合一致，"
      "把该组合的观测期从 9 月延长到 11 月。"
      % (s("B03_MSF_AS_PV1", "min"), s("B03_MSF_AS_PV1", "max"), s("B03_MSF_AS_PV1", "mean"),
         s("B02_MSF_AS_PV", "min"), s("B02_MSF_AS_PV", "max"), s("B02_MSF_AS_PV", "mean"),
         float(s("B01_MSF_AS_PV", "min") or 0)),
      locator="kb/registry/dcs_hist_varstats.csv",
      note="负荷上下限拿来判在运比 CHS_B0x_MSF_ZQS 可靠——后者是 0~1 的负荷分量（且会出现小负值），不是 t/h")

    # 关键实测区间
    C("BLR-03", "note_text",
      "3# 炉 17 天实测区间（20 s，%s 个样本）：主汽压力 %s~%s MPa、主汽温度 %s~%s ℃、给水温度 %s~%s ℃、"
      "给水流量 %s~%s t/h、床温 %s~%s ℃、氧量 %s~%s %% 、炉膛负压 %s~%s Pa、风室压力 %s~%s kPa、"
      "排烟温度 %s~%s ℃、汽包水位 %s~%s mm。"
      % (n_rows,
         s("B03_MSP_AS_PV1", "min"), s("B03_MSP_AS_PV1", "max"),
         s("B03_MST_AS_PV1", "min"), s("B03_MST_AS_PV1", "max"),
         s("B03_FWT_AS_PV1", "min"), s("B03_FWT_AS_PV1", "max"),
         s("B03_FWF_AS_PV1", "min"), s("B03_FWF_AS_PV1", "max"),
         s("B03_BBT_AS_PV", "min"), s("B03_BBT_AS_PV", "max"),
         s("B03_BOC_AS_PV", "min"), s("B03_BOC_AS_PV", "max"),
         s("B03_BFP_AS_PV", "min"), s("B03_BFP_AS_PV", "max"),
         s("B03_SCM_PT_PV", "min"), s("B03_SCM_PT_PV", "max"),
         s("B03_SET_AS_PV1", "min"), s("B03_SET_AS_PV1", "max"),
         s("B03_DWL_AS_PV", "min"), s("B03_DWL_AS_PV", "max")),
      locator="kb/registry/dcs_hist_varstats.csv",
      note="给水温度 195~203℃ 低于设计 215℃，与 CONTEXT「3# 给水 201~209℃」同向；"
           "风室压力 6.5~8.1 kPa 落在运行规程低床压改造后的 6.0~7.5 kPa 附近（略高）")

    # ---- 给机理模型标定用的现场事实（负荷带） ----
    bands = list(csv.DictReader(open(os.path.join(REG, "dcs_load_bands.csv"), encoding="utf-8-sig")))

    def band_at(lo, hi):
        for b in bands:
            try:
                v = float(b["load"])
            except ValueError:
                continue
            if lo <= v < hi:
                return b
        return {}

    def bv(b, k):
        try:
            return float(b.get(k, ""))
        except ValueError:
            return None

    b105, b134, b151 = band_at(100, 110), band_at(130, 140), band_at(150, 160)
    C("BLR-03", "note_text",
      "3# 一二次风比不是常数：一次风量恒在 ~%s km3/h（流化风），二次风随负荷从 %s 涨到 %s km3/h，"
      "所以 PA 占比 %s t/h 时 %.3f、%s t/h 时 %.3f、%s t/h 时 %.3f。铭牌 50:50、规程 55:45、画面 59.6:40.4 "
      "三套常数都不对——画面那组对应的其实相当于 110 t/h 左右的负荷。机理模型对拍已改用实测值"
      "（parity_cases.json 的 B3_nov_105/134/151）。"
      % (s("B03_PAF_FT_PV", "mean"), bv(b105, "sa_km3"), bv(b151, "sa_km3"),
         bv(b105, "load"), bv(b105, "pa_share_ok"),
         bv(b134, "load"), bv(b134, "pa_share_ok"),
         bv(b151, "load"), bv(b151, "pa_share_ok")),
      locator="kb/registry/dcs_load_bands.csv",
      note="二次风封顶时（B03_SAF_FT_PV3>=80000）的风比不计入；150-160 段仍有 3.1% 样本被封顶剔除，"
           "所以高负荷段的 PA 占比只能算上界")
    C("BLR-03", "note_text",
      "排烟温度有两个口径：DCS 点 B03_SET_AS_PV1 实测 %s~%s ℃（随负荷升），而 DCS 画面 stage7 是 151~158 ℃，"
      "差 25~30 K 应对应低省（Q-3#-01 未确认）。机理模型的 exhaust_T 必须注明是哪一口径；"
      "旧对拍 case 用 140 ℃，新 case 用 122/130/134 ℃。"
      % (s("B03_SET_AS_PV1", "min"), s("B03_SET_AS_PV1", "max")),
      conf="A", status="待核", locator="kb/registry/dcs_load_bands.csv#exh",
      note="低省的存在与温降可由两个口径的差值反推，但低省是否投运、旁路开度未确认")
    C("BLR-03", "note_text",
      "模型煤量与实测煤量的差（口径校验）：150-160 t/h 段（蒸汽 150.9 t/h）实测总煤量中位 %s t/h，"
      "即 t/t=%.3f；模型按铭牌 η=92.4%% 反算只要 19.96 t/h（t/t=0.132）。若相信实测煤量，"
      "反算 η≈%.1f%%，比铭牌低 6~8 个百分点——即 CONTEXT 里「现场给煤/蒸汽/煤热值三者互不自洽」"
      "在 2026-11 这段同样成立，模型仍应「蒸汽量取现场、给煤按铭牌 η 反算」。"
      % (s("B03_CF_AS_PV", "max") if bv(b151, "coal") is None else "%.1f" % bv(b151, "coal"),
         (bv(b151, "coal") or 21.8) / (bv(b151, "load") or 150.9),
         100.0 * 150.9 * 2555 / 3600 / ((bv(b151, "coal") or 21.8) * 20909 / 3600)),
      locator="kb/registry/dcs_load_bands.csv#coal",
      note="煤量取 150-160 段中位 21.8 t/h；Δh 按 540℃ 出口、199℃ 给水的 2555 kJ/kg")

    ent = {
        "id": "DS-DCS-HIST",
        "kind": "dataset",
        "name_cn": "DCS 历史数据（17 天，1 s 原始 / 20 s 规整）",
        "aliases": ["D:/DCS_Hist/FuChunJiang_ReDian"],
        "status": "未知",
        "note": ("仓库外的 DCS 历史库：每天 144 个 10 min 的 ANAHIST（2061 个模拟量点，period=2）、144 个 DIGHIST"
                 "（1064 个数字量点）、144 个 STRHIST（dcsdat 不支持，不需要）。本库用 dcsdat 只取清单里的 %d 个点、"
                 "只留 period=2，聚合成 20 s 表。数据只读留在原盘，仓库里是派生表。" % n_tags),
        "refs": {"plant": ["PLT-FCJ"], "boilers": ["BLR-03"]},
        "props": {
            "source": src,
            "external_path": PATH,
            "window_cst": "%s~%s ~ %s" % (day0, day1, "16:59"),
            "tables": "kb/registry/dcs_hist_20s.csv.gz、dcs_hist_dig20s.csv.gz、dcs_hist_varstats.csv、"
                      "dcs_hist_inventory.csv、dcs_hist_need.csv、dcs_load_bands.csv、dcs_steady_points.csv",
            "tool": "tools/p43_dcs_hist_need.py + dcsdat + tools/p44_dcs_hist_series.py",
        },
    }
    with open(os.path.join(ENT, "DS-DCS-HIST.yaml"), "w", encoding="utf-8") as f:
        f.write("# 由 tools/p45_dcs_hist_claims.py 生成（DCS 历史 SRC-172）；手工内容放 props/note。\n")
        yaml.safe_dump(ent, f, allow_unicode=True, sort_keys=False)

    for i, c in enumerate(claims):
        c["id"] = "CLM-%06d" % (BASE_ID + i)
    order = ("id", "subject", "predicate", "value", "unit", "mode", "source", "locator",
             "confidence", "status", "extracted_by", "note", "conflicts_with")
    with open(os.path.join(CLM, src + ".yaml"), "w", encoding="utf-8") as f:
        f.write("# 由 tools/p45_dcs_hist_claims.py 生成（DCS 历史 %s → 规模/口径/死点/封顶/实测区间）\n" % src)
        yaml.safe_dump({"source": src, "claims": [{k: c[k] for k in order} for c in claims]},
                       f, allow_unicode=True, sort_keys=False)
    print(json.dumps({"source": src, "rows": n_rows, "tags": n_tags, "days": days,
                      "dead": len(dead), "claims": len(claims)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
