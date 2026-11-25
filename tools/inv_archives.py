import zipfile, os, sys, json, hashlib
root = os.getcwd()
out = os.path.join(root, '_work', 'inventory', 'zips')
os.makedirs(out, exist_ok=True)
summary = []
for dirpath, dirnames, filenames in os.walk('热电0821'):
    for fn in filenames:
        if fn.lower().endswith('.zip'):
            p = os.path.join(dirpath, fn)
            try:
                with zipfile.ZipFile(p) as z:
                    infos = z.infolist()
                    names = []
                    for i in infos:
                        try:
                            n = i.filename.encode('cp437').decode('gbk')
                        except Exception:
                            n = i.filename
                        names.append(n)
                    safe = fn.encode('utf-8').hex()[:16]
                    with open(os.path.join(out, safe + '.txt'), 'w', encoding='utf-8') as f:
                        f.write('ARCHIVE: ' + p + '\n')
                        f.write('ENTRIES: %d  BYTES: %d\n' % (len(infos), os.path.getsize(p)))
                        for n in names:
                            f.write(n + '\n')
                    summary.append({'zip': p, 'entries': len(infos), 'bytes': os.path.getsize(p), 'sample': names[:12]})
            except Exception as e:
                summary.append({'zip': p, 'error': str(e)})
# big zip at root
p = '模型开发清单收集2.zip'
if os.path.exists(p):
    with zipfile.ZipFile(p) as z:
        infos = z.infolist()
        names = []
        for i in infos:
            try:
                n = i.filename.encode('cp437').decode('gbk')
            except Exception:
                n = i.filename
            names.append(n)
        with open(os.path.join(out, '00big.txt'), 'w', encoding='utf-8') as f:
            f.write('ARCHIVE: ' + p + '\nENTRIES: %d\n' % len(infos))
            for n in names:
                f.write(n + '\n')
        summary.append({'zip': p, 'entries': len(infos), 'bytes': os.path.getsize(p), 'sample': names[:20]})
with open(os.path.join(root, '_work', 'inventory', 'zip_summary.json'), 'w', encoding='utf-8') as f:
    json.dump(summary, f, ensure_ascii=False, indent=1)
print(json.dumps(summary, ensure_ascii=False, indent=1)[:6000])
