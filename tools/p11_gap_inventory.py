# -*- coding: utf-8 -*-
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
reg = json.loads(open(os.path.join(ROOT, 'kb', 'registry', 'sources.yaml'), encoding='utf-8').read().split('\n', 2)[2])
clm_dir = os.path.join(ROOT, 'kb', 'ontology', 'claims')
have_claims = {f[:-5] for f in os.listdir(clm_dir) if f.endswith('.yaml')}
rows = []
for s in reg['sources']:
    sid = s['id']
    txt = os.path.exists(os.path.join(ROOT, 'kb', 'sources', sid, 'text.md'))
    rows.append((sid, s['kind'], 'T' if txt else '-', 'C' if sid in have_claims else '-', s['path']))
out = ['id\tkind\ttext\tclaim\tpath']
for r in rows:
    out.append('\t'.join(str(x) for x in r))
open(os.path.join(ROOT, '_work', 'gap_inventory.tsv'), 'w', encoding='utf-8').write('\n'.join(out))
# 只看没转写的非归档类
miss = [r for r in rows if r[2] == '-' and r[1] in ('document', 'sheet', 'dataset', 'screenshot', 'transcription')]
print('total', len(rows), 'missing text', len(miss))
for r in miss:
    print(r[0], r[1], r[4].replace('raw/extracted/model_dev_list/模型开发清单收集/', ''))
