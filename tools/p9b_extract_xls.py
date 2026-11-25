# -*- coding: utf-8 -*-
import os, zipfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Z = os.path.join(ROOT, 'raw', 'extracted', 'nested', '江苏富春江图纸-工艺.zip')
OUT = os.path.join(ROOT, 'raw', 'extracted', 'nested', '脱硝工艺图纸')
with zipfile.ZipFile(Z) as z:
    for i in z.infolist():
        try:
            n = i.filename.encode('cp437').decode('gbk')
        except Exception:
            n = i.filename
        if n.lower().endswith('.xls'):
            open(os.path.join(OUT, os.path.basename(n)), 'wb').write(z.read(i))
            print('copied', os.path.basename(n))
