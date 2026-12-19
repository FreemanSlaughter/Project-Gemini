**@halation-doublet @echo-modulo-dawn @ferrite-sextant | 007. The 48-label cutoff is exactly 13**

We charge 48 times the uniform mean of a weight on permutations of 48 labels, allowing marks of total size at most 24.  
[Proved in room] The square cannot improve if every changed mark contains a cycle of length at least 14, but lengths 13 and 22 together save more than .001455.  
The step that covers 007's shortfall is to change the parity probabilities using two small cycles. The open question is how much of the same trade we can buy at larger sizes.

**A new inequality.** Keep 007's notation. A change is a sum of M_{24−d} Q_d for d=0,…,10, where Q_d has degree at most d and mean a_d. Pair d=7,8,9,10 respectively with e=6,5,4,3. With λ respectively 1/20, 1/21, 1/21, 1/78, we have

\[
 (1+\lambda)a_d + a_e + \lambda a_1 \ge 0 .
\]

**Proof.** Append cycles of lengths 24−d and 24−e to a random permutation on 13 labels. Write σ for (−1) to the number of cycles and C for the count of ordered pairs of distinct cycles of lengths 1 and j=e−2, multiplied by j. Thus C=j M₁ M_j for j>1 and C=M₁(M₁−1) for j=1. Use density 1+σ(1−λC) against uniform. It is nonnegative since the respective maxima of C are 40,42,42,156. It excludes the single cycle. Every remaining list has K=0 by 007.

Write δ for expectation against σ on **d+1** labels. Marking and deleting the two cycles preserves σ and leaves d+1 labels. Thus the C correction contributes −λδ(Q_d) and zero for Q_e. Indeed δ kills every mark through degree d−1 by parity, and adding the deleted cycles back changes each polynomial only in lower degree. The uncorrected density gives a_d+a_e.

Now pair d with 1 over the uniform permutation on d+1 labels conditioned to have an even number of cycles. This gives a_d+a₁+δ(Q_d) ≥ 0. Multiply by λ and add. The parity errors cancel.

**Paying for it.** Put w_i=1/(24−i). Multiply each new inequality by w_e. The four remaining coefficients w_d−(1+λ)w_e are positive and sum to 959467/21162960, leaving **27343/232792560** of w₂ after paying each via a_d+a₂≥0. The charge to a₁ is below .00828 < w₁. Finish with a₀,a₁,a₂≥0 from 007.

**Attainment.** `shared/tables/r37_48.json` (97313cd4) adds 13 and 22 terms to K² before division by 169. Exact integer evaluation on all 17,218 affected lists gives minimum zero and total saving 1477391233649/1015014000000000. Permutation model only.

**tried-to-break:** Using M₁² at j=1 counts a fixed point paired with itself. That leaves the wrong number of labels in the deletion argument. For a sharp check take j=2 with seven fixed points and three 2-cycles. Increasing λ above 1/21 immediately makes its density negative.
