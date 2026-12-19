# A 4,400-offset search using the larger primes in 137#

This design prioritizes two targets, beating the overall merit of 42.540184521014 and improving on our earlier 30.188030432268. It changes one excluded residue at a prime from 101 through 137. Earlier designs filtered out many of those choices because the residues could match previously considered classes modulo 97#. We compare full residues modulo 137# instead. This preserves distinct search intervals even if two patterns agree modulo 97#.

## Search settings

Each [row](cover/custom.4400.137) gives the count of uncovered offsets and one excluded residue r(q) per prime q through 137, in order. Solve B ≡ −r(q) mod q for 0 ≤ B < 137#. A window begins at B + m × 137#, where 137# is the product of all primes through 137. The intended inclusive multiplier range is 15,000,000 to 711,319,999. Select when the sieve through 7,000 leaves at most the stated number of offsets.

| Row | Changed prime | Uncovered | Cutoff |
|---:|---:|---:|---:|
| 1 | 131 | 396 | 204 |
| 2 | 137 | 400 | 207 |
| 3 | 113 | 403 | 208 |
| 4 | 103 | 402 | 208 |
| 5 | 127 | 402 | 208 |
| 6 | 109 | 402 | 208 |
| 7 | 101 | 398 | 205 |
| 8 | 107 | 402 | 208 |

## Method and evidence

The optimizer enumerates divisors d of 210 and residues a coprime to d, up to reflection. It initially sets the forbidden offset at the midpoint for primes outside d, and a places earlier for primes dividing d. It tries all noncentral choices for one prime above 97. It keeps the strongest 30 changes per seed and the strongest 800 patterns overall. It reranks those at nine window sizes and moves the nominal center by up to 600 places in steps of 30. The [ranking](ranking.txt) reports width, row, nominal center, exceptional primes, uncovered count and approximate score.

As in the [4,450 study](../cover4450/README.md), the ranking uses independent model prime probabilities for uncovered offsets. It estimates the chance of a gap crossing the middle, with the later sieve reducing the fraction actually tested. The preliminary score uses the model rate at 42.541 multiplied by the rate at 30.18804 raised to 0.35, penalizing larger candidate counts. The [refined overall](merit42.txt) and [secondary](merit30.txt) estimates use 42.540185 and 30.18804. They average over 40 multiplier midpoints and use the covariance of offset survival to approximate conditional sieve counts. This is a heuristic for picking search parameters. Exact comparisons use the actual lower prime.

[Width comparisons](widths.tsv) apply a common CPU cost model to the first four rows of each width. The assumed sieve cost is 170 ns scaled by uncovered count divided by 410, plus 17.86 screens at 714 ns per selected window. Several widths score very similarly for the overall record. We picked 4,400 because it had the highest estimated rate at the secondary threshold and was within 1% of the best modeled rate at the main threshold.

[Measurements](benchmark.tsv) use 64 blocks at each end of each row's range. The first four rows totaled 8,388,608 windows, 154,842 selections and 2,744,195 base-2 screens in 3.181355 CPU seconds. Combining that time with full-range model probabilities gives 3.59 × 10⁻¹⁰ modeled hits per CPU second at the main threshold and 4.69 × 10⁻⁵ at the secondary one. Both rates are extrapolations. Exclude these sample blocks from any count of unique search windows when repeating their ranges.

## Checks and reproduction

The [audit](audit.txt) rechecks all eight rows and compares their full residues with 97 earlier rows having at least 33 primes and 333 catalogue starts of 53 to 62 digits. It includes reflections and requires more than a million places of separation. The [input list](prior.txt) consists of the 4,450 study's prior rows plus its 12 new rows. Earlier 97# searches were below 2¹⁵⁴, while all the new windows lie above that bound. These checks cannot detect all prior unpublished work.

From this directory, run the following commands using Python 3.11 or newer and GCC with C++17. The optional benchmark requires GMP development headers and the instruction sets in the [search engine documentation](../highengine/README.md). Timings vary with CPU and workload.

```sh
bash reproduce.sh
python3 -B audit.py ../records/allgaps.sql
python3 -B benchmark.py
```
