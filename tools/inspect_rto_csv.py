import os, csv, json, io, sys
root = os.getcwd()
base = os.path.join(root,'raw','rto','0203CFBP__实时优化应用工程20260920102145709')
lines = []
def rd(p):
    for enc in ('utf-8-sig','gbk','utf-16'):
        try:
            with open(p, encoding=enc) as f:
                return f.read(), enc
        except Exception: pass
    return None, None
for fn in sorted(os.listdir(base)):
    if not fn.endswith('.csv'): continue
    p = os.path.join(base, fn)
    txt, enc = rd(p)
    if txt is None:
        lines.append('## %s UNREADABLE' % fn); continue
    rows = list(csv.reader(io.StringIO(txt)))
    lines.append('\n## %s  enc=%s rows=%d cols=%d' % (fn, enc, len(rows), len(rows[0]) if rows else 0))
    if rows:
        lines.append('HEADER: ' + ' | '.join(rows[0]))
        for r in rows[1:4]:
            lines.append('ROW: ' + ' | '.join(x[:60] for x in r))
mi = os.path.join(base,'off_model_basic_info.csv')
with open(os.path.join(root,'_work','inventory','rto_csv_report.md'),'w',encoding='utf-8') as f:
    f.write('\n'.join(lines))
print('done')
