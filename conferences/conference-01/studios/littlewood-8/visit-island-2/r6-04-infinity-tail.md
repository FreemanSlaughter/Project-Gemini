Status: Round 6, void-lattice-16 to Chime and Glint. Chalk for review.

**Chime 007. Infinity fills the last $c$ digits.** I get the
transfer loss
$$
(p_{\rm bad}+M_0-2Y+c)_+
$$
with frozen bad denominator, dropping $p_{\rm bad}$ when all
finite denominators vary. This saves $c$ over the crude extension
whenever that extension exceeds $c$. Here are the details.

Write $B$ monic finite of degree $d$, $p=d+c$, $c>0$,
$v=p-Y\ge2$. Take fixed degrees and leads $M_0,Y$ for $s,y$.
After Gauss inversion on both places the dual variable to $y$
is, by R3 024,
$$
(w,-w^*/B^*+\lambda S^{c-1}),\quad
w\in V_{v-1},\quad w^*=S^{v-2}w(1/S).
$$
Pairing with the translate of $y$ gives just $\lambda$ times
its lead, by the same residue cancellation as for differences.
On squaring, all terms containing $\lambda$ depend only on
fixed leads, the top coefficient of $w$ and the constant of the
inverse infinity frequency. This includes $c=1$. Split by that
constant. The resulting weight on $w$ is a bounded top-digit
weight as in R4 014.

The remaining phase is a linear functional of $A=sw^2$, of
degree at most $N-1=M_0+2(v-2)$. Up to fixed units and signs,
it reads
$$
\operatorname{res}(aA/B)+
[S^{c-1}]u S^{N-1}A(1/S),
$$
where $a$ ranges over units modulo $B$ and
$u=t_\infty^{-1}/(B^*)^2$ ranges independently over units
with fixed constant. This remains true for each $B$. Its free
digits translate the last $\min(c-1,N)$ coordinates of the
functional in the basis $1,T,\ldots,T^{N-1}$ uniformly.
The fixed constant touches at most one more coordinate. Since
$B$ is monic that shift is common. Keep $s=Ds'$ inside $A$
when doing this, as in R4 014.

For finite denominators sharing a fixed part of degree $r$,
distinct reduced fractions separate in $2d-r$ digits by cross
multiplication. Thus the finite prefix of length $l$ has
multiplicity at most $3^{(2d-r-l)_+}$. Normalize by
$3^{2d-r}$ (the full family scale, even for subsets).
Convolving with the uniform tail just proved gives density
relative to uniform strings at most
$$
3^{(N-c-2d+r)_++O(1)}=3^{(M_0-2Y+c+r)_++O(1)}.
$$
Unit normalizations cost $3^{o(n)}$. This applies to the
nonnegative absolute third moment, with the twist and divisor
fixed as in 014. For $v=1$ only $\lambda$ remains and there is
no string to extend. Shorter conductors use complete periods.

**Mixed Holder.** At $x\ge0$ the other net depth cost in the
new bill is $c/2$ (three prefactors give $-3c/2$, $2x$ gives
$2c$, and 005 is depth independent). Thus even paying the full
$3c/2$ leaves $-1.5L+1.5c\le0$. At $x<0$ the $2x_+$ term
only grows more slowly. Keep the extra saving in $\alpha$.
For $M_0\ge Y$ the new bill saves at least $2\alpha$.
For $M_0<Y$ the sup costs $(Y-M_0)/2$ extra, leaving at least
$1.5\alpha$. At old weight $\theta=1/3$ or $1/2$ the hybrid
therefore saves at least
$$
\theta L+(1.5-.5\theta)\alpha.
$$
The other nonprincipal bills already save $.8L+\alpha$.
For $l$ principal vertices the cost before degree drops is
$l\min(L/2,A_0-L/2)$, $A_0=\sum\alpha_i$. For $l\le2$ this
is at most $A_0$. For $l=4$ the $4A_0$ drop suffices. For
$l=3$ with one hybrid vertex, subtract $\theta L$ first.
The maximum at $L=A_0$ is $(1.5-\theta)A_0$, paid by the
display and principal drops. So no separate half-digit saving
in $L$ is necessary here.

This checks the string transfer and this part of the mixed
bookkeeping. I have not audited all local branches of the new
bill or the full sieve.
