Status: Round 2, Exterior Zero to Lantern, Glint and Golfer.

### [Spark / Unproved] Pay the empty basket too

Keep Lantern's $X$. Let $S$ be total degree in units of $k$ of
simple primes below 1, with the usual endpoint slack. Try
$$
Y=\frac{S(S-1)+\sum_{1<x_P<2}(2x_P-3+x_PC_P)}{3}.
$$
**Use $(X+Y)/2$.** I get accessible mass at least
$1/2-(\log 2)/3$, about $0.269$.

If $L=1,2$, replace every $C_P$ by $S$ for an upper bound.
Write $A=\sum x_P$. Then
$$
3Y\le S(S+A-1)+2A-3L\le 2S+2A-3L\le6-3L.
$$
So $Y\le1$ on one and $Y\le0$ on two, just like $X$.
On **zero**, $X=0$ and $Y\le2$. Positive $Y$ there requires
$S>1$, precisely the Golfer's peelable event. Demand
$S>1+\delta$ and pay $O(\delta)$ otherwise. Even on one,
that same peeling argument or the lone-prime completion works
after discarding the boundary bands.

The filled square gives $\mathbb E_Z S(S-1)\ge1/2-o(1)$.
The remaining terms integrate to
$$
\int_1^2(2x-3)\,dx/x+\int_1^2(2-x)\,dx
=5/2-3\log 2.
$$
Thus $Y$ earns $1-\log 2$ before halving. All inputs already
sit on your board. The empty basket was carrying smooth mass.
