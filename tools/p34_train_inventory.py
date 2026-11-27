# -*- coding: utf-8 -*-
"""P34 训练时序清单：9 个 xlsx 的组合/位号/行数/起止时间/采样间隔 -> kb/registry/training_series_inventory.csv"""
import os, zipfile, csv, warnings, datetime
warnings.filterwarnings('ignore')
import openpyxl

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, 'kb', 'registry')
ZP = os.path.join(ROOT, '热电8月前/训练时序_20251209/汇总运行数据.zip')
TMP = os.path.join(ROOT, '_work', 'train_xlsx')
os.makedirs(TMP, exist_ok=True)
OUT = os.path.join(REG, 'training_series_inventory.csv')

def gbk(i):
    try:
        return i.filename.encode('cp437').decode('gbk')
    except Exception:
        return i.filename

def parse_ts(s):
    s = str(s).strip()
    for fmt in ('%y/%m/%d %H:%M:%S', '%Y/%m/%d %H:%M:%S', '%Y-%m-%d %H:%M:%S', '%y/%m/%d %H:%M'):
        try:
            return datetime.datetime.strptime(s, fmt)
        except Exception:
            continue
    return None

rows = []
with zipfile.ZipFile(ZP) as z:
    for i in z.infolist():
        if i.is_dir() or not i.filename.lower().endswith('.xlsx'):
            continue
        name = gbk(i)
        dst = os.path.join(TMP, os.path.basename(name))
        if not os.path.exists(dst) or os.path.getsize(dst) != i.file_size:
            with z.open(i) as f, open(dst, 'wb') as g:
                while True:
                    b = f.read(1 << 22)
                    if not b:
                        break
                    g.write(b)
        wb = openpyxl.load_workbook(dst, read_only=True, data_only=True)
        ws = wb[wb.sheetnames[0]]
        nrow, ncol = ws.max_row, ws.max_column
        it = ws.iter_rows(min_row=1, max_row=3, values_only=True)
        tags = [str(v).strip() for v in next(it)]
        cn = [str(v).strip() for v in next(it)]
        first = next(it, ())
        wb.close()
        t0 = parse_ts(first[0]) if first else None
        ndata = nrow - 2
        span_s = None
        t1 = None
        if t0:
            # 以文件名里的区间为准（若有），否则按 20 s 推算
            import re as _re
            m = _re.search(r'(\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2})-(\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2})', name)
            if m:
                t1 = datetime.datetime.strptime(m.group(2), '%Y.%m.%d.%H.%M.%S')
            else:
                t1 = t0 + datetime.timedelta(seconds=20 * (ndata - 1))
            span_s = (t1 - t0).total_seconds()
        combo = name.split('/')[1] if '/' in name else ''
        boiler = os.path.basename(name).split(' ')[0].split('.')[0]
        rows.append({
            'file': name, 'combination': combo, 'boiler_file': boiler,
            'rows': ndata, 'cols': ncol, 'tags': ncol - 1,
            'sampling_s': round(span_s / (ndata - 1), 2) if span_s and ndata > 1 else '',
            'first_ts': t0.strftime('%Y-%m-%d %H:%M:%S') if t0 else '',
            'last_ts': t1.strftime('%Y-%m-%d %H:%M:%S') if t1 else '',
            'span_days': round(span_s / 86400, 2) if span_s else '',
            'tag_list': ' | '.join(t.lstrip('\t') for t in tags[1:]),
            'cn_list': ' | '.join(c for c in cn[1:]),
        })

with open(OUT, 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
for r in rows:
    print('%-58s %s rows=%d cols=%d %s ~ %s (%.1f d, %s s)' % (
        r['file'].replace('汇总运行数据/', ''), r['combination'], r['rows'], r['cols'],
        r['first_ts'][:16], r['last_ts'][:16], r['span_days'] or 0, r['sampling_s']))
