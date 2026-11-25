import zipfile, os, json
root = os.getcwd()
L=[]
dst = os.path.join(root,'raw','extracted','model_dev_list')
os.makedirs(dst, exist_ok=True)
exts = ('.doc','.docx','.xls','.xlsx','.pdf','.csv','.txt','.ppt','.pptx')
big = '模型开发清单收集2.zip'
n=0
with zipfile.ZipFile(big) as z:
    for i in z.infolist():
        try: name = i.filename.encode('cp437').decode('gbk')
        except Exception: name = i.filename
        if i.is_dir(): continue
        if not name.lower().endswith(exts): continue
        out = os.path.join(dst, name.replace('/', os.sep))
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with z.open(i) as f, open(out,'wb') as g:
            g.write(f.read())
        n+=1
L.append('extracted %d doc/xls/pdf files to raw/extracted/model_dev_list' % n)
# nested param zips
for zp in ['热电0821/模型文件/../9.20模型01.zip']:
    pass
import glob
for cand in glob.glob(os.path.join(dst,'**','*.zip'), recursive=True):
    L.append('ZIP ' + cand)
for cand in ['模型开发清单收集2.zip']:
    pass
print('\n'.join(L))
