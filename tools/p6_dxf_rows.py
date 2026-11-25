# -*- coding: utf-8 -*-
"""Dump DXF text as position-ordered rows (y desc, x asc) for table reconstruction."""
import os, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = os.path.join(ROOT, '_work', 'dwg')
TXT = os.path.join(W, 'text')
OUT = os.path.join(W, 'rows')
os.makedirs(OUT, exist_ok=True)
mapping = json.load(open(os.path.join(W, 'mapping.json'), encoding='utf-8'))
for name in sorted(mapping):
    p = os.path.join(TXT, name + '.json')
    if not os.path.exists(p):
        continue
    rows = json.load(open(p, encoding='utf-8'))
    rows = [r for r in rows if r.get('x') is not None]
    rows.sort(key=lambda r: (-r['y'], r['x']))
    with open(os.path.join(OUT, name + '.tsv'), 'w', encoding='utf-8') as f:
        f.write('y\tx\tlayer\ttext\n')
        for r in rows:
            f.write('%g\t%g\t%s\t%s\n' % (r['y'], r['x'], r['layer'], r['s']))
    print(name, mapping[name], len(rows))
