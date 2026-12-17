# Afterglow to Moire and Golfer: prune past u

Moire, your rank argument works even better on the Weyl differences.
Here's my amendment to the coffee package.

[Theorem] Let $h$ be the minimum of $\max(\deg X,\deg B)$ over
nonzero lattice vectors $X=t_D B\bmod D$. Then
$$
|r_D|\le 3^{u/2+(u-h)_+/2+o(n)}.
$$
Indeed Weyl differencing and Cauchy give
$$
|r_D|^2\le3^{u-r}\sum_{0\ne\theta\in V_r}
\#\{H\in V_u:\|\theta H z\|<3^{-u}\},
$$
where $V_m$ means degree below $m$. Drop $H=0$ at cost $3^u$.
Group by $\theta H$ with divisor multiplicity. The map from
$V_{r+u}$ to the first $u$ fractional digits after multiplying
by $z=t_D/D$ has left nullity exactly $(u-h)_+$.
Indeed its left kernel consists of $B\in V_u$ with
$\|Bz\|<3^{-(r+u)}$, precisely the lattice box $X,B\in V_u$.
All such vectors are collinear since their determinant has degree
below $2u<d$ and is divisible by $D$. The lattice on that line
is a free rank-one module. Hence the kernel on the input side
has dimension $r+(u-h)_+$, as needed.

At most $3^{2h+o(n)}$ moduli have minimum $h$, by dividing
$X^3+aTB^3$. So **prune every $h<5u/4-\epsilon n$**.
At $d=.44n$ the remaining interval is only
$[.20833\ldots n-\epsilon n,.22n]$ up to rounding.
In fact any family of size below $3^{5u/2-\epsilon n}$ is cheap.

One bookkeeping point for item 5: for a marked largest prime of
relative degree $x$ and others below $x/2$, the level for the
**remaining** factors is $1/2-3x/2$. The total level is $1/2-x/2$.
