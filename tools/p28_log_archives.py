# -*- coding: utf-8 -*-
import os, json, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
reg = json.loads(open(os.path.join(ROOT, 'kb', 'registry', 'sources.yaml'), encoding='utf-8').read().split('\n', 2)[2])
IDS = ['SRC-005', 'SRC-009', 'SRC-013', 'SRC-014', 'SRC-015', 'SRC-016', 'SRC-017', 'SRC-018']
out = []
tot_all = 0
for s in reg['sources']:
    if s['id'] not in IDS:
        continue
    p = os.path.join(ROOT, s['path'])
    tot = cnt = 0
    apps = {}
    try:
        with zipfile.ZipFile(p) as z:
            for i in z.infolist():
                if i.is_dir():
                    continue
                try:
                    n = i.filename.encode('cp437').decode('gbk')
                except Exception:
                    n = i.filename
                if not n.lower().endswith('.log'):
                    continue
                cnt += 1
                tot += i.file_size
                parts = n.replace(chr(92), '/').split('/')
                key = '/'.join(parts[:-2]) if len(parts) >= 3 else n
                apps.setdefault(key, [0, 0])
                apps[key][0] += 1
                apps[key][1] += i.file_size
    except Exception as e:
        out.append('%s ERR %s' % (s['id'], e))
        continue
    tot_all += tot
    out.append('%s %-28s zip=%7.1f MB  logs=%3d  raw=%8.1f MB' % (
        s['id'], os.path.basename(s['path']), s['bytes']/1e6, cnt, tot/1e6))
    for k, (c, b) in sorted(apps.items()):
        out.append('      %-42s %3d files %8.1f MB' % (k, c, b/1e6))
out.append('TOTAL new log bytes: %.1f MB' % (tot_all/1e6))
open(os.path.join(ROOT, '_work', 'log_archives.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('ok')
