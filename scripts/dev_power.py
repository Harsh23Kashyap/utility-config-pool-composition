"""Discriminating-power check on development seeds: paired differences and the cohort size they imply."""
import json
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ext_worker  # noqa: E402
from coupcmp import core  # noqa: E402

DEV_SEEDS = [1, 2, 3]
OUT = os.path.join(ext_worker.PKG, "results", "dev", "power.json")


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    f = open(OUT, "x")
    R = core.load_minisat(ext_worker.DATA)
    units = []
    for s in DEV_SEEDS:
        units.append(ext_worker.unit(R, s))
        print(json.dumps({"seed": s, "diff": units[-1]["diff_random_minus_top"],
                          "random": units[-1]["arms"]["random"]["log10_ratio"],
                          "top": units[-1]["arms"]["top"]["log10_ratio"]}), flush=True)
    d = np.array([u["diff_random_minus_top"] for u in units])
    sd = float(d.std(ddof=1))
    mde = 0.2
    # one-sided paired t, alpha 0.05, power 0.8, normal approximation plus 2 for the t correction
    n_needed = math.ceil(((1.645 + 0.842) * sd / mde) ** 2) + 2
    json.dump({"units": units, "mean_diff": float(d.mean()), "sd_diff": sd, "mde_log10": mde,
               "n_needed": n_needed}, f, indent=1)
    f.close()
    print(json.dumps({"mean_diff": float(d.mean()), "sd_diff": sd, "n_needed": n_needed}))


if __name__ == "__main__":
    main()
