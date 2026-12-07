# Paper selection

Speed-first rule for this package: shortlist at most 2 papers, take the first that passes the feasibility gate, and look at up to 2 more only if neither passes. Gate: CPU-only Apple laptop, free tools, pip or npm code, public data, primary experiment under about 15 minutes per run (30 minutes with its clean rerun), estimated conservatively. Candidates were taken from the publication list at https://www.cs.ubc.ca/~kevinlb/publications.html on 2026-12-02. He did not name or offer a paper. Candidates 1 and 2 both failed, so candidates 3 and 4 were checked; candidate 3 passed.

## Candidate 1: ElementaryNet: A Non-Strategic Neural Network for Predicting Human Behavior in Normal-Form Games

- Venue and year: AAAI 2026. arXiv: https://arxiv.org/abs/2503.05925 (v3).
- Authors: G. d'Eon, H. Murad, K. Leyton-Brown, J. R. Wright. Leyton-Brown is third of four authors; first author d'Eon is listed as his current graduate student on his homepage.
- Code: https://github.com/gregdeon/elementarynet (commit 69005d68b367b8cab4a51327ae00061d2c545d90). No LICENSE file in the repository and no license field in setup.py.
- Data: aggregated human play in normal-form games bundled in the repository, taken from Wright and Leyton-Brown (2019), Fudenberg and Liang (2019) and Chui, Hartline and Wright (2023). No license stated for the bundle. The data are released counts of play per game, with no individual identifiers seen in the file list.
- Gate: authorship pass; access pass; artifact fails the pip-code preference (unlicensed, so it would stay private and the model would need a reimplementation); data pass with no stated license; compute fails. The released commands train every model for 50,000 epochs on 50 cross-validation seeds (scripts/commands.py), and the paper's claim that ElementaryNet and GameNet are statistically indistinguishable needs that many neural fits. A reduced run would drop the statistical comparison, so the scale where the effect still shows does not fit in 15 minutes. Result: fail.
- Substance (not scored past the gate failure).

## Candidate 2: Practical, Utilitarian Algorithm Configuration

- Venue and year: AAAI 2026. arXiv: https://arxiv.org/abs/2510.14683 (v2).
- Authors: D. Graham, E. Rojas Velez, K. Leyton-Brown. Leyton-Brown is last author; Graham is listed as his current graduate student.
- Code: the paper's source names https://github.com/drgrhm/practical-coup. On 2026-12-02 that URL returned HTTP 404 and a clone asked for credentials, so the code is not public.
- Data: a SAT Competition runtime dataset listed on https://www.cs.ubc.ca/~drgraham/datasets.html (about 500 KB, no license stated).
- Gate: authorship pass; access pass; artifact fail (code not public). Result: fail.

## Candidate 3: Utilitarian Algorithm Configuration for Infinite Parameter Spaces

- Venue and year: ICLR 2025. arXiv: https://arxiv.org/abs/2405.18246 (v3, PDF sha256 cf3b79e45a1b28481285d35ad008bc20106f3ee9ea27cb8f10d8a1777092e39d).
- Authors: Devon R. Graham and Kevin Leyton-Brown, both Department of Computer Science, University of British Columbia, per the paper's author block (main.tex in the arXiv source). Leyton-Brown is second of two authors.
- Code: https://github.com/drgrhm/coup (commit 8f55ae6b39dab91f9a6dff0308fa8ee847295358). No LICENSE file. Pure Python, needs only numpy and matplotlib from pip. Because it is unlicensed it stays in private/ and the public package reimplements OUP, UP and the naive baseline from the paper's Algorithm 1 and equations.
- Data: dataset_icar.zip from the first author's UBC page, https://www.cs.ubc.ca/~drgraham/datasets/dataset_icar.zip (1,054,964,827 bytes per the server's Content-Length; not yet downloaded). No license stated on the page. It holds precomputed solver runtimes (minisat on CNFuzzDD instances, and two CPLEX sets), so no people data are involved and no ethics review of human subjects applies. The minisat file is a Python pickle, which can run code when loaded; it will be loaded only in an isolated environment with no credentials, after a first look at its opcodes.
- Gate: authorship pass; access pass (arXiv open access); artifact pass with caveat (pip dependencies only, unlicensed so private use plus reimplementation); data pass (public, no license stated, about 1 GB into the shared cache); compute pass on estimate. The experiment replays a runtime table: every "run" is an array lookup (environment.py), and wall-clock time is not measured, so this is not a timing study. My estimate for the Figure 1 minisat comparison (OUP, UP and the naive baseline, two utility functions) is under 15 minutes on a CPU, but I have not run it; the estimate is unverified until the first run. Scale: one dataset of the paper's three keeps the comparison the paper makes, OUP against UP at the same epsilon.
- Substance: scientific value 22/30 (an order-of-magnitude claim about a configuration procedure with optimality guarantees); centrality 22/25 (his line of work on utilitarian configuration with his student); headroom 15/20 (the conclusion says the comparison uses only the datasets and utility functions from earlier work); scale invariance 13/15 (the comparison is per dataset, so one dataset still shows it); application and fit 7/10 (CPU-only replay, count and time outputs). Total 79/100.

## Candidate 4: How to Evaluate Behavioral Models

- Venue and year: AAAI 2024. arXiv: https://arxiv.org/abs/2306.04778.
- Authors: G. d'Eon, S. Greenwood, K. Leyton-Brown, J. Wright.
- Code: no code URL found in the arXiv source bundle. Not checked further, because candidate 3 passed first.
- Gate: artifact not verified. Result: not chosen.

## Chosen paper

Chosen paper: Utilitarian Algorithm Configuration for Infinite Parameter Spaces (Graham and Leyton-Brown, ICLR 2025, arXiv 2405.18246 v3). It is the first candidate to pass the gate. The reproduced result is Figure 1 on the minisat dataset: the epsilon each procedure (OUP, UP, naive) can guarantee as a function of total simulated CPU time, under the log-Laplace and uniform utility functions with kappa_0 = 60 and alpha = 1.
