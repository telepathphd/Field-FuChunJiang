import openpyxl, json, os
p = os.path.join('raw','extracted','text','收资清单.xlsx')
wb = openpyxl.load_workbook(p, data_only=True)
L=[]
for ws in wb.worksheets:
    L.append('=== SHEET: %s dims=%s' % (ws.title, ws.dimensions))
    n=0
    for row in ws.iter_rows(values_only=True):
        vals = ['' if v is None else str(v) for v in row]
        if any(vals):
            L.append(' | '.join(vals))
            n+=1
        if n>=45: break
print('\n'.join(L)[:9000])
