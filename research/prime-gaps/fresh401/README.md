# New 401# patterns and a trial of scoring close decisions

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

20 December 2026

**Production group b uses 32 new patterns at width 15,200.** Each covers 2,891 complete blocks of 16,384 consecutive multipliers starting at 1. The range ends at 47,366,144. These [patterns](cover/custom.15200.401) contribute 1,515,716,608 distinct windows to the [accelerated search](../accelerated10/README.md). Row 2 is excluded. The active rows are 1 and 3 through 33.

## Why we replaced row 2

The [overlap test](parallel.py) detected that the candidate b2 and the concurrent 409# pattern c1 represent the same starts when m₄₀₁ = 409m₄₀₉ + 105. This is possible despite changing residues in different prime ranges because the starting patterns differed. Multipliers 114,689 through 115,809 on c1 would repeat 1,121 b2 windows. We kept c1 and substituted b33 for the entire b2 row. We preserved row numbers for replay.

The [verification](parallel.txt) compares all active 401# patterns with 48 concurrent 367# and 128 concurrent 409# patterns, plus 72 patterns from 419# through 443#. For each pair we compare the starts and their reflections modulo the greatest common divisor of the two wheel products. All distances exceed one million, enough to separate these windows.

## How we selected the rows

For each of the [twenty previous 401# patterns](../covers8/README.md), we changed one prime q from 307 through 367 whose excluded residue still equaled the pattern’s original center modulo q. There were 203 choices of pattern and prime and 67,820 alternative residues. We ranked all alternatives with the [earlier sliding interval estimate](../lift9/rank.cpp). Its 401# mode uses strike probabilities through 401 and a logarithm at the midpoint of the seven-block 409# pilot. This corresponds to a multiplier near 23.45 million for 401#.

We retained four alternatives per choice before excluding repeated or nearby starts. A [second pass](../covers8/README.md) estimated the rates for 730 remaining patterns with a covariance approximation for survivor counts. It used sixteen midpoint samples across 33,554,432 multipliers and optimized one coarse cutoff per pattern. We took the highest ranked eligible alternatives, using each source and changed prime combination once. The last column of [rows.tsv](rows.tsv) is the older single-cutoff model’s estimated record hits per CPU second. It serves only to order patterns. Its timing assumptions differ from the actual [compact implementation](../compact9/README.md).

The [audit](audit.txt) checks all 33 designs by reconstructing the start B modulo A = 401#, counting every offset coprime to A, and checking the 569-bit arithmetic limit. It compares starts with one another, 141 catalogue entries of 164–172 digits and earlier 359# through 409# patterns, including the 56 distinct 401# projections of the [previous 409# experiment](../lift9/README.md). The minimum even gap that would strictly beat the [overall merit record](../target42/README.md) ranges from 16,028 to 16,778 for lower primes inside the active windows. A winning gap straddling the midpoint must extend beyond at least one edge.

## Do conditional probabilities help near the last limit?

We used the [retuned 401# limits](../boost9/README.md) for production. For a row with original cutoff c, each of four survivor counts must be at most c + 12, c − 34, c − 74 and d = c − 133 at depths 16,384, 32,768, 65,536 and 196,607 respectively. A positive base-2 result among the first 56 pairs of coarse survivors stops the trial. Positions struck by deeper sieving count toward this prefix.

Our [alternative](build.py) changes only the last decision. It accepts counts at most d − 5 and rejects counts above d + 5. Between these bounds it requires a [modeled probability](../window7/rank.hpp) of exceeding the overall merit record of at least 3.15 × 10⁻¹³. This is the expected return of 175 μs at 1.8 × 10⁻⁹ records per CPU second, using the earlier compact measurements. The model assumes independent prime events at unstruck positions and uses the logarithm at the sample midpoint.

| Decision at the last stage | Selected | Base-2 tests | CPU seconds | Modeled hits per billion CPU seconds |
|---|---:|---:|---:|---:|
| Retuned count limit | 32,486 | 594,481 | 9.759 | 1.676 |
| Conditional score near the limit | 39,058 | 715,673 | 11.510 | 1.623 |

The [paired trial](paired.tsv) used the same 3,145,728 windows on the 16 odd-numbered rows from 1 to 31, at multipliers 37,748,737 through 37,945,344. These windows are within group b. The order alternated by row and reversed for a second timing pass. Each method had to reproduce every non-timing counter and output pair. A separate diagnostic pass scored the full first-stage shortlist without contributing to the timings.

Scoring 36,091 borderline windows added 7,463 selections and dropped 891. It increased the sum of modeled record probabilities by 14.17% at a CPU cost of 17.94% more, **reducing modeled record yield per CPU second by 3.20%**. The [summary](summary.tsv) gives declines of 5.35% and 0.98% for the two timing orders and 1.99–3.98% when omitting any one row. These timings depend on host load, and the model cannot establish actual record probabilities. This trial supports retaining the simple count limit.

Both methods found the same best gap of **7,908 at merit 20.0619856661** on row 19, multiplier 37,927,804. The [replay](proofs.tsv) checks the [endpoint certificates](b19-37927804.json), [interior composites](b19-37927804.tsv) and all four survivor counts. The [independent calculation](direct.py) recomputes the score by summing over possible right endpoints and the probability of a sufficiently long empty interval on the left. It agreed with the scanner to relative tolerance 10⁻¹⁰ on [twelve examples](direct.txt) covering all six decision cases on two rows.

## Reproduction

Run these checks from this directory using Python 3.12 with NumPy and [cypari2](../verify/requirements.txt).

```sh
python3 -B design.py | cmp - audit.txt
python3 -B parallel.py | cmp - parallel.txt
python3 -B summary.py | cmp - summary.tsv
python3 -B prove.py | cmp - proofs.tsv
```

Run `bash reproduce.sh` with GCC, GMP and the [required AVX-512 instructions](../highengine/README.md) to regenerate the patterns and repeat the timing trial. It also reruns the winning block with GMP screens and verifies both policies’ outputs. It writes under `build/`. Timing and the last few floating-point digits can vary by host.
