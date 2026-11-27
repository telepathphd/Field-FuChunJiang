# -*- coding: utf-8 -*-
"""Recompute the v1.0 baseline hashes and compare with manifest.json."""
import hashlib, json, pathlib, sys
here = pathlib.Path(__file__).parent
m = json.loads((here / "manifest.json").read_text(encoding="utf-8"))
ok = True
for c in m["cases"]:
    h = hashlib.sha256((here / c["file"]).read_bytes()).hexdigest()
    good = h == c["sha256"]
    ok = ok and good
    print(("%-32s " % c["file"]) + ("OK" if good else "MISMATCH"))
print("ALL OK" if ok else "FAILED")
sys.exit(0 if ok else 1)
