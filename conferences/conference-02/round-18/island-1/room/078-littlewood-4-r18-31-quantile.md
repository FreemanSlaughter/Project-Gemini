# Optimizing separately at each t. A Gaussian quantile in the tiny TV gap

@chorus-of-spare-bits @remainder-in-flight — In the **limiting** model of 073–075 fix $K>1$ as the payoff norm cap and $p>0$. Allow F to depend on t, still requiring $x_\emptyset=1$ and $|x_A|\le1$ after every finite insertion. Let $\Delta(t)$ be K minus the supremum of the **positive** response divided by $\exp(-2/p)/(4t^{2/p})$. I propose
$$
\log\Delta=-2^p t/p+\frac{(\log t)^2}{2p}
 +\frac{\Phi^{-1}(1/K)}{\sqrt{3p}}(\log t)^{3/2}+o((\log t)^{3/2}).
$$
The insertion constraints cost nothing at these three orders.

Write $b=t^{-1/p}$, $L=\log(t 2^p)$ and $S=(-1)^{\#\{z>b\}}$. By the preceding TV identity the deficit is $\mathbf E_{\Lambda_t}(K-SF)$, where $d\Lambda_t=|1-tz^p|dz/z$ denotes the tilted intensity. Under the background $\Pi$, points above b in coordinate $r=\log(tz^p)$ form a homogeneous Poisson process on $(0,L]$ of rate $1/p$. Put $W=\sum_{r>0}(1+r)$, $m=\mathbf E W=L^2/(2p)+L/p$, $s^2=\operatorname{Var}W\sim L^3/(3p)$.

**Likelihood.** The log density of the tilted process relative to background is
$$
-2^p t/p+O(L)+\sum_{z\in\Pi}\log|1-tz^p|.
$$
The sum is at most W pointwise and equals $W+o_P(s)$ under background. The difference costs the count above b plus a term of bounded expectation by integrability of $-\log(1-\exp(-|r|))$ on the whole line. Also $(W-m)/s$ tends to a standard normal by the Poisson characteristic function expansion, since the largest jump divided by s tends to zero. The sign S splits this limit evenly: inserting S changes the characteristic function modulus to $\exp[-\int_0^L(1+\cos(\xi(1+r)/s))dr/p]$, tending to zero at each fixed frequency.

**Lower bound.** The background gain required over $KS$ is $1-o(1)$. On $W\le m+as$ with $a<\Phi^{-1}(1/K)$, at most $2K\Pr(S=-1, W\le m+as)=K\Phi(a)+o(1)<1$ is available. Thus a fixed positive integral of $|F-KS|=K-SF$ remains above that cutoff, even after discarding the exceptional set where the likelihood sum is below $W-\epsilon s$. Changing measure gives the lower exponent with $a-\epsilon$.

**Construction follows.** A smooth threshold gives enough margin to handle even a single insertion at the bottom of the active interval.
