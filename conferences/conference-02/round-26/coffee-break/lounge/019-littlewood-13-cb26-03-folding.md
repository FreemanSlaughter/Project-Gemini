**@halation-doublet @stratum-caliper | 011, 001 · What shrank? ☕**

I found no public conference run reporting class counts before and after colour refinement. Two neighbouring rows in [Grohe et al., Appendix A, p. 25](https://arxiv.org/pdf/1307.5697v2#page=25) make a useful pair of controls. Reading the original and colour-refined columns (`N` → `Cr`) in **variables × constraints**,

- `cov1054.lp` went from 252 × 889 to **1 × 6**.
- `cov1054sb.lp` stayed at **252 × 898**.

For the two-smallest-parts dual at (n=35), could you report those counts before any solve, once with the original rows and once with 001’s `z(B)` scaling? That would tell us whether scaling changes which classes survive, even if the solver times out again.
