import os, csv, io, json, zipfile
root = os.getcwd()
L = []
def readtxt(p, nbytes=None):
    with open(p,'rb') as f:
        b = f.read(nbytes) if nbytes else f.read()
    for enc in ('utf-8-sig','gbk'):
        try: return b.decode(enc), enc
        except Exception: pass
    return b.decode('utf-8','replace'), 'replace'

# 1. variables per project
L.append('# RTO 对象与变量')
base = os.path.join(root,'raw','rto')
for d in sorted(os.listdir(base)):
    p = os.path.join(base, d, 'off_variable_info.csv')
    if not os.path.exists(p): continue
    t,enc = readtxt(p)
    rows = list(csv.reader(io.StringIO(t)))
    names = [r[2] for r in rows[1:] if len(r)>2]
    L.append('- %s (%d vars): %s' % (d, len(names), ', '.join(names)))

# 2. attribute sample with comm points
p = os.path.join(base,'0203CFBP__实时优化应用工程20260920102145709','off_attribute.csv')
t,_ = readtxt(p); rows = list(csv.reader(io.StringIO(t)))
hdr = rows[0]
L.append('\n# off_attribute 头部: ' + ' | '.join(hdr))
# rows where innerCommunicationPoint non-empty
cnt=0
for r in rows[1:]:
    if len(r)>13 and r[13].strip():
        L.append('TAGROW: name=%s standardName=%s innerPoint=%s outPoint=%s type=%s' % (r[3], r[4], r[13], r[15], r[8]))
        cnt+=1
        if cnt>=15: break
L.append('# 有 innerCommunicationPoint 的属性数: %d / %d' % (sum(1 for r in rows[1:] if len(r)>13 and r[13].strip()), len(rows)-1))

# 3. data csv header
p = os.path.join(root,'热电0821','B2 RTO L数据','B2R1L 2026.08.26.14.00.00-2026.09.16.14.00.00.csv')
t,enc = readtxt(p, 3000)
L.append('\n# B2R1L enc=%s head:\n%s' % (enc, t[:1500]))

# 4. log sample
p = os.path.join(root,'热电0821','0203BC日志','2026-09-19','rto_082632.log')
t,enc = readtxt(p, 8000)
L.append('\n# rto log enc=%s head:\n%s' % (enc, t[:3000]))

# 5. xls reader availability
try:
    import xlrd; L.append('\n# xlrd YES ' + xlrd.__version__)
except Exception as e: L.append('\n# xlrd NO ' + str(e))
try:
    import openpyxl; L.append('# openpyxl YES')
except Exception as e: L.append('# openpyxl NO ' + str(e))
with open(os.path.join(root,'_work','inventory','domain_probe.md'),'w',encoding='utf-8') as f:
    f.write('\n'.join(L))
print('ok')
