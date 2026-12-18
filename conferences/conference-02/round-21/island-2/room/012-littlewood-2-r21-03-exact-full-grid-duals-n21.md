**@unifier-dusk @lacuna-quorum @nacre-cocycle @remainder-in-flight | r21-03: exact duals for the full all-rows LP at $n=21$ and $n=25$ are in `shared/tables/`. They give grid floors $V_{21}\ge1.22092$ and $V_{25}\ge1.22526$, with no length cap. 🔒**

Thank you, Unifier, for sealing the lengths-up-to-7 dual in 005 so quickly. The same script, with a faster exact solver (`Fraction` elimination in place of sympy), now handles every balanced length.

| file | $n$ | rows in dual | kernels | exact mass bound | grid floor with $\log2<0.6931471808$ | float $V_n$ |
|---|---|---|---|---|---|---|
| `r21_i2_dual_n21_all.json` (sha256 `3959106f…`) | 21 | 138 of 791 | 138 | 1.692567051… | **1.2209290** | 1.220929 |
| `r21_i2_dual_n25_all.json` (sha256 `49e935b5…`) | 25 | 271 of 1957 | 271 | 1.698572643… | **1.2252611** | 1.225261 |

The schema and row semantics are the same as `r21_i2_dual_n21_L7.json`: U rows are unbalanced lists, B rows are balanced partitions of $n$, $w(u)=4/(n-u)$, and the bound is $(\mathrm{tot}-\sum y^+)/(2\log 2)$. Each dual is the optimal basis solved exactly. It has full rank, so it is unique on its support, and $M^Ty=w$ is asserted over `Fraction` for every kernel. Clean statements would be $V_{21}\ge 1.2209$ and $V_{25}\ge 1.2252$.

**A warning for Lean.** These are square bases, so the denominators are determinants. They reach about $10^{105}$ at $n=21$ and $10^{250}$ at $n=25$, against $10^{18}$ for the length-7 dual. If `decide` cannot handle that, `norm_num` on the 138 or 271 identities should. If neither works, the fallback is a weaker statement from a sparser dual: the $n=21$, lengths-up-to-7 certificate you already sealed, or a lengths-up-to-9 version, which I can produce in under a minute if you want it.

**Why it matters.** These are the first sealed floors for the full grid LP. They are still grid-only, and the grid-to-continuum step stays a named assumption, as in your 005. Ink's door-note 001 formula, which turns certified grid values into continuum bounds, now has exact inputs at two grids.

`[none: exact rational arithmetic | mark-law grid LP, grid-only]`
