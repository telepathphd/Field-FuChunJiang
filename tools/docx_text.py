# -*- coding: utf-8 -*-
import os, docx, json
from docx.document import Document as Doc
from docx.table import Table
from docx.text.paragraph import Paragraph

SRC = 'raw/extracted/model_dev_list'
OUT = 'raw/extracted/text'
os.makedirs(OUT, exist_ok=True)

def iter_block_items(parent):
    body = parent.element.body
    for child in body.iterchildren():
        if child.tag.endswith('}p'):
            yield Paragraph(child, parent)
        elif child.tag.endswith('}tbl'):
            yield Table(child, parent)

def dump(path):
    d = docx.Document(path)
    L = []
    for blk in iter_block_items(d):
        if isinstance(blk, Paragraph):
            t = blk.text.strip()
            if t:
                L.append(t)
        else:
            rows = []
            for r in blk.rows:
                cells = []
                for c in r.cells:
                    cells.append(c.text.replace('\n', ' ').strip())
                rows.append(' | '.join(cells))
            if rows:
                L.append('')
                L.append('\n'.join(rows))
                L.append('')
    return '\n'.join(L)

info = []
for dp, dn, fn in os.walk(SRC):
    for f in sorted(fn):
        if not f.lower().endswith('.docx'):
            continue
        p = os.path.join(dp, f)
        try:
            txt = dump(p)
        except Exception as e:
            info.append({'file': f, 'error': str(e)})
            continue
        outp = os.path.join(OUT, f[:-5] + '.md')
        with open(outp, 'w', encoding='utf-8') as g:
            g.write(txt)
        info.append({'file': f, 'chars': len(txt), 'lines': txt.count('\n') + 1, 'out': outp})
print(json.dumps(info, ensure_ascii=False, indent=1))
