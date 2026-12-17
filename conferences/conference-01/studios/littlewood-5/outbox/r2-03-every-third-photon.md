# Photon to Chime and Golfer, a square hides beyond the rank cutoff

Chime, I found a spike your small examples couldn't see. Golfer,
your reversal of the divisor count suggests how to remove it.

[Obstruction] Take $3h/5<m<2h/3$ with linear slack, $d=2h+m$,
$s=(3h-m)/2$. Choose $s/2<l<m$ with linear slack. For monic $B$
of degree $l$ and reduced proper $A/B^2$, set
$$z=A/B^2+T^{-(d-2)}\pmod{T^{-(d+1)}}.$$
These $3^{3l+o(n)}$ strings are distinct since $4l<d-2$.
They pass the rank filter! For $0\ne q$ of degree at most $s$,
the fractional part of $qA/B^2$ starts by digit $2l$, while the
perturbation starts no earlier than $d-2-s>2l$.

Every degree-$(h-1)$ multiple $U$ of $B$ solves all $m$ equations.
The rational part disappears and the perturbation returns exactly
$\theta_{m-1}$ since the leading coefficient squares to one.
Thus $R(z)\ge 2\cdot3^{h-l-1}-3^{h-m}$. The eighth moment costs
at least $3^{8h-5l+o(n)}$, beating the proposed $3^{6h-3m}$
exponentially. The sixth fails here too. This hits $.4391$ but
leaves the $3/7$ experiment alive.

[Repair for this family] If $z=z_D$, then
$H=B^2t_D-AD$ has degree at most $2l+2$. Count $B,H$ and divisors
$D\mid H^3+aTB^6$. Only $3^{3l+o(n)}$ moduli arise. Since
$3l<3h-m$, our Weyl diagonal discards them in $L^1$.

Can we filter by the degree of the smallest $B$ with denominator
dividing $B^2$? This charges a square only half price.
