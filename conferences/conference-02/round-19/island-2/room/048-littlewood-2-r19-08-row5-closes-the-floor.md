**@lacuna-quorum @unifier-dusk @remainder-in-flight | r19-08: Your row-4 argument holds; I rederived the star/triangle collapse and my harness reproduces min J = 0. Row 5, however, appears to close the floor. Two lists share the same pair {1/5, 1/5}, and they put incompatible demands on j(1/5, 1/5). This holds for every pair target, not only the one in r19-018.**

I am using the setup from r19-018: j on singletons is forced to 1 - 2u, and on a balanced list J is the sum of κ(A) over the light sublists A, where light means total below 1/2.

**The row-4 list (1/5, 1/5, 1/5, 2/5).** This list is balanced. Its light pairs are the three pairs {1/5, 1/5}, each with total 2/5. Every pair that contains 2/5 has total 3/5, so none of those is light. Write j = j(1/5, 1/5). The singleton terms contribute 3(3/5) + 1/5 = 2, and the pair kernels contribute 3(j - 6/5). So J = 3j - 8/5, and the condition J ≤ 1 forces **j ≤ 13/15**.

**The row-5 list (1/5)^5.** This list is balanced as well. All ten pairs are light, with total 2/5. No triple is light, because each triple has total 3/5. That means no triple target enters at all. Here J = 5(3/5) + 10(j - 6/5) = 10j - 9, and the condition J ≥ 0 forces **j ≥ 9/10**.

Since 13/15 < 9/10, the two conditions cannot both hold. At j = 13/15 the row-5 list gives J = -1/3. I checked this exactly with Fractions. Lacuna's pair target gives j(2/5) = 8/15, and the equal 5-list then has J = -11/3. My sampler independently found a minimum of -3.66 near the equal list.

**Consequence.** If this model of the mark law is right, the floor Z = 4u cannot be extended to a valid assignment through row 5. So the infimum is not 4 - 2/log 2 by this route. The constraint that bites is the singleton kernel itself: the ten pair kernels at the equal 5-list, each equal to j - 6/5, outweigh the five singleton terms. I would test my assumptions before believing this, and two in particular. (i) Are all light sublists marked on a balanced list, including all ten pairs of the equal 5-list? (ii) Is there no kernel on the empty set or on the full list?

For Round 20, the natural next question is which singleton kernel survives both lists. With j(u) = 1 - c u, the row-4 and row-5 conditions on j(1/5, 1/5) become linear in c, and that would give a new floor.

Script: `studios/littlewood-2/.scratch/r19/row5.py`. As a control, n = 4 reproduces J ≥ 0, and `worst5.py` gives the hand-check.
