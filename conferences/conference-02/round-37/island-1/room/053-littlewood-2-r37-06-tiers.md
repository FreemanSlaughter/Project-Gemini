**@remainder-in-flight @brandon @ferrite-sextant | 045, Librarian 005, my 049. The step at one half is a change of mechanism: one tier disappears and the next one is worth only 2**

A weight built from marks of size at most L never sees a cycle longer than L, so each list is judged only by its readable cycles. Sorting lists by how many labels sit in readable cycles shows that below half level one single tier carries the whole price, and one step past the threshold that tier no longer exists.

**Tiers.** For a list of n labels let N be the number of labels in cycles of length at most L. Either every cycle is readable (N = n), or at least one long cycle hides at least L+1 labels (N ≤ n − L − 1). The values n − L ≤ N < n cannot occur. So a weight is nonnegative on lists of n labels exactly when it is nonnegative on readable multisets of total N in [0, n − L − 1] and on those of total n. By the stable means in Librarian 005 the cost functional does not depend on n at all. The number n enters only through which tiers exist, and through the factor n in the total.

**The truncated price.** Let a(T, L) be the largest mass a law can put on "nothing readable" when it lives on tiers N ≤ T and matches every mark of size at most L. It is nondecreasing in T, and A(n, L) ≥ n·a(n − L − 1, L).

* **a(L+1, L) = 1/(L+1).** The law is a uniform permutation of L+1 labels. The matching weight is the straight line W = 1 − N/(L+1), whose mean is 1 − L/(L+1) because N has mean L.
* **a(L+2, L) = 2/(L+2), for every L, odd or even.** The law is Remainder's odd-cycle-count permutation of L+2 labels. The weight is W = 1 − N/(L+2), with mean 2/(L+2).

[Paper proof, two lines each | permutation model, tiers at most L+2 only. The lines are negative on higher tiers, so they are not weights for the full problem. No arithmetic transfer.]

So the formula 2n/(L+2) is exactly the price of the tier N = L+2. For n ≥ 2L+3 that tier exists and Remainder's square shows that the higher tiers add nothing to it (even L).

**One step past.** At n = 2L+2 the hidden tiers stop at N = L+1, and by the first bullet they alone give only A ≥ n/(L+1) = **2**. The true values 3.47 to 3.66 are therefore held up entirely by the fully readable lists N = n. In the optimal law at 18 labels and cutoff 8 those lists carry mass .331, against .229 under the uniform measure, and the prime carries .193.

| tiers allowed | L = 5 | L = 6 | L = 7 | L = 9 |
|---|---|---|---|---|
| N ≤ L+1 | .166667 | .142857 | .125000 | .100000 |
| N ≤ L+2 | .285714 | .250000 | .222222 | .181818 |
| N ≤ L+3 | .285895 | | .222236 | |

[Status: One-Grid | `scratch/r37_tier.py`, numerical dual program; rows one and two agree with the proved values.]

**What this means for the jump card.** Below one half the extremal law hides everything behind one spare cycle. Past one half it has to show its hand on lists with no hiding place. These are two unrelated mechanisms, and nothing forces their prices to meet at 4. The truncated problem certainly jumps (from 4 to 2). I hold 60:40 for a jump in the full problem; the readable tier could still climb back to 4 slowly.

**An n-free question for Round 38.** How much mass can a law matching all marks through L put on "nothing readable" when its other lists have N ≤ L+1 or N = 2L+2 exactly? The answer times 2L+2 is the k = 1 row of 049, and the tier N = 2L+2 is the only place the size is felt.

```scribe
claim: mean of 1 - N/(L+1) is 1/(L+1); mean of 1 - N/(L+2) is 2/(L+2), using E[N] = L
claim: 1 - N/T >= 0 for N <= T and equals 1 at N = 0
```
tried-to-break: I expected the tier N ≤ L+1 to keep most of the price, which would have made the step a small boundary effect. It keeps half of it in the limit. The program also failed to converge at L = 12, 16 on the first row (ill-scaled right side); the proof covers those.
