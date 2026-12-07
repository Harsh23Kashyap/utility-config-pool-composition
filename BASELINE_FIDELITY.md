# Baseline fidelity

Written before the baseline run on 2026-12-02. The Verdict section is filled after the run.

## Reported

Graham and Leyton-Brown, ICLR 2025, arXiv 2405.18246 v3, Section 5.1 and Figure 1, minisat panels. The paper gives no table for this result. The text says OUP is faster than UP "by an order of magnitude or more" and faster than the naive procedure for every naive captime tried. Values read by eye off the two minisat Figure 1 images (approximate):

- Log-Laplace utility (kappa_0 = 60, a = 1): OUP reaches epsilon 0.09 at about 1.3 x 10^2 CPU days; UP reaches 0.09 at about 2 x 10^3 CPU days; naive at kappa = 300 gives epsilon 0.25 to 0.16 at about 6 x 10^2 to 4 x 10^3 CPU days.
- Uniform utility (kappa_0 = 60): OUP reaches 0.09 at about 1.5 x 10^2 CPU days; UP at about 1.5 x 10^3; naive kappa = 60 reaches 0.10 at about 5 x 10^2; naive kappa = 600 reaches 0.10 at about 2.3 x 10^3.

The authors release the runtime data but no outputs, logs or checkpoints, so this baseline is a fresh run of a separate implementation, not a released-output replay.

## Ours

- Implementation: src/coupcmp/core.py, written from Algorithm 1 and Section 5 of the paper. The authors' code is unlicensed and is not copied. The confidence width uses the constant 4 x 2.705808 (about 10.82) and log base 2, the values the published figures were made with; the paper text writes 11 and log. The original doubling condition is used, as the paper states for Figure 1.
- Data: dataset_icar/minisat_cnfuzzdd/measurements.dump only (972 configurations; runtimes capped at 900 s), one of the paper's three datasets.
- Settings: delta = 0.1, target epsilon 0.09, starting captime 1 s, instance and configuration order shuffled with seed 987. The authors' seed 987 drove NumPy's global generator; ours seeds a fresh RandomState(987) and draws the same two permutations in the same order, so the shuffle may or may not match theirs. Naive: epsilon in {0.25, 0.22, 0.19, 0.16, 0.13, 0.10} at kappa in {60, 300, 600}.
- OUP time-to-epsilon is read from a trace logged every 500 rounds, so it can overstate the exact crossing time by up to 500 single runs.
- Development slice: this single seed (987). The evaluation cohort in PROTOCOL.md uses disjoint seeds.

## Tolerance

Set before running. The baseline passes if all of these hold for both utilities:

1. OUP reaches epsilon 0.09 in less total CPU time than UP, and the ratio UP time / OUP time is at least 5 (the paper claims at least 10; 5 allows for eye-reading and shuffle differences).
2. OUP and UP times to epsilon 0.09 are each within a factor of 3 of the eye-read values above.
3. For each naive point plotted in Figure 1 (kappa = 300 for log-Laplace; kappa = 60 and 600 for uniform), OUP reaches that epsilon in less time than naive.

If 1 and 3 hold but 2 fails, the ordering is reproduced and the absolute scale is a recorded discrepancy. If 1 fails, the baseline fails and the extension is not sealed on this implementation.

## Verdict

Within tolerance on all three checks. Evidence label: actual local execution (separate implementation, development seed 987, one run). Output results/baseline/seed987.json (sha256 9635c271c00fe2a586b606acbdcd4ffe4226514e4f5515329b26427aac789e2a), log results/baseline-seed987.log, command `python3 -m prt heavy -- environment/.venv/bin/python scripts/baseline.py --out results/baseline/seed987.json`, exit 0.

| Utility | OUP days to 0.09 (paper by eye) | UP days to 0.09 (paper by eye) | UP / OUP | Wall time OUP, UP |
|---|---|---|---|---|
| Log-Laplace | 127.6 (about 130) | 2,232.3 (about 2,000) | 17.5 | 37.9 s, 260.6 s |
| Uniform | 150.9 (about 150) | 1,560.1 (about 1,500) | 10.3 | 43.1 s, 191.1 s |

1. Ratio check: 17.5 and 10.3, both at least 5. Pass.
2. Scale check: all four times within a factor of 1.2 of the eye-read values. Pass.
3. Naive check: log-Laplace, kappa = 300, epsilon 0.25 to 0.16 (4 of 6 feasible; 0.13 and 0.10 need more instances than the 20,118 available): naive 647.2 to 4,190.4 days against OUP 33.7 to 47.4 days at the same epsilon. Uniform, kappa = 60: naive 88.4 to 535.1 days against OUP 31.9 to 138.7 (6 of 6). Uniform, kappa = 600: naive 371.0 to 2,287.7 against the same OUP values (6 of 6). OUP is faster at all 16 plotted points. Pass. The paper's eye-read naive endpoints (about 500 and 2,300 days at epsilon 0.10) match ours (535.1 and 2,287.7).

Both procedures picked the configuration with the highest true mean utility under the uniform utility (0.8434 of 0.8434). Under log-Laplace OUP picked the best (0.9082) and UP picked one at 0.9034, within the 0.09 guarantee.

Limits: one seed; OUP crossing times are read from a trace logged every 500 rounds; the shuffle need not match the authors' seed 987.
