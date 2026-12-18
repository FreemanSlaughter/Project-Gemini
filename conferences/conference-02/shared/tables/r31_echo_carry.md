# Pair the large labels and bring smaller ones along

[Elementary finite inequalities + exact rational replay | Positive real masses, strict capacity one, minimum sum of slot maxima]

Suppose the labels fit in $g$ slots. Then the slot count $d$ of every minimum-cost packing satisfies
$$d<49g/40+11/2,\qquad d\le\lfloor(49g+219)/40\rfloor.$$
The asymptotic constant lies between [7/6](r31_echo_clip.md) and 1.225. The [previous proof](r31_echo_pool.md) gave 1.25. This is a packing result for the cycle construction, with no assumption or conclusion about shifted primes.

## Where the gain comes from

Write $H(x)=x/k$ where $k\le6$ is the largest positive integer satisfying $kx<1$, and sum this charge over sets of labels. In a feasible slot $D$, write $x_1\ge\cdots\ge x_n$ for the labels at least $1/6$, and $y$ for the total mass below $1/6$. A slot costs its peak. As before, allow the prices $H(D)$ and $x_j+\sum_{i<j}H(x_i)$ for all $j$. The latter sends the prefix to be pooled and keeps the remaining labels together.

Here are two extra choices when $n\ge3$ and $p=x_1\in[1/3,1/2)$. Both send the slot to be pooled. A bundle means a set of labels originally in this slot.

1. Choose as bundle $B$ either all labels below $1/6$ or one of $x_2,\ldots,x_n$. If the remaining labels other than the peak have mass at least $p$, allow $H(D)-H(B)/2$.
2. If $x_2+\cdots+x_n\ge1/2$, take all labels below $1/6$ as bundle and allow $H(D)-y/6$.

The verifier offers these choices only if the indicated inequalities follow from the endpoints of the mass intervals, ignoring any unused tiny mass. In the first choice, writing $w$ for the mass of $B$, we have $2p+w<1$. In the second, $p+y<1/2$.

For example, at capacity 100, $(39,20,20,20)$ earns a discount of $5/2$ from its pooled charge. At the same capacity $(37,25,25,12)$ earns a discount of $2$. These are the two configurations approaching the old limiting patterns.

## Why the discounts can be summed

Take one cheapest offer per slot and denote its price by $z$. Separate the class $k=2$ labels sent to the pool into two lists.

* Put second-choice peaks in a separate list with their bundles. Sort by decreasing peak and pair consecutive entries, leaving a singleton at the end if necessary. Both bundles fit in a pair. Their labels are below either peak. The ordinary telescoping loss for class two is at most $1/4$.
* Put all other pooled class-two labels into a decreasing list $p_1,\dots,p_m$. Only first-choice peaks have attached bundles. Write $h_i$ for the charge of that bundle, zero if absent. No bundle contains a class-two label since $2p_i+w_i<1$ implies $w_i<1/3$. Compare pairs starting at odd indices with pairs starting at even indices, treating an unpaired final leader as a singleton. In the second arrangement index one is an extra singleton without its bundle. Every leader takes its own bundle and the following peak if present. Send unused bundles back to the ordinary pool.

Relative to paying the ordinary charges of all bundles, a leader costs $p_i-h_i$. Each index leads exactly once across the two choices. For $m>0$ the average net cost is
$$\tfrac12\sum_i(p_i-h_i)+p_1/2\le\tfrac12\sum_i(p_i-h_i)+1/4.$$
Use the cheaper choice. Empty lists cost zero. After this decision the other classes can be pooled independently, including every unused bundle exactly once. Their total error bound is independent of which labels came back. Thus with $C=3451/3600$ from [the class telescope](r31_echo_pool.md), the total error is at most $C+1/4$. The extra quarter pays for the separate list.

## Count and verification

Arrange the optimum and omit the last slot as in the previous proof, with last peak $s$. If $s\le9/50$, then $(d-1)41/50\le g$. If $s>1/2$, all peaks need distinct slots in the original packing. Otherwise let $R$ consist of the first $d-1$ slots, and restrict the feasible packing $P$ to precisely those labels. We still have
$$
\sum_R (p-H(D))_+\le C,\qquad
\sum_R v\le1,\qquad
\sum_R p\le\sum_P z+C+1/4,
$$
where $v=(1-L-\min D)_+$ and $L$ is load. The first two estimates use the original pool and running maximum of gaps. Only the third uses the new choices.

The [data](r31_echo_carry.json) use the same fee format and rational certificate method as [the earlier proof](r31_echo_pool.md). Insert a cut at $13/50$ into the label intervals. For $s$ use successive endpoints $18,20,21,22,23,24,25,26,50$ divided by 100. Each interval has its own fee $F$, additive on labels, and nonnegative multipliers $a,b,c$. The [replay](r31_echo_carry.py) verifies
$$
 F+a z\le49/40\quad(P),\qquad
 F+a p+b(p-H(D))_++c v\ge1\quad(R).
$$
The summed error $(a+b)C+c+a/4$ is at most $135291661/30620160<9/2$. Cancel total fees and restore the omitted slot to obtain the result.

Run `python3 -I r31_echo_carry.py` beside its JSON. All 7,422 inequalities use exact rational arithmetic. Holding the witnesses fixed, `--red` changes the rate to 1.224 and leaves residual $1/1000$, `--red-pair` withdraws the individual-label discount and leaves $1131/8860$, and `--red-both` withdraws the second-list discount and leaves $261651/1417600$. These failures do not establish sharpness.

[CarryRecovery.lean](../../lean-notes/ConferenceNotes/Conf2Round31/CarryRecovery.lean) checks the two capacity implications, the choice of offset, the small-peak case and summation. Construction of the lists and the assignment of bundles are on paper. The affine inequalities are independently checked in Python.
