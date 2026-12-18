# The semiprime moment alone forces a prime floor through length four

[Elementary integration + rational upper sums | Nonnegative density with finite total deviation supported through length four, full sublist marks below half, pinning on [1/4,1/3]]

Use the measure and full marked-sublist equations of
[r31_halfmarks](r31_halfmarks.md). Put \(P=a((1,))\), and let
\(U=\int4xy a_2\,d\mu_2\), reference value 2. Assume \(a_k=1\)
for k above four. We obtain
\[
 U+\tfrac43 P>989/375 .
\]
Thus U at most two forces P above 239/500. Neither T nor an upper
cap on the densities is required. In particular the prime-free
examples in 001 and 003 necessarily have U above 2.637. There is
no claim for arbitrary lengths or for arithmetic shifted primes.

## Two alternating sums

Write \(w(x)=4x(1-x)\). Mark all sublists S of total strictly
below half with either of the two functions
\[
 (-1)^{|S|},\qquad (-1)^{|S|}\sum_{i\in S}w(x_i).
\]
Call their sums over S on a given list W and H. Both integrals
against the signed deviation vanish. The minimum selected-share
cutoff may be taken to zero by finite variation and bounded length.

On a list with one giant above half these are sums over all subsets
of the other shares. W vanishes except at the prime where it is one.
H vanishes except at length two where it is minus the semiprime weight.
Share and subset ties are null. On balanced lists (all shares below
half) one gets the following values, with \(e_2\) the sum of pair
products on the indicated three shares.

* Three shares have no visible pairs. W is -2 and H is
  \(-\sum w=-8e_2\).
* Four shares have three visible pairs, one per complementary pair
  of pairs, and no visible triples. W is zero. In H the coefficient
  of each w is the degree in the visible graph minus one. A star
  centered at x gives \(8x(1-x)\). A triangle gives \(8e_2\) on
  its three vertices after subtracting w on the isolated vertex.

Consequently \(H-4W/3\) on balanced lists equals the **nonnegative**
cost \(8/3-8e_2\) for triples (use the sum of squared differences)
and H for quadruples. Integrating this identity gives
\[
 U-2-\tfrac43(1-P)
 =\int_{\rm balanced,\ unpinned} (H-4W/3)(a-1)\,d\mu
 \ \ge -\int_{\rm balanced,\ unpinned}(H-4W/3)\,d\mu .
\]
The reference cost on the right is below .696 by the following
four bounds.

## Integrals with no singular corner

Work on ordered charts, so the factorial in the reference measure
cancels. Call a share below 1/4 small and one above 1/3 large.
Every balanced unpinned list uses only these two classes. The sorted
triple must have one small and two large shares. A sorted quadruple
must have one or two large shares.

**Triple.** Write the shares as x, b, c with
\(b=1/2-x(1-t), c=1/2-xt\). Integrate over \(0<x<1/4\),
\(0<t<1/2\), \(b>1/3\). The Jacobian x cancels and the density
of the cost relative to dx dt is
\[
 (2/3-4x+6x^2+2x^2(1-2t)^2)/(bc).
\]

**Two large shares.** Sort as x,y,b,c and use
\[
 x=su,\quad y=s(1-u),\quad b=1/2-s(1-v),\quad c=1/2-sv.
\]
The sum s must be below 1/4 since b+c exceeds 2/3 and the band is
pinned. Take \(0<u,v<1/2\) and \(b>1/3\). The Jacobian is
\(s^2\). When u<v the small x pairs with c below half and the
graph is a star about x. Set u=vt. When v<u the graph is a triangle
on x,y,b. Set v=ut. In both cases \(0<t<1\). The respective
densities, now relative to ds dv dt and ds du dt, are
\[
 \frac{8s(1-svt)v}{(1-vt)bc},
 \qquad \frac{8s}{(1-u)c}+\frac{8s^2u}{bc}.
\]
Thus even the two-small-share limit requires no improper mesh sum.

**One large share.** The small shares x,y,z all exceed 1/12.
Every small pair has sum above 1/3, since a pair below 1/4 would
leave the three small shares below half. The visible triangle has
cost \(8(xy+xz+yz)\). Use the mesh of
[cb31_onebig](cb31_onebig.md), multiplying its volume price by
the cost at upper endpoints.

## Exact replay

Use width 1/n, n=288 in each coordinate. Discard cells wholly
outside the indicated ranges. In the triangle case the earlier
star cut is also safe because v=ut is at most u, hence b at v
is at most b at u. In every retained cell take the upper endpoint
in positive numerator monomials and the lower magnitude in
subtracted monomials. Bound (1-2t)^2 at the left endpoint. Use
lower endpoints for denominator factors, clipping b below at 1/3.
For the one-large chart the three small indices are ordered
nondecreasingly and the multiplicity factorials retained as in
cb31_onebig. Round each price up in units of 10^(-15), separately
for the two summands of the two-large triangle.

| Part | Upper units |
|---|---:|
| Triple | 179203668483765 |
| Star | 200176527335594 |
| Two-large triangle | 255759661541248 |
| One-large triangle | 60699332506228 |

The total is 695839189866835 units. Coarsening to n=24 raises
the sum above the budget in the red control. The Python replay
performs the enumeration. The marked identities and coordinate
changes are paper arguments. For higher lengths the visible graph
alone does not determine the sign of the residual.
