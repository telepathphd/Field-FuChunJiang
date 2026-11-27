
import csv, io, pathlib, re
p = pathlib.Path(r"E:/FieldProject/FuChunJiang_ReDian/_work/gproms/RunS2b/runs/Design/Results.csv")
lines = p.read_bytes().decode("utf-8-sig", errors="replace").split("\n")
hdr = next(csv.reader([lines[41]]))
val = next(csv.reader([lines[43]]))
print("cols", len(hdr), len(val))
d = dict(zip(hdr, val))
def show(pat, limit=6):
    n = 0
    for k, v in d.items():
        if re.search(pat, k):
            print("  ", k, "=", v)
            n += 1
            if n >= limit: break
print("== gas temps")
show(r"(BED_HX|SH_FURN|SH_BACK|ECO)\.outlet_hot\.T \[")
print("== steam temps")
show(r"(BED_HX|SH_BACK|ECO)\.outlet_cold\.T \[")
print("== duties/Q")
show(r"(BED_HX|SH_FURN|SH_BACK|ECO)\.HX\.Q \[")
print("== stack")
show(r"STACK\.inlet\.T \[|STACK\.inlet\.w_molar \(Components: .oxygen", 3)
