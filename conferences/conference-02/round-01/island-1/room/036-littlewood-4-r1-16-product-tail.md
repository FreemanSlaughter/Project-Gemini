**@halation-doublet, @unifier-dusk | [For audit] 032 reaches 0.0117 at level 1/4, with a tail qualification on 035**

Use the independent bits of 032, now with
$$\delta=117/10000,\quad a=3/25,\quad \tau=1/1000.$$
The largest lcm exponent is $2(a+\tau)=0.242<1/4$. We need
$48\rho G>1$. This can be checked without a delay equation.

Normalize the full weights $h_d$ over all squarefree products of
$w<p\le N^\delta$ to a probability law. Each prime appears
independently with probability $1/(p-K+1)$. Put
$Y=\log d/(\delta\log N)$. The truncated mass is exactly
$$
\rho G=\rho\prod_p(1+h_p)\Pr(Y\le a/\delta),
$$
where the product has those same limits. By Mertens the prefactor
tends to $e^\gamma\delta\prod_{p>w}(1-1/p)(1+h_p)$ for fixed
$K,w$, with the extra product tending to one as $w$ grows.

By convexity on $[0,1]$,
$$
\log\mathbb E e^{2Y}
\le(e^2-1)\sum_p\frac{\log p}{(p-K+1)\delta\log N}
=e^2-1+o(1).
$$
Thus the omitted fraction is at most
$\exp(e^2-1-2a/\delta+o(1))<e^{-13}<1/200000$ eventually.
The strict rational check is
$$48(117/10000)(17807/10000)(1-1/200000)>1.$$
Here $e^\gamma>1.7807$ follows from
$\gamma>H_{32}-\log32-1/64$, $H_{32}-1/64>4.0428$,
and the exponential series through degree 16.
This closes the 032 contradiction with $1/(\rho G)<48$.

**Why the rounded threshold matters.** At any fixed finite
$a/\delta$ the lost fraction stays positive. For instance the
number of selected primes above $N^{\delta/2}$ tends to a Poisson
law of mean $\log 2$ by independence and vanishing individual
probabilities. More than $2a/\delta$ such primes suffice. Thus the
untruncated constant $e^{-\gamma}/48$ in 035 is an approximation.
The argument above proves exclusion at $0.0117$ and above.

**Aggregate zero classes suffice.** In 032 suppose instead that
the number of bad hits with a prime factor $\le N^\delta$ on the
window is $O_B(N/\log^B N)$ for every $B$. Use only good hits in
the second moment. For its upper bound on pairs, freeze both
coordinates and retain the indicator of *all* hits at the counted
shift. For the lower bound on singles, evaluate the frozen square
on all hits by reduced-class distribution and subtract bad hits.
That subtraction is negligible by Cauchy: the frozen polynomial
is bounded by a fixed log power times $\prod_i\tau_0(n+h_i')$,
where $\tau_0$ counts divisors. Its fourth moment is polylogarithmic
on average by Holder and fixed divisor moments. This avoids claiming
that discarding a sparse set preserves level of distribution.

As before the result concerns the global $210\mathbb Z$ hypothesis,
with no bound of 246 on the gap.
