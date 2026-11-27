# -*- coding: utf-8 -*-
"""P38 位号断言：把 tag_mapping.csv 的中文含义落到 TAG-* 实体上（来源=训练时序 SRC-154）。"""
import os, csv
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, 'kb', 'registry')
CLM = os.path.join(ROOT, 'kb', 'ontology', 'claims')
ENT = os.path.join(ROOT, 'kb', 'ontology', 'entities')
HEADER = '# 由 tools/p38_tag_claims.py 生成（DCS 位号中文含义来自训练时序第 2 行；与 RTO 变量三角对账）\n'
SRC = 'SRC-154'

rows = list(csv.DictReader(open(os.path.join(REG, 'tag_mapping.csv'), encoding='utf-8-sig')))
ents = {f[:-5] for f in os.listdir(ENT) if f.endswith('.yaml')}
out = []
for r in rows:
    eid = 'TAG-' + r['tag'].replace('_', '-').replace('.', '-').replace('#', '')
    if eid not in ents:
        print('MISS', eid)
        continue
    if not r['meaning_cn']:
        continue
    note = '训练时序工作表第 2 行的中文含义（' + (r['meaning_from'] or '') + '）'
    if r.get('unit_hint'):
        note += '；单位推定 ' + r['unit_hint'] + '（' + (r.get('unit_from') or '') + '）'
    if r['rto_var']:
        note += '；对应 RTO 变量 ' + r['rto_var'] + '（单位码 ' + r['rto_unit_code'] + '，优化上限 ' + r['rto_opt_upper'] + '）'
    else:
        note += '；未在 RTO 变量表里找到同名中文，可能该量未进优化'
    out.append({'id': '', 'subject': eid, 'predicate': 'meaning_cn', 'value': r['meaning_cn'],
                'unit': '', 'mode': None, 'source': SRC, 'locator': 'kb/registry/tag_mapping.csv#tag=' + r['tag'],
                'confidence': 'B', 'status': '采用', 'extracted_by': '脚本', 'note': note,
                'conflicts_with': []})

# 汇总：DCS 位号需求缩小到什么程度
tot = len(rows)
have_cn = sum(1 for r in rows if r['meaning_cn'])
have_unit = sum(1 for r in rows if r.get('unit_hint'))
have_rto = sum(1 for r in rows if r['rto_var'])
out.append({'id': '', 'subject': 'PLT-FCJ', 'predicate': 'note_text',
            'value': 'DCS 位号三角对账（%d 个位号）：中文含义 %d 个已由训练时序第 2 行给出；'
                     '单位 %d 个可推定（ROM 训练脚本 cfb_variable_meta.py 的语义单位 + 关键词规则）；'
                     '%d 个能与 RTO 变量一一对上（并带 OptValidLower/Upper）。'
                     '因此 Q2 的“名称/含义/单位/量程”需求只剩：仪表量程（4-20mA 对应区间）、'
                     '主蒸汽/其他压力量的表压/绝压口径、以及位号与 DCS 点表地址的原始对应'
                     % (tot, have_cn, have_unit, have_rto),
            'unit': '', 'mode': None, 'source': SRC,
            'locator': 'kb/registry/tag_mapping.csv', 'confidence': 'B', 'status': '采用',
            'extracted_by': '脚本',
            'note': '单位来源：ROM_Model_Builder/scripts/rom_impl/cfb_variable_meta.py（本机，非现场点表）；'
                    '训练表本身没有单位', 'conflicts_with': []})

n = 995001
for c in out:
    c['id'] = 'CLM-%06d' % n
    n += 1
order = ('id', 'subject', 'predicate', 'value', 'unit', 'mode', 'source', 'locator',
         'confidence', 'status', 'extracted_by', 'note', 'conflicts_with')
p = os.path.join(CLM, SRC + '.yaml')
existing = []
if os.path.exists(p):
    d = yaml.safe_load(open(p, encoding='utf-8'))
    existing = [c for c in d.get('claims', []) if str(c.get('id', '')).startswith('CLM-95')]
payload = {'source': SRC, 'claims': [{k: c[k] for k in order} for c in existing + out]}
with open(p, 'w', encoding='utf-8') as f:
    f.write(HEADER)
    yaml.safe_dump(payload, f, allow_unicode=True, sort_keys=False)
print('tag claims', len(out), 'merged into', SRC)
