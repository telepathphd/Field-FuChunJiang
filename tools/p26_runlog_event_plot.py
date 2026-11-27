# -*- coding: utf-8 -*-
"""P26 事件可视化：把 rto_runlog_events.csv 的事件投影到运行曲线（低负荷/越限/卡边/中断）。"""
import os, csv, gzip
from datetime import datetime
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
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

ts, steam2, steam3, sa3, o2 = [], [], [], [], []
with gzip.open(os.path.join(REG, 'rto_runlog_wide.csv.gz'), 'rt', encoding='utf-8') as f:
    for row in csv.DictReader(f):
        if row['rto_name'] != 'RTO_0203CFBPC':
            continue
        ts.append(datetime.strptime(row['ts'][:19], '%Y-%m-%d %H:%M:%S'))
        steam2.append(float(row['B02_steam_flow']))
        steam3.append(float(row['B03_steam_flow']))
        sa3.append(float(row['B03_secondary_air_flow']))
        o2.append(float(row['B02_oxygen']))
order = sorted(range(len(ts)), key=lambda i: ts[i])
ts = [ts[i] for i in order]
for arr in (steam2, steam3, sa3, o2):
    pass
steam2 = [steam2[i] for i in order]; steam3 = [steam3[i] for i in order]
sa3 = [sa3[i] for i in order]; o2 = [o2[i] for i in order]

ev = list(csv.DictReader(open(os.path.join(REG, 'rto_runlog_events.csv'), encoding='utf-8-sig')))
def span(e):
    return (datetime.strptime(e['start_ts'][:19], '%Y-%m-%d %H:%M:%S'),
            datetime.strptime(e['end_ts'][:19], '%Y-%m-%d %H:%M:%S'))

fig, axes = plt.subplots(3, 1, figsize=(13, 9), sharex=True)
panels = [(axes[0], '蒸汽流量 (t/h)', [('B02_steam_flow', steam2, '#1f77b4', '2#'), ('B03_steam_flow', steam3, '#ff7f0e', '3#')], 60),
          (axes[1], '3# 二次风量', [('B03_secondary_air_flow', sa3, '#2ca02c', '3#')], 80),
          (axes[2], '2# 氧量 (%)', [('B02_oxygen', o2, '#9467bd', '2#')], None)]
for ax, title, series, hline in panels:
    for name, ys, color, label in series:
        ax.plot(ts, ys, lw=0.4, color=color, label=label + ' ' + name)
    if hline is not None:
        ax.axhline(hline, color='red', ls='--', lw=0.8)
    ax.set_title(title, fontproperties=FP, fontsize=10, loc='left')
    ax.legend(prop=FP, fontsize=7, loc='upper right', ncol=2)
    ax.grid(alpha=0.2)

# 事件阴影
for e in ev:
    s, t = span(e)
    if e['type'] == 'LOW':
        for ax in (axes[0],):
            ax.axvspan(s, t, color='#d62728', alpha=0.12)
    elif e['type'] == 'O2HI' and e['boiler'] == '2#':
        axes[2].axvspan(s, t, color='#8c564b', alpha=0.15)
    elif e['type'] == 'SAHI' and e['boiler'] == '3#':
        axes[1].axvspan(s, t, color='#2ca02c', alpha=0.12)
    elif e['type'] == 'GAP':
        for ax in axes:
            ax.axvspan(s, t, color='black', alpha=0.25)
axes[2].xaxis.set_major_formatter(mdates.DateFormatter('%m-%d %H'))
fig.suptitle('RTO_0203CFBPC 事件投影：低负荷(红)/3#二次风卡边(绿)/2#氧量越限(棕)/采集中断(黑)', fontproperties=FP, fontsize=12)
fig.tight_layout(rect=[0, 0, 1, 0.96])
p = os.path.join(ROOT, '_work', 'runlog_events.png')
fig.savefig(p, dpi=110, facecolor='white')
print('events', len(ev), 'saved', os.path.getsize(p))
