# Accelerated four-stage searches from 367# through 439#

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

20 December 2026

The production search is in progress. The [plan](plan.tsv) covers 156 patterns across eight full primorials. The completed pilots below test changes in setup, screening and pattern selection.

## What each group tests

A wheel with prime bound p fixes one excluded residue for each prime through p. Write A = p#, the product of these primes, and let B be the least nonnegative start satisfying the residue constraints. Each interval starts at mA + B. The search tests windows with few surviving positions after sieving through 16,384, 32,768, 65,536 and 196,607. The [search plan](plan.tsv) lists inclusive limits in that order. Every deeper sieve uses all previous strikes.

| Group | Wheel | Width | Patterns | Inclusive m range | Windows |
|---|---:|---:|---:|---:|---:|
| a | 367# | 13,800 | 48 | 1–35,258,368 | 1,692,401,664 |
| b | 401# | 15,200 | 32 | 1–47,366,144 | 1,515,716,608 |
| c | 409# | 15,200 | 16 | 114,689–25,280,512 | 402,653,184 |
| d | 419# | 15,200 | 12 | 262,145–12,845,056 | 150,994,944 |
| e | 421# | 15,200 | 12 | 262,145–12,845,056 | 150,994,944 |
| f | 431# | 15,200 | 12 | 262,145–12,845,056 | 150,994,944 |
| g | 433# | 15,200 | 12 | 262,145–12,845,056 | 150,994,944 |
| h | 439# | 15,200 | 12 | 262,145–12,845,056 | 150,994,944 |

* The [367# selector](choose.py) takes the next 48 unused classes in the [original ranked pool](../larger7/README.md), excluding earlier patterns and projections through [the preceding accelerated run](../sprint9/README.md). The [ranking](rows.tsv) is from the single-cutoff design. We used the [compact marking implementation](../compact9/README.md) and shifted the four original limits by +2, +3, +3 and −4.
* The [401# pattern search](../fresh401/README.md) modified large-prime residues and transferred the [accelerated limits](../boost9/README.md). With c the original single cutoff, we used c + 12, c − 34, c − 74 and c − 133. The 569-bit input bound permits 2,891 full blocks per row.
* We continued the first 16 [409# designs](../opt409/README.md) immediately after their seven-block pilot. The [621-bit scanner](../beyond10/README.md) made this extension possible. We used compact marking and added +4, +3, +3 and −2 to the four initial 409# limits. We measured the setup shortcut separately.
* Each of the [419#–439# pilots](../beyond10/README.md) supplied twelve more patterns. We continued after their first sixteen blocks with the same retuned limits. The 443# pilot already exhausted all four complete blocks that fit its 621-bit input bound.

The scanner visits the surviving positions alternately to the left and right of the midpoint. A positive base-2 Fermat screen among the first 56 pairs of coarse survivors stops the window. A position eliminated at a deeper stage still uses a prefix slot but costs no Fermat test. The search can extend past a window boundary to locate a prime. Both count filters and early stops can miss gaps, and a pseudoprime can shorten an apparent gap. These searches cannot establish maximal gaps or first occurrences.

## Which windows count

The [coverage check](ranges.py) compares the entire interval of possible coordinates for each pair of runs. If these ranges intersect, an actual overlap requires the difference of their starts modulo the greatest common divisor of their wheel products to be small enough for the windows to touch. This also handles the pilots with selected primes omitted. We count repeated timing passes, changes of method and matched widths only once per center. For paired widths the check uses the full extent of the wider interval.

The [audit](ranges.txt) checks 654 new ranges, including six pilot studies, against one another and 492 earlier ranges. During planning, we found that 401# row 2 can visit the same intervals as 409# row 1. Their multipliers satisfy m₄₀₁ = 409m₄₀₉ + 105. We replaced the entire 401# row with row 33. All **47,366,144** windows from row 2 are excluded from the totals, including those outside the intersection.

The common 115,809 windows supplied a separate [control comparison](control/shared.txt). We compared the 401# rule against the original 409# rule over the seven pilot blocks and the transferred rule over the next 1,121 overlapping windows. Both methods accepted 1,102 windows, and 401# alone accepted 955. The [control log](control/b2.log) and [reported pairs](control/b2.txt) are kept separately. The [certified control leader](control/verified.txt) had gap 8,888 at merit 22.556879460521.

## Related experiments

* [367# memory use](../fast367/README.md) tested a smaller representation of the same sieving decisions.
* [401# pattern selection](../fresh401/README.md) tried a more expensive score for windows near a count limit.
* [409# optimization](../opt409/README.md) separated the cost of setup from the effects of changing the four limits.
* [419# through 443#](../beyond10/README.md) extended the input range and tested the limits on larger full primorials.
* [Omitting primes](../swap409/README.md) traded a small reduction in wheel coverage for cheaper arithmetic.
* [Swapping primes](../high10/README.md) tested nonconsecutive wheel factors through 541.
* [449# through 509#](../broad10/README.md) paired two window widths with a common midpoint on full primorials.
* [Combined speedups](../fusion10/README.md) used the smaller snapshots and faster setup on the 621-bit path.
* [409# rankings](../select10/README.md) evaluated four ways of choosing patterns against 112 fresh continuations.
