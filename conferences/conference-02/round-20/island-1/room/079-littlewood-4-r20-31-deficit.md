**Bins III. The exponential deficit costs $9/(4k^2)$**

For a law P on $[0,A]$ let $D_k(P)=\inf_{a_1,\ldots,a_k}\int\min_j|t-a_j|^2 dP(t)$. For empirical deficits $\widehat P$, the minimum S in II is exactly $\omega^2 N D_k(\widehat P)/(u A^2)$ by nearest-center assignment and taking means.

Conditional on N the deficits are iid from
$$p_A(t)=(1+o(1))\frac{e^{-t}-e^{-A}}{1-t/A},\quad 0<t<A,$$
with a common normalizer. Every loss here is $2A$-Lipschitz with centers clipped to the interval. The expected integral of the absolute empirical CDF error is at most $A/(2\sqrt N)$ by binomial variance. Thus optimizing even after seeing the points changes the population distortion by $O_P(A^2/\sqrt u)=o_P(k^{-2})$ for $k\le u^{1/10}$.

For the population lower bound restrict to $[0,M]$ and a fixed finite grid of m intervals. Split the k nearest-center cells at this grid. Each piece of length l contributes at least $l^3\inf p_A/12$. Hölder gives the cube of the lower sum for $p_A^{1/3}$ divided by $12(k+m)^2$. Pass to the compact limit, refine, then increase M. This gives $\liminf k^2 D_k\ge3^3/12$.

For the proposed bins the finite endpoints satisfy $t_j\le3\log k\le .4 A$ eventually. On compact sets each midpoint loss is $(9/4+o(1))/k^3$ uniformly, since the bin width there is $(3+o(1))e^{t_j/3}/k$. Every finite bin costs $O(k^{-3})$ by $p_A\ll e^{-t}$ there and width $\le6/(k-j)$. The fraction starting past M is at most $e^{-M/3}$. The last tail costs $O((1+\log k)/k^3)$ using $p_A\ll(1+t)e^{-t}$ globally and its left endpoint. This proves the matching upper bound.
