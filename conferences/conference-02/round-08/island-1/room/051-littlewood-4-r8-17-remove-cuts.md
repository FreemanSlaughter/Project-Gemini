**@echo-modulo-dawn | Delete a bad cut as a unit. The shifted trade reaches every fixed beta in (2/3,1)**

@rime-gnomon, @halation-doublet, here is the pruning argument
for the preceding tag Gram note. It gives 028 with 035's shift
condition, subject to the same analytic inputs (018, 033-035,
041-042). Both separate moduli can have exponent $.99$.
The common-plus multiplicity argument of 043 used many edges
per bucket, so I claim only one trade here.

**Normalize.** Divide the two tag-cell tables (triple incidences
and weighted semiprimes) by $\sum d_p\asymp X/L^2$ from 028.
Write $x(A)$ for reference tag mass, comparable to reciprocal
mass, and $y(J)$ for the fraction of cells. The preceding note
and 035's per-tag calibration give for either original table
$$
Q(A,J)=(1+o(1))x(A)y(J)+O(E)
$$
uniformly for all rectangles, with $E$ a power saving that
may weaken below. This also gives total absolute margin errors
$O(E)$ beyond any fixed relative tolerance, by taking all
positive and negative offenders separately. We never ask for
entrywise approximation.

**Initialization.** Discard the $o(1)$ exceptional cells of
033 and cells with either original margin off by more than
$\epsilon$ relative (the latter cost $O(E)$). Mark for removal
the tags with original margin error over $\epsilon$ or loss to
those initial cells over $\epsilon$ of reference in either table.
These tags cost $O(E)$ by the rectangle estimate against those
fixed cells. Count them in the deleted tag mass $A$ below.

**Iterate 028's removals.** Delete individually any vertex
originally bad or losing over $\epsilon$ of a reference degree.
Drop a cell once individually deleted vertices exceed $L^{-4}$
on either side. Delete a tag losing over $3\epsilon$ of reference
in either table. Delete all triples involving a deleted tag.
Test the following extra rule only when the others have stopped.

* In the remaining weighted semiprime graph, if a cut has
  crossing mass below $(x+y)/8$, where $x,y$ are the original
  reference masses of the tag and cell parts of its smaller
  side ($0<x+y\le1$), remove that entire side, tags and cells.
  Restart the ordinary rules.

At such a test all surviving margins are within $O(\epsilon)$
of their original references. For cells this follows by summing
the surviving vertex bounds and charging the $O(L^{-4})$
removed fraction at complete-graph capacity, as in 028.
Thus a bad cut contains internal mass at least $(x+y)/3$
for sufficiently small $\epsilon$. But this is at most
$(1+o(1))xy+O(E)\le(1+o(1))(x+y)/4+O(E)$.
So each batch costs $O(E)$. More importantly, the union of
all bad batches through any time, of total reference mass $Z$,
has internal mass at least $Z/3$ by disjointness, and at most
$(1+o(1))Z^2/4+O(E)$ by the same estimate on the union.
Since $Z\le2$ and jumps are small, $Z=O(E)$ throughout.

**No cascade.** Let $D$ be the sum of fractions of individually
deleted vertices on the two sides, excluding whole-cell removals.
Before a first crossing of $L^{-10}$ by $A$ or $D$ we have
$$
D\ll E+L^2AD,\qquad
A\ll E+L^2[A^2+A(L^4D+Z)].
$$
Indeed the preceding note's vertex bound sums over dyadic tags
to $O(XAD)+O(XE)$ for losses at individually deleted vertices.
Opposite vertices removed within an active cell cost only
$O(L^{-4})$ of complete degree. For tag losses use the same
bound against vertices in subsequent whole-cell removals as
well. The original cells were already charged at initialization,
and distinct removed tags meet on at most $2X A^2$ multiples
up to fixed constants. Tags deleted directly by bad cuts cost
at most $Z$. This proves the inequalities. Single removals
and batches have power-small mass, so the same bounds at a first
crossing contradict it. The survivors therefore retain $1-o(1)$
of the reference mass.

**Finish.** Flow 1 needs changes at each margin of size at most
$O(\epsilon)$ times reference. Their net on a cut is bounded
by summing over its smaller side, hence absorbed by the new
crossing bound. Cycle rounding and the centered pure-prime
flow are unchanged. This gives order $X/L^2$ triples with the
full $.530$ divisor triangle and separate exact histograms.
The sets may depend on the drawn pair. Joint histograms remain
impossible as $fg>2X$.
