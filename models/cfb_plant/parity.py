# -*- coding: utf-8 -*-
"""Build -> run -> summarise -> compare for the three-boiler parity cases.

usage:
  python parity.py --cases parity_cases.json                # run missing cases
  python parity.py --cases parity_cases.json --only B3_130   # one case
  python parity.py --cases parity_cases.json --no-run        # summarise only
Output: parity/three_boiler_parity.csv (one row per case-metric)
"""
import argparse, csv, json, pathlib, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
PAR = HERE / "parity"

TOL = {"bed_C": 15.0, "furn_exit_C": 30.0, "cyclone_out_C": 30.0, "main_steam_C": 20.0,
       "stack_C": 15.0, "sh_h_gas_C": 25.0, "sh_l_gas_C": 25.0, "eco_up_gas_C": 25.0,
       "eco_lo_gas_C": 25.0, "aph_pa_gas_C": 25.0, "shback_gas_C": 25.0, "eco_gas_C": 25.0,
       "sh_l_steam_C": 10.0, "sh_furn_steam_C": 10.0}


def run(cmd):
    p = subprocess.run([sys.executable, "-u"] + cmd, capture_output=True, text=True, cwd=str(HERE.parents[1]))
    return p.returncode, p.stdout, p.stderr


def build_args(case):
    b = case["build"]
    args = ["models/cfb_plant/build_boiler.py", "--boiler", case["boiler"],
            "--out", "models/cfb_plant/projects/%s.gPJ-PB" % case["tag"]]
    for k, flag in (("steam", "--steam"), ("coal", "--coal"), ("alpha", "--alpha"),
                    ("pa_share", "--pa-share"), ("u_scale", "--u-scale"), ("fw_T", "--fw-T"),
                    ("exhaust_T", "--exhaust-T"), ("qnet", "--qnet"), ("p_out", "--p-out"),
                    ("spray1", "--spray1"), ("spray2", "--spray2"),
                    ("furn_hx_mode", "--furn-hx-mode"), ("furn_q", "--furn-q")):
        if b.get(k) is not None:
            args += [flag, str(b[k])]
    if b.get("furn_hx_mode"):
        args += ["--furn-hx"]
    return args


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cases", required=True)
    ap.add_argument("--only", default=None)
    ap.add_argument("--no-run", action="store_true")
    ap.add_argument("--rebuild", action="store_true")
    a = ap.parse_args()
    cases = json.loads(pathlib.Path(a.cases).read_text(encoding="utf-8"))["cases"]
    if a.only:
        cases = [c for c in cases if c["tag"] == a.only]
    PAR.mkdir(exist_ok=True)
    rows = []
    for c in cases:
        tag = c["tag"]
        proj = HERE / "projects" / (tag + ".gPJ-PB")
        res = HERE / "results" / (tag + "_Results.csv")
        status = "ok"
        if a.rebuild or not proj.exists():
            rc, out, err = run(build_args(c))
            print("[build]", tag, rc, out[-300:] if rc else "", flush=True)
            if rc:
                status = "build_failed"
        if status == "ok" and (not a.no_run) and (not res.exists() or a.rebuild):
            rc, out, err = run(["models/cfb_plant/run_case.py", "--project",
                                "models/cfb_plant/projects/%s.gPJ-PB" % tag, "--tag", tag])
            print("[run]", tag, rc, out[-300:] if rc else "", flush=True)
            if rc or not res.exists():
                status = "run_failed"
        if status != "ok":
            rows.append({"boiler": c["boiler"], "case": tag, "metric": "-", "model": "",
                         "field": "", "delta": "", "tol": "", "verdict": status})
            continue
        qnet = c["build"].get("qnet") or c.get("qnet")
        rc, out, err = run(["models/cfb_plant/case_summary.py", "--csv", str(res),
                            "--family", c.get("family", "A"), "--qnet", str(qnet)])
        if rc:
            rows.append({"boiler": c["boiler"], "case": tag, "metric": "-", "model": "",
                         "field": "", "delta": "", "tol": "", "verdict": "summary_failed"})
            continue
        m = json.loads(out)
        (PAR / (tag + "_summary.json")).write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding="utf-8")
        for metric, field in c["targets"].items():
            if field is None:
                continue
            mv = m.get(metric)
            if mv is None:
                rows.append({"boiler": c["boiler"], "case": tag, "metric": metric, "model": "",
                             "field": field, "delta": "", "tol": TOL.get(metric, ""), "verdict": "model_missing"})
                continue
            d = mv - field
            tol = TOL.get(metric)
            verdict = "ok" if (tol is not None and abs(d) <= tol) else ("red" if tol else "info")
            rows.append({"boiler": c["boiler"], "case": tag, "metric": metric,
                         "model": round(mv, 3), "field": field, "delta": round(d, 2),
                         "tol": tol if tol is not None else "", "verdict": verdict})
    out = PAR / "three_boiler_parity.csv"
    fields = ["boiler", "case", "metric", "model", "field", "delta", "tol", "verdict"]
    with out.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    bad = sum(1 for r in rows if r["verdict"] in ("red", "model_missing", "run_failed", "build_failed", "summary_failed"))
    print("WROTE %s  rows=%d  not_ok=%d" % (out, len(rows), bad))
    for r in rows:
        if r["verdict"] != "ok":
            print("  %-8s %-12s %-16s model=%-9s field=%-9s d=%s" % (
                r["boiler"], r["case"], r["metric"], r["model"], r["field"], r["delta"]))


if __name__ == "__main__":
    main()
