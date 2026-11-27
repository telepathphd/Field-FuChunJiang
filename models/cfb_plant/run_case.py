# -*- coding: utf-8 -*-
"""Run one cfb_plant project from a short path, with preclean + retries."""
import argparse, json, pathlib, shutil, sys

REPO = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "_work" / "gproms"))
import runretry  # noqa: E402

STAGE = pathlib.Path(r"C:/pse_run")
RESULTS = pathlib.Path(__file__).resolve().parent / "results"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", required=True)
    ap.add_argument("--tag", default=None)
    ap.add_argument("--tries", type=int, default=3)
    a = ap.parse_args()
    proj = pathlib.Path(a.project)
    tag = a.tag or proj.stem
    STAGE.mkdir(parents=True, exist_ok=True)
    (STAGE / "r").mkdir(parents=True, exist_ok=True)
    staged = STAGE / (tag + ".gPJ-PB")
    shutil.copy2(proj, staged)
    print("preclean:", runretry.preclean(), flush=True)
    ok = False
    outdir = None
    for k in range(1, a.tries + 1):
        outdir = STAGE / "r" / ("%s_a%d" % (tag, k))
        if outdir.exists():
            shutil.rmtree(outdir, ignore_errors=True)
        ok, why = runretry.attempt(str(staged), outdir)
        print("try%d -> %s (%s)" % (k, "OK" if ok else "FAIL", why), flush=True)
        if ok:
            break
        runretry.preclean()
    if not ok:
        print(json.dumps({"tag": tag, "status": "export_failed"}))
        sys.exit(1)
    csv = outdir / "runs" / "Design" / "Results.csv"
    RESULTS.mkdir(parents=True, exist_ok=True)
    dst = RESULTS / (tag + "_Results.csv")
    shutil.copy2(csv, dst)
    print(json.dumps({"tag": tag, "status": "ok", "results": str(dst),
                      "bytes": dst.stat().st_size}, ensure_ascii=False))


if __name__ == "__main__":
    main()
