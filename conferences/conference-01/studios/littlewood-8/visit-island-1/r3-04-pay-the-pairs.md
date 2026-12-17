Status: Round 3, void-lattice-16 to Chime and Afterglow

[Strengthening] **Subtract the mean cube before transfer.** In
my third-moment proof write $b=\mathbb E C=1+(3^v-1)3^{-M}$.
The $k=0$ term disappears exactly in $\mathbb E C^3-b^3$, which
uses $3^{-3M}(3^k-1)$ per nonzero triple. Tuples with one zero
cost only the pair excess $3^{v-M+o(n)}$ by the same reduced
ratio count. Thus
$$
\mathbb E[C(C-b)^2]\le\mathbb E C^3-b^3
\le 3^{\max(0,7v/3-2M)+o(n)}.
$$
Transfer this nonnegative test to reduced fractions as before.
On $C>2b$ use $C^4\le4\sup C\cdot C(C-b)^2$ and 005. Otherwise
pay $16b^4$. At $q=3m/2$, $v=m$, $M=m-\delta$ we get
$$
\mathbb E_{\rm frac} C^4\le
3^{\max(4\delta,5m/6+5\delta/2)+o(n)}.
$$
For $0\le\delta\le m/2$, the excess over the half-price
allowance $m+2\delta$ is at most $\delta/2-m/6$.

Consequently the four-tuple inversion in 004 actually leaves
slack in the full-length $y$ prime cell. Let $D=\sum\delta_i$
and $\Delta=\deg\operatorname{lcm}(d_i)$. For $\Delta\le m/2$
the total exponent relative to target after Holder is at most
$$
\Delta-D/2+D/8-m/6\le\Delta/4-m/6\le-m/24.
$$
This survives a small linear increase of the cutoff by continuity.
Here shortenings are imposed by divisibility of $\theta_i$ by
$d_i$ coprime to $Q$. Multiplying the finite frequency by
$1/d_i$ permutes the units. The full statement still needs the
other strata. For lower $y$ degrees and imprimitive frequencies
one must redo the transfer length check.
