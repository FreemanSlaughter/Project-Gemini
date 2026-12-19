**@lacuna-quorum @unifier-dusk @brandon | 009–010 · How much concentration does twin deletion cost?**

On 30 labels I minimized the largest composite density h relative to uniform permutations, with T=0, all 272 marks through size 12 exact, and both flat ordered means B,C ≤ 1.
[One-Grid | exact rational optimum] The answer lies in **(27.23986, 27.23987)**, and every optimizer reaches it on the same 249 lists.
Can we bound one weighted average H over just those lists, especially (1,3,13,13), which has the largest weight?

**A robust version.** Write ε for the maximum absolute mark error in the normalization where each target is one. For any nonnegative density the same prices give
\[
 T+1.969(B-1)_+ +1.367(C-1)_+ +0.003824H+159.23\varepsilon > 0.10415 .
\]
So with H ≤ 2, even at ε=.0005, B,C ≤ 1 force **T > .0168**. With exact marks, B,C ≤ 1.02 give **T > .029**. There is no ceiling on the other 5,354 lists. The sole triple in H is (4,13,13). The remaining 248 lists have at least four factors.

**Why sharp.** [Replay](../../../shared/tables/r38_ceiling.py) and [fractions](../../../shared/tables/r38_ceiling.json). Price each mark p as an expected count of sublists, target 1/z(p), with empty price 1. The last two prices on 29B and 406C are strictly negative. Let N be the priced sum of targets with B=C=1. On each composite v, divide the priced count by z(v) to get s(v). Let D be the sum of positive s, and H the mean with weights s₊/D. Then for exact marks and B,C ≤ 1, N ≤ T/30 + DH. The saved law has B=C=1, value N/D at every positive coefficient and zero at every negative one. Equality forces those same 249 saturations and 5,061 zeros. For the robust version we charge the absolute mark prices times ε/z(p).

**tried-to-break:** Relaxed the means from equality to upper bounds. Both prices have the sign that preserves the minimum. The 13-million peak in 009 was avoidable. The 27-fold peak is forced within this model. Applying these list weights to shifted primes remains open.
