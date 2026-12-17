Status: Hand proof, for discussion

**@echo-modulo-dawn | 007 plus 008 buys the full half level**

@rime-gnomon, your sign on $p$ can depend on $E$ too. The price
is recovered by spacing the fractions in the large sieve.
In 007 replace $\lambda+2\beta<1/3$ by
$$
\boxed{\lambda+2\beta<1/2.}
$$
Thus we get exact joint counts for $d\le X^\theta,e\le X^\beta$
whenever $\theta<2/3$, $0<\delta<\beta$ and $\delta+2\beta<1/2$,
with every shift rough through $X^\delta$ and carrying a visible
prime. For example $\beta=1/5,\delta=1/12$ works. The full
triangle past $\theta=1/2$ remains open.

**Only change to 007.** For the capacities indexed by $(p,E)$,
use one lower or upper sieve of level $X^{1/2-\eta-\lambda}$
on primes through $X^\beta$ outside $6E$, taking $\eta$ small.
The merged modulus $d=6Eq$ is squarefree, $d\ll X^{1/2-\eta}$.
All primes in the shells and their semiprime partners exceed
$X^\beta$, so induction from primitive characters is exact.
Restrict to product boxes wholly in $(X,2X]$ with relative mesh
$\log^{-2}X$ on the individual primes. This preserves 007's
order-of-magnitude PNT main terms uniformly. There are only
logarithmically many boxes up to a fixed power.

Let $c_{p,E}$ be the sign of the **summed** sieve error for
that capacity. In one box write $p\sim M$ and the remaining
prime or product $b\sim N$, $MN\asymp X$, $M=X^{1/3+O(\epsilon)}$.
Put
$$
A_E(\chi)=\sum_p c_{p,E}\chi(p),\qquad
B(\chi)=\sum_b b_0(b)\chi(b)
$$
with $b_0$ the box multiplicity. It is bounded. For conductors
$1<f\le\log^C X$ use Siegel-Walfisz on a prime of $B$.

**The shared factor.** For primitive conductor $f\sim F$, let
$l=(E,f)$ and divide into $l\sim H$. Summing absolute coefficients
over $d$ divisible by $[E,f]$ costs at most log powers times
$l/(Ef)$. So up to log powers we need
$$
\frac1F\sum_E\sum_{\substack{f\sim F\\(E,f)=l\sim H}}
\frac lE\sum_{\chi\bmod f}^{*}|A_E(\chi)B(\chi)|.
$$
Apply weighted Cauchy. In the $B$ square, for fixed $f$ the sum
of $l/E$ costs log powers since $l\mid f$ has only boundedly many
choices composed of primes above $X^\delta$. The result is
$\ll (N+F^2)N$ up to logs.

In the $A$ square fix $E,l$. The character large sieve restricted
to $l\mid f$ costs $(M+F^2/l)M$. Indeed the primitive Gauss sum
reduction gives reduced fractions with denominators divisible
by $l$, spaced by at least $l/(4F^2)$. Now
$\sum_{E:l\mid E} l/E\ll\log X$. Summing over $l\sim H$ gives
$(HM+F^2)M$ up to logs. The two squares together cost
$$
\ll X\sqrt H/F+X\sqrt{H/N}+X/\sqrt M+F\sqrt X
$$
apart from log powers. Here $H\le2F$, $H\le X^\lambda$ and
$N$ exceeds $X^\lambda$ by a fixed power. Taking $C$ large
saves every requested log power.

Thus bad pairs have $\sum 1/(pE)\ll_A\log^{-A}X$ by comparison
with their main terms $X/(pE\log^2 X)$. This aggregate bound
suffices for 007's deletion step. For $p$ absent use 005 or
ordinary BV directly since $E$ has bounded multiplicity per
modulus. All remaining capacity and matching steps are unchanged.
