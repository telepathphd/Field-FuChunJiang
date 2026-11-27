# -*- coding: utf-8 -*-
"""P23 运行日志宽表与小时聚合（流式，按实例逐段写；支持多实例）。"""
import os, csv, gzip, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, 'kb', 'registry')

stats = list(csv.DictReader(open(os.path.join(REG, 'rto_runlog_varstats.csv'), encoding='utf-8-sig')))
live = collections.defaultdict(list)
for r in stats:
    if int(r['n_unique']) > 1:
        live[r['rto_name']].append(r['var'])
for k in live:
    live[k].sort()
print('instances with live vars', {k: len(v) for k, v in live.items()})

# 小时聚合：单次扫描，用累加器
agg = {}
def bump(key, v):
    a = agg.get(key)
    if a is None:
        agg[key] = [1, v, v, v]
    else:
        a[0] += 1
        a[1] += v
        if v < a[2]:
            a[2] = v
        if v > a[3]:
            a[3] = v

# 宽表：每个实例单独扫一遍（内存只放一个实例）
WIDE = os.path.join(REG, 'rto_runlog_wide.csv.gz')
SER = os.path.join(REG, 'rto_runlog_series.csv.gz')
allcols = sorted({c for cols in live.values() for c in cols})
w = gzip.open(WIDE, 'wt', encoding='utf-8', newline='')
wr = csv.writer(w)
wr.writerow(['ts', 'rto_name'] + allcols)
for rto, cols in sorted(live.items()):
    buf = {}
    with gzip.open(SER, 'rt', encoding='utf-8') as f:
        rd = csv.reader(f)
        next(rd)
        for ts, r_rm, var, val in rd:
            try:
                v = float(val)
            except Exception:
                continue
            bump((ts[:13], r_rm, var), v)
            if r_rm != rto:
                continue
            d = buf.get(ts)
            if d is None:
                d = buf[ts] = {}
            d[var] = v
    for ts in sorted(buf):
        wr.writerow([ts, rto] + [buf[ts].get(c, '') for c in allcols])
    print(rto, 'wide rows', len(buf), 'cols(live)', len(cols), flush=True)
    del buf
w.close()

with gzip.open(os.path.join(REG, 'rto_runlog_hourly.csv.gz'), 'wt', encoding='utf-8', newline='') as f:
    wr = csv.writer(f)
    wr.writerow(['hour', 'rto_name', 'var', 'n', 'mean', 'min', 'max'])
    for (hr, rto, var), a in sorted(agg.items()):
        wr.writerow([hr, rto, var, a[0], round(a[1] / a[0], 4), round(a[2], 4), round(a[3], 4)])
print('hours', len({k[0] for k in agg}), 'agg keys', len(agg))
