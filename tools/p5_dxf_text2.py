# -*- coding: utf-8 -*-
"""Extract text from DXF incl. block contents, decode AutoCAD %% codes, write readable dumps."""
import os, json, re
import ezdxf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = os.path.join(ROOT, '_work', 'dwg')
DXF = os.path.join(W, 'dxf')
OUT = os.path.join(W, 'text')
READ = os.path.join(W, 'readable')
os.makedirs(OUT, exist_ok=True)
os.makedirs(READ, exist_ok=True)
mapping = json.load(open(os.path.join(W, 'mapping.json'), encoding='utf-8'))

SPECIAL = {'d': '°', 'D': '°', 'c': 'Ø', 'C': 'Ø', 'p': '±', 'P': '±', '%': '%'}

def decode(s):
    s = str(s).replace(chr(92) + 'P', ' ').replace(chr(92) + 'p', ' ')
    out, i = [], 0
    while i < len(s):
        m = re.match(r'%%([dDcCpP])', s[i:])
        if m:
            out.append(SPECIAL[m.group(1)])
            i += 3
            continue
        m = re.match(r'%%(\d{3})', s[i:])
        if m:
            out.append(chr(int(m.group(1))))
            i += 4
            continue
        if s[i:i+3] in ('%%u', '%%U', '%%o', '%%O'):
            i += 3
            continue
        out.append(s[i])
        i += 1
    return ''.join(out)

def clean(s):
    return ' '.join(decode(s).split())

def collect(msp):
    rows = []
    stack = list(msp)
    guard = 0
    while stack:
        guard += 1
        if guard > 500000:
            break
        e = stack.pop()
        t = e.dxftype()
        if t == 'INSERT':
            try:
                stack.extend(e.virtual_entities())
            except Exception:
                pass
            continue
        txt = None
        if t == 'TEXT':
            txt = e.dxf.text
        elif t == 'MTEXT':
            txt = e.plain_text()
        elif t == 'ATTRIB':
            txt = e.dxf.text
        elif t == 'DIMENSION':
            m = e.dxf.get('text', None)
            if m and m not in ('<>',):
                txt = m
        if txt is None:
            continue
        s = clean(txt)
        if not s:
            continue
        try:
            ins = e.dxf.insert
            x, y = round(float(ins.x), 1), round(float(ins.y), 1)
        except Exception:
            x = y = None
        rows.append({'s': s, 'layer': e.dxf.layer, 'x': x, 'y': y, 't': t})
    return rows

summary = []
for name in sorted(mapping):
    p = os.path.join(DXF, name + '.dxf')
    if not os.path.exists(p):
        continue
    doc = ezdxf.readfile(p)
    rows = collect(doc.modelspace())
    json.dump(rows, open(os.path.join(OUT, name + '.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=0)
    seen, uniq = set(), []
    for r in rows:
        if r['s'] in seen:
            continue
        seen.add(r['s'])
        uniq.append(r)
    uniq.sort(key=lambda r: (-(r['y'] or 0), (r['x'] or 0)))
    with open(os.path.join(READ, name + '.md'), 'w', encoding='utf-8') as f:
        f.write('# ' + mapping[name] + chr(10) + chr(10))
        f.write('- 源：raw/extracted/nested/锅炉系统图/' + mapping[name] + '.dwg（DXF 矢量文本，非 OCR）' + chr(10))
        f.write('- 文本实体：%d（去重后 %d）' % (len(rows), len(uniq)) + chr(10) + chr(10))
        f.write('## 全部文本（按 Y 降序 / X 升序）' + chr(10) + chr(10))
        for r in uniq:
            f.write('- [%s] %s' % (r['layer'], r['s']) + chr(10))
    summary.append((name, mapping[name], len(rows), len(uniq)))

for name, base, n, u in summary:
    print('%s %-28s raw=%4d uniq=%4d' % (name, base, n, u))
