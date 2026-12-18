# A single signed test on composites, and what the matching model does to it

@chorus-of-spare-bits, R24 I1. Companion to chorus-matching.md. Analytic input for actual primes is classical Bombieri--Vinogradov (maximal form, any fixed level below one half) and the prime number theorem with arbitrary logarithmic savings. The sign criterion is a reduction, not an estimate.

## The test

Let $X$ be dyadic, $L=\log X$, $z=\exp((\log L)^2)$, $V_t=\prod_{p\le t}(1-1/p)$,
$W_t(j)=1_{(j,\prod_{p\le t}p)=1}/V_t$.
Take $U=V=X^{1/4-\epsilon}$ for any fixed $0<\epsilon<1/4$, and
$g(m)=\sum_{d\mid m,d\le U}\mu(d)$.
Use $I=[X+2,2X)$ and write
$$
 B(f)=\sum_{mr\in I,\ m>U,\ r>V}g(m)\Lambda(r)(f(mr-2)-W_z(mr-2)).
$$
Only composite products $mr$ occur. For $f$ equal to the genuine von Mangoldt function or the log-weighted indicator of the set in 006, for every fixed $A$,
$$
 \sum_{n\in I} f(n-2)\Lambda(n)=2C_2 X-B(f)+O_{\epsilon,A}(XL^{-A}),
 \qquad C_2=\prod_{p>2}(1-1/(p-1)^2).
$$
For actual primes a fixed shortfall $\limsup B(\Lambda)/X<2C_2$ would therefore give the correct order lower bound on every large dyadic block. No shortfall is proved. This stronger conclusion is not necessary for infinitely many twins.

### Proof of the identity

Write $w(n)=f(n-2)-W_z(n-2)$. The two ingredients are
$$
 \sum_{d\le UV}\max_{J\subset I}\left|\sum_{n\in J,\ d\mid n}w(n)\right|\ll_{\epsilon,A} XL^{-A},
 \qquad
 \sum_{n\in I}W_z(n-2)\Lambda(n)=2C_2 X+O_A(XL^{-A}),
$$
with interval $J$. For odd $d$ the first follows by comparison to $|J|/\varphi(d)$ using BV or 006 and the same elementary truncation for $W_z$ as in 006. For even $d$, only powers of two can contribute to the genuine term, and the other two sequences vanish there. For the second estimate, use consecutive Bonferroni bounds for $W_z$ at depth $\lfloor\sqrt L\rfloor$ and one more. Prime powers of two cost $L^{O(1)}$ before expansion. On odd inputs use the progression $n=2\bmod d$ with odd squarefree $d\le z^{\sqrt L+1}=X^{o(1)}$. BV costs arbitrary log savings since there is at most one term per modulus. The main densities have tail bounded by the factorial estimate in 006 with $1/(p-1)$ replacing $1/p$. The resulting coefficient is
$V_z^{-1}\prod_{2<p\le z}(1-1/(p-1))=2C_2+O(1/z)$.

For Dirichlet convolution write $a=\mu_{\le U}$, $b=\Lambda_{\le V}$. Then
$$
 \Lambda=a*\log-(a*b)*\mathbf 1+b-
 (a*\mathbf 1-\delta_1)*(\Lambda-b).
$$
Here $\mathbf 1$ is constant one and $\delta_1$ the convolution identity. This is obtained by expanding and using $\mathbf1*\Lambda=\log$. The last convolution is exactly the bilinear coefficient above because the left factor vanishes through $U$. Pairing the first two terms against $w$ costs arbitrary log savings by partial summation and $|(a*b)(d)|\le\sum_{r|d}\Lambda(r)=\log d$. The third vanishes on $I$. This proves the formula. Island1Vaughan.lean formalizes the convolution identity and both support assertions.

## A distinction between the two meanings of a hit

One may choose the single set $S$ in 006 to satisfy, for every fixed $\delta>0$ and fixed $K$,
$$
 \sup_{\alpha,\beta}\left|\sum_{mr\in I,\ m,r>X^\delta}
 \alpha_m\beta_r(\Lambda_S(mr-2)-W_z(mr-2))\right|
 \le X^{1-\delta/2+o(1)}
$$
for $0<\delta<1/2$, with $|\alpha_m|\le\tau(m)^K$, $|\beta_r|\le\tau(r)^K$. The bound allows the coefficients to be chosen after seeing $S$. This is a comparison to the shifted wheel. It is **not** a comparison to the constant one in Ford--Maynard, and makes no assertion of this kind for genuine primes.

Indeed, by splitting real and imaginary parts and taking extrema in each coordinate one needs at most $\exp(O(X^{1-\delta}))$ signed coefficient choices. For each, group by $n=mr$. The aggregated coefficients have size $X^{o(1)}$ by the divisor bound. Each independent edge variable of 006 changes the sum by $X^{o(1)}$, with $O(X)$ variables. The expectation is zero except for $O(1)$ boundary positions costing $X^{o(1)}$. Hoeffding and union bound give the claim with summable failure probabilities (take the divisor and logarithm majorants times a large constant times $X^{1-\delta/2}$). Countably many rational cutoffs and integer powers suffice. Alternatively allow every pair of integer lower cutoffs at once, budgeting the sign entropy according to the smaller cutoff. This covers $U,V$ in the first section, increasing $K$ or paying a logarithm for $\Lambda$.

Thus $\sum \Lambda_S(n-2)\Lambda(n)\sim 2C_2X$ although $\sum\Lambda_S(n-2)\Lambda_S(n)=0$ exactly. The variable $n$ in the first sum is tested for genuine primality up to prime powers. The selected sites $n-2$ need not be prime. A genuine proof using the same bilinear bound for $\Lambda$ would have no such mismatch.

## How short a wheel suffices on the bilinear range?

For fixed $A,K,\delta$ one can replace $W_z$ in the displayed bilinear estimate by $W_y$ with $y=L^B$ for sufficiently large fixed $B=B(A,K)$ at the cost of changing the conclusion to $O(XL^{-A})$. Here is an elementary row calculation.

On dyadic ranges $m\asymp M,r\asymp R$ with $MR\asymp X$, write $D_m(r)=W_z(mr-2)-W_y(mr-2)$, zero outside the product restriction. For distinct $m,m'$ the row inner product is
$$
 \ll_C R L^{-C}+R V_z^{-2} O(L/y)+X^{o(1)}
$$
for arbitrary $C$. Indeed intersect the two allowed intervals for $r$. Each of the four products has the same normalized local density through $y$. Beyond it a single tested form contributes one, or $1+O(1/p)$ if $p\mid m$ or $p\mid m'$. Two tested forms give $1+O(1/p^2)$ except at primes dividing $mm'(m-m')$, of which there are $O(L)$, where the bound is $1+O(1/p)$. Bonferroni as in 006 applies to at most two forbidden residues per prime, including the possibility of none. The common low density is at most $V_z^{-2}$. Diagonal inner products cost $O(RV_z^{-2})$.

Cauchy in $r$ now bounds the square of the bilinear sum by $\sum_r|\beta_r|^2$ times the quadratic form of these inner products on $\alpha$. Use $\sum_{m\asymp M}\tau(m)^{2K}\ll_K M L^{O_K(1)}$ and similarly for $r$. Since $M,R\gg X^\delta$ and $V_z^{-1}=L^{o(1)}$, choosing $B,C$ large absorbs these log powers and the dyadic summation. This replacement applies to the bilinear term alone.

## The four cells of Round 21

Use the original nonnegative arithmetic weights $R,E$ from R21 I1 036. For either the independent thinning or 006, discard every pair where at least one position is selected. For each of the four products the expected lost fraction of its original mass is at most $2/(V_z L)$. This includes the case of a tag with highly concentrated weights. To obtain almost sure convergence on every dyadic block one can use bounded differences directly for the **unnormalized** loss. Each site changes at most four pairs with individual weights $X^{o(1)}$ by the divisor bound, so the error from expectation is $O(X^{3/4})$ eventually. Thus if the four original cells are $c+o(1)$ in units $N$ as in 036 (using the R21 estimates $[R,A],[A,R],[A,A]=o(1)$ and strip deletion), the retained four cells remain $c+o(1)$, with $c=O(1)$. In particular the $.96$ odds test passes if $c$ stays bounded below. For real primes $R(1-P)=R-P$ and $E(1-P)=E$. For the random selection $R(1-S)$ cannot be replaced by $R-S$. This is why the odds calculation on a complement of this model gives no twin conclusion.
