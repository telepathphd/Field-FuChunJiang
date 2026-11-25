# -*- coding: utf-8 -*-
"""P8b 图纸局部放大目视复核：按窗口出图，文字按图幅比例缩放，便于人眼/视觉模型核对
“哪个数字挂在哪个设备上”。不替代矢量文本提取。"""
import os, json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
from matplotlib.font_manager import FontProperties

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = os.path.join(ROOT, "_work", "dwg")
fams = []
for cand in ["C:/Windows/Fonts/simhei.ttf", "C:/Windows/Fonts/msyh.ttc"]:
    if os.path.exists(cand):
        fm.fontManager.addfont(cand)
        fams.append(fm.FontProperties(fname=cand).get_name())
matplotlib.rcParams["font.sans-serif"] = fams + ["DejaVu Sans"]
matplotlib.rcParams["axes.unicode_minus"] = False
FP = FontProperties(family=fams + ["DejaVu Sans"])

import ezdxf
from ezdxf.addons.drawing import RenderContext, Frontend
from ezdxf.addons.drawing.matplotlib import MatplotlibBackend
from ezdxf.addons.drawing.config import Configuration, TextPolicy

mapping = json.load(open(os.path.join(W, "mapping.json"), encoding="utf-8"))

ZOOMS = [
    ("dw02", 17800, 36200, 9700, 12300, "109J-10 燃烧系统图：一次风机 / 二次风机 / 引风机 标注列"),
    ("dw10", 38600, 49500, 24200, 31400, "109J-9 测点布置图：明细表表头与序号 30~39"),
    ("dw07", 20000, 42000, 12000, 26000, "109J-6 配风系统图：二次风侧与空预器分段"),
    ("dw08", 0, 1e9, 0, 1e9, "109J-7 汽水系统图：全图"),
]

for name, x0, x1, y0, y1, title in ZOOMS:
    src = os.path.join(W, "dxf", name + ".dxf")
    texts = json.load(open(os.path.join(W, "text", name + ".json"), encoding="utf-8"))
    doc = ezdxf.readfile(src)
    if x1 - x0 < 1e8:
        w_units, h_units = x1 - x0, y1 - y0
        fw = 14.0
        fh = max(2.5, min(16.0, fw * h_units / w_units))
    else:
        fw, fh = 20.0, 14.0
    fig = plt.figure(figsize=(fw, fh), dpi=140)
    ax = fig.add_axes([0.0, 0.0, 1.0, 0.95])
    ax.set_facecolor("white")
    try:
        Frontend(RenderContext(doc), MatplotlibBackend(ax),
                 config=Configuration(text_policy=TextPolicy.IGNORE)).draw_layout(
            doc.modelspace(), finalize=True)
    except Exception as e:
        print("fallback", e)
        fig.clf()
        ax = fig.add_axes([0.0, 0.0, 1.0, 0.95])
        Frontend(RenderContext(doc), MatplotlibBackend(ax)).draw_layout(
            doc.modelspace(), finalize=True)
    ax.set_aspect("auto")
    if x1 - x0 < 1e8:
        ax.set_xlim(x0, x1)
        ax.set_ylim(y0, y1)
    xa, xb = ax.get_xlim()
    ya, yb = ax.get_ylim()
    ppt = fh * 72.0 / max(abs(yb - ya), 1e-9)
    for t in texts:
        s = t.get("s")
        if not s or t.get("x") is None:
            continue
        if not (xa - 1e-6 <= t["x"] <= xb + 1e-6 and ya - 1e-6 <= t["y"] <= yb + 1e-6):
            continue
        fs = 360.0 * ppt * 0.62
        ax.text(t["x"], t["y"], s, fontproperties=FP, fontsize=fs,
                color="#b01010", ha="left", va="bottom", zorder=5)
    ax.set_xlim(xa, xb)
    ax.set_ylim(ya, yb)
    ax.set_title(title, fontproperties=FP, fontsize=11)
    p = os.path.join(W, name + "_zoom.png")
    fig.savefig(p, dpi=140, facecolor="white")
    plt.close(fig)
    print(name, title, os.path.getsize(p))
