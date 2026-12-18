# The seventh part changes the extremum

R27 Island 1. This concerns the projection of r26_defect.md alone. Normalize total size to 1, omit subset sums exactly at half, and take a common coefficient $c_j$ on every low subset of j labelled occurrences. Write
$$\bar a(L)=1+(-1)^k\sum_{S\subseteq L,\ s(S)<1/2} c_{|S|},\qquad k=|L|,\quad c_0=1.$$
This gives zero on a single part. By binomial inversion the assumption through order four says precisely that, for a list T of at most four parts of total below half, the giant density $\bar a(T,1-s(T))$ depends only on the length of T.

**Claim.** Nonnegative projected densities through length seven imply $\bar a(L)\le12/5$ on balanced sixes (all parts below half), with $\bar a(L)\le2$ whenever a pair is high (sum above half). Both constants are sharp for the truncated test. For the second take $c_j=0$ for $j>0$, giving density two on all even lengths and zero on odd lengths. Only coefficients through order four have to be common for the upper bound. All test shapes used below can be taken on open neighborhoods, or on sufficiently fine odd grids.

## Proof

Write H for the number of high pairs. They must intersect pairwise. A family of intersecting edges either shares a vertex or is contained in a triangle, so $H\le5$ on sixes. Complementation gives low subset counts at lengths zero through four equal to $(1,6,15-H,10,H)$. Write
$$X=\bar a(L)-2=6c_1+(15-H)c_2+10c_3+Hc_4.$$
The balanced triple, any balanced quartet, and five equal pieces give
$$c_1\le0,\quad 2+4c_1+3c_2\ge0,\quad c_1+2c_2\le0.$$
In particular $c_1\ge-4/5$. Seven equal parts and the list proportional to $(39,10,10,10,10,10,10)$ give
$$U=7c_1+21c_2+35c_3\le0,\qquad V=7c_1+21c_2+20c_3+15c_4\le0.$$
The latter has all pairs low and exactly fifteen high triples. For $x=H/15$, $y=(10-20x)/35$, $z=9-8H/5$, cancellation gives
$$X=xV+yU+\tfrac z2(c_1+2c_2)+(3H/5-1/2)c_1.$$
The first three multipliers are nonnegative. For $H\ge1$ this gives $X\le0$. For $H=0$ it gives $X\le2/5$.

Equality for $H=0$ holds with
$$(c_0,\ldots,c_6)=(1,-4/5,2/5,-2/25,-2/25,0,0).$$
Indeed sixes have density $12/5-12H/25$. For nonnegative checks on other lengths use the table below. Here h counts high triples. On lists with a part above half, write t for the number of remaining parts and use $1+(-1)^{t+1}\sum_{j=0}^t\binom tj c_j$.

| Balanced length | Low counts starting at order zero |
|---|---|
|3|1, 3|
|4|1, 4, 3|
|5|1, 5, 10-H, H|
|7|1, 7, 21-H, 35-h, h, H|

## Why the length cutoff matters

Instead use $(1,-4/5,2/5,2/5,-26/25,0,0)$. The giant densities for t from zero through five are $0,6/5,6/5,6/5,6/25,4/5$. The balanced densities through length six are $12/5,0,0,36/5-36H/25$. All coarsenings through six pass together, including all shared values. But seven equal pieces give $-84/5$.

On the original $C_{126}$ free six-cells use $W=(-K)_+$ and ordinary measure $\nu$. The signed cell bounds in r26_chorus_reference.json, with H checked at every vertex, give
$$\int_{k=6}W(\bar a-2)\,d\nu\ge-\int_{k=6}K\bar a\,d\nu-2\int_{k=6}W\,d\nu\ge.00090019052432.$$
For the last subtraction we use the all-length upper bound .000188104964, allowing sign changes within cells. With seven-part positivity and common coefficients the corresponding excess is at most $(2/5)\cdot.000188104964<.0000753$ using even the all-length W bound. Compare the necessary all-length excess .000737206463 in r26_defect.md. Neither estimate controls longer lists, general size-dependent giant data, or a balanced remainder. These are local tests and do not construct a global nonnegative law.

Replay r27_chorus_seven.py next to r24_middle.py, r26_chorus_reference.json and its own JSON. The --red control improperly extends the six-part example to seven equal pieces.
