# Exposure ledger

Every look at outcome data before the seal. The data table is the same for all runs; what separates the development slice from the evaluation cohort is the seed that draws the pools and the instance order.

| Date | What was run | Seeds | Outcome seen | Purpose |
|---|---|---|---|---|
| 2026-12-02 | Smoke run, first 50 configurations after shuffle, log-Laplace, epsilon 0.2 | 1 | OUP and UP times | Code check |
| 2026-12-02 | Baseline, all 972 configurations, both utilities, OUP, UP, naive | 987 | Full Figure 1 replication | Baseline fidelity |
| 2026-12-02 | Discriminating-power check, ext_worker unit (random and top pools) | 1, 2, 3 | Paired differences | Size the cohort |

Evaluation cohort seeds (1000 onward) have not been run.
