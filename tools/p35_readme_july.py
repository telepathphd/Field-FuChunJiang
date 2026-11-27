# -*- coding: utf-8 -*-
import os, json, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = []
for rel in ('热电8月前/README.md', '热电8月前/训练时序_20251209/README.md'):
    p = os.path.join(ROOT, rel)
    out.append('=== ' + rel)
    out.append(open(p, encoding='utf-8', errors='replace').read()[:2500])
    out.append('')
# 七月日志首个 push_attributes 的 rto_name 与时间
d = os.path.join(ROOT, '热电8月前', '0730日志')
f0 = sorted(f for f in os.listdir(d) if f.endswith('.log'))[0]
p = os.path.join(d, f0)
TS = re.compile(r'^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}\.\d{3}) \[(\w+)\] \[([^\]]*)\] (.*)$')
out.append('=== 七月日志 %s' % f0)
with open(p, encoding='utf-8', errors='replace') as f:
    lines = []
    for raw in f:
        lines.append(raw.rstrip('\n'))
        if len(lines) > 6:
            lines.pop(0)
        if '"rto_name"' in raw:
            out.extend(lines[-6:])
            break
open(os.path.join(ROOT, '_work', 'readme_and_july.txt'), 'w', encoding='utf-8').write('\n'.join(out))
print('ok')
