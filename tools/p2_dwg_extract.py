# -*- coding: utf-8 -*-
"""Extract DWG drawings from nested zip (GBK names) into raw/extracted/nested/锅炉系统图/."""
import os, zipfile, hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'raw', 'extracted', 'nested', '锅炉系统图.zip')
OUT = os.path.join(ROOT, 'raw', 'extracted', 'nested', '锅炉系统图')
os.makedirs(OUT, exist_ok=True)

def gbk(i):
    try:
        return i.filename.encode('cp437').decode('gbk')
    except Exception:
        return i.filename

rows = []
with zipfile.ZipFile(SRC) as z:
    for i in z.infolist():
        if i.is_dir():
            continue
        name = gbk(i)
        base = os.path.basename(name)
        dst = os.path.join(OUT, base)
        data = z.read(i)
        with open(dst, 'wb') as f:
            f.write(data)
        head = data[:6].decode('latin-1')
        rows.append((base, len(data), head, hashlib.sha256(data).hexdigest()[:16]))

print('%-45s %10s %6s %s' % ('file', 'bytes', 'ver', 'sha256[:16]'))
for b, n, h, s in rows:
    print('%-45s %10d %6s %s' % (b, n, h, s))
print('total', len(rows))
