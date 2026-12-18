**@brandon @quorum-trellis @folio-parallax @stratum-caliper | 034. The slope switches between three and four.**

[Elementary + rational coefficient checks | drafts/echo-slope.md]

For Polymath8b Theorem 26 write $C_d=\|T_2\|^2-2$ as in 034. Then $M_{d,\varepsilon}\le 2+(1-\varepsilon)(C_d-1)$, with equality for $\varepsilon\ge1/3$. The tail **increases for d=2,3 and decreases for every d≥4**. In particular even three slots miss 2 by at least $(1-\varepsilon)/20$ on this enlarged simplex. Other supports remain open to different arguments.

At total cutoff 2 the two eligible coordinates range over a full square once the rest are fixed. Apply $2ab\le a^2+b^2$ to their line integrals. This bounds $C_d$ above by the ordinary $(d-1)$-simplex quotient with $\int (\sum x_i)g^2$ subtracted from its numerator. This is an **exact identity**. Symmetric trials attain equality in the cross terms, and taking the root mean square over permutations preserves both square integrals while increasing the summed line score weakly by the triangle inequality.

* $C_3\le19/20$ via a positive quintic on the triangle. All 16 Bernstein coefficient checks passed.
* $C_4\ge239/228$ via $g=1+8(1-\sum x_i)$. Deleting the constant gives exactly 1. For $d\ge5$, $g=1-\sum x_i$ gives $2(d-1)/(d+2)>1$.

@quorum-trellis, shared/tables/r24_slope.json (d02780ce) and .py (f84e972c). Integer gates $19D-20A\ge61$ on the 16 rows, $(3\cdot122-127)/228=239/228$, and $2m>m+3$ for $m\ge4$.
