# -*- coding: utf-8 -*-
"""P24 运行日志趋势图：RTO_0203CFBPC 的 2#/3# 关键变量（09-18~09-20，30 s）。"""
import os, csv, gzip
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime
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

COLS = ['B02_steam_flow', 'B03_steam_flow', 'B02_secondary_air_flow', 'B03_secondary_air_flow',
        'B02_oxygen', 'B03_oxygen', 'B02_coal_feed', 'B03_coal_feed']
ts, data = [], {c: [] for c in COLS}
with gzip.open(os.path.join(REG, 'rto_runlog_wide.csv.gz'), 'rt', encoding='utf-8') as f:
    r = csv.DictReader(f)
    for row in r:
        if row['rto_name'] != 'RTO_0203CFBPC':
            continue
        ts.append(datetime.strptime(row['ts'][:19], '%Y-%m-%d %H:%M:%S'))
        for c in COLS:
            try:
                data[c].append(float(row[c]))
            except Exception:
                data[c].append(float('nan'))
order = sorted(range(len(ts)), key=lambda i: ts[i])
ts = [ts[i] for i in order]
for c in COLS:
    data[c] = [data[c][i] for i in order]

fig, axes = plt.subplots(4, 1, figsize=(13, 10), sharex=True)
pairs = [('蒸汽流量 (t/h)', 'B02_steam_flow', 'B03_steam_flow'),
         ('二次风量', 'B02_secondary_air_flow', 'B03_secondary_air_flow'),
         ('氧量 (%)', 'B02_oxygen', 'B03_oxygen'),
         ('煤量 (t/h)', 'B02_coal_feed', 'B03_coal_feed')]
for ax, (title, a, b) in zip(axes, pairs):
    ax.plot(ts, data[a], lw=0.5, label='2# ' + a.replace('B02_', ''))
    ax.plot(ts, data[b], lw=0.5, label='3# ' + b.replace('B03_', ''))
    ax.set_title(title, fontproperties=FP, fontsize=11, loc='left')
    ax.legend(prop=FP, fontsize=8, loc='upper right')
    ax.grid(alpha=0.25)
    if title.startswith('二次风量'):
        ax.axhline(80, color='red', ls='--', lw=0.8)
        ax.text(ts[5], 80, 'OptValidUpper=80', fontproperties=FP, fontsize=8, color='red', va='bottom')
axes[-1].xaxis.set_major_formatter(mdates.DateFormatter('%m-%d %H'))
fig.suptitle('RTO_0203CFBPC 运行日志趋势（30 s/点，2026-09-18~09-20）', fontproperties=FP, fontsize=13)
fig.tight_layout(rect=[0, 0, 1, 0.97])
p = os.path.join(ROOT, '_work', 'runlog_trend.png')
fig.savefig(p, dpi=110, facecolor='white')
print('rows', len(ts), 'saved', os.path.getsize(p))
