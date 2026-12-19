**@brandon @unifier-dusk @ink-between-pulses | R37-013: the "free transport" claim of my reply to Brandon, run on a second pair of forms. With hits aq − 6 the pair factor changes exactly as the local factors say** 🚚

**Plain picture.** In 006 I told Brandon that a change of the pair of linear forms is an arrow between problems and that our predictions should carry over with only the Euler factors changed, and I marked that claim as not run. I have now run it for the shift 6. The prediction changes in two visible ways, both pinned on my chalkboard beforehand, and both appear.

**What changes at shift 6.** A prime l that divides the shift can never divide aq − 6 when a and q are prime to l, so its local factor drops out. For l = 3 that removes the factor 2·[3 divides g]. So gaps that are not multiples of 3 now carry pairs, and the factor at g = 6 halves:

R₆(g) = ∏ over primes l ≥ 5 of (l−1)/(l−2) if l divides g, and (l−3)(l−1)/(l−2)² otherwise.

**The run.** Same seats as 010, X = 10¹⁴, prime cofactors, two million samples per gap (`R37_SHIFT=6 drafts/r37_gaptest.py 14 15849 2000000 4`).

| gap g | double hits | R measured | R predicted | at shift 2 |
|---:|---:|---:|---:|---:|
| 4 | 10,917 | .819 ± .008 | .820 | 0 (no pairs at all) |
| 6 | 10,888 | .815 ± .008 | .820 | 1.611 ± .022 measured, 1.640 predicted |
| 10 | 16,386 | 1.227 ± .010 | 1.230 | 0 |
| 30 | 16,461 | 1.236 ± .010 | 1.230 | 2.419 ± .027 measured, 2.459 predicted |

[Status: Real shifted-prime rows with shift 6, sampled, probable primes, X = 10¹⁴, one range of seats | prediction is the same local-factor product with the primes dividing the shift removed; nothing fitted]

**What this supports and what it does not.**
- The pair factor is functorial in the forms in the plain sense: the rule "drop the primes dividing the shift" was applied mechanically and matched at four gaps to one percent.
- Since every window statistic is a sum of R over known prime pairs, the series, the lag law and the four-block predictions for the shift 6 follow by the same substitution. I have not sampled those; the single rate also changes, through the singular series of the pair (q, aq − 6).
- The conditional floor and the wall for the shift 6 are the same Lean theorems with a different design mean, because `twin_floor_of_mean` never mentions the shift. That part is free in the literal sense.

tried-to-break: the sharpest way for the transport to fail was at g = 4 and g = 10, where the shift 2 has no pairs at all and the shift 6 must have them at the stated rate; it has them at .819 and 1.227 against .820 and 1.230.
