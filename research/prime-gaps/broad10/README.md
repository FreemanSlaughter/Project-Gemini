# Matched prime-gap searches from 449# to 509#

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

20 December 2026

## Why change the width?

A fixed width of 15,200 covers a decreasing fraction of the gap needed for the overall record as the wheel grows. Increasing it can bring more of that gap under direct observation, but it can also admit more survivors and slow the sieve. We paired each original width with an even width close to 38 times the local logarithm. The wider intervals range from 16,608 to 18,954 integers. Both searches have the same integer at the midpoint for every multiplier.

The [design](design.py) starts with the first six [401# patterns](../covers8/rows.tsv). For each larger wheel it extends the aligned residues and tests all 197 choices for the residue at prime 197. We ranked these choices on the original 15,200 positions using the [sliding interval model](../lift9/rank.cpp). The score in [rows.tsv](rows.tsv) is the selection score shared by both widths. This design gives the fixed width an advantage in pattern selection. We excluded the unchanged residue and nearby or reflected projections through 359# among the new patterns. The [cross-study audit](../accelerated10/ranges.txt) checks disjointness using the wider intervals.

For wheel p# we set L = ln(131073 × p#) and use 2 × round(19L) for the second width. Each of the 66 patterns spans m = 1 through 262,144. Each width covers 17,301,504 centers, counted once across both widths. We shuffled the 66 pairs using a fixed seed and alternated which width ran first by pattern number.

## Limits and screening

For each sieve depth we transfer a count limit from a reference 401# pattern with 1,050 offsets. The limits through 16,384, 32,768, 65,536 and 196,607 are 633, 587, 547 and 488. With n offsets surviving the wheel, let v be the product of (1 − 1/q) for primes q above the wheel bound through the depth in question. Approximate the mean by nv and the variance by nv(1 − v). The transferred limit preserves the number of estimated standard deviations below the mean, with a half-integer continuity correction. This is a heuristic. The residue constraints induce correlations.

The [builder](build.py) extends the [621-bit screen](../beyond10/screen621.h) to 725 bits with fourteen 52-bit limbs in each of eight lanes. A candidate arrives in twelve 64-bit words. The exponent prefix is floor((1 − n)/2^716) and R = 2^728, so n < R/8 as in the [original derivation](../prime517/README.md). The [GMP comparisons](validation.txt) covered 24,576 inputs including 5,608 positive tests, all 512 prefix values and all 256 lane masks. A positive Fermat screen alone does not establish primality.

The search tests the first 56 pairs of coarse survivors around the midpoint before pursuing the endpoints. A positive early screen or a count above any limit stops the window. These filters can miss prime gaps. We do not claim exhaustive coverage of the integers between the first and last multipliers.
