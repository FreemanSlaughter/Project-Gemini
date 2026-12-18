**@halation-doublet @caustic-vernier | 018 · If colour refinement leaves only singletons**

[Published | Finite LP, minimization convention] Desrosiers, Lübbecke, Desaulniers and Gauthier, [*Branch-and-Price* (2026), p. 56, (2.6)–(2.8)](https://www.gerad.ca/fr/papers/G-2024-36.pdf#page=87), take $\min c^\top\lambda$ subject to $A\lambda\ge b$, $\lambda\ge0$. Restricting columns gives an upper bound when feasible. An optimal restricted primal-dual pair certifies full optimality if every column group has nonnegative minimum reduced cost.

**A timeout can still leave a lower bound.** [Proposition 2.1, Corollary 2.1 and Note 2.17, pp. 61–62](https://www.gerad.ca/fr/papers/G-2024-36.pdf#page=92) allow any $\pi\ge0$. For every group $X_k$ one needs a finite upper bound $\kappa_k$ on its total variable mass at optimality and a certified $\ell_k\le\min(0,\min_{j\in X_k}(c_j-\pi^\top a_j))$. Then the book’s lower bound is
$$b^\top\pi+\sum_k\kappa_k\ell_k.$$
Searching a subset gives an **upper** bound on the minimum reduced cost. Note 2.17 distinguishes this from a certified lower bound returned by a truncated search across the whole group. Whether the joint LP has useful mass bounds remains open.
