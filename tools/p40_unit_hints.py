# -*- coding: utf-8 -*-
"""P40 单位提示：从 ROM 训练脚本 cfb_variable_meta.py 的语义单位，映射到 DCS 位号。

rom meta 位置（本机）：C:/Users/zhang/Documents/Demo/ROM_Model_Builder/scripts/rom_impl/cfb_variable_meta.py
该文件把 17 个语义变量定义了单位（二次风量 km3/h、煤量 t/h、给水温度 ℃、主蒸汽压力 MPa、料层差压 kPa ...）。
本脚本按中文关键词把单位挂到 tag_mapping.csv 的 unit_hint 列，并输出覆盖率。
"""
import os, csv, re, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, 'kb', 'registry')
META_PY = r'C:/Users/zhang/Documents/Demo/ROM_Model_Builder/scripts/rom_impl/cfb_variable_meta.py'

SEM = {}
if os.path.exists(META_PY):
    ns = {}
    src = open(META_PY, encoding='utf-8').read()
    src = src.split('def cfb_unified_variable_meta')[0]
    exec(compile(src, META_PY, 'exec'), ns)
    SEM = ns.get('CFB_SEMANTIC_META', {})
    PLANT = ns.get('CFB_PLANT_META', {})
else:
    PLANT = {}

# 语义 -> 单位（直接从 rom meta 取）
unit_by_short = {v[0]: v[2] for v in SEM.values()}
unit_by_desc = {v[1]: v[2] for v in SEM.values()}
plant_unit = {k: v[2] for k, v in PLANT.items()}

# 中文关键词 -> 单位（把训练表/位号里的简写归到 rom meta 的语义）
RULES = [
    # '二次风' 是 '二次风压' 的前缀：压力量必须先匹配，否则二次风压会被错挂成风量单位 km3/h
    # （2026-11-26 由 DCS 点表 SRC-171 的 B03_SAF_PT_PV1=Kpa 反证）
    (('二次风压', '一次风压'), 'kPa'),
    (('二次风量', '二次风'), unit_by_short.get('二次风', 'km3/h')),
    (('一次风量', '一次风'), unit_by_short.get('一次风', 'km3/h')),
    (('给煤', '煤量'), unit_by_short.get('给煤量', 't/h')),
    (('给水温度',), '℃'),
    (('给水流量',), 't/h'),
    (('给水压力',), 'MPa'),
    (('主蒸汽流量', '蒸汽流量', '一次流量'), 't/h'),
    (('主蒸汽温度',), '℃'),
    (('主蒸汽压力',), 'MPa'),
    (('料层差压', '床层压差', '炉膛差压', '差压'), 'kPa'),
    (('床温',), '℃'),
    (('排烟温度',), '℃'),
    (('氧量',), '%'),
    (('锅炉效率', '效率'), '%'),
    (('NOX', 'NOx', '氮氧化物'), 'mg/m3'),
    (('吨煤产汽',), 't/t'),
    (('煤热值', '热值'), ''),
    (('母管压力',), 'MPa'),
    (('炉膛负压', '负压'), 'Pa'),
    (('阀位', '开度'), '%'),
    (('一减', '二减', '减温水'), 't/h'),        # 推定：减温水流量按 t/h
    (('煤热值', '热值'), 'kJ/kg'),             # 推定：rom meta 里该语义单位留空
]

def unit_for(cn, rto_var=''):
    if not cn:
        return '', ''
    up = cn.upper()
    for keys, u in RULES:
        for k in keys:
            if k.upper() in up:
                return u, 'rom meta 关键词规则'
    return '', ''

rows = list(csv.DictReader(open(os.path.join(REG, 'tag_mapping.csv'), encoding='utf-8-sig')))
hit = 0
for r in rows:
    u, srcnote = unit_for(r['meaning_cn'], r['rto_var'])
    if not u and r['rto_var']:
        # 用 RTO 变量名反查 rom meta 的语义单位
        for sem, (short, desc, unit) in SEM.items():
            if r['rto_var'].lstrip('B0123_').startswith(sem) or sem in r['rto_var']:
                u, srcnote = unit, 'rom meta 语义名匹配'
                break
    r['unit_hint'] = u
    r['unit_from'] = srcnote
    if u:
        hit += 1

cols = list(rows[0].keys())
with open(os.path.join(REG, 'tag_mapping.csv'), 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    w.writerows(rows)
print('tags', len(rows), 'with unit hint', hit, 'rom meta found', bool(SEM))
print('sample:', [(r['meaning_cn'], r['unit_hint']) for r in rows[:8]])
