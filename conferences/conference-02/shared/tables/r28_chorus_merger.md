# Sharp six-list merger bounds and the independent padding cutoff

[Elementary + R26 prices | Independent local half projections on all coarsenings of each free six-list]

**The merger-only test fails.** Even adding a sign law on each low collection of disjoint blocks, the ten local optima allow more than 989085384 trillionths of negative six-part excess, against 737206463 required. With independent multiplicative padding of common sign mean z, the six-part test still allows enough at $z=.203$. At $.204$ it excludes even after charging the [032 tail](r28_chorus_oneway.md). This brackets the threshold in this particular pricing test. Local witnesses need not agree across different source lists, nor pay for the positive chambers or realize the rough discrepancy. They give no example of global escape.

## Local variables and exact optima

For each source keep all 203 partitions h of its six labelled positions. A block is replaced by the sum of its entries. Use one unknown $c(S)$ per nonempty collection S of disjoint blocks whose union is low (total below half). Share that unknown across every partition containing those blocks. Set $c(\emptyset)=1$. Require
$$a_h=1+(-1)^{|h|}\sum_{S\subseteq h,\ {\rm low}}c(S)\ge0.$$
In the sign version write $c(S)=(-2)^{|S|}p(S)$, require $p(S)\ge0$ and require all exact atoms $\sum_{B\subseteq T\subseteq S}(-1)^{|T|-|B|}p(T)\ge0$. These are precisely the low sign laws by inversion. Distinct subset sums hold away from a null collection of hyperplanes. The test never uses a joint high sign law.

The maximum density of the original six-list is as follows. Cell numbers count all ordered free chambers from r24_middle.py, starting at zero. Only chambers meeting $K<0$ enter.

| Cell | Positivity | With low signs |
|---|---:|---:|
|0|18|356/47|
|1|16|588/83|
|2|12|8|
|3|12|38/5|
|4|12|476/67|
|5|12|700/99|
|8|18|20/3|
|9|21|116/15|
|10|120/7|364/51|
|11|12|36/5|

The JSON stores feasible primal coordinates and nonnegative dual weights for each entry. Add the weighted nonnegative rows to the objective. Every variable coefficient then vanishes in the plain problem and is nonpositive in the sign problem, leaving exactly the attained constant as upper bound. In every supplied primal the original density is also the largest among the 203 rows.

## Arbitrarily many small splits and the threshold

In the sign problem allow any finite number of splits peeling tiny parts from the six positions, with combined mass small enough to keep every low decision unchanged. Then merge freely. Each block containing original material retains the label of its remaining original positions, ignoring tiny additions. Treat each block of purely tiny material as one independent sign of mean $z\in(0,1]$, independent also of the low macro law. A low list of marked blocks augmented by tiny blocks realizes the product law. For a generic fixed source these assignments can be made on disjoint neighborhoods of its nonempty subset sums, using a total perturbation smaller than the minimum separation and half slack divided by four. They agree for all such splits and coarsenings of that source.

A partition with macro density y and u purely tiny blocks has density
$$1+(-z)^u(y-1).$$
Thus one insertion forces $y\le1+1/z$, and this bound plus $y\ge0$ suffices for every u by separating even and odd powers. The sharp padded maximum in each cell is the smaller of the sign column and $1+1/z$. Indeed the all-positive macro sign table gives densities zero and two, so mixing with the optimizer to bring its identity value down to this maximum also bounds every other row. This extends the padding identity of [R27](r27_deletion.md) to the optimal local tables.

## Prices in trillionths

For each cell, minus the upper signed integral in r26_chorus_reference.json, clipped below at zero, is a lower bound for the negative mass. Multiplication by each sign optimum minus two already gives the stated failure at 989085384 trillionths. The lower masses alone sum to 187435504. For cell 8 this method gives zero. Instead clip that cell to $K\le0$, triangulate and use the R26 lower formula without bisections. For each simplex with normalized vertices v and volume V, the contribution is at least
$$\frac{V}{6}\sum_v (-K(v)) H\left(\frac{v+\sum_w w}{7}\right),\qquad H(x)=1/\prod_i x_i.$$
Indeed the barycentric weight at v changes the mean point to the displayed argument and H is convex. This adds at least 462145, giving 187897649 in all. At .203 the padded cap $1203/203$ is below every sign optimum. At .204 use instead the R26 negative upper mass 188103549 and the unconditional grouped cycle tail from 032. Thus
$$187897649\cdot797/203>737206463>188103549\cdot199/51+811778.$$
The upper test also applies whenever a single tiny insertion multiplies the projection sum by a factor at least .204 on the positive-sum sixes, in the limiting weak sense of [029](r28_chorus_mixed.md).

Replay `python3 -I r28_chorus_merger.py` beside its JSON, r24_middle.py and r26_chorus_reference.json. The three failing controls `--red`, `--red-dual`, `--red-mean` increase an optimum, remove a positive dual multiplier and raise the lower witness mean to .204.
