import csv, collections
rows = list(csv.DictReader(open('kb/registry/tags.csv', encoding='utf-8-sig')))
b2 = set(); b3 = set()
per = collections.Counter()
for r in rows:
    dss = [d.strip() for d in r['datasets'].split('|') if d.strip()]
    for d in dss:
        per[d]+=1
        (b2 if d.startswith('B2') else b3).add(r['tag'])
print('tags', len(rows), 'B2union', len(b2), 'B3union', len(b3))
print(dict(per))
