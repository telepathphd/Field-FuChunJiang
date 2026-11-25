# -*- coding: utf-8 -*-
"""P8 图纸目视复核：DXF -> PNG。

几何用 ezdxf 的 matplotlib 后端画（忽略 DXF 自带文字，因为原图字体是 shx/大字体，
matplotlib 只能用方框代替），文字改由本脚本按 DXF 坐标用 SimHei 叠加，字号按图幅比例换算。
用途：人工/视觉模型目视复核“文字是否落在正确设备上”，不替代矢量文本提取。
"""
import os, json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
from matplotlib.font_manager import FontProperties

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = os.path.join(ROOT, "_work", "dwg")
FONT = None
for cand in ["C:/Windows/Fonts/simhei.ttf", "C:/Windows/Fonts/msyh.ttc", "C:/Windows/Fonts/simsun.ttc"]:
    if os.path.exists(cand):
        fm.fontManager.addfont(cand)
        FONT = FontProperties(fname=cand)
        break

import ezdxf
from ezdxf.addons.drawing import RenderContext, Frontend
from ezdxf.addons.drawing.matplotlib import MatplotlibBackend
from ezdxf.addons.drawing.config import Configuration, TextPolicy

mapping = json.load(open(os.path.join(W, "mapping.json"), encoding="utf-8"))
TARGETS = ["dw01", "dw02", "dw05", "dw06", "dw07", "dw08", "dw10", "dw11"]

for name in TARGETS:
    src = os.path.join(W, "dxf", name + ".dxf")
    if not os.path.exists(src):
        continue
    texts = json.load(open(os.path.join(W, "text", name + ".json"), encoding="utf-8"))
    doc = ezdxf.readfile(src)
    fig = plt.figure(figsize=(26, 18), dpi=100)
    ax = fig.add_axes([0.01, 0.01, 0.98, 0.98])
    ax.set_facecolor("white")
    try:
        cfg = Configuration(text_policy=TextPolicy.IGNORE)
        Frontend(RenderContext(doc), MatplotlibBackend(ax), config=cfg).draw_layout(
            doc.modelspace(), finalize=True)
    except Exception as e:
        print(name, "geometry-only failed, fallback:", e)
        fig.clf()
        ax = fig.add_axes([0.01, 0.01, 0.98, 0.98])
        Frontend(RenderContext(doc), MatplotlibBackend(ax)).draw_layout(
            doc.modelspace(), finalize=True)
    y0, y1 = ax.get_ylim()
    x0, x1 = ax.get_xlim()
    h_in = fig.get_size_inches()[1]
    ppt = h_in * 72.0 / max(abs(y1 - y0), 1e-9)   # points per drawing unit (y)
    for t in texts:
        if not t.get("s") or t.get("x") is None:
            continue
        h = 360.0 if name in ("dw01", "dw02", "dw05", "dw06", "dw07", "dw08", "dw10", "dw11") else 200.0
        fs = max(1.2, h * ppt * 0.72)
        ax.text(t["x"], t["y"], t["s"], fontproperties=FONT, fontsize=fs,
                color="#8a1010", ha="left", va="bottom", zorder=5)
    ax.set_xlim(x0, x1)
    ax.set_ylim(y0, y1)
    p = os.path.join(W, name + "_cjk.png")
    fig.savefig(p, dpi=100, facecolor="white")
    plt.close(fig)
    print(name, mapping[name], os.path.getsize(p))
