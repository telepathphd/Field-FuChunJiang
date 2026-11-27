# -*- coding: utf-8 -*-
"""P32b 训练时序快速探测：直接扫 xl/worksheets/sheet1.xml，取 dimension、首 2 行、末行（不逐行过 openpyxl）。"""
import os, re, zipfile, datetime, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ZP = os.path.join(ROOT, '热电8月前/训练时序_20251209/汇总运行数据.zip')
lines = []

def gbk(i):
    try:
        return i.filename.encode('cp437').decode('gbk')
    except Exception:
        return i.filename

base = os.path.join(ROOT, '热电8月前')
lines.append('=== 热电8月前 目录 ===')
for dp, dn, fn in os.walk(base):
    rel = os.path.relpath(dp, base)
    if fn:
        for f in fn:
            lines.append('   %10.2f MB  %s' % (os.path.getsize(os.path.join(dp, f))/1e6, os.path.join(rel, f)))
    elif rel != '.':
        lines.append('DIR ' + rel)

DIM = re.compile(rb'<dimension ref="([A-Z]+)(\d+):([A-Z]+)(\d+)"')
ROW = re.compile(rb'<row[^>]*r="(\d+)"')
CELL = re.compile(rb'<c r="([A-Z]+)(\d+)"([^>]*)>(?:<v>([^<]*)</v>)?')

def colidx(letters):
    n = 0
    for ch in letters.decode():
        n = n * 26 + (ord(ch) - 64)
    return n

def serial_to_dt(v):
    try:
        f = float(v)
    except Exception:
        return None
    if 20000 < f < 80000:
        return (datetime.datetime(1899, 12, 30) + datetime.timedelta(days=f)).strftime('%Y-%m-%d %H:%M:%S')
    return None

lines.append('')
lines.append('=== XLSX（sheet1 XML 直扫） ===')
with zipfile.ZipFile(ZP) as z:
    for i in z.infolist():
        if i.is_dir() or not i.filename.lower().endswith('.xlsx'):
            continue
        name = gbk(i)
        with z.open(i) as f:
            data = f.read()
        # 找到 sheet1.xml
        with zipfile.ZipFile(__import__('io').BytesIO(data)) as x:
            sheets = [n for n in x.namelist() if n.startswith('xl/worksheets/sheet')]
            if not sheets:
                lines.append('%s 无 sheet' % name)
                continue
            xml = x.read(sorted(sheets)[0])
            dim = DIM.search(xml[:4000])
            rows = ROW.findall(xml)
            maxrow = max(int(r) for r in rows) if rows else 0
            first_rows = []
            for m in list(re.finditer(rb'<row[^>]*>(.*?)</row>', xml, re.S))[:2]:
                cells = [(colidx(a), serial_to_dt(v) or (v.decode('utf-8', 'replace') if v else ''))
                         for a, _r, _attr, v in CELL.findall(m.group(1))]
                first_rows.append(cells[:5])
            last = None
            for m in list(re.finditer(rb'<row[^>]*>(.*?)</row>', xml, re.S))[-1:]:
                cells = [(colidx(a), serial_to_dt(v) or (v.decode('utf-8', 'replace') if v else ''))
                         for a, _r, _attr, v in CELL.findall(m.group(1))]
                last = cells[:5]
            cols = colidx(dim.group(3)) if dim else 0
            lines.append('%s' % name)
            lines.append('   dimension=%s  行数=%d  列数=%d' % (dim.group(0).decode() if dim else '?', maxrow, cols))
            lines.append('   首行前5= %s' % (first_rows[0] if first_rows else '?',))
            lines.append('   次行前5= %s' % (first_rows[1] if len(first_rows) > 1 else '?',))
            lines.append('   末行前5= %s' % (last,))
open(os.path.join(ROOT, '_work', 'train_probe.txt'), 'w', encoding='utf-8').write('\n'.join(lines))
print('ok', len(lines))
