# -*- coding: utf-8 -*-
"""P31 校验 汇总运行数据.zip 三份是否同一份 + 列出成员。"""
import os, hashlib, zipfile, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATHS = [
    '热电8月前/训练时序_20251209/汇总运行数据.zip',
    r'C:/Users/zhang/Downloads/汇总运行数据.zip',
    r'C:/Users/zhang/Documents/Demo/ROM_Model_Builder/data/汇总运行数据.zip',
]
out = []
for p in PATHS:
    fp = p if os.path.isabs(p) else os.path.join(ROOT, p)
    h = hashlib.sha256()
    with open(fp, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    st = os.stat(fp)
    out.append('%s  %d B  %s  sha256=%s' % (fp, st.st_size, __import__('datetime').datetime.fromtimestamp(st.st_mtime).strftime('%Y-%m-%d %H:%M'), h.hexdigest()))

zp = os.path.join(ROOT, '热电8月前/训练时序_20251209/汇总运行数据.zip')
out.append('')
out.append('ZIP MEMBERS:')
with zipfile.ZipFile(zp) as z:
    tot = 0
    for i in z.infolist():
        if i.is_dir():
            continue
        try:
            n = i.filename.encode('cp437').decode('gbk')
        except Exception:
            n = i.filename
        tot += i.file_size
        out.append('  %10.2f MB  %s' % (i.file_size / 1e6, n))
    out.append('  members=%d total=%.1f MB' % (len([x for x in z.infolist() if not x.is_dir()]), tot / 1e6))
open(os.path.join(ROOT, '_work', 'zip_probe.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('ok')
