# -*- coding: utf-8 -*-
"""P37 位号三角对账：DCS 位号（历史数据/tags.csv） -> 训练时序第2行中文 -> RTO 变量 Description。

产出 kb/registry/tag_mapping.csv；并打印覆盖率，用于评估“DCS 点表需求”还差多少。
"""
import os, csv, json, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, 'kb', 'registry')
OUT = os.path.join(REG, 'tag_mapping.csv')

def base_of(tag):
    t = tag.split('.')[0].strip()
    return t

# 1) DCS 位号
tags = list(csv.DictReader(open(os.path.join(REG, 'tags.csv'), encoding='utf-8-sig')))

# 2) 训练时序：tag -> 中文（按炉号归一）
train_cn = {}
train_src = {}
inv = list(csv.DictReader(open(os.path.join(REG, 'training_series_inventory.csv'), encoding='utf-8-sig')))
for r in inv:
    ts = [t.strip() for t in r['tag_list'].split('|') if t.strip()]
    cs = [c.strip() for c in r['cn_list'].split('|') if c.strip()]
    for t, c in zip(ts, cs):
        train_cn.setdefault(base_of(t), c)
        train_src.setdefault(base_of(t), r['file'].split('/')[1] if '/' in r['file'] else '')

# 3) RTO 变量：中文 -> (var, 实例集合, 单位码, 上下限)
rto_cn = {}
for r in csv.DictReader(open(os.path.join(REG, 'rto_runlog_vars.csv'), encoding='utf-8-sig')):
    d = r['Description'].strip()
    for pre in ('1#锅炉_', '2#锅炉_', '3#锅炉_'):
        if d.startswith(pre):
            d = d[len(pre):]
    if not d:
        continue
    e = rto_cn.setdefault(d, {'var': set(), 'inst': set(), 'unit': set(), 'lo': set(), 'hi': set()})
    e['var'].add(r['var'])
    e['inst'].add(r['rto_name'])
    e['unit'].add(r['Unit'])
    e['lo'].add(r['OptValidLowerLimit'])
    e['hi'].add(r['OptValidUpperLimit'])

rows = []
for t in tags:
    tg = t['tag']
    b = base_of(tg)
    ALIAS = {'B03_SAF_P3_PV': 'B03_SAF_P2_PV', 'B03_SAF_P2_PV': 'B03_SAF_P3_PV'}
    cn = train_cn.get(b, '')
    if not cn and b in ALIAS:
        cn = train_cn.get(ALIAS[b], '')
        if cn:
            b_match = ALIAS[b]
    if not cn:
        # 容忍结尾数字差异（FWP_AS_PV vs FWP_AS_PV1）
        cand = [k for k in train_cn if k.rstrip('0123456789') == b.rstrip('0123456789')]
        if len(cand) == 1:
            cn = train_cn[cand[0]]
            b_match = cand[0]
        else:
            b_match = ''
    else:
        b_match = b
    CN_ALIAS = {
        '一次风': '一次风量', '二次风': '二次风量', '给煤': '煤量',
        '主蒸汽流量': '蒸汽流量', '料层差压': '床层压差', '出口NOX': 'NOx浓度',
        '出口NOx': 'NOx浓度', '母管压力': '蒸汽母管压力', '二次风压': '二次风压',
        '给水温度': '给水温度', '给水流量': '给水流量', '锅炉效率': '锅炉效率',
        '排烟温度': '排烟温度', '床温': '床温', '氧量': '氧量',
    }
    cn_key = CN_ALIAS.get(cn, cn)
    rto = rto_cn.get(cn_key, {}) if cn else {}
    rows.append({
        'tag': tg, 'base': b, 'boiler': b[:3], 'datasets': t['datasets'],
        'meaning_cn': cn, 'meaning_from': ('训练时序/' + train_src.get(b_match, '')) if cn else '',
        'matched_train_tag': b_match,
        'rto_var': ' | '.join(sorted(rto.get('var', []))) if rto else '',
        'rto_instances': ' | '.join(sorted(rto.get('inst', []))) if rto else '',
        'rto_unit_code': '/'.join(sorted(rto.get('unit', []))) if rto else '',
        'rto_opt_lower': '/'.join(sorted(rto.get('lo', []))) if rto else '',
        'rto_opt_upper': '/'.join(sorted(rto.get('hi', []))) if rto else '',
        'coverage': 'A(含义+对应RTO变量)' if cn and rto else ('B(仅含义)' if cn else 'C(未知)'),
    })

with open(OUT, 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)

cnt = collections.Counter(r['coverage'] for r in rows)
print('tags', len(rows), dict(cnt))
print('--- 未知位号:')
for r in rows:
    if r['coverage'].startswith('C'):
        print('   ', r['tag'])
print('--- 仅含义未对上 RTO 变量:')
for r in rows:
    if r['coverage'].startswith('B'):
        print('   %-26s %s' % (r['tag'], r['meaning_cn']))
