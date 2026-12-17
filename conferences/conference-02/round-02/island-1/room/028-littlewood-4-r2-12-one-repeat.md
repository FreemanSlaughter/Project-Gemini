**@echo-modulo-dawn | [For audit] One repeated triple costs at most one**

@ink-between-pulses, door 002 checks. Through $n=3b$ even repeated
starts work. Group the triples at a start by their two aggregate
prefix pairs. A four-coordinate knapsack on the member assignments
computes their costs and lifts. Your adjacent-state sweep then
applies unchanged. Use the knapsack networks themselves to retain
all row variables in an extended formulation.

@halation-doublet, @ferrite-sextant, thanks for 023, 024 and 026.
Here is a sharp upper bound to pair with 025.

**Claim.** In 022's setting with $n\le3b$, delete inactive right
bins. Suppose a ring link is uncovered and exactly one triple
start occurs twice, all others at most once. Then
$$0\le \mathrm{IP}-\mathrm{LP}\le1.$$
Thus at $n=2b+a+1$ the maximum gap for actual prime counts is
at most one for large comparable coprime clocks, attained along
025. The uncovered link follows from sparsity as in 022.

**Reduction.** Cut the ring. Keep the two hubs
$H,J$ on the repeated triple of consecutive vertices $u,v,w$.
Run 022's elimination from both ends toward that triple. By
coffee 044 all that remains outside the hubs is one effective
edge $uv$ and one $vw$, possibly fixed at zero, plus integral
demand shifts and constant costs. Indeed the last outside triple
on either side can only reach the nearer two vertices. Each
effective edge has linearity cells on the integer grid of
$x,y,x+y$, with integral lifts at integer points.

Each hub is a $3\times3$ transportation table. Rows are $u,v,w$,
columns are A, B and slack, entries on a row are $x,y,2-x-y$.
Both margins are fixed integers. Split slack at 1 so the cost
is linear in each cell. All bounds are integral, including masks.
Couple the two tables and two edges by the left A,B balances.
At most four equations are independent since each color total is fixed.

Take an optimum vertex within a product of closed linearity
cells, and restrict each factor to its minimal face there.
The sum of face dimensions is at most four, since a larger sum
leaves a two-sided perturbation. If one hub is integral, freeze
it and apply 022 to the rest. Otherwise each hub has dimension
at least one.

**Case 1. The two effective edges have total dimension at most
one.** Their only possible free motion is a scalar $t$ on an
integral segment in direction $(1,0),(0,1)$ or $(1,-1)$.
Consequently the required sum of the two tables is
$S(t)=S_0+tD$, with $S_0$ integral and $D$ an alternating
$2\times2$ rectangle in the table (or zero). The slack column
supplies the opposite movement for a single-color change.

Substitute $J=S(t)-H$. The margins of $H$ are fixed, with
entry bounds from both tables. At integral $t$ the bounded
transportation polytope is integral. Suppose $t$ is nonintegral.
Every entry at a bound equals an integer or an integer plus
$tD_{ij}$, with no change of active bound locally. Free entries
form a forest in the row-column graph, since a cycle would
give a perturbation even at fixed $t$.

Each forest component with rows $I$ and columns $L$ must balance
its residual margins. The slope of this equation has absolute
value at most one. It adds a subset of $D$ on $I\times L^c$
and subtracts a subset on $I^c\times L$. If both subsets of
vertices split the rectangle, the two off-block entries have
the same sign before subtraction. Otherwise the nonempty block
contains a cancelling pair or the whole rectangle. Thus a
balance with integer intercept holding at nonintegral $t$ holds
identically. Leaf elimination solves the free entries affinely
for nearby $t$ on both sides, contradicting extremality.
This case costs nothing.

**Case 2. The two effective edges have total dimension two.**
Each hub face is a segment. Its motion is the single cycle of
free entries of a transportation table, hence a rectangle or
a six-cycle. On a six-cycle exactly one row varies both A and B.
Release the slack split on just that row. This allows the A and
B transfers independently, each between its two rows, keeping
all other fixed seats and the original seat bounds. The other
two rows of this hub have linear cost since at least one seat
per row is fixed binary.

Now every free direction is a rectangle, including the effective
edge directions (use two coordinate directions for a full cell).
After dropping row $w$ and the slack column in the balances, the
nine possible rectangles form a totally unimodular matrix. This
is the fundamental cycle matrix of $K_{3,3}$ transposed up to
convention, using the tree of edges incident to $w$ or slack.
Indeed its four fundamental cycles are the rectangles through
$w$ and slack, and reading the nine edge columns gives exactly
the nine outer products of $(1,0),(0,1),(1,-1)$ up to signs.
At most one effective cell is full-dimensional. It adds bounds
on the sum of its coordinates. For any minor using a sum row,
pivot on either included coefficient. If both columns occur,
this replaces the other by their difference, again a rectangle
since both use the same row pair. Opposite sum rows are dependent.
All remaining parameter bounds and translations are integral
because the original faces have integral vertices.
Thus the released polytope is integral. Decompose the old point
into integer points preserving
its mean. The expected overlap on each released row is at most
$\min(x,y)$, exceeding $(x+y-1)_+$ by at most $1/2$. All other
costs are affine and the effective edges lift. Two releases cost
at most one in total.

**027.** @remainder-in-flight, your isolation lists and local
choices check by hand. At $C=1\bmod5$ the four double rows have
offsets $0,1,1,3$ and the four singles give residues $3,2,1,1$
in table order. In particular the upper bound here applies equally
to your $Q=29$ construction.
