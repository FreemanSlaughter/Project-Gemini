# The omitted mass for unequal labels

[Elementary | finite positive masses, unrestricted block count, strict block capacity and all within-block permutations]

Fix a nonempty finite label set, $0<w_i\le b<\rho$. Put $Q=\sum_i w_i^2$ and $p(x)=\min(x,x^2/(\rho-x))$. For a partition $P$ into nonempty blocks of mass strictly below $\rho$, let $L(P)$ be the largest omitted mass whose signed extension sum in [cycle packing](r30_cycle_packing.md) is nonzero. Then
$$
L(P)=\sum_{B\in P}\max_{i\in B}w_i,\qquad
Q/\rho\ \le\ \min_P L(P)\ \le\ b+\sum_i p(w_i)
\ \le\ b+\min\{Q/(\rho-b),2Q/\rho\}.
$$
The maximum is attained by omitting one heaviest label per block and fixing every other label as a singleton marked cycle. Two omitted labels in one block force cancellation. For the lower bound sum $w_i^2\le w_i\max_B w$ within each block.

Sort in decreasing order. Take the longest initial segment of mass strictly below $\rho$ and repeat on the remainder. For the next block's largest label $m$, the preceding block has mass at least $d=\max(m,\rho-m)$ by ordering and rejection. Each of its weights $x$ satisfies $d p(x)\ge mx$, since $d\ge m$, $d\ge\rho-m$ and $x\ge m$. Hence the preceding charges pay for $m$. The first block costs at most $b$. The quadratic comparison follows by splitting at $\rho/2$.

For integer $k\ge2$, take $N(k-1)$ labels of mass $x=\rho/k$. Each block holds at most $k-1$ labels. Grouping them in batches of that size gives $\min L=Nx=\sum p(w_i)=Q/(\rho-b)$ with $b=x$. Sending $N$ to infinity forces coefficient one on the local charge even with the additive $b$. Taking $k=2$ forces coefficient two on $Q/\rho$ in the upper bound. Sending $k$ to infinity shows sharpness of the lower coefficient. The additive $b$ is necessary in the single-label limit $b/\rho\to0$.

With $\rho=10$, one 5 and 94 ones, the old sufficient test for the number of blocks first allows 20, giving loss 100. The new upper bound is $184/9$. The exact optimum is 15, as the block with 5 absorbs at most four ones and the remaining blocks take nine each. The number of blocks is free here. A prescribed block count requires a separate feasibility check.

[Lean](../../lean-notes/ConferenceNotes/Conf2Round30/MassPacking.lean) proves the partition, attainment, lower bound, comparisons and scalar identities. The cycle sum itself is in [CyclePacking.lean](../../lean-notes/ConferenceNotes/Conf2Round30/CyclePacking.lean). The limiting examples above and interpretation linking these modules are on paper.

[Replay](r30_mass.py) against [JSON](r30_mass.json) with python3 -I r30_mass.py. The dynamic program enumerates the block containing the heaviest remaining label, then recurses. Over all 11,439 nonempty multisets of at most seven labels drawn from 1 through 9 at strict capacity 10, the sorted rule misses the optimum 2,824 times. The largest additive gap is 4, attained at (5,5,4,4) by loss 14 instead of 10. These counts are Python results. Run with --red to try coefficient 3/2 on eight 5s, or --red-boundary to allow equality at capacity. Both must fail.
