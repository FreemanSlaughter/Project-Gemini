# The semiprime bound through length five

[Elementary integration and rational sums | Full marked sublists of total below half, pinning on [1/4,1/3], cap four, finite total deviation supported through length five]

In the setup of [005](r32_upair.md), permit deviations at length
five as well. Impose the cap of four. Then
\[
 U+\frac{61}{50}P>2.1729 .
\]
Thus U at most two forces P above 1729/12200. No assumption on
the triple moment T is used. This is a simplex result with no
transfer to shifted primes.

## The sign at five

Use W and H from 005, set \(\lambda=61/50\), and put
\(C=H-\lambda W\). As before,
\[
 U-2-\lambda(1-P)=\int_{\rm balanced,\ unpinned} C(a-1)\,d\mu.
\]
All balanced coordinates are below half, and the price to bound
the right side below is \(\max(C,-3C)\), since \(0\le a\le4\).

At length five let r count pairs of sum above half. Exactly r triples
are visible, the complements of those pairs. There are no visible
four-subsets. If coordinate i belongs to d of the r pairs, its
coefficient in H is \(-1+(4-d)-(r-d)=3-r\). Hence
\[
 W=6-2r,\qquad C=(3-r)\left(4-4\sum x_i^2-2\lambda\right).
\]
The r pairs intersect pairwise and form a subset of a star or a
triangle, so r is at most four. In particular r=3 costs zero.
The sign is genuinely mixed. Five equal shares give C positive.
At shares (.01,.02,.03,.472,.468), the two large deficits from half
are .028 and .032, giving r=2 and C negative. Both examples avoid
the pinned band.

## The cases with at most one large share

Call a share large if it exceeds 1/3. All others are below 1/4.
With no large share, a share below 1/12 paired with any other gives
a sum below 1/4 by pinning. Adding one more share then gives a sum
below half, impossible since the complementary pair also sums to
less than half.

With one large share and a tiny share below 1/12, the remaining
three small shares have every pair above 1/3. Otherwise that pair
would be below 1/4 and stay below 1/4 on adding the tiny share,
forcing total small mass below half. Thus the three sum to more
than half. Each of them forms a pair above half with the large
share, since the complementary triple has the tiny share and two
small ones and sums to less than half. This gives r=3.

For the remaining lists, \(1/5\le\sum x_i^2\le3/8\), by Cauchy
and by bounding all but the large share by 1/4. Thus the parenthesis
is between .06 and .76 and the price is at most 2.28. Use the
[033 mesh](r31_halfmarks.md) with all small shares at least 1/12.
Its weights on (regular,big)=(4,1),(5,0) are exactly 3 and 6
respectively, so dividing the corresponding sums by those integers
bounds the unweighted masses.

## The two-large sector

Use sorted small shares \(s\alpha,s\beta,s\gamma\) where
\(\gamma=1-\alpha-\beta\), and sorted large shares
\(b=1/2-s(1-v), c=1/2-sv\). Necessarily \(s<1/4\) since
\(s<1/3\) and the band is pinned. Integrate over
\(0<v<1/2, b>1/3\). All cross sums miss the band and its
reflection. The chart Jacobian is \(s^3\), canceling all three
powers of s. Ordered charts absorb the reference factorial.

Besides the pair bc, r counts normalized small shares exceeding v
and those exceeding 1-v. Only the largest can exceed 1-v, in which
case \(v>\alpha+\beta\) and r=3. The intervals that cost anything
are therefore as follows, intersected with the allowed v range.

| r | interval in v | length at most |
|---|---|---|
| 4 | (0,alpha) | alpha |
| 2 | (beta,min(gamma,alpha+beta,1/2)) | alpha |
| 1 | (gamma,1/2) | alpha/2 |

The last bound uses \(2\gamma\ge1-\alpha\). Change variables
\(\alpha=u\beta\). The reference density becomes
\(1/(\alpha\gamma bc)\) in du d beta ds dv. Integrating over
the interval in v cancels the remaining small factor alpha.
In these variables C is \((3-r)F\), with
\[
 F=-11/25+4s-4s^2 K,\qquad
 K=\alpha^2+\beta^2+\gamma^2+v^2+(1-v)^2\le2 .
\]
At fixed K this increases up to s=1/4. At fixed s it decreases
with K.

## Reproducing the upper sums

The replay uses n=192, m=960. Grid u and beta at width 1/n and s
at width 1/m. For a cell denote the lower and upper endpoints of
alpha by a,A, of beta by l,L, and of gamma by g,G. Take
\(g=\max(l,1-A-L)\), \(G=1-a-l\), discarding if \(l\ge G\).
Enclose each table interval by replacing its left and right ends
with lower and upper bounds. Raise the left bound to at least the
grid floor of \(1-1/(6s_{\min})\) in units of \(1/n^2\) if
the lower s endpoint is positive. This uses b>1/3. Denote the
resulting bounds by p,q. Discard empty intervals.

Bound length divided by alpha by the last column divided by alpha,
also taking the minimum with \((q-p)/a\) when a is positive for
r=1,2. For r=4 use \((A-p)/A\), by monotonicity. Bound K by
endpoint squares using the decrease of \(v^2+(1-v)^2\) on this
interval and clip its upper bound to two. Use the two s endpoints
and K bounds to enclose F. The product bc is smallest at the upper
s endpoint and lower v endpoint, by \(bc=1/4-s/2+s^2v(1-v)\).
These rules give an upper price per cell even adjacent to zero.

For triples use the x,t chart of 005 at width 1/m. C is minus F
with x replacing s and \(K=1+t^2+(1-t)^2\); the same monotone
bounds apply. Divide by lower endpoint bounds for b,c separately.
The three four-share prices carry over unchanged since W vanishes.
Round each new price upward to units of 10^(-15).

Run r31_halfmarks.py and r32_upair.py to regenerate the inherited
checks, then r32_five.py beside their JSON files. The total is
52353856647998869/50000000000000000 < 1.0471. Red (24,96) fails
this budget. The coordinate changes, integrals and sign analysis
are on paper.
