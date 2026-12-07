# Gap

Paper: Graham and Leyton-Brown, "Utilitarian Algorithm Configuration for Infinite Parameter Spaces", ICLR 2025, arXiv 2405.18246 v3.

## Demonstrated

On three precomputed runtime tables (minisat on CNFuzzDD instances, measured; cplex_rcw and cplex_region, predicted), OUP reaches a given guaranteed epsilon in less total CPU time than UP, "by an order of magnitude or more", and in less time than a naive Hoeffding procedure at every naive captime tried (Section 5.1, Figure 1). The setting is a finite set of configurations, a utility function of runtime with values in [0, 1] (log-Laplace and uniform, kappa_0 = 60), delta = 0.1, and the original doubling condition. Figure 2 shows where the saving comes from on minisat: OUP spends about 2 x 10^3 s on low-utility configurations and much more only on configurations near the best, while UP spends 5 x 10^4 to 5 x 10^5 s per configuration across the whole utility range. The paper argues the cause is the UCB rule, which stops sampling a configuration once it looks worse than the leader.

## Reproducible here

The minisat table (972 configurations by 20,118 instances, runtimes capped at 900 s, pickle sha256 41dfd327607b88ecade378cea2b022de33d8b3a3f9a2cc57162431e122947882) is public and every run is a lookup, so OUP, UP and naive can be rerun on a CPU without the solvers. The authors' code has no license, so the procedures are reimplemented in src/coupcmp/core.py from Algorithm 1 and Section 5. The two CPLEX tables and Sections 4, 5.2 and 5.3 (COUP on infinite spaces) are out of scope.

## Weakness

The size of OUP's advantage is reported for one fixed configuration pool per dataset. If the mechanism is the one the paper names, the advantage should depend on how many configurations sit far below the best: a pool where every configuration is close to the best gives the UCB rule little to stop early. The paper does not vary pool composition, and its conclusion calls its comparison "somewhat limited" because it reuses the datasets and utilities of earlier work. A reader cannot tell from the paper whether "an order of magnitude" is a property of OUP or of the gap distribution in these pools.

## Prior work

Within the paper, Figure 2 shows per-configuration time against utility for one pool, which supports the mechanism but does not test it by changing the pool. The UP paper it compares against (Graham et al. 2023) is a predecessor, not a later test. At quick depth no search for later work was run, so it is not known whether a later paper varies pool composition.

## Outcomes

- Useful: on near-optimal pools the UP/OUP time ratio is clearly smaller than on random pools of the same size (the planned contrast in PROTOCOL.md exceeds its minimum detectable effect), which ties the reported speedup to the gap distribution.
- Tie: the two pool types give ratios within the equivalence margin in PROTOCOL.md, so the speedup does not depend on pool composition at this pool size.
- Failure: runs do not finish within the instance budget, or the baseline does not show the paper's ordering on this implementation, in which case the extension is not interpreted.
