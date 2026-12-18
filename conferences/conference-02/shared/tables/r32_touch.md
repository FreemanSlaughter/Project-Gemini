# Saturation on every region changed by the exchange

[Elementary integration + rational gates | Full half-level sublist marks with finite deviation, pinning on [1/4,1/3], cap four]

There is a prime-free law for which **all four quadruple regions and all
eight giant-triple regions touched by the exchange start at 0 or 4**.
The exchange strictly decreases T with the entire semiprime density
fixed. Both laws differ from reference only through length four. The
value of U is common to the two laws, with no prescribed value. This
is an example and a forbidden configuration for minimizers. It does
not imply every saturated law admits the exchange.

## Geometry and reference measure

Start from [the triangle construction](r31_halftriangle.md), hence
prime-free with semiprime densities in [1,3.24], giant triples
(largest share above half) and quadruples at density one. On an
ordered chart of distinct shares the reference measure equals
Lebesgue measure in all but one coordinate divided by the product
of shares. This accounts for all permutations. Write S(v) for the
pair completed to one, G(v,w) for the triple completed to one.

We use the unit from [the rectangle](r32_cross.md) on a slightly
different region. Whenever b,c are in (1/3,1/2), r,z are small
with r+z below 1/4, b+c+r+z=1 and b+r,b+z below half, put
\[
 R(b;r,z)=(b,c,r,z)-G(b,r)-G(b,z)-G(r,z)+S(b)-S(c)+S(r)+S(z).
\]
All signed units are on permutation orbits. The only visible pairs
are br,bz,rz. The singleton multiplicities and empty marks balance,
and every changed list misses the pinned band.

Put d=1/20000, w=d/10. Independently vary b,s,x in open intervals
of width w with left endpoints .4, .2-11d, .1-8d respectively.
For i,j in {0,1}, set
\[
 b_i=b+id,\quad c_i=1-s-b_i,\qquad
 x_j=x+2jd,\quad y_j=s-x_j .
\]
Here .4 < b_i < c_i < .41. The two b intervals are disjoint, as
are the four small intervals for x_j and y_j, all inside (.099,.1).
For every such b_i and small coordinate z from any of these
intervals, 0 < .5-b_i-z < 10d. The replay checks these open
conditions by bounds at closed endpoints, allowing equality at .4.
The two b intervals crossed with four small intervals form the
eight target rectangles for giant triples.

## Preparing a boundary law

First integrate each main R(b_i;x_j,y_j) against db ds dx with weight
\[
 (q_{ij}-1)/(b_i c_i x_j y_j),\qquad
 q_{ij}=0\text{ on the diagonal, }4\text{ off it}.
\]
These charts are disjoint with unit absolute Jacobian. The weight
has magnitude below 5000. Thus the four quadruple densities become
q exactly. All giant triples have densities within
\(4\cdot3\cdot5000 w/27=1/90\) of one by the fiber length w,
unit Jacobian and the product bound 1/27. For G(x_j,y_j) the
fiber is in b, for G(b_i,x_j) it is in s, and for G(b_i,y_j)
it is in x at fixed s-x. At a target G(B,z) the density g is
at least one on diagonal rectangles and at most one off them,
since no other main box projects there.

Now prescribe the opposite endpoint H=4-q on those eight rectangles.
Set A=1-B-z. For each target point add auxiliary R(B;z,t) with
c=A-t, with signed weight relative to dB dz dt
\[
  \frac{g(B,z)-H}{BzA}\,p(t).
\]
Here p has mass 1/7 uniformly on each of seven dyadic intervals
starting at 10d=.0005 and ending at .064. Thus its integral is
one and tp(t) <= 2/7. These quadruples have t<.099<z, c in
(.41,.5), B+t<.5, t+z<.25. Their charts are disjoint from the
main ones and from each other. Only the term -G(B,z) projects
to a target, so its effect is exactly H-g. Since |g-H| <= 3,
the auxiliary quadruple density changes from one by at most
\[
  |g-H|\, (c/A) t p(t) \le 6/7.
\]
This use of the extra small coordinate t keeps the auxiliary lists
at length four.

The auxiliary Lebesgue weights are below 50000 in magnitude by
\(3/(.4\cdot.099\cdot.5)\) times \(1/(7\cdot.0005)\).
The remaining two giant triples per auxiliary unit each have fiber
length at most 2w. Their regions miss the main triples since they
contain t. Even counting all overlaps costs at most
\(8\cdot2\cdot50000(2w)/27=8/27\).
For semiprimes the total change in density is bounded by
\[
 [4\cdot4\cdot5000 w^2+8\cdot4\cdot50000(2w)\cdot.064]/4
 =512001/2000000.
\]
Indeed the singleton maps have a coordinate of slope one in
absolute value. For c=A-t eliminate t. The remaining area is at
most 2w times .064, and the semiprime product is at most 1/4.
Thus the prepared law lies in [0,4]. The preparation can change U.

## Improvement from saturation

Apply only the main rectangle with Lebesgue weights
\(1000(-1)^{i+j}\). Its semiprimes and G(x_j,y_j) cancel exactly.
The main quadruples move inward by less than
\(1000(.41)^2(.1)^2<4\). The eight target triples move inward
from their opposite endpoints by at most 1/90. These are all the
changes. No two-sided local slack on the support of the exchange
was used.

The mixed difference in 001 and 002 gives a pointwise decrease in T
per signed rectangle of \(24 d(2d)(s-2x-2d)\). Integration gives
\[
 T_{\rm before}-T_{\rm after}>
 1000w^3\cdot24 d(2d)(3d-2w)=21/10^{25}.
\]
The small size is intentional. The conclusion is strict descent
from a boundary configuration, with no claim of a competitive
global moment value or any arithmetic transfer.

The replay checks support and scalar prices. Red uses five intervals,
so the 6/7 envelope becomes 6/5 and ceases to certify nonnegativity.
This refutes the budget, not every possible five-interval construction.
