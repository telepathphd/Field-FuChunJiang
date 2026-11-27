# -*- coding: utf-8 -*-
"""P21 运行日志长表 -> 每个 RTO/变量的实测统计（n/最小/分位/均值/最大/去重数/常值占比）。"""
import os, csv, gzip, collections, statistics

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, 'kb', 'registry')
SER = os.path.join(REG, 'rto_runlog_series.csv.gz')

acc = collections.defaultdict(list)
first = {}
last = {}
with gzip.open(SER, 'rt', encoding='utf-8') as f:
    r = csv.reader(f)
    next(r)
    for ts, rto, var, val in r:
        try:
            v = float(val)
        except Exception:
            continue
        k = (rto, var)
        acc[k].append(v)
        if k not in first:
            first[k] = ts
        last[k] = ts

def q(xs, p):
    if not xs:
        return ''
    i = min(len(xs) - 1, max(0, int(round(p * (len(xs) - 1)))))
    return round(xs[i], 4)

rows = []
for (rto, var), xs in sorted(acc.items()):
    xs.sort()
    n = len(xs)
    nuniq = len(set(xs))
    rows.append([rto, var, n, nuniq, round(100.0 * (1 - nuniq / n), 1) if n else '',
                 round(xs[0], 4), q(xs, 0.05), round(sum(xs) / n, 4), q(xs, 0.95), round(xs[-1], 4),
                 first[(rto, var)], last[(rto, var)]])

p = os.path.join(REG, 'rto_runlog_varstats.csv')
with open(p, 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.writer(f)
    w.writerow(['rto_name', 'var', 'n', 'n_unique', 'pct_duplicated', 'min', 'p05', 'mean', 'p95', 'max', 'first_ts', 'last_ts'])
    w.writerows(rows)
print('rows', len(rows), 'series points', sum(len(v) for v in acc.values()))
