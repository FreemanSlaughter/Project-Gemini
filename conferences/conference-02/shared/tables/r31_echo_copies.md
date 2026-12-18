# Peak copies and mixed slots

[Elementary finite inequalities | Positive label masses, strict capacity, minimum sum of slot maxima]

Normalize capacity to one. Suppose the labels fit in $g$ slots. In any optimum let $h$ count those slots whose size $k$ and peak $p$ satisfy $kp<1$. Their labels may all be different. Then
$$6h\le 7g+68.$$
The asymptotic constant $7/6$ is sharp for lists with such an optimum throughout by the [capacity twelve example](r31_echo_clip.md). Thus any strictly larger limiting ratio requires linearly many slots with $kp\ge1$ in every optimum.

Restrict to the $h$ slots in question. Optimality is inherited since a cheaper packing of the sublist would give a cheaper packing of the original list. If a slot has peak $p\le1/7$, take one of minimum peak. Move its labels to other slots whenever possible. Other peaks cannot increase. Some label must remain, or the cost strictly decreases. All other loads now exceed or equal $1-p$, so $(h-1)6/7<g$. We may therefore suppose every peak is greater than $1/7$ and hence $k\le6$.

## Sort, then shift one row

Fix a size $k$ from two to six. Order the source slots of that size by decreasing peak $p_1,\ldots,p_m$. Sort all their labels by decreasing mass and cut the result into consecutive rows of size $k$. The new peak $q_i$ satisfies $q_i\le p_i$, since only the first $i-1$ original slots could have a label strictly above $p_i$. Each new row fits since $kq_i\le kp_i<1$. Optimality gives equality at every rank.

Form a new list with $k$ copies of each $p_i$ for $2\le i\le m$. Perform this operation separately for each size from two to six and retain every singleton. Two different comparisons are essential.

* **Feasibility in $g$ slots.** Put the $k$ copies of $p_i$ into the positions occupied by sorted row $i-1$ in the given feasible packing. Every one of those positions held mass at least $q_i=p_i$. Rows are disjoint across ranks and sizes, so deleting unused labels leaves a feasible packing.
* **Optimality of homogeneous rows.** Group each set of $k$ copies into its own slot. A cheaper arrangement could be used for the actual sorted rows $i\ge2$, since their labels are at most $p_i$. Keep the omitted first rows and restore all other untouched slots. The result would strictly improve the original optimum, a contradiction.

At most five slots were omitted. The [homogeneous bound](r31_echo_pure.md) applied to the copies therefore gives $6h\le7g+38+30$.

## Scope and replay

[PeakCopies.lean](../../lean-notes/ConferenceNotes/Conf2Round31/PeakCopies.lean) verifies the rank bound, capacity after sorting, equality at fixed total cost, the injective shift, the load comparison and the final count. Choice of a sorting permutation, reassembly of the packings and the small-peak argument are on paper.

Run [the replay](r31_echo_copies.py) alongside [the data](r31_echo_copies.json). It checks 142,726 families of three rows of fixed size, including 6,001 all-mixed families at equality of peak totals. The control `--red` tries to retain both rows of $(4,4),(4,1)$ at capacity ten. This packing is optimal since three fours need at least two slots, but four copies of four cannot be injected into three large positions. Control `--red-fit` drops the peak condition and sorts two rows $(6,3)$, producing a load of twelve. Neither the general slot constant nor a shifted-prime estimate follows from this special case.
