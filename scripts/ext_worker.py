"""One cohort unit: for one seed, run OUP and UP on a random pool and on a near-optimal pool."""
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
POOL = 100
TOP = 150
EPS = 0.09
DELTA = 0.1


def pools(R, true_u, seed):
    rng = np.random.RandomState(seed)
    order = np.argsort(-true_u, kind="stable")
    random_pool = rng.choice(R.shape[0], POOL, replace=False)
    top_pool = rng.choice(order[:TOP], POOL, replace=False)
    inst = rng.permutation(R.shape[1])
    return {"random": random_pool, "top": top_pool}, inst


def unit(R, seed):
    u = core.u_ll
    true_u = np.array([float(np.mean(u(R[i]))) for i in range(R.shape[0])])
    arms, inst = pools(R, true_u, seed)
    out = {"seed": seed, "pool": POOL, "top": TOP, "eps": EPS, "arms": {}}
    for arm, idx in arms.items():
        sub = R[np.asarray(idx)][:, inst]
        tu = true_u[np.asarray(idx)]
        gap = tu.max() - tu
        row = {"configs": [int(i) for i in idx], "max_gap": float(gap.max()), "median_gap": float(np.median(gap))}
        for proc in ("oup", "up"):
            env = core.Env(sub, 900.0)
            t0 = time.time()
            r = (core.oup if proc == "oup" else core.up)(env, u, DELTA, EPS)
            far = gap > 0.1
            row[proc] = {"days": core.time_to_eps(r["trace"], EPS), "pick_gap": float(gap[r["best"]]),
                         "share_time_far": float(r["times"][far].sum() / r["times"].sum()) if far.any() else None,
                         "wall_s": round(time.time() - t0, 1)}
        row["log10_ratio"] = float(np.log10(row["up"]["days"] / row["oup"]["days"]))
        out["arms"][arm] = row
    out["diff_random_minus_top"] = out["arms"]["random"]["log10_ratio"] - out["arms"]["top"]["log10_ratio"]
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    f = open(args.out, "x")
    res = unit(core.load_minisat(DATA), args.seed)
    json.dump(res, f, indent=1)
    f.close()
    print(json.dumps({"seed": args.seed, "diff": res["diff_random_minus_top"]}))


if __name__ == "__main__":
    main()
