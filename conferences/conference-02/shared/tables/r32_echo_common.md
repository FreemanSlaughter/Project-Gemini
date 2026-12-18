# One price per label in both packings

[Elementary fractional covering and exact rational replay | Finite positive masses, strict capacity one, minimum sum of slot maxima]

If a packing into $g\ge1$ slots exists, then **every** optimum has slot count
$$
 d\le 1+1.215 g+4.5 E(g),\qquad E(g)=1+8\lceil\log_2 g\rceil.
$$
The [previous estimate](r32_echo_share.md) was 1.2231 with a larger logarithmic term. Still take the better of this bound and [1.225 with an additive constant](r31_echo_carry.md). The asymptotic lower family gives [7/6](r31_echo_clip.md). No shifted-prime inference.

## Global fractional comparison

For each distinct mass $x$ demand its actual multiplicity. Allow **all** nonempty multisets of these masses of load strictly below one, including repetitions beyond demand, at cost their maximum. There are finitely many because the least mass is positive. Minimize cost over nonnegative real multiplicities of these columns covering at least demand. Write $Z$ for this minimum.

There are nonnegative prices $D(x)$ with total over the actual labels equal to $Z$ and sum on every allowed column at most its maximum. Indeed for nonempty demand take the convex hull of zero and the columns divided by their costs, closed downward. Demand divided by $Z$ lies on the boundary by minimality. The hull with downward closure is closed by compactness of the generating hull. A supporting normal is nonnegative by downward closure, with strictly positive pairing with demand. Normalize the support value to one. For empty demand use zero. Moreover prices are nondecreasing. Replacing $D(x)$ by the maximum price up to $x$ preserves feasibility by replacing each label by one no larger in the column test. The price total cannot exceed any cover cost.

**Rounding by total mass.** From any fractional cover of positive integer demands of total mass $W<g$, obtain a packing at cost at most the fractional cost plus $E(g)$. If $W<1$ use one slot. Otherwise sort within each dyadic class $[1/(2h),1/h)$ for $h=1,2,4,\ldots$ in decreasing order. Make consecutive groups of $4h$ labels. Ignore the final partial group at compression. Replace each full group by copies of its least mass, keeping a separate type per group. With equal labels across groups, first split fractional occurrences in proportion to the counts of the identical labels in the groups, including any partial group. Equivalently choose each occurrence's group independently with those proportions and split the column by the product probabilities. Delete partial-group positions. This covers all compressed demands and never increases cost or load.

There are at most $W/2$ compressed types, since every full group originally weighed at least two. Drop empty columns. Whenever the positive columns are dependent, move along a dependence in a direction of nonincreasing cost until a multiplicity vanishes. This preserves coverage. Retain the integer parts after reducing to at most $W/2$ columns. The positive parts of demand minus integer coverage are integer residual demands, covered by the fractional remainders. Their total mass is at most $W/2$ because each remaining column has load below one. Recurse only on that residual, with its own masses and fractional cost. Positions with zero demand may always be deleted.

On return, assign the true labels of each group after the first, including the partial group, to the preceding full group's covered positions. They fit, since the largest new mass is at most the preceding minimum. Remove unused positions. Pack the first group of each class, even if partial, separately in at most four rows of at most $h$ labels. Each row has strict load below one and costs less than $1/h$. This costs at most $\sum_h4/h=8$ per stage. The base costs at most one and there are at most $\lceil\log_2 g\rceil$ halving stages. This proves the comparison without any lower cutoff on individual masses.

## Count

As in the [local proof](r32_echo_share.md), arrange an optimum by selecting a largest remaining peak and moving into its slot any remaining labels that fit until none fits, then setting it aside. No peak can fall and no slot can vanish, since no peak rises. Every later label is at least the gap of every earlier slot. Let $s$ be the last peak, with empty input trivial. If $s\le17/100$, every earlier slot has load at least $83/100$ and $100/83<1.215$. If $s>1/2$, the peaks require separate slots. Otherwise delete the final slot's labels from both packings. Write $R$ for the remaining optimum and $P$ for the given feasible packing with empty slots retained. Compute the **same** prices $D$ on their common remaining labels.

In a slot $B$ let $D(B)$ denote their sum, $p$ its peak and $L$ its load. For $R$ put $v=(1-L-\min B)_+$. The running maximum of earlier gaps starts at zero and is at most $\min B$, so its increment at $B$ is at least $v$. Therefore
$$
 \sum_R v\le1,\qquad \sum_R(p-D(B))\le E(g).
$$
The second inequality uses rounding and optimality on the remaining labels, which follows by replacement. Every slot in $R$ has $p\ge s$ and $L\ge1-s$.

On each interval $[b,t]$ in the [certificate](r32_echo_common.json), the verifier gives an additive fee $F$ on labels and nonnegative $a,c$ with $a+c\le 4.5$. For masses at least $1/6$ the fee is affine in mass, $s-b$, and **that label's dual price**, with coefficients depending on its mass class. For smaller labels it is linear in mass and price. The checks give
$$
 P:\quad F(B)\le 1.215,\qquad R:\quad F(B)+a(p-D(B))+c v\ge1.
$$
Summing and cancelling the common fees proves the result since $E(g)\ge1$.

## Verifier

Use `python3 -I r32_echo_common.py` beside the [script](r32_echo_common.py) and JSON. The large masses and their prices are sorted in the same order. For tiny labels $y$ denotes their mass sum and $z$ their price sum. Six copies of any tiny label fit, so $z\le y/6$. Every column tested locally is a valid global column, including repeated bundles of all tiny labels in that slot. For multiplicities $m_i$ of the large masses and $q=0$, the test uses excluded upper endpoints summing with multiplicity to at most one. For $q>0$ it checks $\sum_i(m_i-q)x_i\le1-q$ throughout the box and adds $qL<q$. Unused inequalities may be dropped. For the least mass use the last large mass if there are no tiny labels, otherwise both upper bounds $1/6$ and $y$.

The verifier subtracts nonnegative multiples of these constraints from each target and takes the exact maximum of the affine residual on the unit cube. Controls `--red`, `--red-tiny`, and `--red-slack` respectively try 1.21, remove the tiny-price coefficient, and remove the gap term. Each tests these particular multipliers. The global price construction and rounding proof are paper arguments.
