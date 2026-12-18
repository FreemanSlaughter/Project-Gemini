# Ten moments of the translate location suffice through thirteen

[Elementary integration and rational enclosures | Full marked sublists below half, [1/4,1/3] pinning, cap four, finite total deviation supported through the stated length]

Use [013](r32_seven.md) and [015](r32_eleven.md). The prime density P
and semiprime moment U obey
\[
 U-2-\tfrac54(1-P)>-D_k
\]
when the density is one above length k.

| k | outward cost in millionths | D_k | prime floor for U at most two |
|---|---:|---:|---:|
| 7 | 808339 | .81 | .352 |
| 9 | 957172 | .96 | .232 |
| 11 | 1097629 | 1.10 | .120 |
| 13 | 1234385 | 1.24 | .008 |

All floors are strict. These are simplex estimates requiring
individual-share marks. No arithmetic transfer is assumed.

## Outside the translated terms

Keep the first two subtotals of 015, with one improvement. For
three regular shares and one big share b below half the cost is
\(1/4+6(1/2-b)\). Replace the charge of 5/4 times the (3,1) mass
upper sum from the 360 mesh by this exact cost bounded at the upper
endpoints of all three small cells in the [1200 mesh](cb31_onebig.md).
The cost increases with their sum. The new total outside the two-big
balanced lists is at most 369211 millionths. Rounding is outward,
including when subtracting the old charge from the earlier bound.

There are no new contributions in these cases. Two tiny shares
cancel. Eleven regular shares cannot occur since every triple would
be above 1/3 by pinning, contradicting its average sum. One big
share leaves room for fewer than eight regular shares. The earlier
meshes already cover all remaining possibilities.

## A polynomial upper bound for the radial integral

Let \(z=|2v-1|\) and use A from 015. For \(0\le z\le1\),
\[
 A(z/2)\le P_*(z)=10^{-5}\sum_{i=0}^5 c_i z^{2i},
 \quad c=(27412,40471,-465650,1159310,-1191923,443341).
\]
For \(H=\min(1/4,1/(3+3z))\), put \(x=H(1+z),y=H(1-z)\).
The integral equals
\[
 6H^2\sum_{k\ge0}\frac{\sum_{i=0}^k x^i y^{k-i}}{k+2}.
\]
Both x and y are at most 1/3. After k=19 the tail is below
\(3^{-20}\). Bound this series above at j/1800 for j=0 through
1800. The integral is convex on each side of 1/3. On the left,
pair symmetric monomials in the expansion or expand the original
integrand in even powers of z with positive coefficients. On the
right use the fixed-limit substitution in 015. Thus the linear
interpolant of the node bounds suffices. Subtract
\(\sum_i |c_i|2i(2i-1)/(10^5\cdot8\cdot1800^2)\) from every
node margin to allow for interpolation error in the polynomial.
All margins stay positive.

## The angular moments

For m=2,4,6,8,10 take the ordered unit simplex, measure
\(d\sigma\) and random location V from 015. Use \(l=m-2\).
With \(b_2=2\) and \(b_m=2^m\) for m at least four define
\[
 M_{m,r}=b_m\int \mathbb E (2V-1)^{2r}d\sigma,\quad 0\le r\le5.
\]
The cost at this m is at most \(10^{-5}\sum c_r M_{m,r}\).
The translates still pay separately, including where their signs
cancel. The coefficients depend on parity through the distribution
of V. The two continuous summands in the centered location use
independent uniforms on [-1,1]. Each other summand uses a sign.
Relative to independent fair signs their law has density
\(1-\tfrac12\prod \epsilon_i\) when l is positive, since l is
even. For l=0 omit the product correction.

To integrate, multiply the coordinates by a radius and introduce
the exponential of minus their sum as in 015. The radial factor is
\((2r+1)!\). Fix the second coordinate y. Use a formal variable t
and write \(S(t)=\sinh(t)/t\), with constant term one. Define
\[
 F=e^{-y} S(ty),\quad G=\int_0^y e^{-x} S(tx)\,dx,
 \qquad (B,C)=\int_y^\infty e^{-x}(\cosh(tx),\sinh(tx))\,dx/x .
\]
Then
\[
 M_{m,r}=\frac{b_m}{l!(2r+1)}
  \int_0^\infty [t^{2r}]FG(B^l-\tfrac12 C^l)\,dy.
\]
At l=0 replace the parentheses by one. Indeed the larger coordinates
are interchangeable, yielding the factorial. The signed product
selects the odd series in each sign, and the moment factorial
\((2r)!\) cancels all but \(2r+1\) of the radial factor.
Odd m have zero cost as before.

## Rational quadrature and error

Enclose the two nonnegative coefficient integrals separately.
For integer k write \(D_k=e^{-y}\sum_{i=0}^k y^i/i!\).
The coefficient in G for even k is \((1-D_k)/(k+1)\).
For k positive the corresponding coefficient in B (even)
or C (odd) is \(D_{k-1}/k\). The constant of B is
\(E(y)=\int_y^\infty e^{-x}dx/x\). The replay uses scale
\(10^{40}\) with directed rounding and stores moment intervals in
those units. It omits the initial power t from each odd series and
restores the degree shift after convolution.

On each dyadic block from \(2^{-40}\) to 64 use 256 equal Simpson
panels with a lattice of four steps per panel. Enclose the one-step
exponential by Taylor degrees 21 and 20 and multiply outwards.
Accumulate E backwards from the interval \([0,2^{-64}/64]\).
On a two-step panel starting at lattice index i add an error
allowance \(16/i^5\). Indeed for a panel of width h the absolute
Simpson error is bounded by
\(h^4\int_{panel}|f^{(4)}|/24\) by expanding to order three at
the midpoint and bounding the integral remainder separately for
the integral and the positive quadrature rule. For \(e^{-y}/y\)
the fourth derivative is bounded by \(24/y^5\), by its Laplace
integral over rates from one to infinity.

Each raw coefficient integrand is a positive mixture of
\(f=y^a e^{-by}\), with integer \(0\le a\le11\), b positive.
For G use x=yu, and for E use its Laplace integral.
The product rule and the factorial integral give
\[
 \int_0^\infty y^4|f^{(4)}|dy
 \le (2a+4)^4\int_0^\infty f\,dy.
\]
In the term with j derivatives on the power, the ratio before
the binomial coefficient is at most \(a^j(a+4)^{4-j}\).
Since each panel width is at most y/256, the total error on the
mesh is at most \(26^4/(24\cdot256^4)\) times the full integral.
This is used as a relative bound after including the tail allowances.

There are at most 3003 products per raw coefficient by weak
composition of degree at most five among at most ten even series
after odd shifts. Below \(\eta=2^{-40}\) each product is at most
\(y(41+\log(\eta/y))^8\), using G at most y coefficientwise
and \(E(y)\le1+\log(1/y)\). Integrate by the binomial formula.
Above 64, all coefficients except those of F are at most one.
The integral per product is bounded by
\((3/8)^{64}11\cdot64^{10}/10!\) by the integer exponential
tail formula. The same bounds cover l=0.

Run r31_halfmarks.py, r32_seven.py, r32_eleven.py and r32_thirteen.py
with their JSON files alongside. The last --red control reduces the
constant term by .002 and fails at zero. The geometric and analytic
reductions are paper arguments. The replay checks the polynomial
bound, quadrature enclosures and final prices in rational arithmetic.
