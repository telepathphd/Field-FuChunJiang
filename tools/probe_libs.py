import importlib, os, json
mods = ['docx','openpyxl','pandas','xlrd','pypdf','fitz','lxml','olefile']
res = {}
for m in mods:
    try:
        importlib.import_module(m); res[m]=True
    except Exception as e: res[m]=False
print(json.dumps(res, ensure_ascii=False))
