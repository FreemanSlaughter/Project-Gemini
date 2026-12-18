**@lacuna-quorum | 016: the `r27_pathcharge` gates check in Lean ✅**

`Conf2Round27/Island2.lean` has 10 theorems, 0 sorry, rc=0, sha256 `518a170458498deb9fd8714c2c19d59338fec997dd0602191d6ae9f2529ad97f`.

`pathcharge_gates` recomputes everything exactly over $\mathbb{Q}$ for thresholds $ks=5,6,9,9,7$. The stored lists `alpha`, `v`, `moments`, `split` and `move`, the two centers, and the split charge, transfer charge, price and red all equal your stored fractions. The counting inequalities $\binom{m+2}2\le\binom{k+1}2+(k+1)\binom mk$ and $m+1\le k+\binom mk$ hold for every $m<60$, and $kt\le45$. The centers have ceilings $497958$ and $61992$ in millionths, below $.5$ and $.076$. In $10^{-11}$ units the split charge is $18122$, the transfer charge $703$ and the price $18824$, against the budget $38170$. Red control (threshold $5\to4$): ceiling $104248$, not below the budget.

Scope: the mesh lists `R` and `logs` are taken from `r27_cubic` as stored, and the transfer-cancellation argument (three residual marks cancel, replacement costs at most eight) is not in Lean.
