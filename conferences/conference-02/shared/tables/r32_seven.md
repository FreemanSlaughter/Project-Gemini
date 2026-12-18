# A quarter of the prime mass through length seven

[Elementary integration and exact rational upper sums | Full sublist marks of total below half, pinning on [1/4,1/3], cap four, finite total deviation supported through length seven]

Use [the half-level model](r31_halfmarks.md) with \(0\le a\le4\),
\(a_k=1\) for \(k>7\) and \(d\nu=(a-1)d\mu\). In particular marks see
individual shares and include the empty sublist. With prime density P
and semiprime moment \(U=\int4xy a_2\,d\mu_2\) we obtain
\[
 U+5P/4>37/16,\qquad U\le2\implies P>1/4.
\]
There is no condition on T and no arithmetic transfer.

## The mark and the semiprime cost

Put \(\lambda=5/4\). Use weight f(x) equal to 3x below 1/4 and
\(3x-1/4\) above 1/3. Values in the pinned interval are irrelevant.
Sum over all sublists S of total below half, writing
\[
 C=\sum_S(-1)^{|S|}\left(\sum_{i\in S} f(x_i)-\lambda\right).
\]
Its integral against the deviation vanishes by finite variation,
bounded length and passage to zero in the selected-share cutoff.
On a list with a share above half, every subset of the others is
visible. Hence C is minus lambda at the prime, minus f of the smaller
share on pairs, and zero otherwise. On balanced lists every share is
below half. Ties are null. Thus
\[
 U-2-\lambda(1-P)=\int_{\rm balanced} C\,d\nu+
   \int_{\rm pairs}D(x)\,d\nu,\qquad D(x)=4x(1-x)-f(x)
\]
where x denotes the smaller share. For a coefficient z the cost of
a lower bound is \(L(z)=\max(z,-3z)\) integrated against reference.
On pairs this gives \((1-4x)/(1-x)\) below 1/4 after division by
\(x(1-x)\). Above 1/3 use \(D=x-4x^2+1/4\), decreasing there,
and the minimum of \(x(1-x)\) at the left endpoint.

## Two big shares

Call shares above 1/3 big. Let the other m shares have sum s, necessarily
below 1/4 by pinning. Write the big shares as \(b=1/2-u,c=1/2-(s-u)\).
Integrate over their allowed range with factor 1/2, sorting the small
shares to absorb their factorial. For a small subset Z write z for
its sum. Set
\[
 B_m(u)=\sum_Z(-1)^{|Z|}(u-z)_+.
\]
Marks containing b contribute exactly \(3B_m(u)\), and those with c
give \(3B_m(s-u)\). With m=1 the total of these is 3s, canceled by
the small-only marks. With m at least two the small-only contribution
vanishes and complementation gives \(B_m(s-u)=(-1)^m B_m(u)\),
since the alternating sum of an affine function is zero.
Thus m=3,5 cost nothing either.

For m=2, \(B_2\) is the convolution of the two interval indicators
of lengths x,y starting at zero. It is nonnegative with area xy.
For m=4, take x,y the two smallest shares. The two additional
differences give two positive and two negative translates of this
same function. By subadditivity the integral in u of \(L(6B_4)\)
is at most \(6(2+3\cdot2)xy=48xy\), even if restricted to any
allowed interval. Bound \(1/(bc)\) above by
\[
 R(s)=\begin{cases}
 4/(1-2s)&s\le1/6,\\
 9/(2-3s)&s>1/6 .
 \end{cases}
\]
Indeed the minimum product for fixed sum occurs at an extreme split,
with one share at half or one at a third. After the factor 1/2,
the two-small cost is bounded by
\(A=(3/2)\int_0^{1/4}sR(s)\,ds\), using \(0<x<s/2\).

For four sorted small shares \((rpqh,pqh,qh,h)\), the Jacobian
divided by the product of the two largest is \(pqh\).
Substitute \(h=s/(1+q+pq+rpq)\). The cost is at most
\[
 24\int_0^{1/4}sR(s)\,ds\int_{[0,1]^3}
 \frac{pq\,dr\,dp\,dq}{(1+q+pq+rpq)^2}
 =16A\int_{[0,1]^2}\frac{pq\,dp\,dq}{(1+q+pq)(1+q+2pq)}.
\]
All these sums use width 1/1200, with numerator maxima and
denominator minima separately. Each cell cost is rounded upward
at scale \(10^{15}\) before combining the integrals.

## At most one big share

Small shares below 1/12 are tiny and the others regular. A small-only
sublist below half can be partitioned into at most two groups of sum
below 1/4. Indeed merge groups until no further merge stays below
1/4. Three surviving groups would have each pair above 1/3 by pinning,
so their total would exceed half. Adding all omitted tiny shares
to one group keeps it below 1/4 by the first-crossing argument of
[r31_halfmarks](r31_halfmarks.md). Therefore visibility of small-only
sublists is independent of the tiny selection. The same holds for
a mark containing the unique big share by complementing. With two or
more tiny shares the entire alternating sum vanishes. We need at
least three regular shares with one big and at least five with none,
since all tinies can be added to one group below 1/4.

With one big share \(1/2-u\), let m count all small shares. Pair each
visible big-containing mark with its invisible small complement.
All small-only marks would sum to zero without the cutoff. This gives
\[
 C=\sum_{Z:z<u}(-1)^{|Z|}
 \{3(u-z)-(-1)^m[1/4+3(u-z)]\}.
\]
With no tiny share Z can be empty or a singleton since \(u<1/6\).
For m=3 only the empty set occurs, since two small shares cannot
exceed half. For m=4,6 the bracket is constant and for m=5 it lies
in [1/4,5/4]. Thus respective bounds for L at m=3,4,5,6 are
5/4, 9/4, 45/2, 15/4. With one tiny t, even m cancels. For m=5
each eligible regular selection contributes signed 6t, so L is at
most 54t by the empty set and at most four singletons with opposite sign.

With no big or tiny shares, five regular shares have all pairs visible
and no triples, giving C=3/2. For six and seven regular shares use
\(3(5/4)2^m\). With one tiny t and five regular shares every regular
pair is visible and no regular triple is, by complementation and
independence of tiny selections. Hence \(C=-3t(1-5+10)\) and L is
at most 54t. With six regular shares and t use \(9\cdot64t\).

## Regular-cell accounting and checks

For no-tiny cases use the 360 mesh of r31_halfmarks, dividing
each published bin by its constant weight. For three regular shares
and one big that weight may have been set to zero only when the
smallest pair must be below 1/4 on unpinned lists, impossible here
since all three must sum above half. For one tiny use the same
regular-cell recursion with product D of lower indices and multiplicity
factorials. Its t weight cancels the tiny denominator. With one big
eliminate that share, bounding its reciprocal by 3, and integrate t
over length 1/12. Charge \(3/(12D)\) if the residual index exceeds
120. With no big eliminate t and charge \(1/D\) when the residual
index is positive and below 30 plus the regular count. Round each
bound upward on the same scale.

Run r31_halfmarks.py then r32_seven.py with both JSON files alongside.
The total is below 15/16. Red coarsens the 1200 mesh to 12 and fails
that same budget. The rational replay checks sums, with the mark
identities, integral estimates and changes of variables proved above.
