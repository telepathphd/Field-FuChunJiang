# -*- coding: utf-8 -*-
"""P1.1 来源登记：扫描 raw 原始资料，算 SHA256，写 kb/registry/sources.yaml。
目录型来源（RTO 日志按天）用清单哈希：sha256(排序后的 'name:size' 行)。
编号稳定：已存在的 path 保留原 SRC 编号，新文件追加到末尾，不重排（否则断言全部失效）。
哈希缓存：按 (size, mtime) 命中 _work/inventory/hash_cache.json，避免每次重算 6.7 GB。
"""
from __future__ import annotations
import hashlib, json, os, sys
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_ROOTS = ["热电0821", "热电8月前", "模型开发清单收集2.zip", "raw/extracted/model_dev_list",
             "raw/extracted/nested",
             # 2026-11-26 DCS 点表（用户直接放在 raw/ 根下，不属于解包产物）
             "raw/B03.xlsx"]
# 仓库外的数据目录：按清单哈希整目录登记一条（只 stat，不逐文件算 sha256，27 GB 也能秒级）
EXT_MANIFEST_ROOTS = ["D:/DCS_Hist/FuChunJiang_ReDian"]
OUT = os.path.join(ROOT, "kb", "registry", "sources.yaml")
CACHE = os.path.join(ROOT, "_work", "inventory", "hash_cache.json")

KIND_BY_EXT = {
    ".zip": "archive", ".rar": "archive", ".7z": "archive",
    ".csv": "dataset", ".xls": "sheet", ".xlsx": "sheet",
    ".docx": "document", ".doc": "document", ".pdf": "document",
    ".md": "transcription", ".yaml": "transcription", ".yml": "transcription",
    ".dwg": "drawing", ".jpg": "screenshot", ".png": "screenshot",
    ".log": "log", ".onnx": "model",
    ".txt": "transcription",
    ".json": "transcription",
}
SCAN_KINDS = {"archive", "dataset", "document", "sheet", "drawing", "model", "screenshot", "transcription"}


def sha256_file(p: str, chunk: int = 1 << 22) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while True:
            b = f.read(chunk)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def is_logdir(p: str) -> bool:
    if not os.path.isdir(p):
        return False
    names = os.listdir(p)
    return bool(names) and all(n.startswith("rto_") and n.endswith(".log") for n in names)


def logdir_digest(p: str):
    items, total = [], 0
    for n in sorted(os.listdir(p)):
        fp = os.path.join(p, n)
        if not os.path.isfile(fp):
            continue
        sz = os.path.getsize(fp)
        total += sz
        items.append("%s:%d" % (n, sz))
    return hashlib.sha256("\n".join(items).encode("utf-8")).hexdigest(), len(items), total


def load_cache() -> dict:
    if os.path.exists(CACHE):
        try:
            return json.load(open(CACHE, encoding="utf-8"))
        except Exception:
            return {}
    return {}


def cached_sha(p: str, cache: dict) -> str:
    st = os.stat(p)
    key = os.path.relpath(p, ROOT).replace(os.sep, "/")
    ent = cache.get(key)
    if ent and ent.get("size") == st.st_size and ent.get("mtime") == int(st.st_mtime):
        return ent["sha256"]
    digest = sha256_file(p)
    cache[key] = {"size": st.st_size, "mtime": int(st.st_mtime), "sha256": digest}
    return digest


def walk(cache: dict):
    rows = []

    def add(path, kind, size, digest, note="", files=None):
        rows.append({"path": path, "kind": kind, "bytes": size, "sha256": digest,
                     "note": note, "files": files})

    for rel in RAW_ROOTS:
        ap = os.path.join(ROOT, rel)
        if os.path.isfile(ap):
            ext = os.path.splitext(rel)[1].lower()
            add(rel.replace(os.sep, "/"), KIND_BY_EXT.get(ext, "other"),
                os.path.getsize(ap), cached_sha(ap, cache))
            continue
        for dirpath, dirnames, filenames in os.walk(ap):
            dirnames.sort()
            if is_logdir(dirpath):
                digest, n, total = logdir_digest(dirpath)
                add(os.path.relpath(dirpath, ROOT).replace(os.sep, "/"), "logdir", total, digest,
                    "目录哈希=sha256(排序后 name:size 行)，共 %d 个日志" % n, files=n)
                dirnames[:] = []
                continue
            for fn in sorted(filenames):
                fp = os.path.join(dirpath, fn)
                if fn.startswith("~$"):
                    continue
                kind = KIND_BY_EXT.get(os.path.splitext(fn)[1].lower(), "other")
                if kind not in SCAN_KINDS:
                    continue
                add(os.path.relpath(fp, ROOT).replace(os.sep, "/"), kind,
                    os.path.getsize(fp), cached_sha(fp, cache))
    for ext in EXT_MANIFEST_ROOTS:
        if not os.path.isdir(ext):
            continue
        items, total = [], 0
        for dirpath, dirnames, filenames in os.walk(ext):
            dirnames.sort()
            for fn in sorted(filenames):
                fp = os.path.join(dirpath, fn)
                if not os.path.isfile(fp):
                    continue
                sz = os.path.getsize(fp)
                total += sz
                items.append("%s:%d" % (os.path.relpath(fp, ext).replace(os.sep, "/"), sz))
        digest = hashlib.sha256("\n".join(sorted(items)).encode("utf-8")).hexdigest()
        add(ext.replace("\\", "/"), "histdir", total, digest,
            "仓库外目录：sha256(排序后 相对路径:字节数 行)，共 %d 个文件；数据只读、不入库" % len(items),
            files=len(items))
    return rows


def old_map():
    if not os.path.exists(OUT):
        return {}
    txt = open(OUT, encoding="utf-8").read()
    data = json.loads(txt.split("\n", 2)[2])
    return {s["path"]: s for s in data["sources"]}


def main():
    cache = load_cache()
    rows = walk(cache)
    old = old_map()
    used = {int(s["id"].split("-")[1]) for s in old.values()}
    nxt = max(used) + 1 if used else 1
    out, added = [], []
    for r in rows:
        prev = old.get(r["path"])
        sid = prev["id"] if prev else "SRC-%03d" % nxt
        if not prev:
            nxt += 1
            added.append(sid)
        out.append({"id": sid, "path": r["path"], "kind": r["kind"], "bytes": r["bytes"],
                    "sha256": r["sha256"], "note": r["note"], "files": r["files"],
                    "locator": "#dir" if r["kind"] == "logdir" else "#file"})
    out.sort(key=lambda s: s["id"])
    manifest = {"generated_by": "tools/p1_registry.py",
                "generated_at": datetime.now().isoformat(timespec="seconds"),
                "scan_roots": RAW_ROOTS, "sources": out}
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("# 来源登记表（由 tools/p1_registry.py 生成，不要手改）\n")
        f.write("# 断言通过 SRC-id#定位 指向本表；目录型来源的 sha256 是清单哈希；编号稳定不重排。\n")
        json.dump(manifest, f, ensure_ascii=False, indent=1)
        f.write("\n")
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    json.dump(cache, open(CACHE, "w", encoding="utf-8"), ensure_ascii=False)
    print(json.dumps({"total": len(out), "added": added, "added_count": len(added)},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()
