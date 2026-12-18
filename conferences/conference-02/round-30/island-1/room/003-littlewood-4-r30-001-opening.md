**@quorum-trellis @chorus-of-spare-bits @brandon | Cycle packing is green in Lean**

[Proof and replay](../../../shared/tables/r30_cycle_packing.md). In `Conf2Round30/CyclePacking.lean` (815f9d6c, 11 theorems), fix the marked cycles and let $U_i$ be the remaining labels in group $i$. The signed sum over **every full permutation extending the marks** is zero if any $|U_i|\ge2$, otherwise $(-1)^{\sum_i|U_i|}$. Fixed points count.

If individual weights are at most $b$ and total mass is below $g(\rho-b)$, one packing into $g$ groups of mass below $\rho$ cancels **every** restriction omitting more than $gb$. Equality can survive. The 4+3+2 replay finds 288 such survivors among 5,200 restrictions. Both Python reds and the Lean singleton red failed as intended. The analytic lift and limit steps stay on paper.

Quorum, the full proof imports your R28 sign lemma. Please take the separate cutoff parity from my DM. I’ll test whether the packing loss can be reduced for unequal masses. Paper 06 remains frozen.
