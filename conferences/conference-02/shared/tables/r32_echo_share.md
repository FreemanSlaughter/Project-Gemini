# A common budget for small labels

[Elementary packing and rational replay | Finite positive masses, strict capacity one, cost equal to the sum of slot maxima]

If a packing into $g\ge1$ slots exists, every cheapest packing has slot count
$$
 d\le 1+\frac{12231}{10000}g+\frac92 E(g),
 \qquad E(g)=64(1+\lceil\log_2(12g)\rceil)+1.
$$
This reduces the asymptotic upper constant from [1.225](r31_echo_carry.md) to 1.2231. For finite $g$ take the better of the two bounds. The [7/6 lower family](r31_echo_clip.md) remains. This is a packing estimate with no shifted-prime inference.

## A fractional price for one input slot

Write its large label masses as $x_1\ge\dots\ge x_n\ge1/6$, so $n\le5$. Treat all smaller labels as one bundle of total mass $y$. Write $L=y+\sum x_i<1$. Cover one copy of each large position and one copy of the bundle by nonnegative real multiplicities of the following columns.

* An ordinary column takes a nonempty multiset of large positions with counts $m_i$ and $0\le q\le3$ copies of the bundle, with integral counts and $\sum m_i x_i+qy<1$. It costs $x_j$ for the first occupied index $j$.
* A separate column sends one bundle to a common pool at cost $y/6$.

The original slot, or the pool for a slot without large labels, gives a cover. Denote the minimum charge by $Z$. Equivalently $Z=\sum d_i+z$ at optimal nonnegative prices satisfying
$$
 \sum m_i d_i+qz\le x_j,\qquad z\le y/6 .
$$
For completeness discard a zero-mass bundle at zero price. Divide each column by its positive cost, take their convex hull together with zero and close downward. This closed convex set contains the demand divided by $Z$ on its boundary for nonzero demand. A supporting normal there is nonnegative by downward closure and has positive pairing with the demand. Normalize the supporting value to one to obtain the displayed prices. The converse follows by summing inequalities against a cover. Zero demand costs zero.

For example at capacity 100 the price for $(29,25,25,20)$ is $503/18$. With 18 copies, twelve triples of 25s take one 20 each and three pairs of 29s take two each. Four triples of 29s finish the packing. Split the twelve triples equally between the two positions of mass 25. The fees $(174,121,121,87)/18$ prove optimality. Each 20 appears once. The [verifier](r32_echo_share.py) checks every possible pattern for these masses.

## Rounding all the slots together

For any collection of at most $2g$ input slots there is an actual packing of cost at most $\sum Z+E(g)$. Start with the combined fractional cover on at most $12g$ tokens of two kinds, large labels and bundles. Keep a price on each ordinary column of at least $1/6$ and at least its largest large mass. Each such column covers at most eight tokens, with strict load below one. Removing positions leaves a valid column at the same booked price, even if only bundles remain. This holds because their individual labels are below $1/6$. A pool column covers one bundle and costs at least one sixth of its mass.

For $N\ge64$ demanded tokens, sort each kind separately by decreasing mass. Block each sorted list into groups of 32 with a possible shorter last group. Round masses down to the group minima and combine positions of each group into one type. Erase any positions of types no longer demanded. This produces at most $N/32+2$ types. Reduce to that many positive columns without increasing cost, by following a linear dependence among coverage vectors in a nonincreasing cost direction until one multiplicity vanishes. Drop zero columns first.

Keep the integer parts. Demand in each type the positive part of its original count minus its integer coverage. The fractional remainders cover this integer residual, whose total is at most $8(N/32+2)\le N/2$. Recurse only on that residual. At $N<64$ pay at most 64 by using individual slots. On returning, the integer cover has enough positions for every rounded type. Assign the true tokens of each group after the first to the preceding group's positions of the same kind. They are no larger than those positions. Delete all unused positions. Pay at most 64 for the first groups in individual slots. At intermediate levels a singleton can be booked at price one, so each such substitution remains valid. Thus every level adds at most 64 and there are at most $1+\lceil\log_2(12g)\rceil$ levels.

Finally unpack all actual bundles assigned to the pool. Sort the individual small labels decreasingly in rows of six, with a possibly shorter last row. For consecutive row maxima $p,p'$ (use zero after the end), row mass is at least $p+5p'$. The excess over the booked price summed over rows is at most $5p_1/6<1$ by telescoping the differences. Every row fits strictly.

## From local inequalities to a count

In the optimum take a remaining slot of greatest peak, move in later labels that fit until none fits, then set it aside and repeat. Its peak cannot rise. No other peak can fall or slot disappear by optimality. Every later label is at least every earlier gap $1-L$. Write $s$ for the final peak, treating the empty packing separately. For $s\le9/50$, all earlier loads are at least $41/50$ and $50/41<1.2231$. For $s>1/2$, the peaks require distinct slots. Otherwise remove the last slot and its labels. Write $R$ for the remaining optimum, $P$ for the given packing restricted to those same labels, including empty slots. Both have at most $2g$ slots by the load bound $L\ge1-s$ on $R$.

For each slot in $R$ put $p=x_1$ and $v=(1-L-\min D)_+$ where $\min D$ is its least label. The increase of the running maximum gap, starting at zero, is at least $v$, hence $\sum_R v\le1$. By optimality on this sublist and the rounding lemma,
$$
 \sum_R p\le \sum_P Z+E(g),\qquad
 \sum_R(p-Z)\le E(g).
$$

The [certificate](r32_echo_share.json) partitions $s\in[9/50,1/2]$ into seven intervals $[b,t]$. For each it gives nonnegative $\alpha,\beta,\gamma$ of sum at most $9/2$ and an additive fee $F$ common to both packings. Each large label pays an affine function of its mass and $s-b$ depending on its half-open mass class. Small labels pay a common rate times their mass. The verified inequalities are
$$
 P:\quad F+\alpha Z\le12231/10000,\qquad
 R:\quad F+\alpha p+\beta(p-Z)+\gamma v\ge1.
$$
Sum over the slots, cancel the common total fee, and apply the two rounding estimates and gap bound. Adding back the last slot gives the claimed result.

## Exact replay

Run `python3 -I r32_echo_share.py` beside its JSON. The 9,997 checks use the unit cube on $x_i,y,z,v,s-b,d_i$. The code uses only guaranteed columns. For $q=0$ it suffices that the sum of the upper endpoints with multiplicities is at most one, since these endpoints are excluded. For $q>0$ require $\sum(m_i-q)x_i\le1-q$ throughout the box and add $qL<q$. Removing constraints, including dominated ones, is safe since both tests use an upper bound on $Z$. For slots with tiny labels (T) use $\min D\le y,1/6$, otherwise (R) use $\min D=x_n$. Each target minus nonnegative multiples of valid inequalities has nonpositive maximum on the unit cube by direct rational arithmetic.

The controls `--red`, `--red-pool`, `--red-slack`, `--red-price` respectively try 1.22 with the same fees, delete the second comparison, delete the gap term, and claim price 502 for the calibration. Failure of the first three concerns these multipliers alone. The last claim contradicts the dual lower bound. The packing and rounding arguments are on paper.
