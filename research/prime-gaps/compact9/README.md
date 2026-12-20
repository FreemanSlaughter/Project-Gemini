# Faster marking in the four-stage prime-gap sieve

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

20 December 2026

**The faster code processed the same 367# windows in 9.37% less CPU time.** On 1,572,864 held-out windows it reproduced the existing four-stage sieve’s decisions, including all 273,450 base-2 tests. This gave a 10.34% increase in throughput. A separate trial using the faster code with new count limits raised modeled record hits per CPU second by **13.88%** relative to the original implementation. We used this combination on [12 fresh rows](../sprint9/README.md).

| Implementation | Selected | Screens | Mean CPU seconds | Modeled hits per billion CPU seconds | Best merit |
|---|---:|---:|---:|---:|---:|
| Existing four stages | 16,361 | 273,450 | 3.748 | 1.656 | 16.459835 |
| Faster marking, same limits | 16,361 | 273,450 | 3.396 | 1.827 | 16.459835 |
| Faster marking, new limits | 14,734 | 246,295 | 3.253 | 1.885 | 23.742238 |

Changing the limits sacrificed 1.14% of the modeled record probability on this fixed sample. It also reduced the time per window. The comparison assumes that saved time can be spent on new windows. These tests cannot measure the actual frequency of records.

The new limits recovered a [gap of 8,496](winner.txt) that the earlier rule missed. On row 8, multiplier 21,099,482, the initial sieve left 579 candidates. The previous maximum was 577. The new maximum was 579, and the deeper counts were 529, 495 and 438. The [endpoint certificates](winner.json) and [8,495 witnesses](winner.tsv) establish that the gap is between consecutive primes.

## What changed

Each [deep sieve](../cheap6/deep.h) evaluates 16 primes at a time. The existing code visits each set bit of a mask, loads a phase and a prime, multiplies them and writes one strike. The [new kernel](compact.inc) computes all 16 unsigned products by separating even and odd vector lanes. A permutation interleaves their high 32 bits. A masked compression packs the in-range locations into a small buffer. A simple loop then writes all the strikes. The prime ranges, phase calculation, boundary masks and treatment of repeated divisors are unchanged.

Each group of 16 contributes at most 16 indexes. A buffer holding 1,024 indexes accommodates 64 such groups including the last unmasked vector store. The number actually consumed is the sum of the mask population counts. Empty groups write no strikes. The [independent test](check.inc) uses direct modular division over 396 windows at 367#, 379#, 397#, 401# and 409#, including the first and last rows of three blocks. All [8,712,000 byte comparisons](check.txt) across three additional sieve depths agreed. Guard bytes were unchanged.

## Fitting and testing the limits

We [timed](costs.tsv) the original calibration interval on 367# row 16 using the new kernel, with four orders of five settings. The settings isolate the initial sieve, one to three extra sieves, and full screening. A least squares fit estimated costs in microseconds per window, per entrant to each deeper stage and per selected window. The [fit](fit.txt) used 1,572,864 windows on rows 1–6 starting at multiplier 12,582,913. It searched integer adjustments to each of the [original staged limits](../rank8/README.md), maximizing the sum of [record probabilities](../window7/rank.hpp) divided by the estimated cost. The solution increased the first three limits by 2, 3 and 3, then lowered the last by 4. Several nearby solutions gave similar scores.

The [paired test](paired.tsv) used rows 7–12, starting at multiplier 20,971,521 for 16 blocks per row. Both samples lie within [expansion group h](../expansion/README.md). Each row used one of the six permutations of the three methods, then reversed it. Scoring used the same survivor positions and the same 56-pair prefix for all methods. The two engines agreed on every emitted count and score in a forced replay up to the larger first limit. With unchanged cutoffs their normal outputs matched byte for byte after excluding timings.

The [summary](summary.tsv) shows rate ratios for each timing order and the low and high values after omitting any one row. For the new limits these gains were 15.57% and 12.21% by timing order, and 13.16–14.46% with one row omitted. Timing can vary under concurrent load. The independent-prime model uses the logarithm at the midpoint of each sample. The actual record threshold varies with the lower prime.

## Reproduction

From this directory, use Python 3.12, NumPy, [cypari2](../verify/requirements.txt), GCC, GMP and an [AVX-512 host](../highengine/README.md). The fit uses the saved timings so the limits remain fixed. The rerun records new timing data separately.

```sh
mkdir -p build
python3 -B compile.py --self-test -o build/check
build/check | cmp - check.txt
python3 -B compile.py -o build/new
python3 -B ../rank8/compile.py -o build/old
python3 -B fit.py --cost > build/costs.tsv
python3 -B fit.py | cmp - fit.txt
python3 -B paired.py > build/paired.tsv
cut -f1-15,17- paired.tsv > build/reference.tsv
cut -f1-15,17- build/paired.tsv | cmp - build/reference.tsv
python3 -B summary.py | cmp - summary.tsv
python3 -B prove.py | cmp - winner.txt
```
