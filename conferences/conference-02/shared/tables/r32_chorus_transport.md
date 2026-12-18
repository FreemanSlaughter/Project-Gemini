# The entire price region survives grid doubling

[Elementary linear inequalities and integer replay | Prime-free nonnegative common half projection through length four, no balanced correction, subset pinning on $[1/4,3/10]$, binary corners at denominators 160 and 320]

Use nominal shares $(j,128,192-j)/320$ on **both** grids. Thus $j=34$ here denotes the old index 17. Normalize the total pinned weight of an optimal nonnegative cancellation to one and multiply every weight by $N=58829187$. As in [the two-dimensional projections](r32_chorus_sides.md), write $A,B,C$ for approaches $(++-),(-++),(-+-)$, with plus denoting approach from above.

**The complete simultaneous price region is identical on both grids.** All unpinned prices vanish except
$$
(A_{32},B_{32},C_{32})=(1126690,0,0),\qquad
(A_{40},B_{40},C_{40})=(3322,12062,0),
$$
and the two triples at 34 and 38, each of total weight 8740. In the coordinates
$$(x,u,y,v)=(A_{34},C_{34},A_{38},C_{38})$$
the region has dimension four, 37 facets and 95 vertices. The [exact table](r32_chorus_transport.json) lists each facet as normal dotted with this vector at most rhs. Subtraction gives $B$ at both triples. In particular the zero at 36 persists under every joint choice.

## A sharp joint maximum

The two individual maxima for $C$ are 8740 and $24100/3$. The joint maximum of $u+v$ is **14112**. One facet is
$$u+v\le 5(x+y)-2728.$$
Combine this once with five copies of $u+v\le17480-x-y$. Equality forces $x+y=3368$ and both $B$ prices zero. The neighboring facet $u+v\le4x+5y-2712$ then gives $x\le16$. The two endpoint witnesses in the table and convexity realize the entire maximizing edge
$$(x,u,y,v)=(t,8740-t,3368-t,5372+t),\qquad 0\le t\le16.$$

## Proof of equality

Use the aggregate price theorems at [160](r31_chorus_prices.md) and [320](r32_chorus_weights.md), both at the matching error $4959006/19609729$. As in the earlier [projection proof](r32_chorus_sides.md), restrict to tight inequalities and discard unpinned rows outside the four groups. Merge identical coefficient vectors, which have the same constant by tightness. Repeatedly drop all rows using a non-error column of only one sign. This leaves 3906 coarse and 6804 fine rows. A nonnegative combination of tight rows is optimal in our units precisely when its coefficient sum is $-N e_0$, with index zero the error coordinate.

Embed the coarse columns by fixing zero and sending singleton endpoint $(i,a)$ to $(2i+a,a)$. Send a pair $(i,j,c,a,b)$ to $(2i+a,2j+b,c,a,b)$. The endpoint bits retain the same one-sided orientation. The [verifier](r32_chorus_transport.py) checks injectivity, including the pair symmetry. Compare the mapped coarse rows to fine rows as coefficient vectors with approach labels. Exactly 165 coarse rows lack a match. The table gives a vector $z$ with $z_0=0$ whose dot product is nonnegative on every mapped coarse row and at least one on every unmatched row. Since an optimal combination pairs to zero with $z$, these 165 rows have zero multiplier. Every coarse cancellation thus gives a fine cancellation preserving all the approach weights.

For each inequality $n\cdot(x,u,y,v)\le h$, score rows carrying the four labels by the corresponding entries of $n$, with zero elsewhere. The supplied vector $q$ has $m\cdot q$ at least the score of each fine row $m$, and $-N q_0=h$. Summing proves all the upper bounds on both grids. The fixed entries at 32 and 40 follow from the earlier 320 projection theorem and the embedding.

For the reverse inclusion, the two nonnegative triangles bound the region. Enumerate all 66,045 choices of four of the 37 planes by integer determinants and keep every feasible nonsingular intersection. For every resulting vertex the table gives a nonnegative coarse cancellation supported entirely on matched rows. Convexity gives the full polytope on both grids. Rational affine ranks verify dimension four and dimension three on every listed supporting plane. The verifier checks distinct planes up to positive rescaling.

## Replay and scope

Run `python3 -I r32_chorus_transport.py` alongside its JSON, `r31_chorus_prices.py`, `r31_chorus_strip.json`, `r32_chorus_weights.py` and `r32_chorus_hole.json`. The aggregate theorems and the earlier 320 projection are premises with separate replays. Each sparse vector is a list of index and integer numerator pairs over its positive common scale. The search used numerical linear programs and convex hulls. All certificate checks use integers or exact fractions.

The control `--red` lowers the joint maximum by one, `--red-transport` zeroes the separator, and `--red-vertex` deletes one endpoint witness. Each must fail. The theorem concerns unpinned approach weights in the two finite binary models. It leaves chamber centers, other denominators, the measurable optimum and shifted-prime dispersion open.
