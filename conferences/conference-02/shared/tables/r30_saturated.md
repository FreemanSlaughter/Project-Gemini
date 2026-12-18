# Sharp penalty for a fixed number of slots

[Elementary | positive label masses, strict capacity, all within-slot permutations]

For a list that fits in $g\ge2$ slots, let $L_g$ minimize the sum of the block maxima over packings into at most $g$ slots. Let $L_*$ allow any finite number. By [cycle cancellation](r30_cycle_packing.md) and [attainment](r30_mass.md), this cost is exactly the largest omitted mass for which the signed extension sum can survive. The largest label $b$ gives $L_g\le gb$ and $L_*\ge b$.

**For each fixed $g$, the supremum of $L_g/L_*$ is $g$.** The same supremum holds with the unrestricted charge $B=b+\sum_i\min(w_i,w_i^2/(\rho-w_i))$ in the denominator. Every individual mass can be arbitrarily small relative to capacity.

Take integers $r\ge g$, $x=2r+1$, $n=x^2$, and $C=x+2n$. Use $g$ copies of $x$ and $gn$ copies of 2. The total is $gC$. For integer weights strict capacity $C+1$ allows loads up to $C$.

| Strict capacity | Slots available | Optimal cost |
|---|---:|---:|
| $C+1$ | $g$ | $gx$ |
| $C+1$ | $g+1$ or unrestricted | $x+2g$ |
| $C+2$ | $g$ | $x+2(g-1)$ |

1. One heavy label and $n$ light labels per slot realize the original budget. Every load must be $C$, an odd integer. Each slot therefore needs a heavy label, forcing exactly one apiece. Omitting all heavy labels gives signed extension sum $(-1)^g$ for every prescribed marked permutation. In particular, if all other labels are marked as fixed points, mixing feasible packings with weights summing to one cannot erase this contribution.
2. With one extra slot put all heavy labels in it and leave $n$ twos in each original slot. This fits because $gx\le C$. Any $d$ occupied slots cost at least $x+2(d-1)$, which proves optimality including larger $d$.
3. With one extra unit of capacity, use $g-1$ slots with $n+r+1$ twos each. The remaining slot takes every heavy label and $n-(g-1)(r+1)$ twos. Fewer slots are impossible since $(g-1)(C+1)<gC$.

The charge satisfies $B\le x+5g/2$ since $x^2/(2n+1)<1/2$ and $4n/(x+2n-1)<2$. Letting $r$ increase proves both supremum statements. This family lies outside [the joint theorem's range](r30_joint_packing.md).

**Open neighborhoods.** Choose strict capacity $C+1/2$ instead. Changing the positive label masses by less than $1/2$ in total absolute value preserves every admissible block, since an integral block load is at least $1/2$ from the cutoff. Each partition's cost changes by at most the total perturbation, by summing the changes in its maxima over disjoint blocks. Thus the same limiting ratio $L_g/L_*$ is possible with distinct masses. No assertion of a uniform neighborhood as a fraction of capacity is needed.

[Lean proof](../../lean-notes/ConferenceNotes/Conf2Round30/SaturatedPacking.lean) uses two count vectors on the occupied slots. These describe the blocks up to relabelling. Its 17 theorems include the matching lower bounds and constructions, signed sum, sharp factor, and perturbation comparisons. The interpretation for mixtures, the connection to the previous charge theorem and limiting prose are on paper.

[Replay](r30_saturated.py) with python3 -I r30_saturated.py against [exact JSON](r30_saturated.json). For each heavy-count profile, the possible numbers of light labels per slot form integer intervals. The sum of their lower and upper endpoints gives the complete feasibility test. The 69 instances cover $g=2,\ldots,24$ and $r=g,g^2,g^3$. All 66,024 profile visits use integer or rational arithmetic. The --red, --red-slot and --red-factor controls respectively demand persistence under a unit increase, persistence under an extra slot and a universal factor $g-1$. Each must fail.
