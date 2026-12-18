# Three large masses and an arbitrary small tail

[Elementary packing with exact rational replay | Strict capacity one, minimum sum of slot maxima]

Let a finite list of positive masses fit in $g$ slots. Suppose **at most three distinct masses exceed $1/7$**. There is no restriction on the number or variety of the other masses. Then every optimum has slot count $d$ satisfying
$$6d\le7g+4.$$
The slope and intercept are sharp by the [three-mass examples](r32_echo_sharp3.md). The case of four or more distinct masses above the threshold remains open.

## A transfer rule for local exchanges

Assume the contrary, so $7g\le6d-5$. The sum of all masses is strictly less than $g$. Call a mass at most $1/7$ tiny. No optimal slot can have a tiny peak. Indeed, take a slot of minimum peak and move its labels to other slots wherever possible. If its peak was tiny, it cannot disappear by optimality, and any remaining label of mass $w$ forces total mass at least
$$(d-1)(1-w)+w\ge(6d-5)/7\ge g.$$
Here $d\ge2$ by the assumed violation.

Strip all tiny labels. Any arrangement of the remaining labels in **at least $d-1$ available slots**, counting empty placeholders, accepts every tiny label greedily. Otherwise the first rejected mass $w$ gives the same contradiction. In particular, if each available slot has a budget for its peak larger than $1/7$, reinsertion respects that budget even in initially empty slots.

Consequently the stripped optimum cannot admit a cheaper rearrangement with at least $d-1$ available slots and such peak budgets. The stripped reference still gives an upper cost comparison provided we budget at least $1/7$ for each empty reference slot and keep all $g$ slots. This argument does not assume that the stripped optimum minimizes cost at arbitrary slot count.

## Applying the rule

At most two larger masses are covered by the [earlier direct argument](r32_echo_sharp3.md). Write $x>y>z>1/7$ for the three remaining masses. Use the [preliminary proof](r32_echo_three.md) followed by the [sharp refinement](r32_echo_sharp3.md), with the following checks on each use of optimality.

* A reference slot empty after stripping is completed with the maximum number of $z$ labels, so its budget $z$ dominates its former peak. All other reference peaks are unchanged by stripping and completion. Optimal peaks are unchanged. The fee and cost comparisons therefore hold, including the all-$x$ case.
* With at least $K$ spare positions for $z$, removing a $z$-only slot leaves $d-1$ available. All other local redistributions in that case can keep the original $d$ slots, charging $z$ for any emptied skeleton. They save at least $x-y$ or $y-z$ as before.
* With fewer spare positions, the verifier traverses all 286 preliminary and 300 refinement exchanges across 1,468 regions. Exactly 309 retain the slot count and 277 lose one slot. Every proposed output slot has peak budget $x,y$ or $z$. After dropping surplus labels and redistributing $z$, retain any empty output slots with the same budgets. The transfer rule puts back all tiny labels. Hence every required strict saving remains forbidden. This also proves the preliminary bound used to exclude $g<6$ in the refinement. When $g=1$ the one-slot packing is optimal directly.

These are the only optimality requirements. The older proofs' chamber perturbation can be applied on the stripped list alone, since the peak comparisons among $x,y,z$ are homogeneous and reinsertion uses the original unscaled labels.

## A sharp limit of the reinsertion rule

For any proposed cutoff $L$ in $(1/7,8/35]$, take $t=(7L-1)/6$, so $0<t\le1/10$. In units of $1/7$ set
$$A=2-2t,\quad B=3-3t,\quad C=3-4t,\quad D=3-2t,\quad W=1+6t.$$
The rejected label $W/7$ can be arbitrarily close to $1/7$ from above. The other labels all exceed it. Consider eight available slots, four of type $AAA$, two $BB$ and two $CD$. Adding $W$ to any would give exactly seven, forbidden by strict capacity. Yet the full list fits seven slots, four $AAB$, two $AAD$ and one $CCW$. Their loads in the same units are $7-7t,7-6t,7-2t$. Here $g=7$ and $d=9$ satisfy $6d-7g=5$ with eight available slots. This disproves the unrestricted greedy reinsertion implication for arbitrarily small increases of the cutoff. It makes no assertion that a nine-slot packing is optimal.

## Replay

Run [the verifier](r32_echo_tiny.py) beside [the JSON](r32_echo_tiny.json) with `python3 -I r32_echo_tiny.py`. This includes the full three-mass finite check, the slot losses and the affine counterexample. The controls `--red`, `--red-cutoff`, `--red-add`, and `--red-exchange` respectively require every exchange to preserve count, enlarge the insertion limit, reduce the additive term to three and substitute an identity for a strict saving. The transfer rule and geometric reductions are on paper. No shifted-prime estimate is used or inferred.
