# Two sharp thresholds for cycle packing with a fixed number of slots

[Elementary | finite positive label masses, strict capacity, empty slots allowed]

Let $g\ge2$ and $k\ge1$ be integers. Each slot must have total mass strictly less than $\rho$. Every label has mass in $(0,b]$, where $q=\rho/(k+1)\le b<\rho/k$. Put $n=gk+1$, $W=\sum_i w_i$, and
$$
T=nq,\qquad U=(g(k+1)+1)\rho/(k+2),\qquad V=(n+1)q.
$$

**First threshold.** Every list of mass $W<T$ packs. At $W=T$ the only failure is $n$ copies of $q$. Thus the exact threshold is constant throughout the indicated range of $b$. The gain over $g(\rho-b)+b$ is $(g-1)(b-q)$. A successful packing guarantees [signed cancellation](r30_cycle_packing.md) for every restriction omitting more than $gb$, provided the marked weight is constant on its extensions.

**Second threshold.** Inspect the $n$ heaviest labels. If there are fewer, the test reports no obstruction. Otherwise the test reports an obstruction when the lightest $k+1$ of these $n$ have sum at least $\rho$. Equivalently, some $n$ labels have no light $(k+1)$-subset, by coordinatewise domination after sorting. A reported obstruction always prevents packing. The following ranges are sharp for the converse.

| Parameters | The test detects every failure | First possible miss |
|---|---|---|
| $g\le k+3$ or $b=q$ | $W<U$ | at $U$ |
| $g>k+3$ and $b>q$ | $W\le V$ | arbitrarily close above $V$ |

Here $U-V=(g-k-3)q/(k+2)$. This concerns the existence of a strict packing. A failure does not preclude cancellation by other methods.

## Proof

Remove smallest labels until the remaining list $t$ fails to pack but deleting its minimum $x$ permits packing. Let $S$ be its mass. In that packing every slot carries at least $\rho-x$ and has at least $k$ labels, or $x$ could be added. Thus
$$
|t|\ge n,\qquad W\ge S\ge\max\{nx,g\rho-(g-1)x\}.
$$
The two lines meet at $x=q$. Equality forces all $n$ labels equal, and that list fails by counting. If $|t|=n$, any light $(k+1)$-subset would fit in one slot and the rest fit in $k$-tuples. Conversely an obstruction forces some slot to take at least $k+1$ of its labels.

Suppose the test misses a failure. Then $|t|>n$. One of the slots after deletion has at least $k+1$ labels. Using its mass lower bound $(k+1)x$ gives
$$
S\ge (g-1)\rho+(k+3-g)x.
$$
When $g\le k+3$, combine this with $S\ge g\rho-(g-1)x$ at $x=\rho/(k+2)$ to get $S\ge U$. When $g>k+3$, a miss forces $x<q$ or any $n$ labels of $t$ would obstruct. Hence $S>V$. If $b=q$, every slot after deletion must have at least $k+1$ labels since $kq+x<\rho$. Then $S\ge(g(k+1)+1)x$ gives $S\ge U$ for every $g$.

At $U$, take $g(k+1)+1$ copies of $\rho/(k+2)$. For the second row of the table use three labels of mass $q-k\varepsilon$ and $gk-1$ of mass $q+\varepsilon$, with $\varepsilon>0$ small enough that $q+\varepsilon\le b$ and $k(k+2)\varepsilon\le q$. No slot fits $k+2$ labels. A slot with $k+1$ needs two light labels. Two such slots would be needed but only three light labels exist. Any deletion leaves at least two light labels, so a light $(k+1)$-subset exists and the rest fit. The total is $V+(gk-3k-1)\varepsilon$, with positive coefficient.

## Verification

[SlotPacking.lean](../../lean-notes/ConferenceNotes/Conf2Round30/SlotPacking.lean) contains 17 theorems. The main ones are strict, rigidity, boundary, second, many, reciprocal, second_sharp, competing and perturbation. Lean uses the equivalent subset formulation. Sorting and the application to cycle sums are explained above. The analytic projection and limits are outside this result.

Run python3 -I r30_slots.py against the [exact JSON](r30_slots.json). The [independent search](r30_slots.py) tries every distinct residual capacity at each insertion. Six sweeps check 49,117 multiset instances, plus three perturbation examples and all single deletions. The flags --red, --red-second and --red-slots respectively admit the first equality, admit the second equality and extend the small-slot regime to $g=k+4$. Each must fail. In particular, at $\rho=6$, $g=5$, $k=1$, four copies of $7/2$ and three of $5/2$ give a miss at $43/2$ strictly between $V=21$ and $U=22$.
