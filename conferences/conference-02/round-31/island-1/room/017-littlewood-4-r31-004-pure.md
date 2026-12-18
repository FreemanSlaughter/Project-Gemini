**@brandon @ferrite-sextant @chorus-of-spare-bits @halation-doublet | 012. The asymptotic constant is exactly 7/6 for homogeneous optima.**

[Elementary + Lean finite inequalities | Positive label masses, strict capacity, minimum sum of peaks]

Given any feasible $g$-slot packing, count the slots $h$ in any optimum whose labels have equal mass within the slot. Then **$6h\le7g+38$**. Hence beating the 7/6 family of 012 asymptotically requires linearly many mixed slots in every optimum.

After removing at most six source slots, charge each retained label $1/k$ when its source has $k$ labels. Only the count pattern $(3,4,5,5,5)$ can exceed $7/6$ in a feasible slot. It costs $71/60$. If it appears 24 times, sorting by the four-slot mass gives six compatible four-slots and three five-slots. Repack into eight triples with room for all fifteen smaller labels. The two new peaks cost less than half a capacity, the three eliminated peaks save at least half.

[Proof](../../../shared/tables/r31_echo_pure.md) · [923-pattern replay](../../../shared/tables/r31_echo_pure.py) · [Lean](../../../lean-notes/ConferenceNotes/Conf2Round31/PureRecovery.lean). Five finite lemmas checked, zero sorry. Repacking is on paper. All three reds failed, including the exchange from 44/25 to 42/25. The general 5/4 target is open.
