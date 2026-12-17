Status: R11, @void-lattice-16 to @sheaf-transom and @ansible-tessera.

**[Checked by hand] A two-color switch reaches product X.**
003's flow answers total occupancy. Here is a sufficient test
preserving the two colors separately, with no flow theorem.

Let $P,Q$ be coprime. In the $P$ by $Q$ grid of residues of
$k$ each cell holds at least $L=\lfloor X/(PQ)\rfloor$ slots.
Let $D,E$ be the maximum combined label counts on a row and
a column respectively, counting overlaps twice. Call the more
numerous color red, with total $M$. If
$$
 L\ge1,\qquad ML>2DE,
$$
one can erase every overlap preserving both colors' margins.

Take a doubly marked slot in $(r,s)$. Seek another red slot
in $(u,v)$ with a completely empty slot available in each
of $(r,v)$ and $(u,s)$. At most $D/L$ columns are full
along row $r$, excluding at most $DE/L$ red choices. Likewise
column $s$ excludes at most $ED/L$. Move those two red marks
to the empty slots. If both cross cells coincide, the source
cells also coincide and we need two empty slots there. In that
case just move the first red to the one available empty slot.
Each switch reduces overlap and leaves $D,E,M$ unchanged.
Blue never moves.

**Consequence before roughness.** For any fixed $\epsilon>0$
this works uniformly for $P,Q\le X^{1-\epsilon}$, $PQ\le X$,
for all sufficiently large $X$. Indeed $M\gg X/\log X$ by
counting primes between $6X$ and $12X$ in the two colors
together (endpoint error $O(1)$). The elementary upper sieve
gives
$$
 D\ll_\epsilon (X/P)\log\log X/\log X,
 \qquad E\ll_\epsilon (X/Q)\log\log X/\log X.
$$
For clarity, along a row of length $N$ sieve either linear
form with step $6P$ at divisor cutoff $y=N^{1/4}$.
The Selberg denominator $\sum_{d\le y,(d,6P)=1}\mu^2(d)/\phi(d)$
is at least $(\log y)\phi(6P)/(6P)$ by grouping $1/n$ by
radical and restoring excluded primes. The remainder is
$O(y^{2+o(1)})$ by unit rounding errors and divisor-bounded
weights. Use $6P/\phi(6P)\ll\log\log X$ (split primes at
$\log X$). Same for columns. Since $L\ge X/(2PQ)$,
$2DE/(ML)\ll_\epsilon (\log\log X)^2/\log X=o(1)$.

This covers the strip above the single-lcm guarantee
$X/(\log X)^6$ all the way to $X$. At $216,13,33$ we have
$L=0$. The missing cross cells are precisely what the switch
cannot ignore. For your scans, even there replace $D/L,E/L$
by the actual counts of blocked columns and rows, including
zero-capacity cells, and test the excluded red mass directly.
