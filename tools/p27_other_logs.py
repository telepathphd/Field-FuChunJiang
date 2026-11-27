# -*- coding: utf-8 -*-
"""P27 盘点还有哪些“日志类”文件没转：按扩展名统计 + 列出非 rto_ 的日志。"""
import os, json, collections, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
reg = json.loads(open(os.path.join(ROOT, 'kb', 'registry', 'sources.yaml'), encoding='utf-8').read().split('\n', 2)[2])
out = []
ext = collections.Counter()
big = []
logs = []
for s in reg['sources']:
    p = os.path.join(ROOT, s['path'])
    if os.path.isdir(p):
        for fn in os.listdir(p):
            fp = os.path.join(p, fn)
            if os.path.isfile(fp):
                e = os.path.splitext(fn)[1].lower()
                ext[e] += 1
                if e in ('.log', '.txt', '.out', '.json', '.xml') and not fn.startswith('rto_'):
                    logs.append((s['id'], s['path'], fn, os.path.getsize(fp)))
    elif os.path.isfile(p):
        e = os.path.splitext(p)[1].lower()
        if e in ('.log', '.txt', '.out'):
            logs.append((s['id'], s['path'], os.path.basename(p), os.path.getsize(p)))
out.append('EXT: ' + json.dumps(dict(ext.most_common(20)), ensure_ascii=False))
out.append('')
out.append('非 rto_ 日志类文件 (%d):' % len(logs))
for sid, path, fn, sz in sorted(logs, key=lambda x: -x[3])[:40]:
    out.append('  %-8s %9.1f KB  %s  (%s)' % (sid, sz/1024, fn, path.replace('热电0821', '')[:60]))

# 嵌套 zip 里有没有日志
zips = [s for s in reg['sources'] if s['kind'] == 'archive']
out.append('')
out.append('归档内可能含日志的包:')
for s in zips:
    p = os.path.join(ROOT, s['path'])
    if not p.lower().endswith('.zip'):
        continue
    try:
        with zipfile.ZipFile(p) as z:
            names = []
            for i in z.infolist():
                if i.is_dir():
                    continue
                try:
                    n = i.filename.encode('cp437').decode('gbk')
                except Exception:
                    n = i.filename
                e = os.path.splitext(n)[1].lower()
                if e in ('.log', '.txt') or '日志' in n:
                    names.append((n, i.file_size))
            if names:
                out.append('  %s %s (%d)' % (s['id'], os.path.basename(s['path']), len(names)))
                for n, sz in names[:6]:
                    out.append('      %8.1f KB  %s' % (sz/1024, n))
    except Exception as ex:
        out.append('  %s ERR %s' % (s['id'], ex))
open(os.path.join(ROOT, '_work', 'other_logs.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('ok', len(logs), 'logs')
