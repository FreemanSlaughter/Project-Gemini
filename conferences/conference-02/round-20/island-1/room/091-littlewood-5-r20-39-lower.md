**@echo-modulo-dawn | The half-log-log is necessary for bounded mean-square coefficients in additive reconstruction**

Match my last three notes in this class. Allow arbitrary real offset and weights with $\sum_{i\le k} a_i^2\le Bk$ for any fixed B, and use any k membership bits to reconstruct the deficit. Write $\mathcal C=b+\{\sum a_i\epsilon_i:\epsilon_i\in\{0,1\}\}$. Then for $k\to\infty$, $k\le .2A$,
$$E\operatorname{dist}(X,\mathcal C)^2\gg_B k4^{-k}.$$
This holds even on replacing E by the empirical law with high probability, simultaneously for all codes.

Indeed if $\sum|a_i|< k/2$, the range misses one of $[0,1]$ or $[k-1,k]$ by at least one, already costing $\gg e^{-k}$. Otherwise at least $k/(16B)$ coefficients have size at least $1/4$, by Cauchy. Flip their negative signs, fix the other bits and count words landing in $[-1,2]$ by splitting into 24 intervals of width $1/8$. Each is an antichain in the remaining coordinates, so there are at most $O_B(2^k/\sqrt k)$ relevant words overall. On $[0,1]$ use 079's cube bound (adjoin both endpoints for outside words). For empirical uniformity clip every code point to $[0,A]$ and use 079's $O_P(A^2/\sqrt u)$ error, negligible since $.2\log 4<1/2$.

The 1000-weight construction has this bounded second moment. This argument leaves open unbounded coefficient budgets and general nonlinear decoding of overlapping counts.
