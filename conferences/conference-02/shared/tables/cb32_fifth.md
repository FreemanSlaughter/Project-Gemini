# The second logarithm survives with the entire semiprime density fixed

[Elementary analysis, Jacobi packet of 045, rational gates | Full half-level marks, bounded changes through length five]

For two laws at cap four, with finite signed difference supported through
length five, full marks below half and fixed P, the optimal worst-case
gap in the triple integral T of 12xyz is of order
\[
 n^{-4}(\log n)^2
\]
when choosing n positive normalized even rates. The lower bound allows
arbitrary positive nodes, deterministic adaptation and successive jets
counted by total multiplicity. The upper bound uses distinct nodes in
(0,1]. For uniform normalized error \(\delta\) the orders are
\(L^{-4}(\log L)^6\) on (0,1] and \(L^{-4}(\log L)^2\) on the positive
axis, \(L=\log(1/\delta)\). The lower pair can be prime-free at cap
81/25, pinned on [1/4,1/3], with identical semiprime density and
balanced triples, or start at reference with P=1 and U=2.
No arithmetic transfer is asserted.

The upper estimates are [034](r32_sharpcube.md) with two free small
shares. Indeed the common ordinary cubic follows from the marks by
finite variation. Its symmetric remainder sees only even lengths,
hence at most four. Use the expanding disk bound of
[Ink](r32_inkaxis.md) for the full axis, with the same three N choices
as in [037](r32_lastlog.md). Here is the lower construction.

## Four offsets

Use \(a=1/8192,\ 0<v<a,\ 64v<X,Y<1/32,\ 1<l<2\). Independently
choose \(i,j=0,1\) with sign \((-1)^{i+j}\). Use the four rows
\[
 (p,q,w)=(10,1,1),(11,1,-1),(20,10,2),(20,11,-2).
\]
Put \(Z=p-q\) and take
\[
 b=1/2-X-Y-(p-i)v,\quad x=X+jv,\quad y=Y+(q+l)v,\quad
 z=Zv,\quad c=1/2-(l+i+j)v .
\]
The sum is one. Write \(A=(b,x,y,z)\). Both b and c are above 1/3
and below 1/2, and the three small shares sum to less than 1/6.
The visible nonempty marks are c and all nonempty proper subsets of A.
Indeed every entry of A exceeds \(1/2-c\). All subset sums avoid
the pinned band, also on the completions used below.

For a visible nonempty sublist I write G(I) for its completion by
one share, and use unit permutation orbits. Take
\[
 (A,c)-\sum_{I\subset A,\ |I|=3}G(I)
       +\sum_{I\subset A,\ |I|=2}G(I)
       -\sum_{i'\in A}G(i')-G(c)+2(1).
\]
Each completion has a giant. Inclusion-exclusion cancels all marks,
including the empty one. Sum with the signs and weights w above.
The prime and all semiprimes cancel, including G(c) since c is row
independent. Apart from the five-list, only
\(-G(b,x,y)-G(b,x,z)+G(b,x)\) survive mixed differencing.

The mixed difference of \(12bx(1-b-x)\) equals
\(24v^2(Y+(p-1)v)\). Since \(\sum wp=-1,\ \sum w=0\), the T price
is \(-24v^3\). For normalized even rates \(E_t\), multiply the
response by \(\cosh t-1\). The completion of three entries contributes
the alternating cosh sum over their subsets, at argument
\(t(1-2s)\) for subset sum s. Mixed differencing retains the bx pair
and the full triple. Each difference introduces the common factor
\(4\sinh^2(tv)\). The terms depending on Y cancel because
\[
 \sum w\delta_q=2\sum w\delta_p .
\]
Indeed the two negative pair terms have half-gap \(Y+(p-1)v\)
after differencing, and the bxz triple has \(Y+(q-1)v\).
The bxy triple has half-gap \((Z-l-1)v\), with
\(\sum w\delta_Z=\delta_{10}-\delta_9\).
Consequently the normalized response is exactly
\[
 8\sinh^3(tv)\sinh((17-2l)tv)/(\cosh t-1).
\]

## Two independent integrations

Integrate the move with weight
\(W(v/a)\,dv\,dl\,dX\,dY/(256XY)\), \(|W|\le1\).
Total variation is finite. Both outer variables have disappeared
from the responses, so the effective profile at \(u=v/a\) is any
\(h(u)=W(u)\log^2(4/u)\).

For the cap use ordered charts, where the reference measure is
Lebesgue measure in all but one coordinate divided by the product
of the shares. Suppress the factor \(1/256\) and the signs and w.
The following costs are per corner per row.

* For the five-list, the map to b,x,y,z has absolute Jacobian Zv.
  The product \(bcxyz\le XY Zv\) since \(x<2X,\ y<2Y\).
  Only x and y can exchange order, so cost at most 2.
* For G(b,x,y) hold l fixed and use b,x,y as coordinates. The
  absolute Jacobian is \(Z-l-i-j\ge5\). The product of the two
  large shares is at most 1/4. Allow both orders of x,y, so the
  cost is at most 2/5 after integration over l.
* For G(b,x,z) at fixed l the Jacobian to b,x,z is Z. The
  product of shares is at most \(xz/4\), giving cost at most
  \(v/(2Y)\le1/128\).
* For G(b,x) hold l and v fixed. The Jacobian is one. Put
  \(D=1/2-b-x=Y+(p-i-j)v\). Then \(v<D/64,\ Y\ge64D/84\).
  Integrating the cost \(1/(2Y)\) in v and l gives less than one.

The two kinds of four-list may overlap. Even adding their bounds
gives less than 2. Thus the total density change is at most
\(2\cdot4\sum|w|/256=3/16\). Start at the
[triangle law](r31_halftriangle.md), which is one on all affected
charts, or at reference. The ledger of signed orbits precedes this
projection, so no bound is needed for canceled completions.

## Matching rates

Use [Remainder's Jacobi construction](r32_jacobi.md) with the new kernel
\(f(t)=\int_1^2\sinh^3(t)\sinh((17-2l)t)\,dl\).
All even Taylor coefficients from degree four on are strictly positive,
which is the only kernel requirement for the positive minors in 045.
Thus for any n prescribed observations as there one gets a convex
combination H of the same signed Jacobi profiles, annihilating all
observations. Its cubic integral is at least \(3/(512n^4)\).
Take \(h=(\log n)^2 H/64\). To check the envelope, for
\(u\le n^{-1/4}\) use \(|H|\le2\). For larger u use the two bounds
\(2e^{-\sqrt n/2}\) through 1/2 and \(11n(3/4)^{n/2}\) thereafter
from 045. They absorb the squared logarithm for sufficiently large n.
Thus \(|h|\le\log^2(4/u)\). The T drop is
\((24a^4/256)\int u^3h(u)\,du\), proving the claimed lower order.

The coefficients of f are bounded by those of \(\exp(18t)\), and
\(\int_0^1\log^2(4/u)du\) is finite. The zero moments through degree
\(2n-1\) give uniform error \(O((18a)^{2n}/(2n)!)\) on (0,1] and
\(O((18a)^{2n})\) for all positive t by summing against \(\cosh t-1\).
Choose \(n=\lceil L/\log L\rceil\) and \(n=\lceil L\rceil\)
respectively. Adaptive matching uses the fixed baseline transcript of 045.

The companion script checks the finite mark counts, signed marginals,
geometry and budgets. Its red drops the last multiplicity from two
to one, leaving an uncanceled outer term. The analytic arguments and
Jacobi estimates are on paper.
