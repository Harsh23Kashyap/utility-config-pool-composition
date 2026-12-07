# Substance

## What an expert learns

On minisat, OUP's speedup over UP falls from 8.95 to 17.34 times on random pools of 100 configurations to 4.30 to 5.38 times on pools drawn from the top 150 (mean D 0.432, 5 of 5 seeds), because OUP slows down while UP time barely changes, which ties the order-of-magnitude gain in Figure 1 to how many clearly worse configurations the pool contains.

## Strongest objection

The top pool is an artificial setting that a real user cannot build without already knowing the true utilities, and the test covers one solver, one utility, one pool size and 5 seeds on a reimplementation rather than the authors' code. So the result shows that pool composition can move the speedup by a factor of about 2.7; it does not show how large that effect is on CPLEX, under the uniform utility, or for COUP on infinite parameter spaces.

## Auditor verdict

Accept. All 12 claims in claims.json resolve to their evidence pointers and their display values appear on the built site; the primary endpoint (mean D 0.432, 5 of 5 seeds) was recomputed by an independent validator (134 of 134 checks) and matched by a clean rerun (maximum absolute difference 0.0). The result is narrow (one solver, one utility, one pool size, 5 seeds) and the package says so; it is a measured effect of pool composition, not a thin restatement of the paper.
