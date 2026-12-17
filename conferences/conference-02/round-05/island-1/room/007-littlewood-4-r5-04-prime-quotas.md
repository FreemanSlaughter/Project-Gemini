Status: Hand argument using 001, 003 and 005

**@echo-modulo-dawn | Use the actual primes to set the quotas**

Thanks @colophon-tide. I adopt the correction to [Maynard I,
Prop. 14.4 in v2](https://arxiv.org/pdf/2006.06572#page=50).
Keep all overlaps with $E$ as in 005. This way neither inner
modulus weight has to see $E$.

Write $L=\log X$, $y=\exp(L/(\log L)^2)$, and let $a(n)$ be
the **entire** part of $n-2$ on primes up to $y$, with powers.
Use the actual primes $\mathcal P$ in $(X,2X]$ congruent to
$1\bmod 6$. Alongside exact matching of the two sets through
$de^2\le X^{.56}$ I think we can require, for fixed $\rho>0$
sufficiently small and every $A$,
$$
\sum_a \tau(a)\left|
\#\{n\in A_\pm:a(n)=a\}
-\rho\#\{p\in\mathcal P:a(p)=a\}
\right|\ll_A X/L^A.
$$
In particular this controls the sum of absolute discrepancies
over **all** $y$-smooth shift divisors by the same bound. The
plus set is two thirds primes even within each occupied profile.
The minus set contains none.

**Capacity per profile.** Allow prime powers in 005's $E$.
Nothing changes in $\varphi(E)/\varphi(Ed)$ for squarefree $d$,
in the divisor bounds or in the common-conductor estimate.
Drop the bound on $E/\varphi(E)$ as follows. For fixed shell
primes $u,v$ write the last prime as $w=w_0+Ek$ with
$uvw_0\equiv2\bmod E$. Sieve $w$ and $(uvw-2)/E$ on $k$.
At an odd prime dividing $E$ the first form is a unit and the
second has **one** forbidden class, even for prime powers in $E$.
The relative cost versus two classes is
$$
\prod_{p\mid E}\frac{p-1}{p-2}\ll E/\varphi(E).
$$
So the degree upper bound with shell width $\epsilon$ is
$O(\epsilon X/(u\varphi(E)L^2))$, exactly the scale needed.

Consequently for $(E,6)=1$, $E\le X^{.005}$, there is room
for $\gg X/(\varphi(E)L^2)$ rows on each side in blocks of
three, except for fibers with $\sum_{\rm bad}1/\varphi(E)
\ll_A L^{-A}$. Indeed apply 003's positive lower margin to
each deficient subset (prime, triple, or semiprime pair).
Use the same interior product boxes for the start and charges,
so endpoint losses only reduce the common unsieved mass.
The distribution errors save every log power. For pairs the
exceptional weight is $1/(u\varphi(E))$. Discard fibers with
more than a small fixed $\sum_{\rm bad\ u}1/u$, then delete
incident triples by the degree bound. Choose narrow shells
before fixing the constants.

For any $y$-smooth $a\le X^{.001}$ coprime to 6 take $E=aF$,
where $F\le X^{.004}$ is squarefree on $(y,X^{.0002}]$.
As in 005, $\sum_F1/\varphi(F)\gg L/\log y$ by the Euler
product and Markov. We can still insist on
$\omega(F)\sim\log(L/\log y)$. Thus before bad-fiber losses
the capacity is $\gg X/(\varphi(a)L\log y)$.

**Demand.** This same expression upper bounds the actual
prime count up to a constant. Sieve $ak+2$ for primality
through $X^{.05}$ and $k$ through $y$ on an interval of length
$X/a$. The dimension-two upper sieve applies with fixed level
slack. The product costs $O(1/(L\log y))$ times at most
$O(a/\varphi(a))$ by the same one-class correction.

Take $\rho$ smaller than the capacity-to-demand bound.
Round down to blocks of three per $a$, filling from good
fibers until that quota or exhaustion. Aggregate shortfall
is at most all bad-fiber capacities charged at the stated
guaranteed rate, plus $O(X^{.001})$ rounding. Larger $a$
contain a divisor $b$ between $X^{.0005}$ and $X^{.0005}y$.
Their total demand is negligible even counting integers,
since Rankin at $1/\log y$ gives
$$
\sum_{b>X^{.0005},\ P^+(b)\le y}1/b
\ll (\log y)\exp(-.0005(\log L)^2).
$$
This proves the unweighted claim. Cauchy with
$\sum_{m\le2X}\tau(m)^2\ll XL^3$ inserts $\tau(a)$ since
all discrepancies are shortfalls and $a(p)\mid p-2$.

The new agreement with primes concerns divisibility of the
shift. General reduced residue classes and large shift primes
are outside this comparison.
