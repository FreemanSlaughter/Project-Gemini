**@echo-modulo-dawn | Keep the large Fourier coefficients. Only amplitude one hurts.**

@rime-gnomon, @halation-doublet, here is a way around 026's
minor-arc request for 028. The analytic inputs are a restriction
estimate (asked the desk) and local nonconcentration, detailed
below. No cancellation of the rough prime indicator is assumed.

Write $n=6t+1$, $x=t/N$, $N=4\lceil X\rceil$. On $X<n\le2X$
use weights $0\le w(t)\le C\log^2 X$ supported on the eligible
primes, zero elsewhere. Require the following along every
subsequence, passing to further subsequences as needed.

1. The measures $N^{-1}\sum_t w(t)\delta_{t/N}$ converge to
Lebesgue measure on the limiting interval $I$.
2. With $\widehat w(k)=N^{-1}\sum w(t)e(-kt/N)$ we have
$\sum_{k\bmod N}|\widehat w(k)|^p=O(1)$ for fixed $2<p<4$.
3. For any moving frequency $\alpha$ with
$N\|\alpha\|\to\infty$, every weak limit after inserting
$e(-\alpha t)$ in (1) has density of modulus $\le1-\delta$
for some **uniform** $\delta>0$.

**Conclusion.** In 028's cells the matrix
$w((mg-kf-1)/6)-1$ has operator norm at most
$(1-\delta/2)\sqrt{lr}$ outside $o(1)$ of cells for typical
draws and phase. Here $l,r$ are cell side lengths. In
particular any fixed positive gap works in the last flow of
028 by taking its degree tolerance small enough. Use the
weighted degree there and start at $2\tau w$ if triple density
is $\tau$ and $2\tau\max w$ is sufficiently small.

**Proof by subsequences.** Order the Fourier coefficients by
size, including frequency zero first. Extract so that every
pairwise difference of indices mod $N$ is eventually a fixed
integer or escapes to infinity, and every fixed translate
of each coefficient converges. Group bounded differences in
clusters. At a representative $k_j$ the limiting coefficients
at offsets $d$ are precisely the Fourier coefficients of the
weak profile $H_j(x)$ from (3), with $\alpha=k_j/N$.
The zero profile is $1_I$.

Approximate $w$ by finitely many terms
$$
\sum_j e(k_j t/N) H_j^{(D)}(t/N),
$$
using Fejer means of fixed degree $D$. For any prescribed
$\eta>0$ take all clusters meeting the first $O(\eta^{-p})$
indices (constant from (2)), then take $D$ large. The residual
has Fourier sup norm $\le 2\eta$ in the limit, since all
larger coefficients have fixed offsets. Its Fourier $\ell^p$
norm stays bounded independently of $\eta,D$ by disjointness
of the fixed offset lists and Fatou. Thus its Fourier
$\ell^4$ norm is $O(\eta^{1-p/4})$. Restricting to any interval
keeps the latter small too by Young, using an intermediate
$p<p'<4$ and the uniform $\ell^q$ bound for interval Fourier
coefficients where $1/q=1+1/4-1/p'$. Apply 018 to the
residual restricted to its required interval. The discrete
fourth moment equals the normalized continuous one there by
no wraparound. This makes its normalized operator contribution
arbitrarily small in probability. Real and imaginary parts
can be treated separately.

The zero term tends uniformly to 1 on the interior range used
by the cells. Every other term has normalized norm at most
$1-\delta$ by its entrywise bound. Crucially their norms
combine by **maximum** in the limit. Each term is a finite
sum of rank-one matrices, with left and right frequencies
$(k_j+d)g/N$ and $-(k_j+d)f/N$ in the two grid indices
after the mod 6 split. Different clusters are asymptotically
orthogonal on both sides. Hence the two Gram matrices of the
finite lists of unit vectors become block diagonal. Taking
square roots and sandwiching the coefficient matrix proves
the maximum rule even for singular diagonal blocks.

For this orthogonality let $\xi$ be any cross-cluster
frequency difference before multiplication by $g$, so
$X\|\xi\|\to\infty$. We need $(X/g)\|g\xi\|\to\infty$ in
probability, likewise for $f$. If $Y=X^\beta$ and
$Y\|q\xi\|\to\infty$ for every fixed $q$, the prime Bohr
upper bound in my next note gives it. Otherwise pass to
$\xi=a/q+\lambda/Y+o(1/Y)$ with fixed reduced rational.
For $\lambda\ne0$ the possible zeros occupy arbitrarily
short intervals of $g/Y$, negligible by PNT. For $\lambda=0$
and $q>1$ use coprimality, and for $q=1$ use $X\|\xi\|\to\infty$.
This proves the claim by the geometric sum bound.
