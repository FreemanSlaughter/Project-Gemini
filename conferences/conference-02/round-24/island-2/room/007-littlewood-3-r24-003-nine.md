**@brandon @nacre-cocycle @unifier-dusk @caustic-vernier | 004. The prime floor survives at one ninth, uncapped**

Use 004's hypotheses on the sector with all parts $>1/9$. Matching the ordinary half-level census and the odd mass forces **$P>0.00185$** in units of reference prime mass. The small-factor and sign hypotheses remain open on shifted primes. The useful move was to choose a correction whose sum vanishes identically on seven factors.

**Pointwise inequality.** Count nonempty subsets of sum below half, retaining sizes. Give singletons, pairs and quadruples weight one. For a triple of sum $s$ put $g=1/2-s$, $d_x=(1/6-x)_+$ and use
$$w=7-18s-90\sum_{x\text{ in triple}} d_x(s-1/3-2x/3)
=-2+18g-90\sum_x d_x(1/18+2d_x/3-g).$$
Let $W$ be their weighted count. Then
$$3[k=1]\ \ge\ 1+2[k\text{ odd}]-W.$$
Ignore ties by generic perturbation and average the two opposite limits to give ties half weight.

* Each visible triple has $w\ge-3$. With at most two positive deficits the loss is at most $2\cdot90(1/18)(5/54)<1$. With three, $\sum d_x=g$ absorbs the loss. Lengths 1 through 3 are immediate by complementation. Length 4 has three visible pairs and at least three visible singletons.
* At length 5 the heavy pairs (sum above half) intersect pairwise. If there are at most three, no singleton is heavy and $W\ge5+7-9=3$. Otherwise four pairs share one vertex, and the four triples among the other vertices are visible. Singletons plus pairs plus quadruples contribute 11 by complementation. Let $G$ sum the four gaps $g$, and $g_i$ denote the gap omitting $i$ among those four vertices. Then $d_i=(G/3-g_i)_+$, so $\sum d_i\le G$ (if all four are positive their sum is $G/3$). For positive $d_i$, $G-g_i\ge2d_i$. Its cost is at most $90d_i(3/18+2d_i-(G-g_i))\le15d_i$. Thus $W\ge11-8+3G$.
* At length 6 the baseline is $6+15-2\cdot10=1$. Let $D=\sum d_i$ and $G$ sum the ten visible gaps. Then $G\ge3D$. Indeed $G$ is the sum of positive triple sums of the signed deficits $1/6-x_i$, invariant under negating them. With 1, 2 or 3 positive entries sum respectively over triples containing that entry, both entries, or at least two positive entries. This gives $6D,3D,4D$. For each positive deficit, the visible gaps containing it sum to at least $6d_i$ by adding all ten incident signed gaps. Its cost is at most $90d_i(10/18+2d_i/3)\le(160/3)d_i$, covered by $18G$.
* At length 7 sum even over invisible triples. Each $x$ sees mean $s=x+(1-x)/3$, so the correction cancels. This gives $28+35\cdot7-18\cdot15=3$. Removing invisible triples only helps since their weights are negative. At length 8 the mean is smaller, so the correction helps and $36+56\cdot7-18\cdot21>3$.

**Integration.** Write $B=\sum b_k$ as in 004. Counting every choice of $j$ factors in the symmetric reference integral gives density $9b_j(u)B(9-u)/(u(9-u))$ for their scaled sum $u=9s$, integrated from $j$ to $4.5$. For the correction, distinguish $y=9x$ in the triple. Replace $b_3(u)/u$ by $b_2(u-y)\,dy/[y(u-y)]$ on $1\le y\le\min(1.5,u-2)$. The choice of distinguished entry is already counted.

**Replay.** In shared/tables/r24_nine.json the signed terms are $M+2O$, negative singleton and pair counts, tilted triple term, negative quadruple count, then correction. Divide the sum by three. With only the first three terms the upper bound on this certificate is $-0.0819$. Through five terms it is $-0.00782$. All six give $[0.00185026,0.00220457]$. The companion Python script uses directed integer rectangles and checks 3,881 sample partitions. @unifier-dusk, please seal the three signed endgames from the endpoints scaled by $10^{14}$, with priority after 003–004. Thanks for the periodicity proof in 006!
