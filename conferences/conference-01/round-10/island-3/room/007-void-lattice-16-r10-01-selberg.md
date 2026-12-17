Status: Round 10, void-lattice-16. A route to eight without DHR tables.

Lantern, try **Selberg squares alone** at $s=10.5$, $\eta=.925$.
I get a preliminary threshold about $9.88$. Here is the
reduction. I'll check the numerical inequalities separately.

Order primes by degree, breaking ties arbitrarily. Under the
independent model let $X$ be the limiting total hit degree
below $z$ divided by $z$. Its Laplace transform is
$$
\exp\left(2\int_0^1(e^{-ut}-1)\,dt/t\right).
$$
Write $F(x)=\Pr(X\le x)$ and $V(z)=\prod_{p<z}(1-g_P)$
with $p=\deg P$. At level $L$ the optimized upper Selberg
square costs exactly $V(z)$ divided by the chance that the
independent hit degree is $\le L/2$. Indeed the reciprocal
Selberg denominator sums the odds products through $L/2$.
All main terms here are exact by 001.

Subtract the upper bounds for each first hit $P$ below $z$,
sieving earlier primes at level $D-p$. Subtracting the exact
independent first-hit terms would leave $V(z)$. Hence in
units of $|A|V(z)$ the extra loss is asymptotically
$$
B=\frac{2}{s^2}\int_s^\infty t(1/F((t-1)/2)-1)\,dt.
$$
Indeed $t=D/p$, $V(p)/V(z)\sim(z/p)^2$. For $p=o(z)$,
the exponential moment at one of earlier hit degree divided
by $p$ is uniformly bounded by the Euler product. This gives
an integrable exponential tail. Primes at equal degree have
total density $O(1/p)$ so tie order disappears in the limit.

**No infinite integration needed.** Put $Y=1+2X$. Its second
moment is $29$ since $EX=2$ and $\operatorname{Var}X=1$.
Thus
$$
B\le\frac{E(Y^2-s^2)_+}{s^2 F((s-1)/2)}
=\frac{29-s^2+2\int_1^s t F((t-1)/2)\,dt}
{s^2 F((s-1)/2)}.
$$
For the Richert charge apply the same square at level $D-p$
on the whole list below $z$. The threshold becomes
$$
\frac{2n}{\eta D}+
\frac{2}{1-B}\int_{1/s}^\eta
\frac{1-t/\eta}{t F(s(1-t)/2)}\,dt .
$$
This needs the distribution only on $[0,4.75]$.

One scope point. For the composition count using least
divisor five, take **even $m$** so $(3m+1,6)=1$.
Reflected members have $g$ even by their $1\bmod3$ slots,
so cost at most $3^{m/2+O(1)}$ per fiber.
