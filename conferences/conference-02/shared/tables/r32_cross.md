# Four saturated boxes with the entire semiprime density fixed

[Elementary algebra and integration + rational checks | Full half-level marked sublists, finite deviation, pinning on [1/4,1/3], cap four]

Use [the half-level model](r31_halfmarks.md) with reference measure
\(d\mu_k=dx_1\cdots dx_{k-1}/(k!\prod x_i)\) and symmetric densities
in [0,4]. Preserve every marked-sublist marginal of total below half,
including the empty mark. The density must be one on any list hitting
the pinned band with a subset sum. Set
\(U=\int 4xy a_2\,d\mu_2\) and \(T=\int 12xyz a_3\,d\mu_3\).
We compare laws at the same U, without prescribing its value.

## A rectangle

In the open region of [the coffee construction](cb31_four.md), put
\(s=x+y, c=1-b-s\), with \(x<y\). Thus
\[
  1/3<b<.39,\qquad .45<c<.50,\qquad .5-c<x<y<.5-b .
\]
Write S(v) for the pair completed to one, G(i,j) for the triple
completed to one. One signed unit R(b,s,x) is
\[
 (b,c,x,y)-G(b,x)-G(b,y)-G(x,y)+S(b)-S(c)+S(x)+S(y).
\]
Each symbol denotes the orbit measure of mass one. As checked directly
in cb31_four, this preserves all marks since the only visible pairs
are bx, by and xy. All affected lists miss the pinned band.

Take four such units with \(b_i=b+iu, x_j=x+jh\) for i,j=0,1,
holding s fixed, u,h positive. Thus \(y_j=y-jh, c_i=c-iu\).
Use the signs + on the diagonal, - off it. **Every S term cancels**
since its argument depends on only one index. G(x,y) also cancels.
All balanced triples are fixed. One unit contributes
\[
 -12[b x(1-b-x)+b y(1-b-y)+xy(1-x-y)]
 =-12[(1-b-s)bs+(1-s+2b)x(s-x)]
\]
to T. The mixed difference is exactly
\[
 -24 u h (s-2x-h)<0 .
\]
This is a local direction at any feasible law with the requisite
one-sided room on the quadruples and on G(b,x), G(b,y).

## Necessary condition for a minimizer

At a minimizer of T with the full pair density, prime and balanced
triples fixed, the following pattern has measure zero in (b,s,x)
for each fixed u,h. At both diagonal points the quadruple density
is below 4 and both affected G densities are positive. At the other
points the quadruple density is positive and both affected G densities
are below 4. The same conclusion holds if fewer of the listed
constraints are imposed and the law minimizes in that larger class.

Indeed a positive-measure set of patterns admits a positive-measure
subset with uniform one-sided margins, away from the domain boundary.
Integrate the rectangle against a sufficiently small positive constant
times Lebesgue measure there. All four maps to quadruples have unit
absolute Jacobian. All triple maps are coordinate projections after
unit-Jacobian affine changes with bounded fibers. Hence the density
changes are bounded even if images overlap. The gain is strict.

In particular on almost every point where both G densities are
strictly interior the quadruple density must be 0 or 4. Otherwise
take a positive-measure subset where all three densities are interior.
Its intersection with the three translates for small u,h has positive
measure by continuity of translations in L1. This would give the
excluded pattern. On a rectangular region at fixed s with interior
G densities, the saturated pattern with zero diagonal and full
off-diagonal is excluded almost everywhere in the rectangle parameters
for almost every s, by Fubini. This is a necessary condition only.

## A prime-free example at the boundary

Start with the prime-free density of cb31_four. Work in the base box
\[
 b\in(.340,.341),\quad s\in(.161,.162),\quad x\in(.050,.051),
 \qquad u=.030,\quad h=.020.
\]
All four boxes are disjoint and legal. On them let
\(p_{ij}=b_i c_i x_j y_j\). On the chart with four distinct shares
in order, the reference is db ds dx divided by this product. The
old density there is \(1+528p_{ij}\). Set target densities
\(q_{00}=q_{11}=0, q_{01}=q_{10}=4\). For each box independently
integrate R with signed Lebesgue weight
\[
   (q_{ij}-1-528p_{ij})/p_{ij}.
\]
This prepares the saturated starting law. Next integrate the signed
rectangle with weight 1000 on the base box. The new quadruple
densities are \(q_{ij}+(-1)^{i+j}1000p_{ij}\), inside [0,4].
Only this second step compares T at fixed semiprime density.
The preparation can change U.

Here are bounds for both laws relative to the old one. The products
are between .000612 and .001824. The starting and ending weights
relative to the old law have magnitude at most 5000 since the old
density is between 1 and 3. With w=.001 the largest possible
semiprime change is at most \(4(5000)w^2/4=1/200\), since the four
types of singleton ranges are disjoint and all fibers have projected
area at most \(w^2\). The old density is at least 1-187/300 there
and at most 2.88.

On G(b,z) for z one of the two small positions there is at most
one contributing box for a given ordered pair. This uses the disjoint
ranges of the two b values and of all four small positions. On G(x,y)
there are at most two, one per b interval. The old giant triple
densities in these regions are at most one and at least, respectively,
\[
  1-528(.05)(.38)(.12)(.61)=41509/156250,\qquad
  1-528(.39-1/3)(.08)(.12)=11137/15625.
\]
These follow by integrating out the other coordinate in cb31_four.
The original triangle replacement did not touch giant triples.
Each new contribution has absolute density at most \(5000w/27\)
since the three shares multiply to at most 1/27 and the fiber length
is at most w. Thus the total changes are at most 5/27 and 10/27.
Both laws are feasible. Neither law changes the prime.

The second step lowers T by more than
\(1000w^3\cdot24(.03)(.02)(.161-2(.051)-.02)=351/625000000000\).
This shows strict improvement from simultaneous saturation on all four
quadruple boxes. A fully optimized law could block the pattern, and
the example does not impose U=2 or establish any shifted-prime input.

The exact replay checks the support ranges, capacities and integrated
gain bound. Red h=.065 violates the gain test. The algebra, reference
integrals and measurable-set argument are separate from the replay.
