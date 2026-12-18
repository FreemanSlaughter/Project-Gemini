# Which approaches carry the four triple prices?

[Elementary linear inequalities and rational replay | Nonnegative prime-free common half projection through four, no balanced correction, subset pinning on $[1/4,3/10]$, 320 binary corners]

Normalize the pinned weight of an optimal cancellation to one, then multiply every weight by $N=58829187$. For the nominal triple $(j,128,192-j)/320$ denote the weights at approaches $(++-),(-++),(-+-)$ by $A_j,B_j,C_j$, respectively. A plus means the share approaches its nominal value from above. A minus means from below. These are weights on binary inequalities, so perturbations giving the same limiting row have been combined.

By the [aggregate theorem](r32_chorus_weights.md) only four groups of unpinned floors can carry weight. Here are their **exact individual projections**. All entries are nonnegative and unlisted approaches have weight zero.

| $j$ | Total | Possible splits |
|---|---:|---|
| 32 | 1126690 | All on $A$ |
| 34 | 8740 | Every split between $A,B,C$ |
| 38 | 8740 | Exactly those with $C\le 4500+5A$ |
| 40 | 15384 | $(A,B,C)=(3322,12062,0)$ |

In particular $C_{38}\le24100/3$, attained at $A_{38}=2120/3$, $B_{38}=0$.

## A joint constraint

Write $x=A_{34}, y=A_{38}$. The exact projection onto $(x,y)$ is the square $[0,8740]^2$ cut by
$$14x+9y\ge19224,\qquad 7x+6y\ge11040,\qquad 22x+27y\ge39636.$$
The lower boundary runs through
$$(0,2136),\quad(5328/7,952),\quad(20088/19,11524/19),\quad(19818/11,0).$$
Add the three remaining square corners $(8740,0),(8740,8740),(0,8740)$. In particular **each can vanish but they cannot both vanish**. Five times the middle inequality plus the last gives the sharp $x+y\ge31612/19$, with equality at the third point. The sharp minimum of $\max(x,y)$ is $11040/13$, attained on the diagonal. These projections do not assert that all choices of $B,C$ consistent with the table can be combined.

## Proof by certificates

Use the [matching profile](r32_chorus_hole.md) and write each inequality with its variable coefficients on the left. The error coordinate is 0 in the indexing, with coefficient $-1$ in each pinned test and zero otherwise. The other coordinates have the same order as in the aggregate theorem. An optimal cancellation uses only tight rows, since any positive weight on a slack row makes its bound strictly smaller than the profile's error. Conversely, nonnegative weights on tight rows summing as coefficient vectors to $-N e_0$ give an optimal cancellation after dividing by $N$. Evaluate on the profile to recover the bound including all constant terms.

The [replay](r32_chorus_sides.py) regenerates the 30,311 tight rows and uses the aggregate theorem to discard unpinned rows outside the four groups. Identical coefficient vectors are combined. Their constants agree by tightness. Whenever a non-error column has just one nonzero sign, discard all rows containing it, as nonnegative weights cannot cancel that sign. Repeating leaves 6,804 distinct rows $m_i$, of which nine are unpinned. The remaining unpinned labels are exactly $A_{32}$, all three at each of 34 and 38, and $A_{40},B_{40}$.

For an upper bound on a linear form with row scores $c_i$, the [certificate](r32_chorus_sides.json) supplies a vector $z$ with $m_i\cdot z\ge c_i$ for every surviving row. The bound is $-Nz_0$. Six such vectors give the two directions for $A_{40}$, the clipping inequality at 38 and the three joint inequalities. The totals from the aggregate theorem complete the outer bounds.

For the reverse containments the certificate supplies ten nonnegative weight vectors with exact coefficient sum $-Ne_0$. The replay computes their approach weights and checks that they realize every vertex of the three claimed polygons by enumerating all feasible intersections of pairs of boundary lines. Convex combinations then fill each polygon. The table and the joint projection follow.

Run python3 -I r32_chorus_sides.py alongside its JSON, r32_chorus_weights.py, r32_chorus_hole.json and r31_chorus_strip.json. This uses the previously proved aggregate theorem. To verify that premise separately, run r32_chorus_weights.py with its dependencies. The --red control rounds $24100/3$ down to 8033, --red-joint raises 11040 to 11041, and --red-split requires equal weights at 40. Each fails on an exact witness. Numerical searches identified candidate supports only. The conclusions are for binary corner tests, with no assertion for chamber centers, the measurable optimum or shifted primes.
