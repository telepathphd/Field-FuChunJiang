# -*- coding: utf-8 -*-
"""P30 定向搜索：找 汇总运行数据.zip / ROM_Model_Builder / 热电8月前 / 训练时序_20251209。"""
import os, time, json

ROOTS = ['C:/Users/zhang', 'D:/', 'E:/']
SKIP = {'Windows', 'Program Files', 'Program Files (x86)', 'ProgramData', 'AppData',
        'node_modules', '.git', '$Recycle.Bin', 'System Volume Information', 'Windows.old',
        'AppData\Local\Temp', 'Temp', 'tmp', 'OneDriveTemp'}
NEEDLES = ['汇总运行数据', 'ROM_Model_Builder', '热电8月前', '训练时序_20251209']
found = []
t0 = time.time()
for root in ROOTS:
    if not os.path.isdir(root):
        continue
    for dirpath, dirnames, filenames in os.walk(root):
        if time.time() - t0 > 240:
            dirnames[:] = []
            break
        dirnames[:] = [d for d in dirnames if d not in SKIP and not d.startswith('$')]
        base = os.path.basename(dirpath)
        for n in NEEDLES:
            if n in base:
                found.append(('DIR', os.path.join(dirpath, ''), None))
        for fn in filenames:
            for n in NEEDLES:
                if n in fn:
                    try:
                        sz = os.path.getsize(os.path.join(dirpath, fn))
                    except Exception:
                        sz = -1
                    found.append(('FILE', os.path.join(dirpath, fn), sz))
seen = set()
out = []
for kind, p, sz in found:
    if p in seen:
        continue
    seen.add(p)
    out.append('%s\t%s\t%s' % (kind, sz if sz is not None else '', p))
open(os.path.join('_work', 'search_found.tsv'), 'w', encoding='utf-8').write('\n'.join(out))
print('hits', len(out), 'elapsed %.0fs' % (time.time() - t0))
