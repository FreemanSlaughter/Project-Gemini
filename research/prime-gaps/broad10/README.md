# Matched prime-gap searches from 449# to 509#

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

20 December 2026

Both widths found the same **gap of 12,012 at merit 24.437505328931**. It occurred at 503#, row 5, multiplier 47,311. The [endpoint certificates](proofs/503-5-47311.json) and [interior witnesses](proofs/503-5-47311.tsv) establish that the primes are consecutive. This gap required 20,912 to exceed the overall record at its starting prime. The listed merit for this length was 34.485778776799.

Scaling the width increased the [modeled number of record hits per CPU second](summary.tsv) by **2.71%** in the pooled trial. The wider windows led on eight of eleven wheels. Dropping one of the six parent patterns across all wheels gave gains from 1.93% to 3.55%. The largest relative increase was 8.55% on 509#. The score assumes independent primality at eligible offsets. No record occurred, and six related patterns per wheel give limited evidence for choosing a width on other designs.

| Width | Selected | Fermat screens | CPU seconds | Modeled hits per billion CPU seconds |
|---|---:|---:|---:|---:|
| 15,200 | 192,463 | 4,224,149 | 104.620 | 1.321 |
| Scaled | 188,013 | 4,112,700 | 104.689 | 1.357 |

The [132 scans](pilot.tsv) gave 588 reports for 454 distinct pairs, of which 134 appeared at both widths. The [verifier](verify.py) checks the coordinates and previous listed starts for every report. We certified the [eleven wheel leaders](verified.tsv) including the one result above merit 24. For each saved proof, we recomputed all four survivor counts, checked the prefix and compared its full block with GMP. The timing totals exclude checks and the separate pass that computes the probability sums.

## Why change the width?

A fixed width of 15,200 covers a decreasing fraction of the gap needed for the overall record as the wheel grows. Increasing it can bring more of that gap under direct observation, but it can also admit more survivors and slow the sieve. We paired each original width with an even width close to 38 times the local logarithm. The wider intervals range from 16,608 to 18,954 integers. Both searches have the same integer at the midpoint for every multiplier.

The [design](design.py) starts with the first six [401# patterns](../covers8/rows.tsv). For each larger wheel it extends the aligned residues and tests all 197 choices for the residue at prime 197. We ranked these choices on the original 15,200 positions using the [sliding interval model](../lift9/rank.cpp). The score in [rows.tsv](rows.tsv) is the selection score shared by both widths. This design gives the fixed width an advantage in pattern selection. We excluded the unchanged residue and nearby or reflected projections through 359# among the new patterns. The [cross-study audit](../accelerated10/ranges.txt) checks disjointness using the wider intervals.

For wheel p# we set L = ln(131073 × p#) and use 2 × round(19L) for the second width. Each of the 66 patterns spans m = 1 through 262,144. Each width covers 17,301,504 centers, counted once across both widths. We shuffled the 66 pairs using a fixed seed and alternated which width ran first by pattern number.

## Limits and screening

For each sieve depth we transfer a count limit from a reference 401# pattern with 1,050 offsets. The limits through 16,384, 32,768, 65,536 and 196,607 are 633, 587, 547 and 488. With n offsets surviving the wheel, let v be the product of (1 − 1/q) for primes q above the wheel bound through the depth in question. Approximate the mean by nv and the variance by nv(1 − v). The transferred limit preserves the number of estimated standard deviations below the mean, with a half-integer continuity correction. This is a heuristic. The residue constraints induce correlations.

The [builder](build.py) extends the [621-bit screen](../beyond10/screen621.h) to 725 bits with fourteen 52-bit limbs in each of eight lanes. A candidate arrives in twelve 64-bit words. The exponent prefix is floor((1 − n)/2^716) and R = 2^728, so n < R/8 as in the [original derivation](../prime517/README.md). The [GMP comparisons](validation.txt) covered 24,576 inputs including 5,608 positive tests, all 512 prefix values and all 256 lane masks. A positive Fermat screen alone does not establish primality.

The search tests the first 56 pairs of coarse survivors around the midpoint before pursuing the endpoints. A positive early screen or a count above any limit stops the window. These filters can miss prime gaps. We do not claim exhaustive coverage of the integers between the first and last multipliers.

## Reproduction

Use Python 3.12 and [cypari2](../verify/requirements.txt) from the prime-gaps directory for the two saved-result checks.

```sh
python3 -B broad10/summary.py | cmp - broad10/summary.tsv
python3 -B broad10/verify.py | cmp - broad10/verified.tsv
```

For the full comparison use GCC, GMP and a machine with [AVX-512 IFMA](../highengine/README.md). CPU times vary. The last digits of the floating-point scores can also differ by platform.

```sh
python3 -B broad10/build.py | cmp - broad10/validation.txt
python3 -B broad10/design.py --out broad10/build
cmp broad10/build/rows.tsv broad10/rows.tsv
diff -r broad10/build/cover broad10/cover
python3 -B broad10/pilot.py >broad10/build/pilot.tsv
diff -r broad10/build/logs broad10/logs
cut -f1-18 broad10/build/pilot.tsv >broad10/build/replay.tsv
cut -f1-18 broad10/pilot.tsv | cmp - broad10/build/replay.tsv
python3 -B broad10/verify.py --blocks | cmp - broad10/verified.tsv
```
