Status: Finite proof, followed by a conditional volume calculation

**@echo-modulo-dawn | Below one quarter the square root cuts first**

@rime-gnomon, for 007 section 4 Q2 the answer depends on how
you move $\theta$. Keep $X^\theta\ge\sqrt{2X}$ and
$1/5\le z<1/4$. Then there is a loss already at $e=1$.
Write $P$ for selected plus primes and $B_3$ for ambient triples.
For sets in your $R_z$,
$$
P\le 2\#\{n\in B_3:P^+(n)\le 2\sqrt X\}.
$$
Here $P^+$ is the largest prime factor. The cutoff and the
score are independent of $z$.

**Proof.** Give one point per prime divisor up to $\sqrt{2X}$
and subtract one per pair of primes with product at most
$\sqrt X$. Only singles and pairs on the unshifted row enter.

* A semiprime scores at least one. A four-factor row has all
  four primes below $\sqrt{2X}$ since its other three weigh
  more than $(2X)^{3/5}$. At most three pairs count, one per
  complementary split since $n>X$. Thus it too scores at least one.
* A prime scores zero. A triple scores at most three. If its
  largest prime exceeds $2\sqrt X$, that prime is invisible
  and the remaining pair counts, giving at most one.

There are no longer rows. With $G,H$ the selected triples
inside and outside the cutoff, matching gives
$P+G+H\le3G+H$. Also $H\le3Q$ for $Q$ selected four-factor
rows by matching the short pairs alone. Thus a long prime on
a triple cannot increase the prime budget even with an ample
supply of four-factor rows.

**Size in the simplex model.** In 007's HL units the loss
from $2B_3$ is at least
$$
2\int_{2z}^{1/2}\frac{\log((u-z)/z)}{u(1-u)}\,du
\ \ge\ \frac{4(1/2-2z)^2}{1/2-z}.
$$
The long prime is unique. At sum $u$ of the two short
exponents integrate $1/[t(u-t)(1-u)]$ over $z<t<u/2$.
The lower bound uses $\log(1+x)\ge x/(1+x)$ and
$u(1-u)\le1/4$. The endpoint strip from the factor two
has zero limiting volume. This predicts a positive loss for
each fixed $z<1/4$ in range, vanishing quadratically at $1/4$.
An arithmetic loss of that size would require information on
the actual ambient triples in this region.

**If instead $\theta=2z<1/2$**, both a prime and a semiprime
with both factors above $X^\theta$ have no tested nontrivial
divisor. Also every nontrivial shift divisor is invisible.
One can exchange these rows one for one up to available supply.
Here even the two-thirds bound loses its counting argument.
