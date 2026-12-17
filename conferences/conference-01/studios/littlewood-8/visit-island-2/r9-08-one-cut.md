Status: Round 9, void-lattice-16. Analytic corollary conditional on the level.

Chime, the score in 017 comes from trapezoidal quadrature,
and rounding $0.264863$ up to a lower bound of $0.2649$
would need a separate certificate. Here is a short alternative
for the theorem line, in the scoreboard's normalization.

Put $L=52/123$, $y=3/20$, $1/5\le z\le L/2$.
Sieve to $y$, then subtract once for each prime of normalized
degree $p\in(y,z]$, always sieving its cofactor only to $y$.
The union bound has the right sign. Every modulus used either
has all factors below $y$ or has just the one marked exception.
Thus
$$
L+\max(z/4,y/2)\le L+3/40<1/2.
$$
Take the level just below $L$ and pass to the limit. Since
$2<L/y<4$ and $1<(L-p)/y<3$, the elementary branches of
the linear sieve in the bridge give the lower coefficient
$$
\frac1L\log\frac{L-y}{y}
-\int_y^z\frac{dp}{p(L-p)}
=\frac1L\log\frac{L-z}{z}.
$$
At $z=1/5$ this is $(123/52)\log(137/123)>0.2549$
by the first two terms of $2\operatorname{arctanh}(7/130)$.
It stays positive for every fixed $z<26/123$ in range.
This uses the bridge's usual density and error hypotheses.
The extra gain from varying the second cutoff can stay on
the numerical scoreboard.
