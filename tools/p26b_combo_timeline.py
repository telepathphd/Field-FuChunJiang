# -*- coding: utf-8 -*-
"""P26b 并联组合时间线：按天统计各组合的优化周期数（堆叠柱）。"""
import os, csv, collections
from datetime import datetime
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
from matplotlib.font_manager import FontProperties

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, 'kb', 'registry')
fams = []
for cand in ['C:/Windows/Fonts/simhei.ttf', 'C:/Windows/Fonts/msyh.ttc']:
    if os.path.exists(cand):
        fm.fontManager.addfont(cand)
        fams.append(fm.FontProperties(fname=cand).get_name())
FP = FontProperties(family=fams + ['DejaVu Sans'])

# rto -> 组合（取该实例 COMB 事件的组合标签）
combo_of = {}
for r in csv.DictReader(open(os.path.join(REG, 'rto_runlog_events.csv'), encoding='utf-8-sig')):
    if r['type'] == 'COMB':
        combo_of.setdefault(r['rto_name'], r['combination'])

cnt = collections.defaultdict(int)   # (date, combo) -> cycles
for r in csv.DictReader(open(os.path.join(REG, 'rto_runlog_state.csv'), encoding='utf-8-sig')):
    d = r['ts'][:10]
    c = combo_of.get(r['rto_name'], '未知')
    cnt[(d, c)] += 1

days = sorted({d for d, _ in cnt})
combos = sorted({c for _, c in cnt})
colors = {c: col for c, col in zip(combos, ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728'])}

fig, ax = plt.subplots(figsize=(13, 4.6), dpi=110)
bottom = [0] * len(days)
for c in combos:
    vals = [cnt.get((d, c), 0) for d in days]
    ax.bar(days, vals, bottom=bottom, label=c, color=colors[c], width=0.75)
    bottom = [b + v for b, v in zip(bottom, vals)]
ax.set_ylabel('运行快照数（各实例 5~30 s/条）', fontproperties=FP, fontsize=10)
ax.tick_params(axis='x', rotation=60, labelsize=8)
for lbl in ax.get_xticklabels():
    lbl.set_fontproperties(FP)
ax.legend(prop=FP, fontsize=9, title='并联组合', title_fontproperties=FP)
ax.grid(axis='y', alpha=0.25)
ax.set_title('并联组合按天分布（柱高=该天该组合的运行快照数；空白天=无日志）', fontproperties=FP, fontsize=12)
fig.tight_layout()
p = os.path.join(ROOT, '_work', 'runlog_combo_timeline.png')
fig.savefig(p, dpi=110, facecolor='white')
print('days', len(days), 'combos', combos, 'saved', os.path.getsize(p))
