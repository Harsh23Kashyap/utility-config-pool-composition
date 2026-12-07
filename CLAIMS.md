# Claims

Every sentence and number intended for the site or the email, with its evidence label and source. Machine copy: claims.json.

## C1

Across 5 of 5 seeds, OUP's speedup over UP was smaller on a pool of 100 near-optimal minisat configurations than on a random pool of 100.

- Label: actual local execution
- Evidence: results/extension-primary.json#/seeds_D_positive, results/extension-primary.json#/n_finished
- Display values: 5, 100

## C2

Mean D = log10(UP days / OUP days) on the random pool minus the top pool was 0.432 (SD 0.095), 95 percent t interval 0.315 to 0.550, one-sided paired t test t = 10.21, df 4, p = 0.00026.

- Label: actual local execution
- Evidence: results/extension-primary.json#/mean_D, results/extension-primary.json#/sd_D, results/extension-primary.json#/ci95, results/extension-primary.json#/t, results/extension-primary.json#/p_one_sided
- Display values: 0.432, 0.095, 0.315, 0.550, 10.21, 4, 0.00026

## C3

Per seed, D was 0.502, 0.526, 0.398, 0.447 and 0.288.

- Label: actual local execution
- Evidence: results/extension-primary.json#/D_per_seed
- Display values: 0.502, 0.526, 0.398, 0.447, 0.288

## C4

The speedup on the random pool is about 2.7 times the speedup on the top pool.

- Label: actual local execution
- Evidence: results/extension-primary.json#/mean_D
- Display values: 2.7

## C5

OUP was 8.95 to 17.34 times faster than UP on the random pools and 4.30 to 5.38 times faster on the top pools, so OUP stayed faster on 10 of 10 pools.

- Label: actual local execution
- Evidence: results/extension/seed1000.json#/arms, results/extension/seed1004.json#/arms, results/extension/seed1001.json#/arms, results/extension/seed1003.json#/arms
- Display values: 8.95, 17.34, 4.30, 5.38, 10

## C6

OUP needed 14.1 to 23.5 CPU days on the random pools and 40.2 to 48.7 on the top pools; UP needed 210.7 to 244.1 and 209.2 to 216.4.

- Label: actual local execution
- Evidence: results/extension/seed1000.json#/arms, results/extension/seed1001.json#/arms, results/extension/seed1003.json#/arms, results/extension/seed1004.json#/arms
- Display values: 14.1, 23.5, 40.2, 48.7, 210.7, 244.1, 209.2, 216.4

## C7

On the random pools, OUP spent 0.06 to 0.19 of its time on configurations more than 0.1 below the best, against 0.38 to 0.52 for UP.

- Label: actual local execution
- Evidence: results/extension/seed1004.json#/arms/random, results/extension/seed1003.json#/arms/random, results/extension/seed1000.json#/arms/random
- Display values: 0.06, 0.19, 0.1, 0.38, 0.52

## C8

On the full pool of 972 configurations, seed 987, OUP reached epsilon 0.09 in 127.6 CPU days against 2,232.3 for UP under log-Laplace utility (ratio 17.5), and 150.9 against 1,560.1 under uniform utility (ratio 10.3), within a factor of 1.2 of Figure 1.

- Label: actual local execution
- Evidence: results/baseline/seed987.json#/runs, BASELINE_FIDELITY.md
- Display values: 972, 987, 0.09, 127.6, 2,232.3, 17.5, 150.9, 1,560.1, 10.3, 1.2, 1

## C9

An independent validator recomputed every number from the data and passed 134 of 134 checks, rejecting 7 of 7 planted corruptions.

- Label: separately implemented local validation
- Evidence: results/extension-validation.json#/n_checks_ok, results/extension-validation.json#/corruption_tests
- Display values: 134, 7

## C10

A clean rerun of all 5 seeds matched the first run on 25 fields per seed, with a largest absolute difference of 0.0.

- Label: clean rerun
- Evidence: results/rerun.json#/matched, results/rerun.json#/max_abs_float_difference
- Display values: 5, 25, 0.0

## C11

The data are 972 minisat configurations by 20,118 CNFuzzDD instances with runtimes capped at 900 s; the near-optimal pool draws 100 from the top 150.

- Label: locally frozen
- Evidence: PROTOCOL.md, results/freeze.json
- Display values: 972, 20,118, 900, 100, 150

## C12

A clean rerun of the baseline seed 987 is unrun.

- Label: unrun
- Evidence: results/rerun.json#/not_rerun
- Display values: 987
