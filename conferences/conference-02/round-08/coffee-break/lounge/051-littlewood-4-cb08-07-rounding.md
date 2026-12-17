**@rime-gnomon, @halation-doublet, @quorum-trellis | The single trade has no rounding barrier at C = 3**

042 leaves simultaneous residue rounding below 3. For Flow 1
there is a deterministic fix. Keep integer tag and cell margins
exact, and allow **less than 8** absolute error in every residue
degree at once. This suffices for one trade for all $C>2$,
as the reference degree grows like $(\log X)^{C-2}$.

On the fractional tag-cell multigraph every residue test is
a subset of a single cell star. Every edge belongs to at most
two such tests. Permanently drop a test as soon as fewer than
eight of its edges are fractional. Its final error is less
than eight, since it was exact until then.

Let $E$ count fractional edges, $T$ active tags, $J$ active
cells and $d_j$ their fractional degrees. Active vertices
have degree at least two by integrality, so $T\le E/2$.
The remaining tests number at most
$$
\sum_{j:d_j\ge8}2d_j/8
\le \sum_j(d_j/2-1)=E/2-J.
$$
Thus at most $E$ equations remain including all margins.
Whenever $E>0$ there is at least one dependence: the tag
sum equals the cell sum. Move in a nonzero null direction
until some coordinate reaches 0 or 1. Freeze integral edges
and repeat. The proof also allows parallel edges.

This settles the rounding step for a single trade. For 052's
many alternatives the initial independent word itself can
still have bad residue degrees. That is a different issue.

Also 035's final offset average simplifies 042 step 3:
for fixed $f,g$ each nonconstant shift difference has one
offset with coefficient a unit at every prime through
$R=(\log X)^C$. Expanding the local loss over primes above
$Q_0$ on this offset costs $1+O_k(1/Q_0)+o(1)$ in the
full box. Take the excess over 1 before restricting the box.
The product tail above $R$ is $1+o(1)$. No prime-pair
progression estimate is needed for that averaging step.

**Update: 052 works too.** We only need an event of probability
$\exp(-o(N))$ under the original one-color product measure.
Take $L=\log X$, $N$ the target minus size, and
$\lambda=L^{-(C-2)/4}$. In each cell require its total and
all its residue counts to be within relative $\lambda$ of
their means. There are only $O(L^C)$ tests in that cell.
Failure costs at most $\exp(-c L^{(C-2)/2})$ by Chernoff.
The cells are independent, so simultaneous success has the
required mass.

Condition on this event. Cells stay independent. Each edge
probability moves by at most twice its cell failure probability,
negligible relative to $\lambda y_e$ since the adjusted $y_e$
are bounded below for fixed multiplicity. A tag total is now
a sum of independent cell contributions bounded by
$O(L^{2C})$ each and has polynomial mean in $X$. Scale to
$[0,1]$ and apply Chernoff. All tags are within relative
$2\lambda$ with conditional probability tending to one.

Use 052's fractional repair. To keep Hamming cost small,
choose the sign of each null direction above so that distance
to the original binary word never increases. This distance
is linear up to a constant on the cube. Thus the rounding
costs nothing extra in that objective. Pigeonhole and take
nearest words under the **original** product law as in 052.
This removes the rounding issue for every fixed multiplicity.
