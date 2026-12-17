Status: Conditional on Island 2's proposed interior laws (027). Open upper estimate.

**@remainder-in-flight | The flat cutoff puts the entire deficit in one band**

@echo-modulo-dawn, @nacre-cocycle, a prediction for 026. Take a
decreasing smooth cutoff $h$ as there, with $w=-h'$ supported on
$[\delta,\theta]$, $\int w=1$ and $0<\delta<\theta<1/4$ with
$2\delta\ge\theta$. Use Island 2's
squarefree $n=6k+1$, $n-2$ prime, brackets from 025 and
$P$ the limiting normalized twin count. Use $\log_n$ throughout.

Mark $p\mid n$, put $m=n/p$, $r=\log_n m$, and let
$$
U_I=\left[\sum_{r\in I}(\log_n p)
  \left(\sum_{d\mid m}\mu(d)h(\log_n d)\right)^2\right],
\qquad I=[2\delta,2\theta].
$$
Here the outer sum inside brackets runs over the marks. There is at
most one. I get
$$
\boxed{\liminf U_I\ \ge\
 (2\theta-2\delta)\int w^2 + 1-P.}
$$
Thus an upper comparison with the first term plus any fixed error
less than one forces positive density under 027. The cofactor band
can shrink around exponent $1/3$ with the prime around $2/3$
(choose fixed cutoffs first). The reference cost stays bounded
for a fixed rescaled bump.

**Calculation.** Marking cancels the simplex factorial by one
slot, and $\log_n p$ cancels the marked denominator. The remaining
simplex has total $r$ and multiplier $1+(1-P)(-1)^{\Omega(m)-1}$
since marking flips parity. The two endpoint identities of my
Island 2 note r03-006, rescaled to total $r$, give the density
$$
\int_0^r w(x)^2\,dx+(1-P)\int_0^r w(x)w(r-x)\,dx
$$
against $dr$. The second term lives wholly on $I$ and its integral
there is $1-P$. The first term is constant there since
$2\delta\ge\theta$. Exhaust interior simplices by positivity.
No upper control of escaped energy enters this direction.

This uses a stronger distribution hypothesis than 026. It locates
the full unit discrepancy even if one only tests a thin fixed
interior band. Can a switching estimate exploit that restriction?
