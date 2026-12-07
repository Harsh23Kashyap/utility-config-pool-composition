"""Evaluation cohort runner. Refuses to start if the seal is broken or results already exist."""
import os
import sys

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLKIT = os.path.join(os.path.dirname(os.path.dirname(PKG)), "toolkit")
sys.path.insert(0, TOOLKIT)
from prt import integrity  # noqa: E402

COHORT_SEEDS = list(range(1000, 1005))
OUT = os.path.join(PKG, "results", "extension")


def check(pkg=PKG):
    if not os.path.exists(os.path.join(pkg, "results", "freeze.json")):
        return ["no seal"]
    return integrity.check_seal(pkg)


def main():
    problems = check()
    if problems:
        sys.exit(f"seal check failed: {problems}")
    if os.path.exists(OUT):
        sys.exit(f"{OUT} exists; results are never overwritten. Use an AMENDMENT and a new run directory.")
    os.makedirs(os.path.join(OUT, "receipts"))
    py = os.path.join(PKG, "environment", ".venv", "bin", "python")
    worker = os.path.join(PKG, "scripts", "ext_worker.py")
    for s in COHORT_SEEDS:
        rec = integrity.run_with_receipt([py, worker, "--seed", str(s), "--out", os.path.join(OUT, f"seed{s}.json")],
                                         os.path.join(OUT, "receipts", f"seed{s}.json.gz"), timeout=1800)
        integrity.append_progress(os.path.join(OUT, "progress.jsonl"),
                                  {"seed": s, "returncode": rec["returncode"], "seconds": rec["seconds"]})


if __name__ == "__main__":
    main()
