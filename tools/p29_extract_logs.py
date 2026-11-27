# -*- coding: utf-8 -*-
"""P29 解出未入库的日志归档（SRC-005/009/013~018）到 raw/extracted/logs_extra/，保留内部目录结构。"""
import os, json, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
reg = json.loads(open(os.path.join(ROOT, 'kb', 'registry', 'sources.yaml'), encoding='utf-8').read().split('\n', 2)[2])
IDS = ['SRC-005', 'SRC-009', 'SRC-013', 'SRC-014', 'SRC-015', 'SRC-016', 'SRC-017', 'SRC-018']
OUT = os.path.join(ROOT, 'raw', 'extracted', 'logs_extra')
os.makedirs(OUT, exist_ok=True)

def gbk(i):
    try:
        return i.filename.encode('cp437').decode('gbk')
    except Exception:
        return i.filename

total = 0
for s in reg['sources']:
    if s['id'] not in IDS:
        continue
    p = os.path.join(ROOT, s['path'])
    stem = os.path.splitext(os.path.basename(s['path']))[0]
    n = 0
    with zipfile.ZipFile(p) as z:
        for i in z.infolist():
            if i.is_dir():
                continue
            name = gbk(i).replace('\\', '/')
            if not name.lower().endswith('.log'):
                continue
            dst = os.path.join(OUT, stem, name)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            if os.path.exists(dst) and os.path.getsize(dst) == i.file_size:
                n += 1
                continue
            with z.open(i) as f, open(dst, 'wb') as g:
                while True:
                    b = f.read(1 << 22)
                    if not b:
                        break
                    g.write(b)
            n += 1
    print('%s %-28s %3d files' % (s['id'], stem, n), flush=True)
    total += n
print('extracted', total)
