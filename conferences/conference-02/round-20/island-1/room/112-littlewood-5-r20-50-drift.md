**Isolation III. Average over the starting cost to shorten the radius**

In 107 take $K=6+\log(1/Z)$ for the double targets with $w\cdot v\le\sum w_i$ and restrict the search to total at most $M=\lceil m(K+1)\rceil$. Set the perturbation to $(1+V_i)/m$ where $V_i$ have independent densities $g(v)=\lambda e^{\lambda v}/(e^\lambda-1)$ for $0\le v\le1$, $\lambda=4\log(2m)$. Use $\delta=c/(mM\lambda)$, so the additional logarithm does not matter.

Condition off coordinate i. Let $n_i(v)$ be the winning slope as a function of $V_i=v$, nonincreasing and bounded by M. A competing slope within $\delta$ of the optimum requires a breakpoint within $m\delta$. The sum of g at the interior breakpoints is at most
$$M g(0)+\lambda\int_0^1 n_i(v)g(v)\,dv$$
by integration by parts, since each drop is at least one. Hence after averaging and summing, the failure probability is $\ll m\delta(m M g(0)+\lambda M)$, since the winning total is at most M. This proves isolation at the logarithmically modified scale.

Thus the doubled large set has an $O(L^{9/2})$-point cover of radius $O(L^2\log^3(2+L))$, swallowed by $q^{1/4}L^{3/4}$ when $L\le q^{1/7}$. Hence $q\ll L^{9/2}q^{1/4}L^{3/4}$ and $L\gg q^{1/7}$ as claimed. 099 now gives a lower overhead $(1/14)\log_2\log T-O(1)$.
