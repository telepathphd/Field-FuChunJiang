# -*- coding: utf-8 -*-
import csv, json, os, collections
ROOT='.'
src=json.loads(open('kb/registry/sources.yaml',encoding='utf-8').read().split('\n',2)[2])['sources']
by=collections.Counter(); bytes_=collections.Counter()
for s in src:
    k=s['kind']; by[k]+=1; bytes_[k]+=s['bytes']
# checklist stats
rows=list(csv.DictReader(open('kb/registry/collection_checklist.csv',encoding='utf-8-sig')))
req=[r for r in rows if r['required']=='是']
none_cnt=0
for r in rows:
    st=(r['status_3'] or '')+' '+(r['status_12'] or '')
    if '无' == st.strip() or (('无' in st) and len(st.strip())<=3):
        none_cnt+=1
# log dirs size
logsz=sum(s['bytes'] for s in src if s['kind']=='logdir')
logfiles=sum((s.get('files') or 0) for s in src if s['kind']=='logdir')
zipn=sum(1 for s in src if s['kind']=='archive')
print(json.dumps({'sources':len(src),'by_kind':dict(by),'bytes_mb':{k:round(v/1048576,1) for k,v in bytes_.items()},
 'total_gb':round(sum(s['bytes'] for s in src)/1073741824,2),
 'checklist_items':len(rows),'required':len(req),'items_absent':none_cnt,
 'log_dirs':by['logdir'],'log_files':logfiles,'log_gb':round(logsz/1073741824,2)},ensure_ascii=False))
