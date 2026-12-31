# Pool composition and OUP's speedup over UP

[Open the interactive study](https://harsh23kashyap.github.io/utility-config-pool-composition/)

A small reproduction and extension of Graham and Leyton-Brown, "Utilitarian Algorithm Configuration for Infinite Parameter Spaces" (ICLR 2025, arXiv 2405.18246 v3), on the paper's public minisat runtime data, with a static website that shows the result per seed.

## Question

Figure 1 of the paper shows OUP reaching a guaranteed epsilon about an order of magnitude faster than UP. The paper credits OUP's early stopping on configurations that look worse than the leader. If that is the cause, the speedup should shrink when every configuration in the pool is close to the best. Does it?

## Finding

Yes, on minisat. Across 5 of 5 seeds (1000 to 1004), D = log10(UP days / OUP days) on a random pool of 100 configurations minus the same quantity on a pool of 100 drawn from the top 150 was positive. Mean D was 0.432 (SD 0.095), 95 percent t interval 0.315 to 0.550, one-sided paired t test t = 10.21, df 4, p = 0.00026. The preregistered target (mean D at least 0.2, p < 0.05, 5 of 5 positive) was met.

Control: on the random pools of the same size, with the same seeds and instance order, OUP was 8.95 to 17.34 times faster than UP; on the top pools it was 4.30 to 5.38 times faster. OUP stayed faster on 10 of 10 pools. The drop comes from OUP slowing down (14.1 to 23.5 CPU days on random pools, 40.2 to 48.7 on top pools) while UP barely moved (210.7 to 244.1 vs 209.2 to 216.4).

Main limit: one solver, one utility (log-Laplace), one pool size and one near-optimal rule, 5 seeds, and our own implementation of OUP and UP rather than the authors' code.

## What was done

- Reproduced: Figure 1 on minisat, full 972-configuration pool, seed 987. OUP 127.6 vs UP 2,232.3 CPU days to epsilon 0.09 under the log-Laplace utility (ratio 17.5), 150.9 vs 1,560.1 under the uniform utility (ratio 10.3). All four times are within a factor of 1.2 of values read by eye from the figure; OUP beat the naive procedure at 16 of 16 plotted points.
- Extended and measured: the pool-composition contrast above, under a protocol sealed before the cohort ran (PROTOCOL.md, results/freeze.json).
- Checked: an independent validator recomputed every number from the data (134 of 134 checks, 7 of 7 planted corruptions rejected); a clean rerun of all 5 seeds matched on 25 fields per seed with a largest absolute difference of 0.0.
- Application: website/ is a static page with the question, the paper's result next to ours, one log-scale chart with a table fallback, a seed bench (pick a seed, compare two, step through, export a case card) and the evidence for every claim.

## Install and run

Needs uv and Python 3.12. The data file (234,988,550 bytes) is not in this repository; environment/README.md gives its URL, the byte-range download and its sha256.

```
cd environment && uv sync --frozen && cd ..
environment/.venv/bin/python -m pytest -q tests
environment/.venv/bin/python validate/validate_extension.py "$(mktemp -d)/validation.json"
```

The cohort runner (scripts/run_extension.py) and the rerun (validate/rerun_cohort.py) refuse to overwrite existing results; validate/compare_rerun.py compares results/rerun/ with results/extension/. The sealed cohort took 7 minutes 42 seconds here on a laptop CPU.

Site:

```
cd website
npm ci
npm run build
npm run check
npm run preview
```

## Evidence labels

- actual local execution: baseline, cohort, mechanism check (results/).
- separately implemented local validation: results/extension-validation.json.
- clean rerun: results/rerun.json (cohort only; the baseline rerun is unrun).
- locally QA checked: qa/qa-report.json, 39 of 39 checks passed.
- awaiting deployment: the hosted site.

## Limits

From FINDINGS.md: one solver, one utility, one pool size, 5 seeds, a reimplementation checked against the figure only, OUP times read from a trace logged every 500 rounds, and a near-optimal pool that a real user could not build without knowing the true utilities. This is a difference in setup, not a contradiction of the paper.

## Licenses and credits

Our code is MIT (LICENSE). The paper is by Graham and Leyton-Brown. The minisat measurements come from https://www.cs.ubc.ca/~drgraham/datasets/dataset_icar.zip, which states no license and is not redistributed here. The authors' code repository has no license file, so none of it is included. See DATA_AND_LICENSES.md and THIRD_PARTY_NOTICES.md.

Written with AI assistance and checked by the author. This project is not affiliated with or endorsed by the paper's authors or their institution.

## Running the scripts from this repository

The scripts import one helper module, prt.integrity (file hashes and run receipts), which is included in vendor/prt/. Run them from the repository root with PYTHONPATH=vendor, for example `PYTHONPATH=vendor python3 -B scripts/<script>.py`. Where a command above sets PYTHONPATH=../../toolkit, use PYTHONPATH=vendor instead.
