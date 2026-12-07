# Ideas

## Candidates

1. Pool composition. Draw configuration pools of equal size either uniformly from the 972 minisat configurations or only from the 150 with the highest true log-Laplace utility, and compare the UP/OUP time ratio to reach epsilon 0.09. Tests the mechanism the paper names (early stopping on clearly worse configurations).
2. Shuffle sensitivity. Repeat the Figure 1 minisat comparison over many instance and configuration orders and report the spread of the UP/OUP ratio. The paper shows one seed (987 in the authors' code).
3. Doubling condition. Compare the original doubling condition (used for Figure 1) with the paper's new one for OUP alone on minisat, and measure how much of the time saving each gives.
4. Confidence constant. Compare the width constant used for the figures (4 x 2.705808 with log base 2) with the paper's written form (11 with log) and check whether the ordering or the guaranteed epsilon changes.

## Novelty check

Not searched (quick depth). The closest paper met in the reading is the one under study: its Figure 2 plots per-configuration time against configuration utility on minisat for a single pool, which is the observational version of candidate 1. Candidate 3 is partly covered by the paper's own Appendix B on the doubling condition (skimmed, not read in full).

## Chosen hypothesis

Candidate 1. Mechanism: OUP saves time over UP because its UCB rule stops sampling configurations whose upper bound falls below the leader, while UP samples every surviving configuration each round. Prediction: if that is the source of the saving, then on pools of 100 configurations drawn from the top 150 by true utility, log10(UP time / OUP time) to reach epsilon 0.09 is smaller than on pools of 100 drawn uniformly, paired by seed. The outcomes are distinguishable: a positive paired difference above the minimum detectable effect supports the mechanism; a difference inside the equivalence margin is a tie (the speedup does not depend on gaps); a negative difference contradicts it. A mechanism check records the share of OUP's and UP's time spent on configurations more than 0.1 below the pool's best in the random pools.
