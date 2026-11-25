import zipfile, os, json, io
root = os.getcwd()
outdir = os.path.join(root, 'raw', 'rto')
os.makedirs(outdir, exist_ok=True)
report = []
targets = []
for dirpath, dirnames, filenames in os.walk(os.path.join('热电0821','模型文件')):
    for fn in filenames:
        if fn.lower().endswith('.zip'):
            targets.append(os.path.join(dirpath, fn))
# also controller zips
for dirpath, dirnames, filenames in os.walk('热电0821'):
    if '模型文件' in dirpath: continue
    for fn in filenames:
        if fn.lower().endswith('.zip') and ('实时优化应用工程' in fn or fn.startswith('Model_')):
            targets.append(os.path.join(dirpath, fn))
report.append('# targets: %d' % len(targets))
for p in targets:
    tag = os.path.basename(os.path.dirname(p)) + '__' + os.path.basename(p).replace('.zip','')
    try:
        with zipfile.ZipFile(p) as z:
            names = []
            for i in z.infolist():
                try: n = i.filename.encode('cp437').decode('gbk')
                except Exception: n = i.filename
                names.append(n)
            dest = os.path.join(outdir, tag)
            os.makedirs(dest, exist_ok=True)
            z.extractall(dest)
            report.append('\n## %s  (%d entries)' % (tag, len(names)))
            report.append('   src: ' + p)
            for n in names:
                if n.endswith('/'): continue
                report.append('   - ' + n)
    except Exception as e:
        report.append('\n## %s ERROR %s' % (tag, e))
with open(os.path.join(root,'_work','inventory','rto_extract.md'),'w',encoding='utf-8') as f:
    f.write('\n'.join(report))
print('targets', len(targets))
