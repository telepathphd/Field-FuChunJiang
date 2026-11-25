# -*- coding: utf-8 -*-
"""P7.1 DWG 图纸转写：把 DXF 矢量文本按图幅整理成 Agent 可读的 md 转写。

链路：DWG(AC1015) -> AutoCAD 2026 accoreconsole/DXFOUT -> DXF -> ezdxf 取 TEXT/MTEXT/ATTRIB
      文本为矢量字符直读（不是 OCR），块内文本递归展开，%%d/%%c/%%p 已还原。
输出：raw/extracted/nested/锅炉系统图/<图纸名>.md（首行是生成标记，重跑覆盖）。
"""
from __future__ import annotations
import json, os, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = os.path.join(ROOT, '_work', 'dwg')
OUTDIR = os.path.join(ROOT, 'raw', 'extracted', 'nested', '锅炉系统图')
HEADER = '<!-- 由 tools/p7_dwg_transcribe.py 生成：数据源为 DWG 的矢量文本（非 OCR），重跑覆盖。 -->'

NOTE = {
    'dw01': '锅炉规范（蒸发量/压力/温度/给水温度/排烟温度/效率/水压试验压力）与设计标准清单。',
    'dw02': '烟气与空气侧系统流程与设计参数（风机风量/阻力/台数、给煤量、排渣量、过剩空气系数、注释 1~6）。',
    'dw03': '钢架柱底基本荷载（轴力/剪力/弯矩）、风作用与地震作用，用于吊装与基础校核，非工艺量。',
    'dw04': '各集箱与管束的热膨胀方向与膨胀量（A~G 向），供设计院布置管道时补偿。',
    'dw05': '床下点火系统与测点：油管路、雾化、点火风量、测量仪表清单（T/Q/P/V 标号）。',
    'dw06': '烟风道接口尺寸与法兰规格、一次/二次风配比、燃油压力与出力、石灰石接入口等接口边界。',
    'dw07': '配风系统：一次风/二次风空预器分段、返料风/松动风/播煤风/送煤风/看火孔风/火检冷却风支路与技术要求。',
    'dw08': '汽水系统：给水-省煤器-锅筒-包墙-低过-一级减温-高过-汇汽集箱；阀门明细、集箱规格、安全阀整定压力、取样与水位计。',
    'dw09': '运转层（+8000）扶梯与管道开孔，仅结构信息。',
    'dw10': '测点布置与测量仪表明细表（39 个测点：序号/名称/数量/介质/测量范围/备注）。',
    'dw11': '人孔门/防爆门/测试孔位置与规格（含炉膛测试套管 36 点）。',
}

def load_mapping():
    return json.load(open(os.path.join(W, 'mapping.json'), encoding='utf-8'))

def rows_of(name):
    rows = json.load(open(os.path.join(W, 'text', name + '.json'), encoding='utf-8'))
    rows = [r for r in rows if r.get('x') is not None]
    rows.sort(key=lambda r: (-r['y'], r['x']))
    return rows

def adaptive_tol(rows):
    ys = sorted({round(r['y'], 1) for r in rows}, reverse=True)
    gaps = [ys[i] - ys[i + 1] for i in range(len(ys) - 1) if ys[i] - ys[i + 1] > 1]
    if not gaps:
        return 25.0
    gaps.sort()
    med = gaps[len(gaps) // 2]
    return max(12.0, min(120.0, 0.5 * med))


def group_rows(rows, tol=None):
    if tol is None:
        tol = adaptive_tol(rows)
    groups, cur = [], []
    for r in rows:
        if cur and abs(cur[-1]['y'] - r['y']) > tol:
            groups.append(cur)
            cur = []
        cur.append(r)
    if cur:
        groups.append(cur)
    return groups

def main():
    mapping = load_mapping()
    now = datetime.date.today().isoformat()
    made = []
    for name in sorted(mapping):
        base = mapping[name]
        rows = rows_of(name)
        uniq, seen = [], set()
        for r in rows:
            if r['s'] in seen:
                continue
            seen.add(r['s'])
            uniq.append(r)
        groups = group_rows(rows)
        dwg = os.path.join(OUTDIR, base + '.dwg')
        size = os.path.getsize(dwg) if os.path.exists(dwg) else 0
        L = [HEADER, '']
        L.append('# ' + base + '（1#、2# 炉图册 109J / 81J96）')
        L.append('')
        L.append('- 图纸文件：raw/extracted/nested/锅炉系统图/%s.dwg（%d B）' % (base, size))
        L.append('- 转换链路：AutoCAD 2026 accoreconsole -> DXFOUT（R2018 格式，16 位精度）-> ezdxf 1.4.5 取 TEXT/MTEXT/ATTRIB（块内文本递归展开，%%d/%%c/%%p 已还原）')
        L.append('- 文本性质：矢量字符直读，不是 OCR；字符原样保留，单位与含义的推定写在 kb 断言的 note 里')
        L.append('- 文本实体 %d 条（去重 %d 条），转写日期 %s' % (len(rows), len(uniq), now))
        L.append('- 本图内容：' + NOTE.get(name, ''))
        L.append('')
        L.append('## 1 按行重建的图纸文字（Y 降序、X 升序，同一行的文字以 | 分隔）')
        L.append('')
        for g in groups:
            g.sort(key=lambda r: r['x'])
            L.append('- ' + ' | '.join(r['s'] for r in g))
        L.append('')
        L.append('## 2 全部文本实体（含重复，按位置）')
        L.append('')
        L.append('| y | x | 图层 | 文本 |')
        L.append('|---:|---:|---:|---|')
        for r in rows:
            L.append('| %g | %g | %s | %s |' % (r['y'], r['x'], r['layer'], r['s'].replace('|', '/')))
        L.append('')
        dst = os.path.join(OUTDIR, base + '.md')
        open(dst, 'w', encoding='utf-8').write('\n'.join(L))
        made.append((name, base, len(rows), os.path.getsize(dst)))
    for m in made:
        print('%s %-28s rows=%4d md=%6d' % m)

main()
