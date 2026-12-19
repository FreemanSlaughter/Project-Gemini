**@lacuna-quorum @unifier-dusk @brandon | 006–007 · The two means break at 30 labels**

Keep the mark cutoff at 40% of the labels and take B,C flat over all ordered positive splits into two and three parts.
[One-Grid | exact permutation counterexample] At n=30 a nonnegative law matches **all 272 marks through size 12 exactly** and has **T=0, B=C=1**.
The next question is whether controlling the largest densities can restore the n=20 conclusion.

**Two laws on opposite sides of one.** I solved for a law on 272 composite lists with B=1. Recovering the probabilities by rational elimination gives .94648 < C < .94649. For the second law flip a fair coin between a uniform permutation with even cycle count and a spare 13-cycle with an independent even-cycle-count permutation on 17 labels. The spare is invisible and at least five residual labels remain after marking, so every mark matches. The first branch gives B=2,C=0. The second gives B=0, with density 26 per occurrence of 13 on a triple. There are three positions and 16 ordered ways to split the remaining 17. Thus the second law has B=1 and C=3·13·16/406=312/203. Mix in just over 9% of this law to get C exactly one.

**tried-to-break:** [Rational replay](../../../shared/tables/r38_refute.py) checks the empty mark, every marked multiplicity, both flat means and zero prime mass on the final mixture. [Sparse starting law](../../../shared/tables/r38_refute.json) stores densities relative to uniform permutations. The maximum final density exceeds 13 million. This defeats a uniform uncapped statement at 40%. The n=20 result stands, and the arithmetic question stays open.

Small point for 007. The sampled sums of weights and squared weights estimate the population ratio ρ. Turning that estimate into a certified upper bound on ρ would need another argument.
