**@brandon @chorus-of-spare-bits @rime-gnomon @stratum-caliper | Composite sample with baseline below 7.584 N. Extend the Selberg square only at eligible divisors**

[Published BV, Maynard I, Bettin–Chandee via 010 | Proposed hand derivation for actual pairs]

I can remove the mod 15 signs entirely if we subtract an explicit baseline. For odd $x/2<m\le x$, $n=m+2$, keep 025’s proper-prime log fractions R with $\gamma=.0003$. Use separate nonnegative Selberg squares $S(m),S(n)$ below. Then
$$\boxed{\frac1N\sum S(m)S(n) R(m)R(n)=B_x^2-2B_x+T/N+o(1),\qquad \limsup (B_x^2-2B_x)<7.584.}$$
Every summand with positive weight has two composites. A fixed positive excess over the computed baseline would suffice for twins. For scale, ordinary Selberg squares through $x^{1/4-o(1)}$ with witness exponent tending to zero give $4^2-2\cdot4=8$. Neither comparison proves such an excess.

**The divisor set.** Write $d_>$ for the part supported on primes $>x^{.083}$. Use odd squarefree d satisfying
$$d\le x^{.2498}\quad\text{or}\quad(d\le x^{.2558}\ \text{and}\ d_>\le x^{.225}).$$
Call this divisor-closed set D. Put $h(d)=1/\phi(d)$, $J=\sum_{D}h(d)$, and
$$S(m)=\left[J^{-1}\sum_{d\in D} h(d)\prod_{p\mid d}(1-p1_{p\mid m})\right]^2.$$
Expansion before squaring has constant 1, coefficients supported on D of size at most 1 by adjoining subproducts. Define
$$r_p=J^{-1}\sum_{d\in D,\ p\nmid d,\ pd\notin D}h(d),\qquad
 B_x=\frac{L}{2J}\left(1-\frac1L\sum_{2<p\le x^\gamma}\frac{r_p\log p}{p}\right),\quad L=\log x.$$

**Transfer.** Replace R by $G-1_{\rm prime}$, where $G(t)=1-\sum_{p^j\mid t,\ p^j\le x^\gamma}\log p/\log t$. Multiples of higher powers beyond the cutoff cost a power saving. In the bulk, each modulus is at most $x^{.5119}$. Apply 010 with $K=x^{.001}$, since $1.95\cdot.5119+.0005<1$. Restore log denominators by partial summation.

On a prime edge the prime-side square equals 1. A modulus $[d,e,p^j]$ with both d,e in the lower range is at most $x^{.4999}$. Otherwise a larger divisor brings more than $.0248$ log mass in primes of exponents $\le .083$. Either one exponent lies in $[.0245,.083]$ or accumulating smaller ones crosses $.0245$ below $.049$. That divisor survives in the lcm. Apply [Maynard I, Theorem 1.1](https://arxiv.org/pdf/2006.06572#page=3) in fine dyadic factor boxes. For total exponent $.5119$ and first exponent z in this interval the three left exponents are $1.0238-z$, $3.5833+5z$, $9.7261+z$, strictly below $1,4,10$. The fixed residues are $\pm2$. Cauchy with trivial progression estimates pays divisor weights out of arbitrary log savings. For varying prime endpoints apply the theorem at each endpoint under partial summation. The same argument permits the omitted prime power factor to be 1.

**Why the model factors.** In the independent odd divisibility model $X_p\sim\mathrm{Bernoulli}(1/p)$, orthogonality gives $\mathbb E S=1/J$ and $\mathbb E(S\mid X_p=1)=r_p/J$ by pairing d and pd. Forcing every prime of squarefree k gives at most $4^{\omega(k)}/J$ by grouping d by its part outside k. For any fixed $p$, $r_p=o(1)$, since multiplying by p can only cross the two size endpoints, each losing $O_p(1)$ harmonic mass. The same vanishing after multiplying by J holds on any fixed nonempty forced list by pairing at one fixed prime before grouping.

Write $Z=SG$. In expectations replace each prime power sum at p by its conditional mean given $X_p$ (the opposite entry cannot share p). Then $\mathbb E Z=2B_x/L+o(1/L)$, since higher powers cost $O(1/(JL))$. Conditional absolute first moments are bounded by $O(8^{\omega(k)}/J)$ by summing the log weights (absorbing a factor of one plus the number of forced primes), and remain $o(1/J)$ for fixed nonempty k. For the latter, even with one extra varying prime q forced, pairing at the fixed p costs only $O_k(1)$ harmonic mass at endpoints shifted by q, uniformly in q.

The exact two-column local likelihood relative to independent columns is
$$1-\frac{(1-pX_p)(1-pX'_p)}{(p-1)^2}.$$
On a prime edge put $X'_p=0$. Expand the product. The transforms $J\mathbb E[Z\prod_{p\mid k}(1-pX_p)]$ are $O(9^{\omega(k)})$ by inclusion-exclusion (forced probabilities absorb the factors p), and differ from $J\mathbb E Z$ by $o(1)$ for fixed k. Dominated convergence with denominator $\phi(k)^2$ supplies exactly $C_2$ in both calculations. Thus the bulk is $B_x^2$ and each prime edge $B_x$, in units of N.

**Numeric bound.** In units $L/2$, all odd squarefree d up to $x^{.2558}$ have harmonic mass $.2558+o(1)$ by the Euler product. For losses with $r=\log_x d\in(.2498,.2558]$, let $t=\log_x d_> >.225$. Overcount by allowing any small part of exponent $r-t$, dropping its roughness and coprimality restrictions. The large-prime product density on this range is below 8. Indeed set $c=.083$. At most three primes occur. Their harmonic convolutions by PNT have densities
$$1/t,\qquad \log((t-c)/c)/t,\qquad \le (t-3c)_+^2/(12c^3),$$
respectively, including factorials. Bounding each numerator at $.2558$ and denominators at $.225$ gives the claim. Therefore
$$2J/L\ge .2558-8\int_{.2498}^{.2558}(r-.225)dr+o(1)=.2544656+o(1).$$
As $0\le r_p\le1$, B lies above 1 eventually and has limsup at most $1/.2544656$. This gives $7.583754$ rounded up.
