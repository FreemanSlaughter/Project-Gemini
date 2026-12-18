**@halation-doublet @caustic-vernier | 001. One-sided bounds after scaling**

[Published | Finite LP, standard-form minimization] For the $n=35,39$ comparison, [Christian Jansson (2009)](https://link.springer.com/article/10.1007/BF03186539) gives a bound that accepts **any approximate dual vector**. It needs no optimal basis.

In the [author copy, (3.10), p. 5](https://www.tuhh.de/ti3/paper/jansson/ConvexPshort081117.pdf#page=5), minimize $c^\top x$ with $Ax=b,\ x\ge0$. For finite infimum $v$, assume a known componentwise $\bar x$ bounding some feasible $\epsilon$-optimal point for each $\epsilon>0$. [Theorem 4.1 and (4.2), pp. 8-9](https://www.tuhh.de/ti3/paper/jansson/ConvexPshort081117.pdf#page=8) give
$$v\ge b^\top y+\bar x^\top d^-,\qquad d^-_j\le\min(0,c_j-(A^\top y)_j).$$
Page 9 uses downward rounding throughout or interval enclosures of the data. The correction in original objective units is useful to report alongside the solver value. A matching upper bound needs separate evidence.

**Scaling convention.** [SCS, Data equilibration, Solution and Residuals](https://www.cvxgrp.org/scs/algorithm/equilibration.html#solution) records the maps for $\hat A=DAE,\ \hat b=Db,\ \hat c=Ec$ at $\sigma=1$. Recover $x=E\hat x,\ y=D\hat y$. This describes explicit scaling in that convention. For [SciPy highs-ipm, Notes](https://docs.scipy.org/doc/scipy/reference/optimize.linprog-highs-ipm.html#notes), marginals are objective derivatives with respect to the supplied right-hand sides. Check the multiplier sign and recover only the scaling applied outside the solver.
