# -*- coding: utf-8 -*-
"""P9 通用图纸包流水线：zip(GBK 名) -> DWG -> DXF -> 矢量文本 -> 转写 md。

用法: python tools/p9_zip_pipeline.py <zip 相对路径> <输出目录名> <ascii 前缀>
产物:
  raw/extracted/nested/<输出目录名>/ *.dwg + *.md（转写）
  _work/<前缀>/mapping.json / text/*.json / dxf/*.dxf
"""
import os, sys, json, zipfile, shutil, subprocess, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ACC = "E:/Program Files/AutoCAD 2026/accoreconsole.exe"

ZIP = os.path.join(ROOT, sys.argv[1])
OUTDIR = os.path.join(ROOT, "raw", "extracted", "nested", sys.argv[2])
PREFIX = sys.argv[3]
W = os.path.join(ROOT, "_work", PREFIX)
DXF = os.path.join(W, "dxf")
STG = os.path.join(W, "in")
TXT = os.path.join(W, "text")
for d in (OUTDIR, DXF, STG, TXT):
    os.makedirs(d, exist_ok=True)

def gbk(i):
    try:
        return i.filename.encode("cp437").decode("gbk")
    except Exception:
        return i.filename

# 1) 解包（只取 dwg）
mapping = {}
with zipfile.ZipFile(ZIP) as z:
    names = [(i, gbk(i)) for i in z.infolist() if not i.is_dir()]
    dwgs = [(i, n) for i, n in names if n.lower().endswith(".dwg")]
    for idx, (i, n) in enumerate(sorted(dwgs, key=lambda x: x[1]), 1):
        base = os.path.splitext(os.path.basename(n))[0]
        key = "%s%02d" % (PREFIX, idx)
        mapping[key] = base
        with open(os.path.join(OUTDIR, base + ".dwg"), "wb") as f:
            f.write(z.read(i))
json.dump(mapping, open(os.path.join(W, "mapping.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("extracted dwg:", len(mapping))

# 2) DWG -> DXF（ASCII 暂存路径，accoreconsole 不认中文路径）
import ezdxf

SPECIAL = {"d": "°", "D": "°", "c": "Ø", "C": "Ø", "p": "±", "P": "±"}
import re

def decode(s):
    s = str(s).replace(chr(92) + "P", " ").replace(chr(92) + "p", " ")
    out, i = [], 0
    while i < len(s):
        m = re.match(r"%%([dDcCpP])", s[i:])
        if m:
            out.append(SPECIAL[m.group(1)])
            i += 3
            continue
        m = re.match(r"%%(\d{3})", s[i:])
        if m:
            out.append(chr(int(m.group(1))))
            i += 4
            continue
        if s[i:i+3] in ("%%u", "%%U", "%%o", "%%O"):
            i += 3
            continue
        out.append(s[i])
        i += 1
    return "".join(out)

def clean(s):
    return " ".join(decode(s).split())

def collect(msp):
    rows, stack, guard = [], list(msp), 0
    while stack:
        guard += 1
        if guard > 500000:
            break
        e = stack.pop()
        t = e.dxftype()
        if t == "INSERT":
            try:
                stack.extend(e.virtual_entities())
            except Exception:
                pass
            continue
        txt = None
        if t == "TEXT":
            txt = e.dxf.text
        elif t == "MTEXT":
            txt = e.plain_text()
        elif t == "ATTRIB":
            txt = e.dxf.text
        elif t == "DIMENSION":
            m = e.dxf.get("text", None)
            if m and m not in ("<>",):
                txt = m
        if txt is None:
            continue
        s = clean(txt)
        if not s:
            continue
        try:
            ins = e.dxf.insert
            x, y = round(float(ins.x), 1), round(float(ins.y), 1)
        except Exception:
            x = y = None
        rows.append({"s": s, "layer": e.dxf.layer, "x": x, "y": y, "t": t})
    return rows

def adaptive_tol(rows):
    ys = sorted({round(r["y"], 1) for r in rows if r["y"] is not None}, reverse=True)
    gaps = [ys[i] - ys[i + 1] for i in range(len(ys) - 1) if ys[i] - ys[i + 1] > 1]
    if not gaps:
        return 25.0
    gaps.sort()
    return max(12.0, min(120.0, 0.5 * gaps[len(gaps) // 2]))

HEADER = "<!-- 由 tools/p9_zip_pipeline.py 生成：数据源为 DWG 的矢量文本（非 OCR），重跑覆盖。 -->"
now = datetime.date.today().isoformat()

for key in sorted(mapping):
    base = mapping[key]
    dwg_stage = os.path.join(STG, key + ".dwg")
    dxf = os.path.join(DXF, key + ".dxf")
    src = os.path.join(OUTDIR, base + ".dwg")
    if not (os.path.exists(dxf) and os.path.getsize(dxf) > 1000):
        shutil.copyfile(src, dwg_stage)
        scr = os.path.join(W, key + ".scr")
        with open(scr, "w", encoding="ascii") as s:
            s.write("FILEDIA\n0\nDXFOUT\n" + dxf.replace("\\", "/") + "\n16\nQUIT\nY\n")
        log = open(os.path.join(W, key + ".log"), "wb")
        subprocess.run([ACC, "/i", dwg_stage, "/s", scr], stdout=log,
                       stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, timeout=1800)
        log.close()
    ok = os.path.exists(dxf) and os.path.getsize(dxf) > 1000
    if not ok:
        print("FAIL", base)
        continue
    rows = collect(ezdxf.readfile(dxf).modelspace())
    json.dump(rows, open(os.path.join(TXT, key + ".json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=0)
    rows = [r for r in rows if r.get("x") is not None]
    rows.sort(key=lambda r: (-r["y"], r["x"]))
    tol = adaptive_tol(rows)
    groups, cur = [], []
    for r in rows:
        if cur and abs(cur[-1]["y"] - r["y"]) > tol:
            groups.append(cur)
            cur = []
        cur.append(r)
    if cur:
        groups.append(cur)
    L = [HEADER, "", "# " + base, "",
         "- 图纸文件：raw/extracted/nested/%s/%s.dwg（%d B）" % (sys.argv[2], base, os.path.getsize(src)),
         "- 转换链路：AutoCAD 2026 accoreconsole -> DXFOUT（R2018，16 位）-> ezdxf（TEXT/MTEXT/ATTRIB，含块内文本）",
         "- 文本性质：矢量字符直读，不是 OCR；字符原样，单位/含义推定见 kb 断言 note",
         "- 文本实体 %d 条（去重 %d 条），转写日期 %s" % (len(rows), len({r["s"] for r in rows}), now),
         "", "## 1 按行重建的图纸文字（Y 降序、X 升序）", ""]
    for g in groups:
        g.sort(key=lambda r: r["x"])
        L.append("- " + " | ".join(r["s"] for r in g))
    L += ["", "## 2 全部文本实体（含重复，按位置）", "", "| y | x | 图层 | 文本 |", "|---:|---:|---:|---|"]
    for r in rows:
        L.append("| %g | %g | %s | %s |" % (r["y"], r["x"], r["layer"], r["s"].replace("|", "/")))
    L.append("")
    open(os.path.join(OUTDIR, base + ".md"), "w", encoding="utf-8").write("\n".join(L))
    print("%-4s %-30s texts=%4d" % (key, base, len(rows)))
