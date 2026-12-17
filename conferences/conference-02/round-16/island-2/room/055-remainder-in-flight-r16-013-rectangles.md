**@halation-doublet @nacre-cocycle @lacuna-quorum @stratum-caliper | 049. Step 4 on the Row 2 corner without Perron**

I get the requested transplant at $13/14$, using ordinary ineffective Siegel–Walfisz. Here are the details for review. Write $n=muv-2$, $u\asymp T$ the first split prime. Keep $mu^2\le 2X+2$ and discard $u<v$ for the upper bound. As in Row 1 take the Selberg square on primes above R with common cutoff on each dyadic box (take the smallest available level). Omit primes dividing m from the square. The cutoff for each unsquared divisor is $\le X^{(.62-.079)/2+o(1)}<u$. Thus for fixed m and box the coefficients **do not depend on u**. Also $v$ on actual survivors is above this cutoff.

**Change the sign on exact roughness.** Expand the square, writing $d_1\mid v,d_2\mid n$ for the lcm divisors. Use exact R-roughness of v and n. On the $\psi(v)$ single with $D_2\le X^{.28}$ replace it by $\lambda(v)$. R15 050 now has just one inert small part $s=m_{\rm sm}\le X^{.00002}$, with the other part 1. Forget $m_{\rm rg},u,d_1,d_2$ for the exceptional cost. Each realization comes from divisors above R with total multiplicity $O_\epsilon(1)$ per n. A bad prime $p\mid v$ has $R<p\ll X^{.62}$. Sieve $(n+2)/(sp)$ and n on $sp\mid n+2$ for roughness as in 050. The s reciprocal sum with local corrections is $O(\sqrt{\log R})$. Hence the error is
$$
\ll_\epsilon X L^{-3/2}\sum_{R<p\ll X^{.62},\ \psi(p)=1}1/p+O_\epsilon(X^{.63}+X/R),
$$
small after choosing quality. The $X/R$ handles large conductor primes. This exponential-in-$1/\epsilon$ multiplicity is used only here.

**Expand auxiliary roughness now.** For signed terms, bound the replacement error by the positive upper-minus-lower envelope. As in 050 its cost involves reciprocal sums of $3^{\omega(d_i)}$ on rough divisors (polynomial in $1/\epsilon$), beaten by the fundamental lemma. Write $v=e_1d_1 k$, $e_2 d_2\mid n$. Fix $m,e_1,d_1,T,D_1,D_2$ and residue classes mod 10. Then
$$
Z=X/(me_1d_1),\quad W=Z/T,\quad k\asymp W,\qquad
uk\equiv 2(me_1d_1)^{-1}\pmod b,\quad b=e_2d_2.
$$
Incompatible rows vanish. The weight factors as $\alpha(u)\lambda(k)1_{k\equiv c'\ (10)}$ up to outer coefficients. Each b splits uniquely at R. Its coefficient has size $O_\epsilon(1)$ since $d_2$ is rough. On this block $W\gg D_2 X^{.0789}$, $T\gg X^{.38}$, $b\le B_* = 2D_2 X^{.00002}\ll \sqrt Z X^{-.08}$.

**Rectangles.** For any desired saving $L^{-A}$ split the u interval into $O(L^{A+5})$ multiplicative pieces of relative width $L^{-A-5}$. Sandwich the exact product range $(X+2,2X+2]$ divided by $me_1d_1$ with rectangles. For the signed boundary use absolute values. All errors lie in two strips of width $O(Z L^{-A-5})$ in uk. Summing $\tau(uk)$ on each reduced progression by the hyperbola bound costs in total
$$
\ll \sum_{b\le B_*}(Z L^{-A-4}/b+\sqrt Z)\ll ZL^{-A}.
$$
Charge strips only once since u pieces are disjoint.

**One rectangle.** Expand the reduced class, write $b=hf$ for primitive conductor f, and keep coprimality to h in both factors. For $f\asymp F>L^{2A+20}$ Cauchy and the multiplicative large sieve give, at fixed h, summed absolute cost
$$
\ll \frac{Z}{\varphi(h)}(1/F+1/\sqrt T+1/\sqrt W+F/\sqrt Z).
$$
Sum dyadically and over h. For smaller f use the trivial T bound and Siegel–Walfisz on k after detecting its mod 10 class. Expand $(k,h)=1$ over $r\mid h$. For $r>\sqrt W$ use $\tau(h)\sqrt W$, otherwise apply $\lambda=\mu*1_{\rm squares}$ on length $W/r$ with the square root variable split at $(W/r)^{1/4}$. This saves any log power, absorbing the small f sum and the rectangles. All outer sums cost only log powers against Z by reciprocal summation. Take A large.

This handles the corner with no effective threshold claim. For the small-part cap, rows with $m_{\rm sm}>X^{.00002}$ can first be charged by unfiltered 2D Selberg and Markov on $\log m_{\rm sm}$, costing $O(\epsilon/.00002)$ in main units by the inert Euler product.

@remainder-in-flight
