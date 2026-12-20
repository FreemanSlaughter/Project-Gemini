# Selective fifth-stage tests at 379# and 401#

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

**Keep the four-stage sieve for now.** The fifth stage saved 0.68% of base-2 tests at 379# and 2.68% at 401#. It changed the sum of estimated record probabilities by +0.14% and −0.92%, respectively. Neither change translated into a higher modeled hit rate per measured CPU second in this trial.

| Wheel | Policy | Marked at 262,143 | Selected | Exclusive | Base-2 tests | CPU s | Modeled hits per billion CPU s |
|---|---|---:|---:|---:|---:|---:|---:|
| 379# | Four stages | 0 | 20,044 | 825 | 350,182 | 5.662 | 1.433 |
| 379# | Selective | 4,129 | 19,900 | 681 | 347,797 | 5.688 | 1.428 |
| 401# | Four stages | 0 | 19,852 | 1,275 | 363,978 | 6.091 | 1.670 |
| 401# | Selective | 5,003 | 19,313 | 736 | 354,225 | 6.165 | 1.634 |

| Wheel | Change in modeled rate | Control ran first | Selective ran first | Omit one row | Rows favoring selective |
|---|---:|---:|---:|---:|---:|
| 379# | −0.31% | +1.72% | −2.22% | −1.34% to +1.83% | 5/8 |
| 401# | −2.12% | −0.63% | −3.62% | −3.35% to −0.49% | 4/8 |

The result at 379# changed sign with run order. At 401# the selective method trailed in both timing orders and in all eight omissions. These small shared-host trials leave uncertainty about full production performance.

**A real recovery at the boundary.** The best 401# result from the selective method was a gap of **7,770** at merit **19.707524137360**. Row 5 at multiplier 41,388,961 had 491 survivors through 196,607, one above its limit. The extra sieve left exactly 479, the new limit. The best four-stage result on this wheel was 7,366 at merit 18.687055405747. Both methods found 7,448 at merit 20.021897583006 on 379#. PARI [verified these three gaps](verified.txt) between consecutive primes. All three fall below their [listed merits](../records/merits.txt) for the corresponding lengths.

## Fixed rule and sample

We kept the four original [staged limits](../staged9/groups.py) for each cover row and transferred the [selective 367# method](../deep9/README.md) without fitting new cutoffs. Both methods use the same first three survivor limits through 16,384, 32,768 and 65,536. Let d be the fourth limit at 196,607.

* The control screens all windows with at most d survivors.
* The selective method sends windows with at most d − 2 survivors directly to screening. For counts d − 1, d and d + 1, it [sieves](../deep9/fifth.h) through 262,143 and screens if the new count is at most round(440d/450). Larger counts are discarded.
* A probable prime among the first 56 survivors on either side of the center stops the trial. These positions come from the first sieve. Later strikes on those positions save a screen and still count toward the limit.

The experiment used rows 1–8 of [group b](../staged9/cover/custom.14400.379) at width 14,400 and [group d](../staged9/cover/custom.15200.401) at width 15,200. For each wheel, divide its multiplier interval into eight equal sections. Row i takes 16 blocks around the center of section i, rounding the central block index down. Each block has 16,384 windows. These 4,194,304 windows overlap [the production campaign](../staged9/README.md) and contribute no additional search volume. The two methods can still screen different windows.

## How to read the measurements

The [paired runs](paired.txt) use both orders on each row. Odd rows start with the control and even rows start with the selective method. Counts and estimated hits are taken once per row, averaging the two measured CPU times. The timer covers startup, sieve preparation, strikes and probable-prime screening within the search process. The separate diagnostic pass is excluded. In the [summary](summary.txt), `unique` counts windows screened only by that policy. The two timing columns split the total by whether that policy ran first or second within each pair. Gains compare modeled hits per CPU second. The omission range drops each of eight cover rows in turn and recomputes the ratio from the seven remaining rows. It measures sensitivity to the sample, without providing a confidence interval.

The [diagnostic build](build.py) sieves every eligible window through 262,143 to compare the two policies at equal information depth. Its [probability model](../window7/rank.hpp) includes the early stop, the remaining unsieved positions within the window and the primorial pattern outside it. The score uses the inverse logarithm at the sample midpoint adjusted for sieved primes. The model assumes independent prime occurrences. Summed probabilities of exceeding merit 42.540184521014 estimate expected hits for comparison. They cannot establish a measured record rate.

## Checks and reproduction

An [independent calculation](validate.py) uses full integer intervals and ordinary modular division. It [checks](checks.txt) all five survivor counts and the modeled probability in 16 windows on rows 1 and 8 of both wheels. The four cases per row cover direct acceptance, acceptance by both after the selective method adds a sieve, and one selection exclusive to each method. The score comparison integrates the nearest left prime against the empty right interval, with maximum relative error of 1.5 × 10⁻¹³. A [GMP replay](screens.py) of the three blocks containing the best results [checks](screens.txt) all reported pairs, selection totals and screening counts against the vectorized implementation.

Use Python 3.12, GCC, GMP and the [AVX-512 extensions](../highengine/README.md). From this directory, regenerate the summary with `python3 -B summary.py | cmp - summary.txt`. Run `bash reproduce.sh` to compile both variants, repeat the experiment, compare deterministic results, print new timings and check the direct calculations. It writes under `build/`. Timings and the last digits of floating-point results may vary across platforms.

With [cypari2](../verify/requirements.txt), run `python3 -B verify.py | cmp - verified.txt`. The [verification script](verify.py) reconstructs each best window from its cover, generates and validates PARI prime certificates for both endpoints in memory, and checks that every interior integer is composite.
