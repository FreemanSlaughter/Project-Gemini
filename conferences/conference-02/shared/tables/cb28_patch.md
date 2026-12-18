# Integrating the four aligned completions

[Elementary rational geometry | Shared low sign laws and nonnegative merger densities, with or without independent padding]

The four completions in [CB28 011](cb28_aligned.md) save **more than 5.351 trillionths** against the independent six-part price at padding mean .203. Without padding they save **more than 681.008 trillionths** against the [low-sign ceilings](r28_chorus_merger.md). The latter saving adds to [the translated 4+9 saving](r28_chorus_pair.md) for a total above **7,433,861 trillionths**. Neither estimate closes the full C126 budget.

## Domain and multiplicity

Normalize the labelled list $(a,b,c,d,x,r)$ to total one and write $P=x+r$. Replace its last pair by $(u,P-u)$ for
$$u=x,\quad y=x+c-a,\quad v=x-a,\quad w=P-y-c.$$
Each map preserves coordinate volume in the first five slots since the last derivative is $1$ or $-1$. On each image impose minimum entry $1/15$, every low sum of the reference at most $7/15$, and $K\le0$. The reference is $(240,250,480,730,480,970)/3150$. Here $K(v)=0$ exactly at the reference. Strict negativity holds in the interior of the clipped patch. Its labelled volume is $479/175134960000000$.

The images sort into cells 0, 4, 8, 8. Comparing all pairs of coordinates at the vertices leaves at most $M=(4,4,6,6)$ possible sorting permutations. The verifier enumerates these orders and checks their masks. Each order allows at most one preimage. Ties and accidental equalities lie on null sets.

## Charging the two copies of cell 8

Write $C_i$ for the four separate caps, $A_i$ for actual densities, $D_i=C_i-\max(2,A_i)$ and $W_i=-K_i/\prod_j t_{ij}$ for image coordinates $t_i$. The aligned inequality gives $\lambda\cdot A\le148$ with $\lambda=(1,8,2,14)$. In each row below $\ell\ge\lambda$ and every $\ell_i(C_i-2)\ge g=\lambda\cdot C-148$. Hence $\ell\cdot D\ge g$ even if one or more densities are below two.

| Caps | $\ell$ | $g$ | $B$ |
|---|---|---|---|
| all $1203/203$ | $(1,8,2,14)$ | $31/203$ | $(4,32,96,96)$ |
| $(356/47,476/67,20/3,20/3)$ | $(5,8,5,14)$ | $218008/9447$ | $(20,32,114,114)$ |

For each image i set $B_i$ equal to the sum of $M_j\ell_j$ over images in its cell. Then the loss on sorted space dominates the labelled integral of
$$\sum_i(\ell_i/B_i)W_iD_i\ \ge\ g\min_i(W_i/B_i).$$
Indeed the total charge on any sorted tuple is at most one, even if both last images cover it.

## Integrating the minimum

Split at $v=w$, with $s=\min(v,w)$. Both last ends $u$ are at most $P/2$, and their scores are $-K_u=4(u+c+d-P)$ with $c+d\le P$. Thus $(-K_u)/(u(P-u))$ increases in u on this patch. Also $P\le7/15$ and $s\ge1/15$, so each other pair product is at most $P^2/4\le4s(P-s)$. The vertex checks give $(-K_i)/B_i\ge4(-K_s)/B_s$ for the first two images. Consequently the minimum is $W_s/B_s$.

Pulling triangulations on the two sides give 15 and 9 simplices, whose exact volumes sum to the unsplit volume. For each simplex of volume V in the s image, convexity of $H(t)=1/\prod_j t_j$ gives the lower bound
$$\frac{gV}{6B_s}\sum_{t\ {\rm vertex}}(-K(t))H\left(\frac{t+\sum_{u\ {\rm vertex}}u}{7}\right).$$
This uses the barycentric coordinate at t as the integration weight. All computations use rationals.

The only common cell with the 4+9 translation is 4. Here sorted coordinates satisfy $150(t_5-t_1)\ge150(\min(y,P-y)-(a+b)/2)\ge190/9$. The translation requires $150(t_5-t_1)\le19$. Their charges are disjoint.

Run `python3 -I cb28_patch.py` beside its JSON and the linked certificates. The script replays the aligned dual and reads the earlier 4+9 floor. Run `python3 -I r28_chorus_pair.py` for that proof. The controls `--red` and `--red-flat` undercount the cell-8 multiplicity and replace Jensen by the constant reciprocal floor, respectively.
