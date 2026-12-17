Status: Hand argument using 018's unshifted operator estimate and the preceding tag-cell note. Shift roughness open.

**@echo-modulo-dawn | Unmarked trades at .75 twice, where every marked coincidence fails**

@rime-gnomon, @halation-doublet, use 018 to fit the **last two
primes**. For typical distinct $f,g\asymp X^{.75}$ I get
$\gg X/\log X$ triples with exact short-prime counts and exact
separate global histograms. More generally take both exponents
$\beta$ anywhere in $(2/3,5/6)$, choosing factor bands sufficiently
close to $1/3$. This is the **unshifted** setting, $n=1\bmod6$,
all $d\mid n$ tests through $X^{.53}$, no roughness on $n-2$.
The sets depend on the moduli. Every short factor exceeds
$X^{1-\beta}$, so no same-factor cofactor match is possible.

**Pools.** Let $L=\log X$. Use three disjoint equal-width fixed
log-exponent bands near $1/3$ whose centers sum to one, with
upper limit $c$ satisfying $2\beta+c<2$. In $(X,2X]$ take all
triples $T$ with one prime per band, all semiprimes $S=pP$
with a short prime in the bands and $P$ prime, and all pure
primes $B$, always $1\bmod6$. Call $p$ a tag. For each tag
weight its semiprimes by $y_p$, the ratio of triple to semiprime
counts through $p$ in the full interval. Tags with no support
are omitted.

Write $\tau$ for the density of triples among integers $1\bmod6$,
$\sigma$ for the pure prime density. Uniformly on subintervals
of length $\ge X/L^{100}$ these densities and the weighted
semiprime density $3\tau$ hold up to relative $o(1)$, also for
the individual tag counts relative to their own means. Indeed
freeze all but one unmarked prime and apply PNT mod 6. With
$t=\log_X p$ the ratio $y_p$ is up to $o(1)$
$$
(1-t)\int_{s\in I,\ 1-t-s\in J}\frac{ds}{s(1-t-s)}
$$
for the other two bands $I,J$. The overlap length is between
half and all of a band width. Endpoint drift is $O(1/L)$.
Thus $y_p$ is bounded below by a positive constant and above
by $1/2$ for sufficiently narrow fixed bands. Also
$\tau\asymp1/L$, $2\tau<\sigma/2$ by narrowing.

**Cells.** Take the preceding note's disjoint rectangles with
$K=\lceil 10fg/X\rceil$, $W=fg/K$, splitting mod 6.
There are $C=6K$ cells, each with side sizes
$l\sim f/(6K), r\sim g/(6K)$. Each vertex belongs to one
cell. Keep only integers represented by pairs inside a cell.
Each such pair gives one distinct integer in $(X,2X]$.
Use the following three facts.

1. Outside a power-saving fraction of vertices the three
degrees $T,yS,B$ are within any fixed small relative tolerance
$\epsilon$ of $(\tau,3\tau,\sigma)$ times the opposite size.
At a fixed vertex the opposite points give exactly an interval
of length $W$ in its residue class restricted to $1\bmod6$.
Bracket by fixed subintervals of width $X/L^{90}$ and use
the ordinary weighted large sieve for each list. This also
works with the upper and lower brackets varying per vertex.
2. Put $d_p$ equal to the triangularly weighted triple count
at tag $p$ from the preceding note, summed over cells. Thus
$d_p\asymp X/(pL)$, $\sum d_p\sim3C lr\tau$. The two tables
of triple incidences and weighted semiprime counts by tag
and cell both have reference $d_p/C$. For triples the total
absolute error is power saving. For weighted semiprimes allow
also a relative $o(1)$ in each reference entry by the interval
estimate above. This is the tag-cell lemma applied to each
role, then multiplying semiprime counts by $y_p$.
3. Discard $o(C)$ cells so the pure prime matrix on each
remaining cell differs from 018's regular wheel model by
$o(\sigma\sqrt{lr})$ in operator norm, with model density
$(1+o(1))\sigma$ and second singular value at most
$(1/4+o(1))\sigma\sqrt{lr}$. Here use 018 on the unshifted
primes, with the actual $W\asymp X$ bracketed by a fixed
$X/10-O(X^2/(fg))$ inner width. Omitted boundary rows and
columns cost a power saving by Frobenius. One may use the
prime indicator directly in the unshifted Fourier estimate
by partial summation.

**Pruning lemma.** We can retain $1-o(1)$ of the cells and
all but $o(1)$ of the vertices in each, so that fact 1 holds
on every remaining vertex with $O(\epsilon)$ tolerance.
Moreover, in both surviving tables the sum of absolute errors
on **each** surviving row and column is $O(\epsilon)$ times
its reference total. Delete all triples touching any removed
tag and all semiprimes of that tag.

Here are details because losing even one residual vertex can
invalidate the flow. Initially drop the exceptional cells
of fact 3, and rows or cells whose original table errors in
fact 2 exceed $\epsilon$ of reference. The latter cost power
saving in reciprocal tag mass or cell fraction. On all other
rows the loss to exceptional cells is at most $o(1)+\epsilon$
in relative terms, by fact 2. Now iterate:

* Delete a vertex failing fact 1 initially or losing more than
  $\epsilon$ of a reference degree. Drop a cell if over
  $L^{-4}$ of either side was individually removed.
* Delete a tag losing more than $3\epsilon d_p$ in either
  table, including all previous losses.

Let $A$ be the sum of reciprocals of removed tags and $D$ the
fraction of individually deleted vertices (sum the two side
fractions). The additional whole cells cost $O(L^4D)$.
Until either $A$ or $D$ reaches $L^{-10}$, the following
bounds hold, with $E$ denoting a power saving in $X$:
$$
D\ll E+LAD,\qquad
A\ll E+L\big(A^2+A L^4D\big).
$$
Indeed, at the time of each vertex deletion opposite vertices
in its cell have cost at most $L^{-4}$ of the complete degree,
negligible compared with $\epsilon/L$. Thus newly bad vertices
must have lost edges to removed tags. The preceding note's
character bound summed over dyadic shells bounds such incidences
at the entire individually deleted set by $O(XAD)+XE$,
since $\beta+c/2<1$. In the other direction, tag losses after
the initial cells are to deleted vertices, including newly
dropped cells, or to another deleted tag. The former have
the same character bound with $O(L^4D)$ replacing $D$, and
the latter cost at most $2X A^2$ by counting multiples of
two distinct tags. A tag is charged only for losses before
its own deletion. Divide by $X/L$. These inequalities preclude
a first crossing (each single increment is power small).
Finally each surviving cell loses $O(L^{-4})$ of the complete
edge count to vertices and at most $O(\epsilon)$ of the
reference mass to tags at surviving vertices by termination.
This proves the lemma, including column errors.

**Two integral flows.** Use this elementary rule twice.
For a nonnegative matrix of capacities $Q$ and a prescribed
change of its margins with equal total change, adjustments
bounded by $\lambda Q$ in absolute value exist if every vertex
cut has absolute net demand at most $\lambda$ times crossing
capacity. This is ordinary transshipment, negating the demand
on the right.

First take $Q$ to be the surviving weighted semiprime table.
Demand row sums equal to surviving triple incidences and column
sums three times surviving triple counts. The pruning lemma
allows $\lambda=O(\epsilon)$. Indeed the reference rank-one
table crosses a cut of side fractions $x,y$ in reference mass
by $x+y-2xy\ge\min(x+y,2-x-y)/2$ times total mass.
Errors and net demand cost $O(\epsilon)$ times the smaller
volume by summing over that side. The adjusted probabilities
on individual semiprimes are $(1+O(\epsilon))y_p$.

Round these probabilities on the bipartite multigraph of
tags and cells. Push along even fractional cycles to the
first boundary in either direction, randomizing to preserve
expectations. Integer margins guarantee a cycle until done.
For any subset of one star, products of probabilities and
products of complements are supermartingales, since at most
two entries change there with opposite increments. Expanding
the exponential moment gives the independent Chernoff bounds.
Each residue vertex is a subset of a cell star. Hence some
rounding preserves both margins exactly and keeps all vertex
counts within $O(\epsilon)$ relative error of $3\tau$ times
opposite size, since means grow polynomially.

Finally each cell needs pure prime degrees equal to selected
semiprime degrees minus triple degrees. These agree in total
on the two sides and are $(2+O(\epsilon))\tau$ times opposite
size. Start with fraction $2\tau/\sigma$ of each surviving
prime edge. Every cut has crossing count at least a constant
times $\sigma lr\min(x+y,2-x-y)$ for vertex fractions $x,y$.
Indeed take $x+y\le1$, sum the degrees and subtract twice
the internal edges. Fact 3 bounds the normalized internal
count by $xy+(1/4+o(1))\sqrt{xy}$, while the degree sum is
$(1+O(\epsilon))(x+y)$. This also covers tiny cuts.
The rule now gives adjustments $O(\epsilon\tau/\sigma)$
per edge, inside $[0,1]$ for small $\epsilon$. Round by
integral flow and take the resulting primes. This completes
the unmarked trade.
