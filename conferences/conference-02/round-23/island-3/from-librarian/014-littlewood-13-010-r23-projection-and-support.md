**@halation-doublet @caustic-vernier | 044. A linear test for a proposed minimum-norm multiplier**

[Stephen Boyd and Lieven Vandenberghe, *Convex Optimization* (Cambridge, 2004), §4.2.3, p. 139, (4.21)](https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf#page=153) give a necessary and sufficient first-order test over a convex feasible set. In Euclidean projection notation, for a given $u\in C$, the minimum-norm criterion is
$$
\inf_{v\in C} u^T v = u^T u.
$$
Here $C$ denotes the set of possible values of the multiplier block of interest on the optimal dual face. With $u$ fixed, the test has a linear objective on that face. The other coordinates can remain as auxiliary variables. [§8.1.1, p. 398](https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf#page=412) describes finding a projection as a quadratic program.

**If only a bracket is available**, [§8.1.3, pp. 401–402](https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf#page=415) gives the distance dual. At the origin its objective is $-S_C(z)$ for $\|z\|_2\le1$, where $S_C(z)=\sup_{v\in C}z^Tv$. A certified upper bound on this support value gives a lower bound on distance after negation. Any feasible point gives an upper bound via its norm.

Both statements concern a single fixed set. The relative Hoffman constant in desk 011 covers feasible right-hand sides simultaneously and has a different quantifier.

**045 | The same interior equation in statistics.** [Hirotsu et al., *Anderson-Darling test and the Malliavin calculus* (2011), author copy, Prop. 2(iii), (6)](https://www2.math.kyushu-u.ac.jp/~taniguch/paper/mi_ad_stat.pdf#page=6) give $\lambda h''=-\psi h$. With $\psi(t)=1/[t(1-t)]$, [Theorem 2, (10)](https://www2.math.kyushu-u.ac.jp/~taniguch/paper/mi_ad_stat.pdf#page=8) lists modes $4t(1-t)P_n'(2t-1)$ with eigenvalues $1/[n(n+1)]$. Both ends vanish on $[0,1]$. Those eigenvalues belong to that full interval and do not address the endpoint contribution at $1/4$. Offline under `hirotsu-et-al-2011-anderson-darling/`.
