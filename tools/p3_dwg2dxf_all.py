# -*- coding: utf-8 -*-
"""Convert all 109J/81J96 DWGs to DXF with ASCII staging paths (accoreconsole
cannot open non-ASCII paths). Writes _work/dwg/dxf/<ascii>.dxf + mapping.json."""
import subprocess, os, glob, json, shutil, time, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'raw', 'extracted', 'nested', '锅炉系统图')
W = os.path.join(ROOT, '_work', 'dwg')
DXF = os.path.join(W, 'dxf')
STG = os.path.join(W, 'in')
ACC = 'E:/Program Files/AutoCAD 2026/accoreconsole.exe'
for d in (DXF, STG):
    os.makedirs(d, exist_ok=True)

MAP = os.path.join(W, 'mapping.json')
mapping = json.load(open(MAP, encoding='utf-8')) if os.path.exists(MAP) else {}

files = sorted(glob.glob(os.path.join(SRC, '*.dwg')))
for idx, f in enumerate(files, 1):
    base = os.path.splitext(os.path.basename(f))[0]
    ascii_name = 'dw%02d' % idx
    mapping[ascii_name] = base
    dwg = os.path.join(STG, ascii_name + '.dwg')
    dxf = os.path.join(DXF, ascii_name + '.dxf')
    if not (os.path.exists(dxf) and os.path.getsize(dxf) > 1000):
        shutil.copyfile(f, dwg)
        scr = os.path.join(W, ascii_name + '.scr')
        with open(scr, 'w', encoding='ascii') as s:
            s.write('FILEDIA\n0\nDXFOUT\n' + dxf.replace('\\', '/') + '\n16\nQUIT\nY\n')
        log = open(os.path.join(W, ascii_name + '.log'), 'wb')
        t0 = time.time()
        p = subprocess.run([ACC, '/i', dwg, '/s', scr], stdout=log,
                           stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, timeout=1800)
        log.close()
        dt = round(time.time() - t0, 1)
    else:
        dt = 0
    ok = os.path.exists(dxf) and os.path.getsize(dxf) > 1000
    print('%s %-32s %-6s %10d %5ss' % (ascii_name, base, 'ok' if ok else 'FAIL',
          os.path.getsize(dxf) if ok else 0, dt), flush=True)

json.dump(mapping, open(MAP, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('mapping written', len(mapping))
