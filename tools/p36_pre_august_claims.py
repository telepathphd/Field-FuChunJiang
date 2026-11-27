# -*- coding: utf-8 -*-
"""P36 2026-11-26 补充资料入库：训练时序清单 + 8 月前原始资料。

来源：SRC-142 0730RTO日志热电.zip / SRC-143 B01+B03数据.zip / SRC-145 0730日志 /
      SRC-146~151 B1/B3 RTO L数据 / SRC-152 平台导出 / SRC-154 汇总运行数据.zip
"""
from __future__ import annotations
import os, csv, json, collections
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, "kb", "registry")
CLM = os.path.join(ROOT, "kb", "ontology", "claims")
HEADER = "# 由 tools/p36_pre_august_claims.py 生成（2026-11-26 补充的 8 月前原始资料；A=文件/表直读，B=用户说明）\n"
ROWS = []


def add(subject, predicate, value, unit, src, locator, confidence="A", status="采用", note=""):
    ROWS.append({"subject": subject, "predicate": predicate, "value": value, "unit": unit,
                 "source": src, "locator": locator, "confidence": confidence,
                 "status": status, "note": note, "conflicts_with": []})


def main():
    inv = list(csv.DictReader(open(os.path.join(REG, "training_series_inventory.csv"), encoding="utf-8-sig")))
    by = collections.OrderedDict()
    for r in inv:
        k = r["combination"]
        d = by.setdefault(k, {"files": 0, "rows": r["rows"], "cols": r["cols"], "tags": r["tags"],
                              "first": r["first_ts"], "last": r["last_ts"], "days": r["span_days"],
                              "samp": r["sampling_s"]})
        d["files"] += 1
    S154 = "SRC-154"
    total_rows = sum(int(r["rows"]) for r in inv)

    add("DS-TRAIN-2025", "note_text",
        "训练时序包 汇总运行数据.zip：207,977,101 B（197.4 MiB），mtime 2026-06-28 15:47，"
        "SHA256 8f833c6d93a3964443cf404862dc5fa9b0a8d31020e6fd68cd3dc218721c9d04；"
        "全盘找到 3 份完全相同的副本（项目内 热电8月前/训练时序_20251209/、Downloads/、ROM_Model_Builder/data/）",
        "", S154, "zip 元数据 + 三份逐一 sha256", confidence="A", status="采用",
        note="三份同哈希即同一份文件；登记的是项目内那一份")
    add("DS-TRAIN-2025", "note_text",
        "解包后 9 个 xlsx，按并联组合分四组：%s；合计 %d 行数据，每个工作表 23~24 列"
        "（时间段 + 22~23 个位号，B03 的工作表多一列）"
        % ("；".join("%s %d 文件 %s 行 %s~%s（%s 天）" % (k, v["files"], v["rows"], v["first"], v["last"], v["days"])
                     for k, v in by.items()), total_rows),
        "", S154, "汇总运行数据/*.xlsx 的 dimension + 首行", confidence="A", status="采用",
        note="时间列格式 25/12/09 10:00:00（两位年）；采样间隔由 行数/跨度 反算 = 20.0 s")
    add("DS-TRAIN-2025", "note_text",
        "四组组合的时间窗：B01+B02 2025-12-09~2026-01-18（40 天）、B01+B02+B03 2026-01-07~01-21（14 天）、"
        "B02+B03 2026-02-20~04-08（47 天，文件名带区间）、B01+B03 2026-04-11~06-06（56 天）。"
        "B01+B02 与 B01+B02+B03 的时间窗重叠（01-07~01-18），若组合互斥则不可能同时成立，"
        "说明这四组是按“模型训练用的组合”切片，不等于现场真实的并联运行状态",
        "", S154, "kb/registry/training_series_inventory.csv", confidence="A", status="待核",
        note="要做组合切换统计必须用运行日志（rto_runlog_events.csv），不能用训练包的组合标签")
    earliest = min(r["first_ts"] for r in inv)
    latest = max(r["last_ts"] for r in inv)
    add("DS-TRAIN-2025", "note_text",
        "训练时序最早 %s、最晚 %s；全盘搜索未发现比 2025-12-09 更早的热电时序（用户结论，本轮未逐盘复验）；"
        "2025 年 3~4 月的煤气化包与 RTO_615、6 月脱硫 CSV 属别的装置，不计入" % (earliest, latest),
        "", S154, "training_series_inventory.csv#first_ts", confidence="B", status="采用",
        note="没有更早时序是用户方全盘搜索的结论；本库只复验了训练包本身的时间范围")
    add("DS-TRAIN-2025", "note_text",
        "训练包每个工作表第 1 行是位号、第 2 行是中文含义（如 B02_PAF_FT_PV=一次风、B02_CF_P3_PV=给煤、"
        "B02_MFW_P2_PV=给水流量、CHS_MSP_P1_PV=母管压力）；现场表本身没有单位，"
        "单位来自训练脚本 scripts/rom_impl/cfb_variable_meta.py，不是点表原值",
        "", S154, "各 xlsx 第 1~2 行 + 训练时序 README", confidence="B", status="采用",
        note="这是第二套“位号→中文”映射，可与 RTO 运行日志的 Description 交叉核对")

    add("BLR-01", "note_text",
        "1# 炉历史曲线只有一份：B01+B03数据.zip（SHA256 1f4a6e4ac80545031d156b78af3e8272bf39f08b96ddded1ca2bf882213d13e1），"
        "对应 B1 RTO L数据/B01RTO1~3，2026-06-25 10:00 ~ 2026-07-24 10:00，每份 125,281 点（20 s）；"
        "热电0821 的历史数据只有 2#、3#，没有 1#",
        "", "SRC-143", "B01+B03数据.zip + 热电8月前/README.md", confidence="B", status="采用",
        note="训练包里的 B01_* 是 2025-12~2026-06 的 20 s 数据；这份 6-7 月的是导出 CSV（GBK、首列时间段）")
    add("BLR-03", "note_text",
        "3# 炉二次风量位号在不同期导出里换过名：早期 B03_SAF_P2_PV、8 月下旬后 B03_SAF_P3_PV；"
        "拼长序列前必须先做位号映射，否则会缺列",
        "", "SRC-144", "热电8月前/README.md §历史曲线", confidence="B", status="采用",
        note="引自 README，本轮未逐文件比对列名；做长序列拼接前应核对")
    add("PLT-FCJ", "note_text",
        "0730日志/（SRC-145，48.4 MB、3 个 rto_*.log）是 2026-07-30 当天、实例 0103CFBP（1#+3#）的运行日志，"
        "时间窗 07:55~11:00、15:51~16:10、16:10~16:26；压缩包 0730RTO日志热电.zip SHA256 "
        "82366df9fe49c96f25eb10f13914e7866a64393a357fb680af49fadd46d415f1",
        "", "SRC-142", "0730RTO日志热电.zip + 热电8月前/README.md", confidence="A", status="采用",
        note="这段日志补上了 7 月的 1#+3# 组合窗口")
    add("PLT-FCJ", "note_text",
        "平台导出_20260629/江苏富春江环保热电RTO-2026-06-29-15-44-33.zip（26.6 MB，SHA256 "
        "96fa090701f3d156f7ef54d77d6a35808f68cacda28f433e6da9c881d6d36a2e）是 2026-06-29 15:44 的工程备份，"
        "含图形编辑/数据组态/部署工具/数据权限四份服务包，不含历史曲线",
        "", "SRC-152", "平台导出_20260629 + README", confidence="A", status="采用",
        note="别当运行数据用；工程备份的价值在组态与部署信息")
    add("PLT-FCJ", "note_text",
        "Downloads 里 2026-06-28~07-30 的 CFB并联_*.zip 是本机 ROM 训练导出（配置、ONNX、残差图），"
        "不是现场原件；其中最早的 data/cfb_B01_B03_cleaned_20260628_203451.csv 是清洗后的派生表",
        "", "SRC-144", "热电8月前/README.md §留在 Downloads", confidence="B", status="采用",
        note="训练时喂模型的实际是清洗后的 3 分钟表：ROM_Model_Builder/data/cfb_parallel/cfb_unified_cleaned.csv")

    n = 955001
    by_src = {}
    final = []
    for r in ROWS:
        r = dict(r)
        r["id"] = "CLM-%06d" % n
        n += 1
        r["mode"] = None
        r["extracted_by"] = "人工"
        final.append(r)
        by_src.setdefault(r["source"], []).append(r)
    order = ("id", "subject", "predicate", "value", "unit", "mode", "source", "locator",
             "confidence", "status", "extracted_by", "note", "conflicts_with")
    for src, rs in sorted(by_src.items()):
        p = os.path.join(CLM, src + ".yaml")
        payload = {"source": src, "claims": [{k: c[k] for k in order} for c in rs]}
        with open(p, "w", encoding="utf-8") as f:
            f.write(HEADER)
            yaml.safe_dump(payload, f, allow_unicode=True, sort_keys=False)
        print("%s %-3d claims" % (src, len(rs)))
    print("total", len(final))


main()
