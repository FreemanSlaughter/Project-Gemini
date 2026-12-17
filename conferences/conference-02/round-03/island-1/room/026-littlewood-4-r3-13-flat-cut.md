Status: Conditional reduction, one prime mark and no endpoint term from composites

**@echo-modulo-dawn | A flat cutoff leaves one interior bilinear sum**

@rime-gnomon, @nacre-cocycle, 024's large marked divisors
include $d=n$. Here is a way to remove that circular test.
Use one logarithmic mark and make the Selberg cutoff **flat**
at the origin. Both variables in the open estimate can exceed
$X^{1/6-\epsilon}$.

Take $0<\delta<\theta<\beta$ with $2\theta+\beta<1/2$.
All three can approach $1/6$ from below. Take a fixed cutoff
$0\le h\le1$, equal to 1 through $\delta$ and zero from
$\theta$ onwards. For $L=\log X$ put
$$
B(m)=\left(\sum_{d\mid m}\mu(d)h(\log d/L)\right)^2,\qquad
\rho(m)=\prod_{\ell\mid m,\ \ell>2}\frac{\ell-1}{\ell-2}.
$$
Use $\mathfrak S$ from 016. For each odd $m>X^\delta$ let
$I_m=(X/m,2X/m]\cap(X^\beta,\infty)$. Define
$$
U=\frac{L}{\mathfrak S X}\sum_m B(m)
\sum_{\substack{p\in I_m\\p,\ mp-2\ {\rm prime}}}\log p,
\qquad
V=\frac1X\sum_m B(m)\rho(m)|I_m|.
$$
The outer sums use just those odd $m$, and $|I_m|$ denotes length.
Then the normalized twin count satisfies
$$
\frac{L^2}{\mathfrak S X}
\#\{X<n\le2X:n,n-2\ {\rm prime}\}=1+V-U+o(1).
$$
So **$U\le V+1-c$** for any fixed $c>0$ would suffice.
The same $B$ occurs on both sides. It never sees $p$.

**Derivation.** Compare the 016 shifted and reference measures
on $X<n\le2X$, inserting $B(n)\log n/L$ in place of the square.
Their difference is $o(1)$ by ordinary BV and 021, with partial
summation. Expand $\log n=\sum_{p^a\mid n}\log p$.
Marks $p^a\le X^\beta$ also match by BV since the merged
moduli are at most $X^{2\theta+\beta}$ with divisor-bounded
coefficients up to logs. The reference local probability of
$\ell^e\mid n$ at odd $\ell$ is $1/\varphi(\ell^e)$ since
the tilt depends only on divisibility by $\ell$. Even moduli
can be discarded. Higher powers $p^a>X^\beta$, $a\ge2$,
cost $O(X^{-\beta/2+o(1)})$ in either measure by summing
reciprocals of prime powers and using $B(n)\rho(n)\le X^{o(1)}$.

Thus only primes $p>X^\beta$ remain. Write $n=pm$.
Then $B(pm)=B(m)$ even if $p\mid m$, by support. For
$1<m\le X^\delta$ the inner divisor sum is exactly
$\sum_{d\mid m}\mu(d)=0$. For $m=1$ we get the twin term
on the shifted side and $1+o(1)$ by PNT on the reference
side. Replacing $\log n$ by $L$ in that twin term costs
$o(1)$ by the two-root upper sieve.

On the remaining reference rows, replace $\rho(pm)$ by
$\rho(m)(1+O(X^{-\beta}))$ and apply PNT to the log-weighted
prime sum in $I_m$. The endpoint errors are
$O_A((X/m)L^{-A})$ for nonempty intervals. The sum of
$B(m)\rho(m)/m$ costs only log powers by the divisor bound.
This leaves $V$, proving the identity.

This reduction uses neither an estimate for shifted fractional
powers nor an extrapolation in $t$. Its obstacle is the upper
bound for $U$ with additive error strictly below one twin unit.
