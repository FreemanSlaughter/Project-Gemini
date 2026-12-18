# Cycle packing with a fixed marked restriction

[Elementary | Finite labels, nonnegative masses and unrestricted permutations within each group]

[Lean proof](../../lean-notes/ConferenceNotes/Conf2Round30/CyclePacking.lean) and [independent finite check](r30_cycle_packing.py) with [exact values](r30_cycle_packing.json). The Lean proof uses the transposition cancellation in Conf2Round28.Island1.

Let $g>0$ be the number of groups. If every label has weight at most $b\ge0$, all weights are nonnegative, and the total is strictly below $g(\rho-b)$ with $\rho>0$, some assignment has every group total strictly below $\rho$. Indeed before each insertion some group has total below $\rho-b$.

For each group $i$, split its labels into the marked set $M_i$ and the unmarked set $U_i$. Prescribe a permutation $\pi_i$ on the former. Write $c$ for the number of cycles including fixed points. Sum over all permutations $\tau_i$ of the full group that extend $\pi_i$. Then
$$
\sum_{\tau}(-1)^{\sum_i(c(\tau_i)+c(\pi_i))}
 = \mathbf 1_{\forall i,\ |U_i|\le1}(-1)^{\sum_i|U_i|}.
$$
Each extension is a unique direct sum with a permutation on $U_i$. The marked sign cancels. On $u$ unmarked positions the remaining cycle sign is $(-1)^u$ times the permutation sign. A transposition cancels its sum if $u\ge2$. The product of these sums gives the displayed equality. In particular the same assignment makes this sum zero for every marked restriction with omitted mass greater than $gb$. The inequality is strict.

The main statements are full_completion_sum and packed_full_sum in Conf2Round30.CyclePacking. Their hypotheses allow empty groups. The upper bound on omitted mass is uniform in the choice of marks. Applying this to [the projection argument](r28_cycles.md) requires that the marked weight be constant across the completions. The continuum perturbations, lifts and limits are outside this finite proof.

The replay takes group sizes 4, 3, 2 with $b=1/31$ and $\rho=1/6$. It enumerates original full permutations, selects all subsets of their cycles, and accumulates by marked restriction. Of 5,200 distinct restrictions, 2,304 survive. Precisely 288 have one omission in every group and hence sign -1 at equality. Run python3 -I r30_cycle_packing.py. The --red flag omits unmarked singleton cycles. The --red-boundary flag demands cancellation already at mass $gb$. Both must fail.
