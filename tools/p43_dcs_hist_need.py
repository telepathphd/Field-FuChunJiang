# -*- coding: utf-8 -*-
"""P43 DCS 历史取数清单：把"训练/标定/对拍到底要哪些点"写成表，并直接当 dcsdat 的 --tags 用。

背景（2026-11-26）：
- DCS 历史在 D:/DCS_Hist/FuChunJiang_ReDian（17 天，每天约 532 个 .dat，ANAHIST/DIGHIST/STRHIST 各 144）。
- 每个 ANAHIST 文件 = 10 min，period=2 有 2061 个模拟量点、1 s 一条、600 行；period=20 是 12 个 10 s 点。
- 文件头时间戳是 **UTC**（20261110/ANAHIST0.dat 的 16:00:00 = 北京时间 11-10 00:00）。
- 点表（SRC-171）能给出 1233/2061 个点的中文描述、单位、量程。

口径：
- 本表只登记"要哪些点、为什么"，是取数清单，不是断言；数值事实进 kb/registry 的派生表与断言。
- 第一列 dcs_pn 可直接给 dcsdat：--tags kb/registry/dcs_hist_need.csv（它读 CSV 第一列）。
- 2# 炉本体点在这份 DCS 历史里没有（只有 10 个 B02 点），清单因此以 3# 炉 + 母管 + 汽机 + 脱硝为主。
"""
from __future__ import annotations

import csv
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, "kb", "registry")
OUT = os.path.join(REG, "dcs_hist_need.csv")
GLOBALS = os.path.join(REG, "dcs_hist_scope.csv")


def R(prefix, suffixes):
    """把 B03_MSF_AS_PV 与 [1,2,3] 展开成三个点名。"""
    return [prefix + str(s) for s in suffixes]


GROUPS = [
    # (组, 优先级, 点名, 用途, 对应知识库对象)
    ("汽水-主蒸汽", "P1", R("B03_MSF_AS_PV", [1, 2, 3]) + ["B03_MSF_AS_PV"] +
     R("B03_MSP_AS_PV", [1, 2]) + ["B03_MSP_AS_PV"] + R("B03_MST_AS_PV", [1, 2]),
     "主蒸汽流量/压力/温度：三炉模型汽水侧入口、稳态工况点、效率反算的分母",
     "BLR-03 / VAR-STEAM-FLOW / VAR-MAIN-STEAM-PRESSURE"),
    ("汽水-给水与汽包", "P1", R("B03_FWF_AS_PV", [1, 2]) + ["B03_FWF_AS_PV", "B03_FWP_AS_PV1",
     "B03_FWT_AS_PV1", "B03_FWF_MSF_PV"] + R("B03_DPE_AS_PV", [1, 2]) + ["B03_DPE_AS_PV"] +
     R("B03_DWL_AS_PV", [1, 2, 3]) + ["B03_DWL_AS_PV"],
     "给水流量/压力/温度、汽包压力/水位：汽水侧能量平衡与动态边界",
     "BLR-03 / VAR-FEEDWATER-TEMP"),
    ("减温水", "P1", R("B03_STL_FT_PV", [1, 2]) + R("B03_NDL_FT_PV", [1, 2]) +
     R("B03_STL_RTE_PV", [1]) + R("B03_STL_CTE_PV", [1]) + R("B03_NDL_RTE_PV", [1]) +
     R("B03_NDL_CTE_PV", [1]) + ["B03_STL_M1_FB", "B03_NDL_M1_FB", "B03_STL_AS_PV", "B03_NDL_AS_PV"],
     "一/二级减温水流量、进出温度、阀位：过热器段能量平衡与喷水份额",
     "BLR-03 / 过热器段"),
    ("给煤", "P1", R("B03_CF_AS_PV", [1, 2, 3]) + ["B03_CF_AS_PV",
     "B03_CF_M1_FB", "B03_CF_M2_FB", "B03_CF_M3_FB", "B03_CF_ML_YC", "B03_CF_MH_YC"],
     "三台给煤机煤量/转速 + 总煤量：燃烧侧输入，效率与煤热值反算的分子",
     "BLR-03 / VAR-COAL-FEED"),
    ("风量-一次风", "P1", R("B03_PAF_FT_PV", [1, 2, 3]) + ["B03_PAF_FT_PV", "B03_PAF_PT_PV1",
     "B03_PAF_M1_FB", "B03_PAF_M1_DL1", "B03_PAF_AS_ZB"],
     "一次风热风量（左右+总）、风压、风机频率/电流：配风与流化",
     "BLR-03 / VAR-PRIMARY-AIR-FLOW"),
    ("风量-二次风", "P1", R("B03_SAF_FT_PV", [1, 2, 3]) + ["B03_SAF_PT_PV1", "B03_SAF_M1_FB",
     "B03_SAF_M1_DL1", "B03_SAF_M2_FB", "B03_SAF_M2_AI", "B03_SAF_AS_ZB", "B03_SF_AS_SUM"],
     "二次风量（两条支路+总风量）/风压/风机与挡板：训练表里没有的独立二次风量，DCS 有",
     "BLR-03 / VAR-SECONDARY-AIR-FLOW"),
    ("燃烧-床温氧量负压", "P1", R("B03_BBT_AS_PV", [1, 2, 3, 4, 5, 6]) + ["B03_BBT_AS_PV"] +
     R("B03_BOC_AS_PV", [1, 2]) + ["B03_BOC_AS_PV"] +
     R("B03_BFP_AS_PV", [1, 2, 3, 4]) + ["B03_BFP_AS_PV"],
     "床温（左右侧多点）、氧量（两侧）、炉膛负压（多点）：CFB 燃烧与流化的主状态量",
     "BLR-03 / VAR-OXYGEN"),
    ("燃烧-差压与排烟", "P1", R("B03_SCM_PT_PV", [1, 2]) + ["B03_SCM_PT_PV", "B03_SCM_PT_PVL",
     "B03_SCM_DPT_PV"] + R("B03_SET_AS_PV", [1, 2]) + R("B03_NOX_AS_PV", [1, 2]),
     "料层差压/风室压力/炉膛差压、排烟温度、NOx 进/出口：循环流化床压差、排烟热损失、环保侧",
     "BLR-03 / SYS-DENOX"),
    ("风机电流与转速", "P1", ["B03_IDF_M1_FB", "B03_IDF_M1_DL1", "B03_IDF_M2_FB", "B03_IDF_M2_DL1",
     "B03_REF_M1_DL1", "B03_REF_M2_DL1", "B03_REF_M3_DL1"],
     "引风机/返料风机频率与电流：厂用电与风机特性曲线标定",
     "BLR-03 / 风机设备"),
    ("煤质与飞灰", "P1", ["B03_CF_AS_MT", "B03_CF_AS_MAD", "B03_CF_AS_AAD", "B03_CF_AS_VAD",
     "B03_CF_AS_SAD", "B03_CF_AS_QET", "B03_CF_AS_QAD", "B03_CF_AS_CS", "B03_CF_AS_CF"],
     "入炉煤水分/灰分/挥发分/硫分/发热量、炉渣与飞灰含碳：效率与煤热值校验（慢变量）",
     "BLR-03 / 煤质"),
    ("1#/2# 炉（只有负荷与效率）", "P1", ["B01_MSF_AS_PV", "B01_MSF_AS_SP", "B01_OPT_PC_NG1",
     "B01_OPT_PC_NG2", "B02_MSF_AS_PV", "B02_MSF_AS_SP", "B02_OPT_PC_NG1", "B02_OPT_PC_NG2"],
     "1#/2# 炉在这份 DCS 里只有主汽流量与优化效率计算点（本体点不在本 DCS）：判在运、三炉效率对拍",
     "BLR-01 / BLR-02 / VAR-STEAM-FLOW"),
    ("母管与并联", "P2", R("CHS_MSP_AS_PV", [1, 2, 3, 4]) + ["CHS_MSP_P1_PV", "CHS_MSP_P1_SP",
     "CHS_B01_MSF_ZQS", "CHS_B02_MSF_ZQS", "CHS_B03_MSF_ZQS"],
     "母管蒸汽压力与三炉负荷分量：并联组合（1+3 / 2+3 / 1+2+3）的边界条件",
     "PLT-FCJ / GRP-0103 / GRP-0203"),
    ("汽机", "P2", R("T01_MSF_AS_PV", [1, 2, 3, 4]) + R("T02_MSF_AS_PV", [1, 2, 3, 4]),
     "汽机进汽/抽汽/低压排汽流量与功率：电热负荷分配与母管平衡闭合",
     "PLT-FCJ / 汽机"),
    ("脱硝 SCR（3#）", "P2", ["AIBG_TC58052", "AIBG_TC58053", "AIBG_TC58051", "AIBG_AI58041",
     "AIBG_AI58074", "AIBG_AI58031", "AIBG_ASLJ_58", "AIBG_AN600101", "AIBG_AN620101"],
     "SCR 进/出口烟温、SCR 差压、入口含氧、氨水管压力、氨水累计量、氨水罐液位：脱硝效率与氨耗",
     "SYS-DENOX / EQP-SCR"),
    ("RTO 输出与设定", "P3", R("B03_MSF_AS_", ["SP", "SU", "SD"]) + R("B03_MSP_AS_", ["SP", "SU", "SD"]) +
     ["B03_BOC_AS_SP", "B03_BOC_AS_SP1", "B03_BBT_AS_SP", "B03_PAF_FT_SP1"] +
     ["B03_PAF_M1_AO", "B03_SAF_M1_AO", "B03_IDF_M1_AO", "B03_CF_M1_AO", "B03_CF_M2_AO",
      "B03_CF_M3_AO", "CHS_MSP_P1_AO"],
     "RTO 设定值/上下限与 OPT 指令（AO）：与运行日志的优化周期逐点对拍（指令是否真下发）",
     "RTO-0103CFBP / RTO-0203CFBPC"),
    ("数字量-设备运行状态", "P1", ["B03_IDF_M1_RUN", "B03_IDF_M1_RM", "B03_PAF_M1_RUN",
     "B03_PAF_M1_RM", "B03_SAF_M1_RUN", "B03_SAF_M2_RUN", "B03_CF_M1_RUN", "B03_CF_M1_RM",
     "B03_CF_M2_RUN", "B03_CF_M3_RUN", "B01_CF_AS_MODE", "B02_CF_AS_MODE"],
     "风机/给煤机运行与自动状态（DIGHIST，1 s）：判炉在运、投自动，替代只用流量的组合判定",
     "PLT-FCJ / GRP 组合判定"),
    ("优化指标", "P3", ["B03_OPT_EFF_DAY", "B03_OPT_YMH_DAY", "B03_OPT_BMH_DAY",
     "B03_BY11_AS_AM17", "B03_BY11_AS_AM6", "B03_BY11_AS_AM7"],
     "DCS 侧锅炉效率/煤耗日平均、吨煤产汽、一二次风占比：与 RTO 效率列交叉校验",
     "BLR-03 / 效率口径"),
]


AVAIL_FILE = os.path.join(ROOT, "_work", "dcs_hist", "avail_anahist.txt")


DIG_AVAIL_FILE = os.path.join(ROOT, "_work", "dcs_hist", "avail_dighist.txt")


def _read_names(path):
    with open(path, encoding="utf-8") as f:
        return {line.strip().rsplit(".", 1)[0] for line in f if line.strip()}


def load_avail():
    """dcsdat tags 导出的历史点名单：模拟量（ANAHIST）与数字量（DIGHIST）各一份。"""
    a = _read_names(AVAIL_FILE) if os.path.exists(AVAIL_FILE) else None
    d = _read_names(DIG_AVAIL_FILE) if os.path.exists(DIG_AVAIL_FILE) else None
    return (a or set()) | (d or set()) if (a or d) else None


def main():
    avail = load_avail()
    pts = {r["pn"]: r for r in csv.DictReader(open(os.path.join(REG, "dcs_points.csv"),
                                                  encoding="utf-8-sig"))}
    tags = [r["tag"].split(".")[0] for r in
            csv.DictReader(open(os.path.join(REG, "tag_mapping.csv"), encoding="utf-8-sig"))]
    train = [t for t in tags if t in pts]
    GROUPS.append(("训练表位号（45 中的子集）", "P1", sorted(set(train)),
                   "训练时序 xlsx 用过的位号，DCS 历史里有的部分：与旧训练表逐点对拍",
                   "DS-TRAIN-2025 / VAR-*"))

    seen, rows, warns, dropped = set(), [], [], []
    for group, prio, pns, purpose, kb in GROUPS:
        for pn in pns:
            if not pn or pn in seen:
                continue
            seen.add(pn)
            p = pts.get(pn)
            in_hist = "" if avail is None else ("是" if pn in avail else "否")
            if avail is not None and pn not in avail:
                warns.append("DCS 历史无此点，已剔除：%s（%s）" % (pn, group))
                dropped.append([pn, group, "历史里没有该点名（点表%s）" %
                                ("有" if p else "无")])
                continue
            rows.append({"group": group, "priority": prio, "dcs_pn": pn,
                         "desc": p["desc"] if p else "",
                         "unit": p["unit_norm"] if p else "",
                         "range_lo": p["range_lo"] if p else "",
                         "range_hi": p["range_hi"] if p else "",
                         "in_point_table": "是" if p else "否", "in_hist": in_hist,
                         "purpose": purpose, "kb_ref": kb})

    # dcs_pn 必须放第一列：dcsdat 的 --tags 只读 CSV 第一列（放错列会静默选出 0 个点）
    cols = ["dcs_pn", "group", "priority", "desc", "unit", "range_lo", "range_hi",
            "in_point_table", "in_hist", "purpose", "kb_ref"]
    with open(OUT, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in cols})

    with open(os.path.join(REG, "dcs_hist_need_tags.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(r["dcs_pn"] for r in rows) + "\n")

    with open(GLOBALS, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["key", "value"])
        w.writerow(["external_path", "D:/DCS_Hist/FuChunJiang_ReDian"])
        w.writerow(["days", "2026-11-10 ~ 2026-11-26（17 天，20261126 只有半天）"])
        w.writerow(["file_families", "ANAHIST(144/天,10min) / DIGHIST(144/天) / STRHIST(144/天) / CompleteLog(~93/天)"])
        w.writerow(["analog_tags_per_file", "2061（period=2, 1 s, 600 行/文件）"])
        w.writerow(["timestamp_basis", "文件头 start/end 为 UTC；北京时间 = UTC+8"])
        w.writerow(["needed_tags", str(len(rows))])
        w.writerow(["dropped_tags", "; ".join("%s（%s）" % (d[0], d[2]) for d in dropped)])
        w.writerow(["command", "python -m dcsdat convert D:/DCS_Hist/FuChunJiang_ReDian -o <out> "
                               "--tags kb/registry/dcs_hist_need.csv --only-period 2 --parquet "
                               "--no-csv --workers 16"])
    print("need tags:", len(rows), "groups:", len(GROUPS))
    print("not in point table:", len(warns))
    for w_ in warns[:20]:
        print("  ", w_)


if __name__ == "__main__":
    main()
