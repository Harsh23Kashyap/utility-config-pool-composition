"""Clean rerun of the sealed cohort into results/rerun/ with bytecode and user site off.

Runs the same worker command as the sealed runner, one subprocess per seed, in the
existing locked environment. Refuses to overwrite an existing seed file.
"""
import json
import os
import subprocess
import sys
import time

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(PKG, "results", "rerun")
PY = os.path.join(PKG, "environment", ".venv", "bin", "python")
WORKER = os.path.join(PKG, "scripts", "ext_worker.py")
ENV = {"PATH": "/usr/bin:/bin", "PYTHONDONTWRITEBYTECODE": "1", "PYTHONNOUSERSITE": "1", "PYTHONHASHSEED": "0",
       # empty prefix so no existing __pycache__ is read; -B so nothing is written
       "PYTHONPYCACHEPREFIX": os.path.join(OUT, "empty-pycache")}


def main():
    os.makedirs(ENV["PYTHONPYCACHEPREFIX"], exist_ok=True)
    for s in range(1000, 1005):
        out = os.path.join(OUT, f"seed{s}.json")
        if os.path.exists(out):
            sys.exit(f"{out} exists; not overwriting")
        cmd = [PY, "-B", WORKER, "--seed", str(s), "--out", out]
        t0 = time.time()
        r = subprocess.run(cmd, env=ENV, capture_output=True, text=True, timeout=1800)
        with open(os.path.join(OUT, "progress.jsonl"), "a") as f:
            f.write(json.dumps({"seed": s, "cmd": cmd, "returncode": r.returncode, "seconds": round(time.time() - t0, 1),
                                "stdout": r.stdout[-500:], "stderr": r.stderr[-2000:]}) + "\n")


if __name__ == "__main__":
    main()
