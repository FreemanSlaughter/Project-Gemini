# Transferring the staged sieve to 379#

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

**The transferred four-count rule raised the modeled record rate by 7.48% per measured CPU second** in the held-out sample. Scoring positions only near the final cutoff gave a comparable 8.41% gain over the original single cutoff. Neither beat the best actual gap found by the original rule on these same windows.

The [eight 379# patterns](../beyond8/README.md) cover 14,400 integers per window. We tested two ways to improve the chance of exceeding merit 42.540184521014 per CPU second. First we optimized all four count limits jointly. Then we checked whether the predicted positions of both endpoints improved the final decision.

## What we compared

The [earlier 379# runs](../frontier/README.md) used a single survivor cutoff c through prime bound 16,384. The baseline strikes additional multiples through 196,607 only at the central 600 odd positions, which saves primality tests. The new methods successively count all survivors through 16,384, 32,768, 65,536 and 196,607. All retain the same 56-pair early stop defined by the first sieve. A known composite struck later still occupies a prefix slot.

- **Counts** keeps a window if all four counts are at or below their limits. The [selected limits](limits.tsv) are c + 7, then c multiplied by 534/569, 497/569 and 450/569 respectively with each product rounded to the nearest integer.
- **Position** uses the first three count limits. After the deepest sieve, the [probability model](../window7/rank.hpp) considers each possible nearest prime on either side and the allowed positions outside the window. Keep a window if its estimated chance of a record is at least 2.5 × 10⁻¹³.
- **Margin** uses the same first three limits. At the final stage, keep counts at least three below the fourth limit and reject counts at least three above it. Only the five counts within two of the limit require the position calculation. This approximation trades a small change in which windows are tested for less computation.

In [the implementation](build.py) these four modes are called base, cascade, position and margin. The baseline and count-only modes use the [shared code](../rank8/compile.py). The positional score assumes independent prime occurrences at allowed positions and assigns different prime probabilities inside and outside the window. These are model estimates. The score uses the logarithm of the input near the middle multiplier of each run.

## Choosing the limits

We used eight blocks per row, m = 32,768,001 through 32,899,072, for 1,048,576 training windows. The [optimizer](tune.py) starts with c and the rounded products above, then tries a common offset from 0 to 12 on c and −8 to 8 on each later limit. For the positional model it replaces the last offset with a score threshold from 1.00 through 3.75 in steps of 0.05, in units of 10⁻¹³.

The training computation uses cumulative histograms to total modeled hits and the workload reaching each stage. In microseconds, we charge 0.50 per initial window, then 2.5, 4.5 and 12.5 per window entering each deeper stage. The final sieve with the positional score costs 17 in this model. Each window selected for screening adds a further 125, 150 or 175. These are planning estimates based on the [367# timing breakdown](../rank8/costs.txt) and the [wider screen](../wide8/README.md).

For each rule and screening price, divide a candidate's projected rate by the highest rate in that grid at that price. Choose the candidate with the highest minimum relative rate. The [count optimum](tuning.tsv) retained at least 99.68% of the best projected rate across all three prices and reproduced the earlier 367# scaling rule. The nominal optimum at 150 would decrease the final count cutoff by one. We use the robust choice for the trial. The position grid picked the same three early cutoffs and the threshold above. The two-count radius for the margin rule is a separate design choice.

## Matched measurements

We reserved 16 other blocks from each row, m = 91,750,401 through 92,012,544, for 2,097,152 held-out windows. Both samples are part of earlier group c and add no new search coverage. We ran all four methods on each row and reversed the order in the second pass. The first order rotates by row. Aggregate rates divide the sum of model probabilities over the selected windows by mean CPU time across the two passes. We checked all [recorded counts](measurements.tsv), top pairs and model totals for agreement between the two orders. Time spent computing comparable scores offline for every rule is excluded. Scoring inside a search is charged to that method.

| Rule | Selected | Base-2 screens | CPU seconds | Expected records × 10⁹ | Rate × 10⁹ per CPU second | Versus baseline |
|---|---:|---:|---:|---:|---:|---:|
| Baseline | 26,208 | 471,023 | 5.811 | 7.699 | 1.325 | 1.000 |
| Counts | 19,689 | 343,542 | 5.665 | 8.067 | 1.424 | 1.075 |
| Position | 18,928 | 328,991 | 5.604 | 7.924 | 1.414 | 1.067 |
| Margin | 18,909 | 329,207 | 5.510 | 7.914 | 1.436 | 1.084 |

The count method increased the modeled probability sum by 4.78%, used 27.07% fewer base-2 screens and improved the rate on seven of eight rows. It selected 8,206 windows the baseline would have skipped. The margin variant needed just 6,792 position calculations among 28,915 windows reaching the last stage. It changed 367 decisions relative to computing the score on all 28,915.

The [summary](summary.tsv) includes paired row-level bootstrap intervals. We resampled eight rows with replacement 4,000 times, reusing the same draws across methods. The middle 95% of rate ratios relative to baseline ranged from 1.012 to 1.135 for counts and 1.046 to 1.126 for margin. Margin led counts by 0.86%, with a ratio interval of 0.947–1.092. The data give little reason to favor one of these two methods over the other. The intervals describe variation across the eight rows, excluding errors in the extreme-gap model and changes in machine load.

## What the higher modeled rate misses

**The best actual pair came from the original rule.** Its [gap of 7,560](proof.txt) has merit 20.367881868585. We checked its [two prime certificates](winner.json) and [7,559 interior witnesses](winner.tsv). It reached the last stage with 471 survivors, two above the limit of 469. All three staged variants rejected it. Their [best gap of 6,816](staged.txt) has merit 18.363323693550 and was also found by the baseline. We checked the [prime certificates](staged.json) and [6,815 witnesses](staged.tsv) for this pair too. Neither changes a listed record.

We separately [replayed the 15 previously certified pairs](retained.tsv) from group c using the logarithm at each actual window start. Of the 14 above merit 24, counts would have kept eight. Position and margin would each have kept ten. All three would have rejected the earlier best gap of 10,842 on row 8 at m = 68,621,518. Its first two counts were 581 and 556. The third count of 526 exceeded 518, even though the final count of 464 was below 469. These historical examples were all discovered under the original rule. They show real losses, without measuring gains on windows that the original rule skipped.

## Audits and reproduction

An [independent sieve](check.py) recomputed all four counts at 64 training and test coordinates by direct modular remainders. It also evaluated record probability by summing over possible left endpoints and computing the required empty right interval. [Both samples](audit.txt) matched with relative score differences below 10⁻¹⁰. The [GMP comparison](agreement.tsv) covered the first held-out block on rows 1 and 8. Across four rules on both blocks, the accelerated and GMP builds agreed on all emitted candidates and counts for 1,303 selections and 24,542 base-2 screens. Those totals count repeated trials on the same windows.

From this folder, use Python 3.12 with NumPy and [cypari2](../verify/requirements.txt) to repeat the summary and endpoint checks.

```sh
python3 -B summary.py | cmp - summary.tsv
python3 -B evidence.py | cmp - proof.txt
python3 -B evidence.py --staged | cmp - staged.txt
```

Run `bash reproduce.sh` to rebuild the two binaries and check the design, historical retention, sampled counts and matched trials. This requires GCC with C++17, GMP and [AVX-512](../highengine/README.md). It writes temporary files and new timing data under build/. The comparison skips CPU seconds. Small floating-point differences are possible across toolchains.

To regenerate the top proof files on a working copy after the rebuild, use the following commands.

```sh
make -C ../verify
python3 -B evidence.py --generate
python3 -B evidence.py --generate --staged
```
