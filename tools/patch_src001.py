import yaml, io
p = 'kb/ontology/claims/SRC-001.yaml'
d = yaml.safe_load(open(p, encoding='utf-8'))
target = {'CLM-900003': 'SRC-067', 'CLM-900006': 'SRC-067', 'CLM-900009': 'SRC-070'}
for c in d['claims']:
    if c['id'] in target:
        c['status'] = '弃用'
        c['note'] = ('2026-11-25 现场另存 docx（%s）后已数字化，本条被 CLM-910069 起的铭牌断言取代'
                     % target[c['id']])
with open(p, 'w', encoding='utf-8') as f:
    f.write('# 人工断言：锅炉本体与说明书（来源 SRC-001 = 模型开发清单收集2.zip 内的工程文档）\n')
    f.write('# 2026-11-25：说明书类文档已另存 docx（SRC-063~073），以下待数字化条目改为 弃用。\n')
    yaml.safe_dump(d, f, allow_unicode=True, sort_keys=False)
print('patched', sum(1 for c in d['claims'] if c['status'] == '弃用'))
