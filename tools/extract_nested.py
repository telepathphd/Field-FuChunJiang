import zipfile, os
root = os.getcwd()
nested_dir = os.path.join(root,'raw','extracted','nested')
os.makedirs(nested_dir, exist_ok=True)
want = ('10.21 运行参数.zip','2#炉.zip','3#炉参数.zip','锅炉系统图.zip','江苏富春江图纸-工艺.zip')
L=[]
with zipfile.ZipFile('模型开发清单收集2.zip') as z:
    for i in z.infolist():
        try: name = i.filename.encode('cp437').decode('gbk')
        except Exception: name = i.filename
        if i.is_dir(): continue
        base = os.path.basename(name)
        if base in want:
            out = os.path.join(nested_dir, base)
            with z.open(i) as f, open(out,'wb') as g: g.write(f.read())
            L.append('extracted nested: ' + base)
            try:
                with zipfile.ZipFile(out) as nz:
                    for j in nz.infolist():
                        try: nn = j.filename.encode('cp437').decode('gbk')
                        except Exception: nn = j.filename
                        L.append('   - %s (%d KB)' % (nn, j.file_size//1024))
            except Exception as e:
                L.append('   nested read err ' + str(e))
print('\n'.join(L))
