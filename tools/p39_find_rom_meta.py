# -*- coding: utf-8 -*-
import os, re, json
ROOT = r'C:/Users/zhang/Documents/Demo/ROM_Model_Builder'
hits = []
for dp, dn, fn in os.walk(ROOT):
    if any(x in dp for x in ('.git', 'node_modules', '__pycache__', 'dist', 'release')):
        continue
    for f in fn:
        if 'variable_meta' in f or f == 'cfb_variable_meta.py':
            hits.append(os.path.join(dp, f))
print('hits', hits)
out = []
for p in hits[:2]:
    out.append('=== ' + p)
    out.append(open(p, encoding='utf-8', errors='replace').read()[:4000])
open(os.path.join('E:/FieldProject/FuChunJiang_ReDian', '_work', 'rom_meta.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('ok')
