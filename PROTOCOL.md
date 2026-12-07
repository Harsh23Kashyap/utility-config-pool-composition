# Protocol: does OUP's speedup over UP depend on how far the configurations sit below the best?

## Status at registration

UNRUN; locally frozen on 2026-12-02 by `python3 -m prt seal`. The baseline (BASELINE_FIDELITY.md) and the development check below ran before the seal; no evaluation cohort seed has been run. Every look at outcome data before the seal is listed in results/exposure-ledger.md.

## Question

Graham and Leyton-Brown (ICLR 2025, arXiv 2405.18246 v3) report that OUP reaches a guaranteed epsilon an order of magnitude faster than UP. Does that speedup shrink when every configuration in the pool is close to the best one?

## Hypothesis

The saving comes from OUP's UCB rule, which stops sampling a configuration once its upper bound drops below the leader, while UP samples every surviving configuration each round. If so, log10(UP time / OUP time) to reach epsilon 0.09 is smaller on pools of near-optimal configurations than on uniformly drawn pools of the same size.

## Data

dataset_icar/minisat_cnfuzzdd/measurements.dump from https://www.cs.ubc.ca/~drgraham/datasets/dataset_icar.zip, sha256 41dfd327607b88ecade378cea2b022de33d8b3a3f9a2cc57162431e122947882: 972 minisat configurations by 20,118 CNFuzzDD instances, runtimes capped at 900 s. True utility of a configuration is its mean log-Laplace utility (kappa_0 = 60, a = 1) over all 20,118 instances.

## Evaluation cohort

The independent unit is one seed. A seed draws, with numpy RandomState(seed): a random pool of 100 configurations from all 972, a top pool of 100 from the 150 with the highest true utility, and one instance order shared by both pools. Cohort: seeds 1000, 1001, 1002, 1003, 1004 (5 units), fixed now in scripts/run_extension.py. Development slice used before the seal: seed 987 (baseline, full pool) and seeds 1, 2, 3 (power check); these are excluded from the cohort.

## Methods

For each seed and each pool, run OUP and UP from src/coupcmp/core.py with delta = 0.1, target epsilon 0.09, starting captime 1 s, the original doubling condition, log-Laplace utility, and record the simulated CPU days at which each procedure's guaranteed epsilon first reaches 0.09. Runner: `cd toolkit && python3 -m prt heavy -- <pkg>/environment/.venv/bin/python <pkg>/scripts/run_extension.py`. It checks the seal, refuses to run if results/extension/ exists, runs one subprocess per seed (scripts/ext_worker.py) with a gzip receipt each, and appends progress to results/extension/progress.jsonl.

## Control

The random pool of the same size, run on the same instance order and seed, is the control for the top pool. UP is the comparison procedure, as in the paper; both procedures get the same data, bounds and stopping target.

## Primary endpoint

Per seed, D = log10(UP days / OUP days) on the random pool minus the same quantity on the top pool. Numerical target: mean D across the 5 cohort seeds at least 0.2 (a factor of 1.58 in the speedup), with the one-sided paired t test p < 0.05.

## Analysis plan

- Independent unit: the seed; no clustering beyond it (both pools within a seed share the instance order, so the comparison is paired).
- Minimum detectable effect: 0.2 in D. Development check on seeds 1 to 3 (scripts/dev_power.py, results/dev/power.json): D = 0.412, 0.441, 0.409; mean 0.421, standard deviation 0.017.
- Sample size: the normal-approximation formula at one-sided alpha 0.05 and power 0.8 gives 3 seeds at that standard deviation. Because the standard deviation comes from only 3 seeds, the plan assumes 3 times that (0.052); then 4 seeds give a 95 percent confidence half-width of 3.18 x 0.052 / 2 = 0.083, under the 0.1 tie margin. The discordant-pair floor raises this to 5: a sign test needs 5 of 5 positive seeds to reach p = 0.031. So the cohort is 5 seeds, the smallest that clears both floors.
- Discordant-pair floor: at least 5 of 5 seeds with D > 0 for a supported result.
- Tie: the 95 percent confidence interval of mean D lies inside (-0.1, 0.1).
- Method: paired one-sided t test on D, plus the sign count; report mean D with a 95 percent t interval.
- Seeds: 1000 to 1004 as above.
- Inconclusive: neither supported nor tie, or fewer than 5 seeds finish.

## Secondary measures

- Mechanism check: on the random pools, the share of each procedure's total time spent on configurations more than 0.1 below the pool's best true utility. The mechanism predicts a lower share for OUP than for UP (development seeds: OUP 0.12 to 0.21, UP 0.53 to 0.54).
- The two per-pool ratios separately, both procedures' true-utility gap of the returned configuration, and wall time.

## Costs

Development units took 81 to 86 s of wall time each (sum of the four OUP and UP runs per seed, measured per run in results/dev/power.json), while other jobs shared the machine. The cohort of 5 is estimated at about 10 minutes including data loading on one CPU core, with the 235 MB data file in memory per subprocess.

## Rerun tolerance

The procedures are deterministic given the seed and the data, so a clean rerun must reproduce every D to 1e-9. Any larger difference is a reproducibility failure to be investigated before reporting.

## Failure handling

A seed that raises (a procedure runs out of the 20,118 instances) or times out (30 minutes) is kept with its receipt and counted as not finished; the result is then inconclusive under the analysis plan. No seed is replaced or rerun to change the count. Corrections go in AMENDMENT-1.md with a new run directory.

## Validation scope

The implementation is checked against the paper through the baseline (BASELINE_FIDELITY.md: OUP and UP times within a factor of 1.2 of Figure 1 on minisat, ratios 17.5 and 10.3) and the unit tests in tests/test_core.py. It is not checked against the authors' code by running it. Only minisat, one utility (log-Laplace), one pool size (100) and one top-pool rule (top 150) are tested; the result says nothing about the CPLEX datasets, the uniform utility, or COUP on infinite spaces.

## Unrun

- The evaluation cohort: `cd <workspace>/toolkit && python3 -m prt heavy -- ./environment/.venv/bin/python ./scripts/run_extension.py`
- A clean rerun of the baseline and of the cohort.
- A search for later work that varies pool composition (quick depth).
