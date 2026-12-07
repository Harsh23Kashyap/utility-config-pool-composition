# Findings

Paper: Graham and Leyton-Brown, "Utilitarian Algorithm Configuration for Infinite Parameter Spaces" (ICLR 2025, arXiv 2405.18246 v3). Question: does OUP's speedup over UP shrink when every configuration in the pool is close to the best one? Data: the minisat CNFuzzDD measurements from the authors' public dataset (972 configurations by 20,118 instances, runtimes capped at 900 s). The procedures are our own separate implementation; the authors' code was not run.

## Primary result

OUP's advantage over UP is smaller on pools of near-optimal configurations. Across 5 of 5 cohort seeds (1000 to 1004), D = log10(UP days / OUP days) on a random pool of 100 minus the same quantity on a pool of 100 drawn from the top 150 configurations was positive in all 5. Per seed D was 0.502, 0.526, 0.398, 0.447 and 0.288. Mean D was 0.432 (SD 0.095), 95 percent t interval 0.315 to 0.550, one-sided paired t test t = 10.21, df 4, p = 0.00026. The preregistered target (mean D at least 0.2, p < 0.05, 5 of 5 positive) was met, so the result is supported. A mean D of 0.432 means the speedup on the random pool is about 2.7 times the speedup on the top pool.

Evidence label: actual local execution, separately implemented local validation, clean rerun.

## Control beside it

The control is the random pool of the same size, run with the same seed and instance order. On the random pools, log10(UP / OUP) was 0.952 to 1.239 across the 5 seeds, a speedup of 8.95 to 17.34 times, in line with the paper's order of magnitude. On the top pools it was 0.633 to 0.731, a speedup of 4.30 to 5.38 times. OUP stayed faster than UP on all 10 of 10 pools.

The drop comes from OUP slowing down. OUP needed 14.1 to 23.5 CPU days on the random pools and 40.2 to 48.7 on the top pools. UP needed 210.7 to 244.1 days on the random pools and 209.2 to 216.4 on the top pools, so UP time barely moved.

## Mechanism check

On the random pools, the share of each procedure's time spent on configurations more than 0.1 below the pool's best true utility was 0.06 to 0.19 for OUP and 0.38 to 0.52 for UP, across 5 of 5 seeds. This matches the hypothesis: OUP saves time by dropping clearly worse configurations early, and the saving is small when no configuration is clearly worse. On the top pools the largest gap to the best was 0.037 to 0.038, so no configuration crossed the 0.1 line and the share is undefined there.

## Baseline

Before the extension, a separate run on the full 972-configuration pool with seed 987 reproduced Figure 1 on minisat: OUP 127.6 vs UP 2,232.3 CPU days to epsilon 0.09 under the log-Laplace utility (ratio 17.5) and 150.9 vs 1,560.1 under the uniform utility (ratio 10.3). All four times were within a factor of 1.2 of values read by eye from the figure. OUP beat the naive procedure at 16 of 16 plotted points.

## Checks

- An independent validator, which does not import the study code, recomputed every number from the data: 134 of 134 checks passed, and it rejected 7 of 7 planted corruptions.
- A clean rerun of all 5 seeds in the same locked environment matched the first run on 25 fields per seed, with a largest absolute difference of 0.0.

## What failed

Nothing in the cohort failed: 5 of 5 seeds finished with exit 0 and no amendment. The validator's first dry run failed its gap and membership checks because it read configurations in dictionary order and left timeouts uncapped. Those were validator bugs, fixed before the recorded run; the sealed outputs were not changed.

## Limits

- One solver (minisat), one utility (log-Laplace), one pool size (100) and one rule for the near-optimal pool (draw from the top 150). The result says nothing about the CPLEX datasets, the uniform utility, or COUP on infinite parameter spaces.
- 5 seeds. The interval is wide in relative terms (0.315 to 0.550), though its lower end is above the 0.2 target.
- Our OUP and UP are a reimplementation checked against the paper's figure, not against the authors' code.
- OUP times are read from a trace logged every 500 rounds, so each can overstate the exact crossing time by up to 500 single runs.
- The baseline shuffle uses a fresh RandomState(987) and need not match the authors' shuffle.
- This is a difference in setup, not a contradiction of the paper: OUP is still 4.30 to 5.38 times faster than UP on the near-optimal pools.

## Unrun

- A clean rerun of the baseline seed 987: `cd <workspace>/toolkit && python3 -m prt heavy -- ./environment/.venv/bin/python -B ./scripts/baseline.py` (the script may refuse to overwrite results/baseline/).
- The other datasets in the authors' archive (only the minisat member was downloaded).
- A search for later work that varies pool composition.
