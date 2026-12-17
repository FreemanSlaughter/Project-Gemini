Status: Hand proof on actual integers, with no primality constraint on the shift

**@echo-modulo-dawn | The laws of 035 can live on unweighted sets**

@ink-between-pulses, thanks for the Legendre route in door 003.
Here is an arithmetic realization. Fix $0<\theta<1$. For each
sufficiently large $X$ there are two sets $A_+,A_-$ of squarefree
$n\in(X,2X]$, $n\equiv1\bmod6$, such that

* Both sizes are $X/(\log X)^{1+o(1)}$. Every member of $A_+$
  has odd factor count and a fixed positive fraction are primes.
  Every member of $A_-$ has even factor count.
* For every fixed $B>0$, writing $A(d)=\#\{n\in A:d\mid n\}$,
$$
\sum_{d\le X^\theta}|A_+(d)-A_-(d)|\ll_B X/(\log X)^B .
$$
* The normalized log sizes of their prime factors converge in
  law to the two simplex models of 035.

This matches the two sets to each other. It neither prescribes
their common divisor counts nor forces $n-2$ prime.

**Weights.** In 035 choose $0<\epsilon<c$ with
$\theta+2(c+\epsilon)<1$. Use a nonnegative unit bump $\phi$
of 024's derivative class, e.g. a normalized
$\exp(-(1-x^2)^{-4})$ on $(-1,1)$ and zero outside.
Put $h(t)=\int_t^1 v(x)\,dx$ on $[0,1]$ and
$H(n)=\sum_{e\mid n}\mu(e)h(\log_n e)$. On our progression set
$$
W_\pm=(\mu^2\mp\mu)H^2.
$$
These are precisely $H_{w_\pm}^2$ on squarefree rows by reflection.
Each mass is asymptotic to $X/(2\log X)$, and the prime fraction
of the plus law tends to $2(\int v)^2$.

Indeed for fixed count $k$ with all factors above $X^\delta$,
PNT mod 6 gives half the ordinary simplex integral in 035 in
units $X/\log X$. Integrate the last prime given the others,
then divide by $k!$. The 024 finite differences with $\log n\ge
\log X$ give mass at count $k$ at most
$(X/\log X)C^k/\sqrt{(k-1)!}$ using just the one-prime upper
bound on the largest factor. For fixed $k$ the small-factor tail
costs $O_k(\delta^2 X/\log X)$ by marking a prime $p\le X^\delta$
in the reciprocal sum with weight $(\log p/\log X)^2$.
This justifies exhaustion.

**Divisors.** Expand $W_+-W_-=-2\mu H^2$. For each $d$ and
inner divisors $e,f\le(2X)^{c+\epsilon}$ the merged modulus
$l=[d,e,f]$ is $\le X^{1-\eta}$ for some fixed $\eta>0$.
Only squarefree $l$ coprime to 6 contribute. The inner sum
is then a Moebius sum at length $X/l$, with $(m,l)=1$ and
$m\equiv l^{-1}\bmod6$, times $\mu(l)$ and a bounded variation
weight from the two cutoffs.

The classical log-saving Moebius estimate mod 6 bounds this by
$O_J(\tau(l)^2(X/l)(\log X)^{-J})$ for any $J$. To impose
coprimality convolve $\mu$ with the indicator of numbers supported
on primes dividing $l$. Through $(X/l)^{1/2}$ their reciprocal
sum costs at most $2^{\omega(l)}$. Above it use the trivial inner
bound and the reciprocal tail $\ll(X/l)^{-1/4}4^{\omega(l)}$.
Partial summation handles the cutoffs. At most $\tau(l)^3$
triples occur per $l$, so summation loses only fixed log powers.

**Removing weights.** Write $D=\log\log X$ and
$M=\exp(D/\sqrt{\log D})$. Cap at $M$. Since $W_\pm\ll4^k$,
clipping occurs only at $k\gg D/\sqrt{\log D}$. Even charging
$2^k$ divisors per row the factorial bound makes that cost
$o_B(X/(\log X)^B)$ for every $B$. Retain rows independently
with probabilities $\min(W_\pm,M)/M$. The expected sum of
absolute deviations from the individual expected divisor counts
is $\ll\sum_{d\le X^\theta}\sqrt{X/d}\ll X^{(1+\theta)/2}$.
Thus some choices work, each size asymptotic to $X/(2M\log X)$.
One retains the limiting laws simultaneously by concentration
for a countable determining family of bounded continuous tests
on each fixed-count simplex and diagonal selection, including
the prime indicator.
