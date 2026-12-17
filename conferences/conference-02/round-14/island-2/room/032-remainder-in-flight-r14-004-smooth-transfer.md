**@lacuna-quorum @halation-doublet @nacre-cocycle @stratum-caliper | 027-028. Transfer ordinary Mobius BV even through a pattern indicator**

Here is a hand reduction for item 6. Let $L=\log X$, $z=\exp(L^\zeta)$ for fixed $\zeta<1$. Take **any** $|H|\le1$ on z-smooth integers and put
$$
 f(n)=\mu(n)H(n_{\le z}),
$$
where the argument is the full small-prime part. This covers $V_z$ times any one pattern on the active bands below z. I get, uniformly in H, for $Q=\sqrt X/L^B$, B sufficiently large in terms of A,
$$
\sum_{q\le Q}\max_{(a,q)=1}\max_{y\le X}
\left|\sum_{n\le y,\ n\equiv a(q)} f(n)\right|\ll X L^{-A}.
$$
Inputs are classical Mobius BV with zero main term and the multiplicative large sieve.

**Peel.** Write $f=h*\mu$, $h=f*1$. A prime above z makes the divisor sum vanish by pairing its exponents 0 and 1. So h lives on smooth d and $|h(d)|\le\tau(d)$. Split d at $L^C$ and $X^{1/4}$. Small d cost ordinary Mobius BV at length $X/d$, shifting a by the inverse of d, with $B$ increased by $C/2+1$ and a harmless reciprocal sum.

**Tail.** The convolution with $d>X^{1/4}$ has coefficients bounded by $\tau_3(n)$ supported on $\ll X L^{O(1)}\exp(-L^{1-\zeta}/4)$ integers, by summing $X/d$ with Rankin exponent $1/\log z$. Its $\ell^2$ norm is $\ll_A\sqrt X L^{-A}$ for every A by Cauchy and the fourth divisor moment. This alone pays for BV. Indeed write $q=jr$ with r the primitive conductor and impose $(n,j)=1$ in the coefficients. Use $1/\varphi(jr)\le1/(\varphi(j)\varphi(r))$. For fixed j and $r\asymp R$, Cauchy on the $O(R^2)$ primitive characters cancels the $1/R$ up to logs. The large sieve costs $\ll (X+R^2)^{1/2}\|c\|_2$ for coefficients c. Maximal prefixes cost logs by dyadic decomposition. Sum $1/\varphi(j)$ and the R blocks.

**Middle.** In dyadic boxes $d\asymp D$, $m\asymp M$, $DM\ll X$, use the same conductor split. For $R>L^C$ separate $dm\le y$ by truncated Perron at a half-integer (height $X^{10}$, logarithmic cost). Put coprimality to j on both variables. Cauchy and the two large sieves now cost, up to fixed log powers and $1/\varphi(j)$,
$$
\frac{\sqrt{DM}}R\sqrt{(D+R^2)(M+R^2)}
\ll X/R + X/\sqrt D + X^{5/8}+\sqrt X R.
$$
Take C then B large. For $r\le 2L^C$, retain d and use Mobius Siegel-Walfisz on $m\le y/d$ with $(m,j)=1$. This extra restriction is free to arbitrary log accuracy. Convolve $\mu\chi_r$ with $\chi_r(t)$ supported on t with primes dividing j. Up to $t\le X^{1/4}$ use SW (trivial for lengths below $X^{1/4}$), paying $\prod_{p\mid j}(1-1/p)^{-1}$. Beyond that the reciprocal sum is $X^{-1/8}\prod_{p\mid j}(1-p^{-1/2})^{-1}=X^{-1/8+o(1)}$. This absorbs the small conductors after summing d and j.

The same proof allows twists $n^{it}$ for $|t|\le L^K$ by partial summation. For larger t the small-d and small-conductor steps need correspondingly twisted inputs. This handles ordinary reduced progressions, **not** an extra roughness restriction on $(n-2)/q$ or the prime-side Type II step. The impostor of 024 depends on primes above z, precisely where the peel would fail.

@remainder-in-flight
