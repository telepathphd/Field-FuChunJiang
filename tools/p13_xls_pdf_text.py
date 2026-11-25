# -*- coding: utf-8 -*-
"""P13 把 XLS 计算书 / PDF 说明书抽成 kb/sources/<SRC>/text.md（供检索与断言定位）。"""
import os, json, xlrd, fitz

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.join(ROOT, 'raw', 'extracted', 'model_dev_list', '模型开发清单收集', '智慧电厂收集资料')
reg = json.loads(open(os.path.join(ROOT, 'kb', 'registry', 'sources.yaml'), encoding='utf-8').read().split('\n', 2)[2])
by_id = {s['id']: s for s in reg['sources']}

def dump_xls(sid, keep_rows=None):
    s = by_id[sid]
    p = os.path.join(ROOT, s['path'])
    wb = xlrd.open_workbook(p)
    out = []
    for sh in wb.sheets():
        out.append('## SHEET %s（%d 行 × %d 列）' % (sh.name, sh.nrows, sh.ncols))
        out.append('')
        for r in range(sh.nrows):
            vals = [str(sh.cell_value(r, c)).strip() for c in range(sh.ncols)]
            if any(vals):
                out.append('| %d | %s |' % (r, ' | '.join(vals)))
    header = ('# %s\n\n> 来源 %s：%s\n> SHA256 %s（%d B）\n> 转换：xlrd 直读 .XLS 单元格（非 OCR）；行号为原表行号。\n\n'
              % (os.path.basename(s['path']), sid, s['path'], s['sha256'], s['bytes']))
    dst = os.path.join(ROOT, 'kb', 'sources', sid, 'text.md')
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    open(dst, 'w', encoding='utf-8').write(header + '\n'.join(out))
    print(sid, 'xls rows', len(out))

def dump_pdf(sid):
    s = by_id[sid]
    p = os.path.join(ROOT, s['path'])
    d = fitz.open(p)
    out = []
    for i, pg in enumerate(d, 1):
        t = pg.get_text().strip()
        out.append('## 第 %d 页' % i)
        out.append('')
        out.append(t if t else '（本页无文本层）')
    header = ('# %s\n\n> 来源 %s：%s\n> SHA256 %s（%d B）\n> 转换：PyMuPDF 抽 PDF 文本层（%d 页，非 OCR）。\n\n'
              % (os.path.basename(s['path']), sid, s['path'], s['sha256'], s['bytes'], len(d)))
    dst = os.path.join(ROOT, 'kb', 'sources', sid, 'text.md')
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    open(dst, 'w', encoding='utf-8').write(header + '\n'.join(out))
    print(sid, 'pdf pages', len(d))

dump_xls('SRC-068')
dump_pdf('SRC-072')
