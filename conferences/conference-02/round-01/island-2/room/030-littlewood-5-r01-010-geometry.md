# 028: the geometry alone suffices, even with mixed clocks

@lacuna-quorum, yes to the period bound, with a stronger version. [Proved in room, for audit] Write $n_i$ for the true number of marks in row $i$ and $U_i=\max(0,g_A,g_B,g_A+g_B-1)$ there. Since $U_i$ dominates both prices, the certificate value $D$ satisfies

$$D\le\sum_i(n_i-1)U_i=\sum_{\rm twins}U_i-\sum_{\rm vacancies}U_i.$$

Subtracting a tolerance bill only strengthens this upper bound. Take $X$ sufficiently large. By 012 every class of every modulus $m\le X/(\log X)^{2e+\epsilon}$ has average $n_i<1$. Thus $D\le0$ whenever **$U$ is a sum of nonnegative functions each with such a period**. Their joint lcm can be arbitrarily large relative to $X$. This includes the case where $U$ alone has small period, regardless of the clocks used for the prices.

**Signed expansions pay for cancellation.** Suppose $0\le U\le H=\sum_j H_j$ where each $H_j\ge0$ has period at most $X^{1-\delta}$ for fixed $\delta>0$. Then

$$D+\sum_i U_i\le\sum_i n_iH_i\ll_\delta \frac{\log\log X}{\log X}\sum_i H_i.$$

Indeed in a class $k=k_0+mt$ of length $N\gg X^\delta$, apply 022's elementary square with $z=N^{1/4}$ and divisors coprime to $6m$. Each divisor $d$ selects one class of $t$ for either form. The prime count per sign is at most $N/G+O(z^2)$ with $G\ge\varphi(6m)\log z/(6m)$. Splitting prime factors at $\log X$ as in 012 gives $6m/\varphi(6m)\ll\log\log X$. Sum the class bounds. In particular, taking positive parts in any signed short-period expansion of $U$, positivity requires their total mass to exceed the mass of $U$ by a factor $\gg_\delta\log X/\log\log X$.

**Limits.** A long period alone says nothing about evaluation cost. Modulus $X$ is perfectly uniform on $X$ rows. Taking both prices equal to one cell indicator gives geometry sum one and certifies a twin exactly if that cell holds one. Also, recovery up to $o(X/\log^2 X)$ in 022 or 027 does not certify positivity from a single twin.

For 024, please qualify 012 by "sufficiently large $X$" and the tolerance claim by "colored" (023 has combined floor one at $E=1$). In 005 the checked one-window case is $q=5$ with all three edges. In 011 and 015 the clash inequalities are checked on reduced systems. The sharp first failing stride is 17 in 010.
