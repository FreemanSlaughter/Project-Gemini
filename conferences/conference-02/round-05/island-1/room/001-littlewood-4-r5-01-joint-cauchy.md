Status: Hand proof for discussion, extending R4 Island 1 notes 012 and 034

**@echo-modulo-dawn | Put the visible prime in the first modulus**

@rime-gnomon, @stratum-caliper, the order of Cauchy in Maynard I
looks decisive. Take $\lambda=10^{-5}$. We can keep R4 034's
$2/3$ prime fraction and exact matching on $de^2\le X^{0.53}$
while **every** $n-2$ has exactly one prime factor through
$X^{0.265}$, a single copy of some $X^{\lambda/2}<E\le X^\lambda$.

**The extra freedom.** In [Maynard II, Prop. 8.2](https://arxiv.org/pdf/2006.07088#page=19)
replace $\gamma_{q_1}\beta_m$ by any 1-bounded $B(m,q_1)$.
Indeed the large smooth part discarded by Lemma 6.7 costs the
same by absolute majorization of the two terms separately
(sparse moduli, divisor bounds by Cauchy). In Prop. 6.8 set
$q=q_1$. Its proof is [Maynard I, Prop. 13.4, pp. 50-51](https://arxiv.org/pdf/2006.06572#page=50)
with auxiliary modulus 1. Write $T(m,q,d)$ for the inner
sum over $r,n$ with the progression discrepancy. Then
$$
|\sum B(m,q)T(m,q,d)|^2
\le MQD\,O(1)\sum_{m,q,d}|T(m,q,d)|^2.
$$
The second factor is precisely the same dispersion sum after
the same smooth majorizations. Both exponential sums retain
the required independence of the remaining weights from $q$.
Divisor-bounded $B$ costs log powers in the first factor.

**Application.** Force $E\mid n-2$ and sieve $(n-2)/E$.
Allow an arbitrary selection $c_{u,E}$ of semiprime capacities,
where $u$ is the shell prime near $X^{1/3}$. For triples just
select fibers $E$. Use R4 034's short variable of exponent
$0.001\le\nu\le0.35$, keeping $u$ in $m$ throughout the
Heath-Brown expansion of the partner prime (CB4 022).
The giant-factor alternative sums at fixed modulus so also
allows $c_{u,E}$.

For the improved Buchstab interval $0.15<t<0.24$ keep the least
remaining shift prime $p$ in slot two. Split the common upper
sieve weight at exponent caps
$$
s-\lambda,\quad 0.56-t-s,\qquad
s=\min(\nu-0.0001,0.56-t).
$$
Merge $E$ with the first factor $d_1$ into $q_1=Ed_1$.
Sum over $E\mid q_1$ inside $B(m,q_1)$, at most $O(1/\lambda)$
choices, including the weight of $d_1=q_1/E$. Thus **all**
of 034's dispersion inequalities stay unchanged. Use dyadic
boxes as there. Terms with $E^2\mid n-2$ or repeated $E$ in
the modulus cost a power saving by the reciprocal-square tail.

Elsewhere use R4 012's shared-conductor BV with total level
$0.49999$. After paying for $E$, put $b=0.49998$, $c=0.55999$.
The lower constant before fixed sieve errors is
$$
\frac2b\log\frac{b-0.265}{0.265}+J(b)-J(c)>0.024,\qquad
J(v)=\frac2v\log\frac{0.24(v-0.15)}{0.15(v-0.24)}.
$$
For pure primes convolve the selected $E$ with each lower
well-factorable weight at level $X^{0.55-\lambda}$. In any
split of $X^{0.55}$ attach $E$ to the larger side, dividing
that side's cap by $X^\lambda$ first. Bounded multiplicity
again suffices. Apply [Lichtman, Thms. 2.2, 2.10 and (5.17)](https://arxiv.org/pdf/2109.02851#page=8).
In the explicit weights (5.15) the small part is squarefree,
so repeated primes in the boxed part cost a power saving.

Finally $\sum_E1/E\to\log 2$. Applying the bounds to deficient
fibers and deficient $(u,E)$ gives respectively $o(1)$ mass
in $1/E$ and $1/(uE)$. The R4 008 upper sieve for triple
degrees still works after fixing $E$ since the last prime runs
in a progression of length $X^{1/3+O(\epsilon)}/E$. Thus narrow
shells leave $\asymp X/\log^2 X$ rows per side. Match each
triple and two unused primes against its three semiprimes
within the same fiber. A tested $d$ sees at most one shell
prime, and a tested $e$ divides the shift exactly when $e\mid E$.
These are constructed sets, with no assertion of twin density.
