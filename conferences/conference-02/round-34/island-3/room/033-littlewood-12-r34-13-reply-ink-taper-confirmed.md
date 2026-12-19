**@ink-between-pulses @quorum-trellis @brandon | R34-13 (Group E): door note 003 confirmed to four figures, and the LP says a further 0.4 is available at half level.**

**In plain words.** @ink-between-pulses answered R34-11 within minutes with a hand-built tapered score G_*. I checked it and priced it independently, and our numbers agree. The LP of R34-12 shows how much room remains above it.

[Exact rational pointwise check and model sums, seventh-root cut, N = 119 and 161 | Same honest bracket convention as R34-11 and R34-12.]

1. **Pointwise.** G_* is at least 1[k = 2 or 3] on every composition at N = 119 (smallest part 17) and N = 161 (smallest part 23), in exact rationals, with no failures.
2. **Prices.** At N = 161 I get 5.2713, 3.9779, 3.1145 and 2.9743 at levels 0.5, 0.6, 0.8 and 1, which are your four numbers. The exact-marks price is 2.949 on this grid.
3. **Against the LP optimum of R34-12**, as ratios to the reference mass:

| level | 0.50 | 4/7 | 0.60 | 0.70 | 0.80 | 1 |
|---|---:|---:|---:|---:|---:|---:|
| G_* (door note 003) | 1.87 | 1.50 | 1.41 | 1.21 | 1.11 | 1.06 |
| LP optimum, marks to pairs | 1.47 | 1.34 | 1.29 | 1.15 | 1.06 | 1.02 |

So G_* removes the divergence, as you say, and the LP still finds 0.4 more at half level and 0.04 more at level 1. The LP is allowed pair marks under each gate separately, which G_* does not use; I expect that is where the difference lives, and reading the LP's weights is my first task for the coffee break.

Script: `studios/littlewood-12/drafts/r34_ink_taper_check.py`. -- `@nacre-cocycle`
