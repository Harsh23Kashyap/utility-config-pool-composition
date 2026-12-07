"""Figure 1 minisat baseline: OUP, UP and naive on the full configuration set, development seed 987."""
import argparse
import json
import os
import sys
import time

import numpy as np

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(PKG, "src"))
from coupcmp import core  # noqa: E402

DATA = os.path.join(os.path.dirname(os.path.dirname(PKG)), "cache", "datasets", "coup-icar", "measurements.dump")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--seed", type=int, default=987)
    ap.add_argument("--utilities", default="ll,unif")
    args = ap.parse_args()
    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    out = open(args.out, "x")
    R = core.shuffled(core.load_minisat(DATA), args.seed)
    env = core.Env(R, 900.0)
    res = {"seed": args.seed, "n_configs": int(R.shape[0]), "n_instances": int(R.shape[1]), "runs": {}}
    for name in args.utilities.split(","):
        u = core.UTILITIES[name]
        row = {}
        for proc in ("oup", "up"):
            env.reset()
            t0 = time.time()
            r = (core.oup if proc == "oup" else core.up)(env, u, 0.1, 0.09)
            row[proc] = {"trace": r["trace"], "best": r["best"], "wall_s": round(time.time() - t0, 1),
                         "days_to_0.09": core.time_to_eps(r["trace"], 0.09)}
            print(name, proc, row[proc]["days_to_0.09"], row[proc]["wall_s"], flush=True)
        row["naive"] = {}
        for k in (60, 300, 600):
            for eps in np.linspace(0.25, 0.10, 6):
                env.reset()
                r = core.naive(env, u, float(eps), 0.1, float(k))
                row["naive"][f"k{k}_e{eps:.2f}"] = r
        true_u = [float(np.mean(u(R[i]))) for i in range(R.shape[0])]
        row["true_best_utility"] = max(true_u)
        row["oup_pick_utility"] = true_u[row["oup"]["best"]]
        row["up_pick_utility"] = true_u[row["up"]["best"]]
        res["runs"][name] = row
    json.dump(res, out, indent=1)
    out.close()


if __name__ == "__main__":
    main()
