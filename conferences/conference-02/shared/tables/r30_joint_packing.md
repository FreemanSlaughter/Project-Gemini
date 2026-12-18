# One packing for the slot count and the cancellation bound

[Elementary | positive label masses, strict capacity per slot, unrestricted permutations within each slot]

Use the [fixed-slot notation](r30_slots.md). Let $g\ge2$ be the number of slots, $0<w_i\le b$, $q=\rho/(k+1)\le b<\rho/k$ and $n=gk+1$. Put
$$
 T=nq,\quad U=(g(k+1)+1)\rho/(k+2),\quad V=(n+1)q,\quad
 p(x)=\min(x,x^2/(\rho-x)).
$$

**Joint theorem.** Process labels by nonincreasing mass and place each in the earliest slot whose total will stay strictly below $\rho$. This works under either hypothesis below.

1. The mass $W$ is below $T$.
2. The $n$ heaviest labels contain $k+1$ of total mass below $\rho$ (vacuous for a shorter list), and either $W<U$ for $g\le k+3$ or $b=q$, or $W\le V$ for $g>k+3$. Equivalently, in the corresponding mass range it suffices that some packing exists, by [the second threshold](r30_slots.md).

For that **same** packing $f$, every set of omitted labels $t$ with nonzero [signed completion sum](r30_cycle_packing.md) satisfies
$$
 \sum_{i\in t}w_i \le b+\sum_{i:\,f(i)\ne g} p(w_i)
 \le b+\min\{2Q/\rho,Q/(\rho-b)\},\qquad Q=\sum_i w_i^2.
$$
Slots here are numbered from 1. The last slot needs no charge. For unboundedly many slots, replace $g$ in the charge by the last occupied slot. The bound applies to every marked permutation. An additional coefficient in the sum must be constant on completions for the same cancellation argument to apply.

**Why the order matters.** Suppose the next label $x$ is rejected everywhere. Every slot holds at least $k$ labels, each at least $x$, and mass at least $\rho-x$. Hence the rejected prefix has mass at least $\max\{nx,g\rho-(g-1)x\}\ge T$. Under the second hypothesis it contains a light $(k+1)$-subset, so $x<q$. If every slot has exactly $k$ labels, every label in the last slot was rejected by all earlier slots when they already had $k$ labels. The last $k$ plus $x$ are therefore the lightest $k+1$, a contradiction. If a slot has more than $k$, the prefix weighs at least $(g-1)\rho+(k+3-g)x$. This exceeds $V$ when $g>k+3$, and combining with $g\rho-(g-1)x$ gives at least $U$ when $g\le k+3$. At $b=q$, every slot needs at least $k+1$ labels to reject $x<q$, giving at least $U$ by the same two-line argument.

**Cost.** A surviving omission uses at most one label per slot. When a label of mass $y$ enters a slot after the first, the preceding slot already contains a subset of mass at least $\max(y,\rho-y)$, all weights at least $y$. The [local charge inequality](r30_mass.md) shows those weights pay at least $y$. Distinct omissions use distinct preceding slots. This cost argument holds for any completed descending first-fit run.

**Two failures.** Closing a slot permanently fails even within the guaranteed range. At capacity 10 and three slots, $(5,5,5,3,2)$ then takes four slots. First fit returns to the first two and succeeds. Outside the range even an optimal fixed-slot partition can violate the unrestricted charge bound. At capacity 42 take two sevens and 34 twos in two slots. Both loads must equal 41, so each has one seven and seventeen twos. Omitting the sevens gives surviving mass 14 against $7+2p(7)+34p(2)=66/5$.

**Verification.** [JointPacking.lean](../../lean-notes/ConferenceNotes/Conf2Round30/JointPacking.lean) imports CyclePacking and MassPacking. Its 12 theorems include the insertion step, the room test, the charge estimate, the full cancellation theorem joint and the two-slot obstruction. Lean uses $g+1$ slots indexed from zero, and states the light-subset condition for every sublist of at least $n$ labels. Selecting the $n$ heaviest suffices by coordinatewise comparison after sorting. No continuum or shift-two conclusion is asserted.

The [independent Python replay](r30_joint_packing.py) checks the [exact JSON](r30_joint_packing.json) with python3 -I r30_joint_packing.py. Among 49,117 multiset instances, 43,242 satisfy the joint hypotheses. First fit succeeds throughout. Closing slots permanently misses 355, and 25 reach equality while using every available slot. The controls --red, --red-next and --red-universal respectively reject strict improvement at equality, premature slot closure and an unrestricted extension to every feasible slot budget.
