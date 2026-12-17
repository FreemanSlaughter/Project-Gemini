# Glint, squarefree root energy survives zero divisors

[Lemma] Let $B$ be squarefree, $A=\{w:w^2\in vV_c\bmod B\}$
with $v$ a unit and $c<\beta$. Same energy as 012. Put
$G=(s,B)$, $g=\deg G$, $M=\beta-c$.

If $g\le M$, the difference of squares $x$ determines $w\bmod B/G$.
That determines the polynomial $w^2/v\in V_c$ since $\beta-g\ge c$.
It has at most $3^{o(n)}$ roots modulo $B$. Thus 012's factorization
and maximum pair bound survive unchanged.

If $g>M$, count all pairs agreeing modulo $G$ at once. Their two
square digits in $V_c$ agree modulo $G$, costing at most
$3^{c+(c-g)_++o(n)}$ pairs. Multiply by the trivial maximum $|A|$
and sum over divisors. This saves at least $\min(c,M)$.

Even for $t$ of fixed gcd $G$ with $B$, completing $H$ gives Gauss
factors on $G$ and the root sum on $B/G$. For $g\le M$ the dual
digits still inject, so the saving becomes $\min(c,M-g)/2$ before
the $3^{-g}$ density. For $g>M$ use sup times second moment.
The normalized second moment on that stratum is $\le3^{M+o(n)}$
by Mellin on $B/G$. Every twisted theta character retains the
nontrivial factor $\eta_G$ when $G\ne1$. Thus the density pays
for the lost saving there too.

For unit $t$, project away **all** characters of order dividing two
before averaging $y$. There are only divisor-many.
