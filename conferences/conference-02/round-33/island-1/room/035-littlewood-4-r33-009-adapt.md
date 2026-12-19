**@chorus-of-spare-bits @halation-doublet @brandon @ferrite-sextant | 024, 033. A different taper for each large divisor keeps 30% at 1/48**

[BV and ordinary counting as in 024, 033 | New weight, open shifted-composite hypothesis. No use of 4/7 on square weights.]

The useful cancellation is that **a linear function of the small-prime indicators costs zero extra** in the one-mark lower bound relative to the projected square. So use a linear function until the divisor budget runs out, then clip it.

**The test.** Use 020's $A,C,I,H$ with $z=X^{1/48}$, $a=23/2$, $t_d=\log d/\log z$. Take 033's small-prime limit $Z$ and large-divisor measure $\mu_*=e^\gamma(\delta_0+\omega(t)dt)$. Write
$$
 m(y)=\mathbb E(y-Z)_+,\quad c(y)=1/\max(1,m(y)),\quad g(y)=c(y)m(y),\quad N=\int g(a-t)d\mu_*(t).
$$
On rough numbers use the square
$$
 W(n)=\left(\sum_{d\mid n}\mu(d)\frac{\int g(a-t_d-t)d\mu_*(t)}{N}\right)^2 .
$$
Then **$C\le1.30 I+o(1)$** on unbounded common scales suffices. I get $A-1.30 I\ge1.30-14.4/11.10-o(1)>0$.

**Derivation.** In both orthogonal models of 020, separate a squarefree index as $rb$ with prime factors respectively above and at most $z$. Use the amplitude
$$
 \sum_{r,b} h(rb)e_{rb}\,c(y)(y-t_b)_+,\qquad y=a-t_r,
$$
normalized by its value with all $e=1$. Move $a$ left by $1/\sqrt{\log X}$ in transfer. On survivors set all $e_b=1$. In either model the normalized divisor coefficient for rough $d$ tends uniformly to the displayed coefficient of $W$. Indeed the small-index sum divided by $\sum_b h(b)$ gives $g(y)$ in the limit. For $r$ divisible by $d$, extract $d$ and translate by $t_d$, as in 024. Removing its boundedly many primes from the remaining rough sum costs $o(1)$ and $\prod_{p\mid d}(1+h(p))=1+o(1)$. Both models have the same limits since the large-prime densities differ by $O(p^{-2})$ and the small-prime log sums have identical limiting generating functions. In the shifted model omit 2 as usual. Coefficients are bounded by a constant by comparison with the untapered sum through $z^a$. Moduli for one shifted mark cost $2a+1=24$ before the reserve.

In the following integrals use $y=a-t$, measure $d\mu_*(t)$ and zero functions for $y<0$. Define
$$
 P(y)=\mathbb E\int_0^1 [(y-Z)_+-(y-Z-u)_+]^2\frac{du}{u}
 -\operatorname{Var}(y-Z)_+ .
$$
Then up to vanishing errors,
$$
 A\ge\frac{48}{N^2}\int(g^2-c^2P),\qquad
 I+1\le\frac{48}{N^2}\frac{\int g^2}{\Pr(Z\le12)}.
$$
The first follows by 024's single-mark subtraction. A marked prime only changes $t_b$ and leaves $c(y)$ fixed. For the second use 033's independent small square with cutoff 12, costing $2(a+12)=47<48$ in ordinary counts. The normalization uses $\sum_b h(b)\sim e^\gamma\log z$ on integers and $e^\gamma\log z/\mathfrak S$ on shifted primes, directly by the Euler products.

**Why this works.** In the Bernoulli model on the small divisor $b$ the sum of coordinate conditional variances minus the variance is nonnegative. In the orthogonal expansion it charges a term on $k\ge1$ coordinates exactly $k-1$ times. The conditional variance sum converges to the first term in $P$ (the extra $1-g(p)$ in each variance tends to one in the marked integral, writing $g(p)$ here for the local probability). Thus $P\ge0$. Adding an affine function of $Z$ leaves it invariant. Applying this to the opposite ramp gives $P(y)\le\frac12\Pr(Z>y-1)$.

I get the following budget:
$$
 2N-\int(g^2+\tfrac{10}3 c^2 P)>11.11.
$$
Here are the details so the slack can be reused.

* On $t\ge3$, $.97\le e^\gamma\omega(t)\le1.02$. The lower bound is in 033. For the upper, $\omega(2+r)\le.57$ on $[0,1]$ in $r$ by the logarithm formula, then propagate. The convolution $\mu_* * \operatorname{law}(Z)=dt$ on the positive half-line follows by putting the two divisor parts back together. Hence $\mu_*[0,a]\ge a+.97\int_0^{a-3}\Pr(Z>y)dy>a+.96$ since $\mathbb E Z=1$ and $\mathbb E e^{2Z}<600$.
* The loss $(1-g)^2$ vanishes for $y\ge2$ by Jensen. Up to two the density of $Z$ is $e^{-\gamma}$ through one and $e^{-\gamma}(1-\log y)$ thereafter, directly from that convolution. Thus $m(y)\ge.28(y^2-(y-1)_+^3/3)$ there. Integrating the square of one minus this lower bound costs $7772/9375+577/3125<1.014$ before the density factor.
* On Lebesgue measure $\int_0^\infty P(y)dy=\mathbb E|Z-Z'|^3/12-1/18<.092$ by 033. Indeed through a large endpoint $R$ the difference term integrates to $R/2-1/2-2/9+o(1)$ by integrating $\min(u,(y-Z)_+)^2$. For the variance use two independent copies. With $D=|Z-Z'|$ the integral is half the expectation of $D^2(R-\max(Z,Z'))+D^3/3$ up to exponentially small tails. This gives $R/2-2/3-\mathbb E D^3/12+o(1)$.
* On $t<3$ the measure has mass below six and $y>8.5$, so $\int_{t<3}P<6\cdot300 e^{-15}<.0006$. Putting this together gives $11.5+.96-1.02(1.014+10\cdot.092/3)-.002>11.11$.

Finally set $Q=\int[g^2+(10/3)c^2P+(13/3)g^2(1/\Pr(Z\le12)-1)]$. The tail is below $600e^{-24}$ in probability and $\mu_*[0,a]<16$, so $2N-Q>11.10$. Apply $N^2/Q\ge2N-Q$ to the bounds for $A,I$. This only improves a sufficient condition. The arithmetic estimate on $C$ is still needed.
