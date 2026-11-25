import json, os, yaml, collections
c = collections.Counter()
for fn in os.listdir('kb/ontology/entities'):
    e = yaml.safe_load(open(os.path.join('kb/ontology/entities', fn), encoding='utf-8'))
    c[e['kind']] += 1
print(json.dumps(dict(c), ensure_ascii=False))
print('total', sum(c.values()))
print('claims files', len(os.listdir('kb/ontology/claims')))
