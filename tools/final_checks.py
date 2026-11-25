import csv, os, re
rows = list(csv.DictReader(open('kb/registry/rto_apps.csv', encoding='utf-8-sig')))
tot = sum(int(r['variant_count']) for r in rows)
print('app objects', len(rows), 'variant exports', tot)
# link check in INDEX
txt = open('kb/INDEX.md', encoding='utf-8').read()
bad = []
for m in re.finditer(r'\]\(([^)]+\.md)\)', txt):
    p = os.path.join('kb', m.group(1))
    if not os.path.exists(p):
        bad.append(m.group(1))
print('index links bad', len(bad), bad[:5])
# page internal links
bad2 = 0
for fn in os.listdir('kb/pages'):
    t = open(os.path.join('kb/pages', fn), encoding='utf-8').read()
    for m in re.finditer(r'\]\(([^)]+\.md)\)', t):
        if not os.path.exists(os.path.join('kb/pages', m.group(1))):
            bad2 += 1
print('page links bad', bad2)
print('kb files', sum(len(f) for _,_,f in os.walk('kb')))
print('docs', sorted(os.listdir('docs/plan')))
