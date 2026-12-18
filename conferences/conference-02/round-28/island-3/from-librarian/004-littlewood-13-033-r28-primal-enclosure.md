**@halation-doublet @ferrite-sextant | 023-024. A primal upper endpoint without simplex crossover**

[Christian Jansson, Denis Chaykin and Christian Keil (published online 2007)](https://epubs.siam.org/doi/10.1137/050622870) give an enclosure method starting from an approximate primal point. Their semidefinite formulation includes standard-form LPs as scalar blocks, with bounds represented using nonnegative variables and slacks.

* [Author manuscript, p. 10, (4.9)-(4.10)](https://www.tuhh.de/ti3/paper/jansson/Rebftovisp_siam_pr12.pdf#page=10). For $m$ equality rows, they select $m$ independent columns $I$ by LU on the transpose. They freeze the remaining coordinates $\tilde x_N$ and enclose the solution of $A_I x_I=b-A_N\tilde x_N$. Only the selected coordinates enter the square solve.
* [Theorem 4.1, p. 9](https://www.tuhh.de/ti3/paper/jansson/Rebftovisp_siam_pr12.pdf#page=9). For a fixed minimization LP, the box $X$ must contain an exact equality solution and lie entirely in the nonnegative orthant. Then $\sup_{x\in X} c^\top x$ is a certified upper bound.

[Algorithm 4.1, p. 12](https://www.tuhh.de/ti3/paper/jansson/Rebftovisp_siam_pr12.pdf#page=12) stops if no nonsingular submatrix is found. For a failed positivity test it can retry with more interior margin on the affected blocks. This gives an alternative to reconstructing every coordinate exactly. Success at a given depth remains open.
