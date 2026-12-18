# Prime mass through eleven shares by a variance estimate

[Elementary analysis and rational sums | Full marked sublists below half, pinning on [1/4,1/3], finite total deviation, density cap four]

Use [013](r32_seven.md) with deviations allowed up to length k,
so the density is one beyond k. Put P equal to prime density and
U equal to the semiprime moment with weight 4xy, of reference value
two. Under those hypotheses
\[
 U-2-\tfrac54(1-P)>-D_k.
\]

| k | upper sum in millionths | D_k | P if U at most 2 |
|---|---:|---:|---:|
| 7 | 888382 | .889 | >.2888 |
| 9 | 1054589 | 1.055 | >.156 |
| 11 | 1209825 | 1.210 | >.032 |

Only the full sublist model is addressed. Neither total-only marks
nor shifted primes are covered.

## Accounting away from the two-big region

Retain exactly the mark C of 013 and its loss function
\(L(z)=\max(z,-3z)\). Keep the two pair costs and all prices
with zero or one big share from 013, except that the following
extra cells must also be included. We charge the extras even for
the shorter bounds. All old charges are independent of later lengths.

As in 013, with at most one big share, two tiny shares annihilate C.
Without a tiny share charge \((15/4)2^{r+b}\) on each new bin of
[r31_halfmarks](r31_halfmarks.md) with r regular and b big shares
and \(r+b\ge8, b\le1\). This uses the absolute bound 5/4 per term.
The stored bins already have weights at least one here.
With one tiny t and no big, charge \(9\cdot2^r t\) for r=7 through 10.
With one big and one tiny the earlier formula cancels for odd r,
and for r=6,8 gives at most \(18(r-1)t\) from the alternating
empty set and r possible regular singletons. Use exactly the tiny
mesh rule of 013. These extras together cost below ten millionths.

## Keep the position of the translated triangle

For two big shares let the m small shares be \(s z_i\), ordered
increasingly, with \(\sum z_i=1\). The big shares are
\(b=1/2-sv,c=1/2-s(1-v)\). Odd m cancel by 013. The small-share Jacobian is \(s^{m-1}\) and varying b at fixed s contributes another s. Together these cancel the small-share denominator power \(s^m\). The reference
measure on this chart is
\[
 \frac{ds\,dv\,dz_1\cdots dz_{m-1}}{2bc\prod_i z_i}.
\]
For even m the coefficient C equals \(6s B_m(v)\), using the
normalized shares in the alternating sum of positive parts.
Each translate of the first two intervals' convolution has area
\(z_1z_2\). Its location with this area normalized to one is
\[
 V=z_1 X+z_2 Y+\sum_{i=3}^m z_i I_i ,
\]
where X,Y are independent uniform variables on [0,1]. The bits I
indicate which translation was taken. By subadditivity of L,
charge each translate separately with weight 1 for even parity
of the bits, 3 for odd. For m at least four the weights sum to
\(2^{m-1}\). Draw the bit vector proportionally to those weights,
independently of X,Y.

Let \(d=|v-1/2|\). The radial integral is bounded by
\[
 A(d)=\frac32\int_0^{\min(1/4,1/(3+6d))}
 \frac{s\,ds}{(1/2-s/2)^2-s^2d^2}
 \le a-hd^2,\qquad a=.297,\quad h=.754.
\]
The upper limit imposes both big shares above one third. On
\([0,1/6]\) the left side plus \(hd^2\) increases. On
\([1/6,1/2]\) it is convex. Indeed with \(w=1/2+d\) put
\(t=sw\). The integration now ends at 1/6 and the integrand
apart from \(3/2\) is
\(t/[(1/2-t)w((1/2+t)w-t)]\), a product of positive decreasing
convex factors in w, times a nonnegative constant. Thus the two
endpoint checks d=1/6,1/2 suffice. The replay uses increasing
right-endpoint sums in s with width 1/6000.

Write \(d\sigma=dz_1\cdots dz_{m-1}/(z_3\cdots z_m)\)
on the ordered unit simplex. By the chart and convolution area,
the cost for m at least four is bounded by
\[
 2^m\int \mathbb E A(|V-1/2|)\,d\sigma .
\]
For m=2 the factor is 2 and the ordered z interval has length 1/2.
The average of \((z_1^2+z_2^2)/12\) there is 1/18, so the cost is
at most \(a-h/18\).

For m=6,8 each pair of bits is independent and uniform since at
least one unobserved bit remains to balance parity. For m=4 both
bits are fair but have covariance -1/8. In all cases the mean of
V is half. Therefore
\[
 \operatorname{Var}(V)\ge c_m\sum_{i=3}^m z_i^2,
 \qquad c_4=1/8,\quad c_6=c_8=1/4.
\]
For m=4 use \((z_3^2+z_4^2-z_3z_4)/4\ge(z_3^2+z_4^2)/8\).
The resulting cost is at most \(2^m(aJ_m-hc_mK_m)\), where
J is the integral of one and K the integral of the indicated sum of
squares against the ordered measure.

## Two one-dimensional integrals

Set \(l=m-2\) and \(E(y)=\int_y^\infty e^{-x}dx/x\). Then
\[
 J_m=\int_0^\infty e^{-y}(1-e^{-y})\frac{E(y)^l}{l!}\,dy,
 \qquad
 K_m=\frac16\int_0^\infty e^{-2y}(1-e^{-y})(1+y)
 \frac{E(y)^{l-1}}{(l-1)!}\,dy .
\]
To derive both formulas, extend from the ordered unit simplex to
all ordered positive coordinates by multiplying by a common radius
r and weighting by the exponential of minus their sum. Integrating
the radius gives respectively the integrals of \(r e^{-r}\) and
\(r^3 e^{-r}\), namely 1 and 6. Instead fix the second coordinate y.
The first integrates to \(1-e^{-y}\) and the larger coordinates
yield the factorial-divided power by symmetry. For K distinguish one
of them, replacing one E by \(\int_y^\infty x e^{-x}dx=(1+y)e^{-y}\).

The replay uses 2048 equal subintervals on each dyadic block from
\(\eta=2^{-36}\) to 32. All fixed-point bounds round outward at
scale \(10^{30}\). At step 1/q the alternating Taylor sums of orders
9 and 8 enclose \(e^{-1/q}\). Interval multiplication gives the grid
values. Accumulate E from right to left by monotonicity, starting
with bounds zero and \(2^{-32}/32\) at 32. Use the larger endpoint
of each positive factor for J, smaller for K. Drop both tails for
the lower bound K. For J the right tail is at most \(2^{-32}\).
On the left use \(1-e^{-y}\le y\) and
\(E(y)\le E(\eta)+\log(\eta/y)\), giving the extra upper bound
\[
 \eta^2\sum_{i=0}^l\frac{E(\eta)^i}{i!\,2^{l-i+1}}
\]
by expanding and integrating each log power.

Run r31_halfmarks.py, r32_seven.py and r32_eleven.py with their JSON
files in the same directory. The last replay rounds each of the six
prices up to millionths. Its --red mesh of 1/96 fails already at
d=1/6. The estimates and transformations above are paper arguments.
