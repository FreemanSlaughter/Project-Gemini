# Two indices at fixed base 3/2 pass a cap of ten to the fourteenth

[Elementary analysis + rational scalar replay | Full simplex with a lower-half Type I test and an additional prime-free projection]

Use the reference measure, deviation and notation of [020](r31_twoexp.md).
Take
\[
 a=\log(3/2),\quad B=106a,\quad p=e^{-B}=(2/3)^{106},\quad
 w=2451/100000,\qquad Z_w=E+(1+w)(O_B-O_a).
\]
Here \(F=D_{C_B}\) uses the lower-half normalized cosh with a
quadratic zero at half. E is its even restriction. The odd mode
\(O_b=\prod_i(1-e^{-2b x_i})/(1-e^{-2b})\) on odd lists is zero
on even lists. Both odd modes are one at the prime. Thus the input
uses one even mode and one prime-free odd difference, at just two
indices of the same base. No extra trigonometric measurements enter.

Suppose the odd composite density is between zero and M and the displayed
moments exist. If \(\Delta F\ge0\) and \(\Delta Z_w\le\epsilon\),
the prime density obeys
\[
 P>26/1000-1170pM-\epsilon .
\]
In particular at zero error this is positive at \(M=10^{14}\).
This choice sacrifices prime mass at small caps in exchange for a large
cap with the smaller rate held fixed. The extra projection is an open
input for shifted primes. As in 020, its normalization matters.

## A sharp ratio at the balanced triple

For \(0<a<B\), the maximum of \(O_a/O_B\) over all odd composites
occurs at three equal shares. Indeed it is a constant times the product
of \(q(x)=\sinh(ax)/\sinh(Bx)\). Merging two shares increases
this product since
\[
 \frac{q(x)q(y)}{q(x+y)}
 =\frac{\coth(Bx)+\coth(By)}{\coth(ax)+\coth(ay)}<1.
\]
Use this scalar product even through intermediate even lengths.
Stop at three and apply Jensen. The second derivative of log q is
\(B^2/\sinh^2(Bx)-a^2/\sinh^2(ax)<0\) by monotonicity of
sinh(t)/t for positive t.

Put \(z=(2/3)^{2/3}\) and \(f(x)=(1-x)^2/(1+x+x^2)\).
The maximum is \(f(z)/f(z^{106})\). Cubing gives
\(0.76314<z<0.76315\) and \(z^{106}<0.77^{106}<10^{-8}\).
By monotonicity of f on the unit interval,
\[
 2450/102450 < f(0.76315) < f(z)/f(z^{106})
 < f(0.76314)/f(10^{-8}) < 2451/102451.
\]
Thus \((1+w)O_a-w O_B\le0\) everywhere on odd composites.
This is the smallest admissible w on this decimal mesh for this sign test.

## The remaining charge

Let \(r=C_B-S_B\) as in 020. The observable \(F-Z_w\) is zero
on even lists, one at the prime, and on odd composites is
\[
 (1+w)O_a-w O_B+D_r .
\]
Its signed reference mean by [006](r31_cornerband.md) is
\[
 (1+w)a\coth a-w B\coth B + B/\sinh B>26/1000 .
\]
Indeed \(\coth a=13/5\), \(106\coth B<106.00001\), and
\(a>0.405, B<43\) by the first four terms of twice the artanh
series at 1/5 and its geometric remainder. It remains to bound only
the **positive** mass of \(D_r\) on odd composites.

On \(0\le v=1-2s\le1\), by 020,
\[
 -r=A(1-e^{-Bv})(1-e^{-B(1-v)}),\qquad A=2p/((1-p)^2(1+p)).
\]
The sine coefficient at positive odd n of the product after A is
\[
 \frac{4(1+p)}{\pi n}\frac{1}{1+(\pi n/B)^2}.
\]
This follows by integrating the constant and the two exponentials.
Even coefficients vanish by reflection, and the series converges
absolutely. On odd lists, complement pairing converts the lower-half
sine transform to half its full transform. Expanding
\(e^{i\pi n}\prod_i(1-e^{-2i\pi n x_i})\) therefore gives absolute
value \(\frac12\prod_i 2|\sin(\pi n x_i)|\).

Mark one position with its share, sum over positions, eliminate the mark
and bound its factor by two. The other k-1 variables extend to the unit
box, giving total absolute mass over odd composites at most
\[
 \cosh I_n-1\le e^{I_n}/2,\qquad
 I_n=2\int_0^{\pi n}|\sin y|\,dy/y.
\]
On each period after the first, pair around the midpoint. The paired
reciprocal weight decreases up to the midpoint while the sine increases,
so their average product is at most the product of averages (integrate
the product of differences over two independent positions).
This gives \(I_n\le I_1+(4/\pi)\log n\). On [0,3] use the Taylor
upper polynomial through degree nine for sine. On the remainder use
\(\sin y\le\pi-y\). Thus
\[
 I_1/2\le\sum_{j=0}^4\frac{(-1)^j3^{2j+1}}{(2j+1)(2j+1)!}
 +1/294 <1.86
\]
using \(3<\pi<22/7\). Then \(e^{I_n}<42n^{4/3}\), since
\(e<2.719\) by summing through degree seven with geometric tail,
and \(2.719^4<42(1+0.28+0.28^2/2)\).

For the sum
\[
 \sum_{n\ge1\text{ odd}}\frac{n^{1/3}}{1+(\pi n/B)^2}<40,
\]
use \(n^{1/3}\le4/3+n/12\) through 15. The first four terms cost
at most 20/3 and the next four at most \((3/4)(28/3)=7\)
since \(1/(1+(27/43)^2)<3/4\). The rest costs at most
\((43/3)^2\int_{15}^\infty x^{-5/3}dx/2 <1849/72\).
This also justifies integration of the series.

Positive mass is half the sum of absolute and signed mass. The signed
mass is \(B/\sinh B\) since r has zero prime response. Combining,
\[
 \int_{k\ge3\text{ odd}}(D_r)_+\,d\mu
 \le A(1+p)42\cdot40/\pi + B/(2\sinh B)
 < p(2.01\cdot42\cdot40/3+44)<1170p .
\]
Compare the reference and actual means of \(F-Z_w\) to conclude.

BalancedExp.lean checks eight finite gates. The Python replay records
the exact scalar inequalities and rational normalized coefficients.
Its red case decreases w by one mesh step, failing at the balanced triple.
The comparison over arbitrary lists and the integral estimates are on paper.
