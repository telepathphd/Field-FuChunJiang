# -*- coding: utf-8 -*-
"""P33 精确探两个 xlsx：解析 sharedStrings 取表头，读前 3 行数据看时间列与采样间隔。"""
import os, zipfile, warnings, io
warnings.filterwarnings('ignore')
import openpyxl

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ZP = os.path.join(ROOT, '热电8月前/训练时序_20251209/汇总运行数据.zip')
TMP = os.path.join(ROOT, '_work', 'train_xlsx')
os.makedirs(TMP, exist_ok=True)

def gbk(i):
    try:
        return i.filename.encode('cp437').decode('gbk')
    except Exception:
        return i.filename

want = ['B02+B03/B02R1', 'B01+B03/B01R1']
lines = []
with zipfile.ZipFile(ZP) as z:
    for i in z.infolist():
        if i.is_dir() or not i.filename.lower().endswith('.xlsx'):
            continue
        n = gbk(i)
        if not any(w in n for w in want):
            continue
        dst = os.path.join(TMP, os.path.basename(n))
        if not os.path.exists(dst) or os.path.getsize(dst) != i.file_size:
            with z.open(i) as f, open(dst, 'wb') as g:
                while True:
                    b = f.read(1 << 22)
                    if not b:
                        break
                    g.write(b)
        wb = openpyxl.load_workbook(dst, read_only=True, data_only=True)
        ws = wb[wb.sheetnames[0]]
        lines.append('=== %s  sheets=%s dims=%s x %s' % (n, wb.sheetnames, ws.max_row, ws.max_column))
        it = ws.iter_rows(min_row=1, max_row=4, values_only=True)
        for k, row in enumerate(it):
            vals = [str(v)[:14] if v is not None else '' for v in row]
            lines.append('  row%d(%d): %s' % (k + 1, len(row), ' | '.join(vals)))
        wb.close()
open(os.path.join(ROOT, '_work', 'train_probe2.txt'), 'w', encoding='utf-8').write('\n'.join(lines))
print('ok', len(lines))
