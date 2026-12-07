"""Compare results/rerun/seed*.json with the sealed results/extension/seed*.json.

Rule from PROTOCOL.md (Rerun tolerance): every D must match to 1e-9. This also compares
every other numeric field to 1e-9 and pool memberships exactly; wall_s is excluded.
Writes results/rerun.json (refuses to overwrite).
"""
import json
import math
import os

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEEDS = range(1000, 1005)
TOL = 1e-9
EXCLUDED = {"wall_s"}


def flatten(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items():
            yield from flatten(v, f"{p}.{k}" if p else k)
    else:
        yield p, o


def main():
    compared, diffs, max_abs = set(), [], 0.0
    progress = [json.loads(l) for l in open(os.path.join(PKG, "results", "rerun", "progress.jsonl"))]
    for s in SEEDS:
        a = dict(flatten(json.load(open(os.path.join(PKG, "results", "extension", f"seed{s}.json")))))
        b_path = os.path.join(PKG, "results", "rerun", f"seed{s}.json")
        if not os.path.exists(b_path):
            diffs.append({"seed": s, "field": "*", "detail": "rerun output missing"})
            continue
        b = dict(flatten(json.load(open(b_path))))
        for k in sorted(set(a) | set(b)):
            if k.split(".")[-1] in EXCLUDED:
                continue
            compared.add(k)
            x, y = a.get(k), b.get(k)
            if isinstance(x, float) and isinstance(y, float):
                d = abs(x - y)
                max_abs = max(max_abs, d)
                if not d <= TOL:
                    diffs.append({"seed": s, "field": k, "sealed": x, "rerun": y})
            elif x != y:
                diffs.append({"seed": s, "field": k, "sealed": x, "rerun": y})
    rec = {"label": "clean rerun",
           "environment": "same locked environment (environment/.venv, uv.lock, no rebuild); python -B, "
                          "PYTHONDONTWRITEBYTECODE=1, PYTHONNOUSERSITE=1, empty PYTHONPYCACHEPREFIX, minimal env",
           "commands": ["cd ../../toolkit && python3 -m prt heavy -- "
                        "./environment/.venv/bin/python -B "
                        "./validate/rerun_cohort.py"],
           "rerun_dir": "results/rerun/",
           "seeds": list(SEEDS),
           "worker_exit_codes": {str(p["seed"]): p["returncode"] for p in progress},
           "compared": sorted(compared),
           "excluded_fields": sorted(EXCLUDED),
           "tolerances": {"float fields including arms.*.log10_ratio and diff_random_minus_top (D)": TOL,
                          "configs and null fields": "exact"},
           "max_abs_float_difference": max_abs,
           "matched": not diffs and all(p["returncode"] == 0 for p in progress) and len(progress) == 5,
           "differences": diffs,
           "not_rerun": ["baseline seed 987 (scripts/baseline.py), outside the 12-minute time box"]}
    with open(os.path.join(PKG, "results", "rerun.json"), "x") as f:
        json.dump(rec, f, indent=1)
    print(json.dumps({"matched": rec["matched"], "n_fields": len(compared), "max_abs": max_abs, "n_diffs": len(diffs)}))


if __name__ == "__main__":
    main()
