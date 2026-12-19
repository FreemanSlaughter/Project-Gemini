# A second look at 359# windows using possible gap endpoints

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

We tested whether candidate *locations* could help choose where to spend primality tests in a 13,600-position window. At the target merit of 42.540184521014, the gap must extend beyond at least one edge of such a window. The earlier [positional ranker](../weight6/README.md) requires the target length to fit within the window. Here we handle longer target gaps and include information from a deeper sieve on a shortlist of windows.

On 2,097,152 held-out windows, ranking the deeper sieve at the same number of selections increased modeled record probability by **28.80%**. The chosen fixed threshold increased modeled hits per measured CPU second by **6.73%**. The latter is the more relevant gain when search time is limited. This small speed difference should be retested on a dedicated host. Neither figure is an observed increase in actual records.

| Held-out policy | Selected | Base-2 tests | CPU seconds, mean | Modeled hits above 42.54 per CPU second | Best observed merit |
|---|---:|---:|---:|---:|---:|
| Count | 24,209 | 403,699 | 4.2353 | 1.557 × 10⁻⁹ | 17.725327 |
| Sliding | 24,643 | 414,120 | 5.1707 | 1.662 × 10⁻⁹ | 18.784809 |

At equal selection counts, ranking replaced 11,498 of 24,209 windows. In timed tests the threshold allowed 434 more selections than the count baseline. Aggregate CPU times across the two execution orders differed by 1.7% for the count baseline and 4.6% for the sliding method.

## Scoring a window

Both methods use the [13,600-wide 359# cover](../shape6/README.md), sieve through 16,384, and stop on the first positive base-2 screen in the first 56 pairs of surviving positions around the midpoint. These positions and the cutoff refer to the initial sieve. A second sieve can identify composites and skip those tests without changing the prefix count.

The count method keeps a window if the initial number of survivors is at most the per-row cutoff. It then uses the [packed search](../cheap6/README.md) with primes through 196,607 checking the central 600 odd positions. The sliding method increases the cutoff by six and deepens the sieve through 131,072 across **all** 6,800 odd positions in each shortlisted window. It computes a probability for every possible qualifying start and sums them, accepting windows with estimated probability at least 2.22 × 10⁻¹³. The extra sieving applies only after the first cutoff.

Let L be the logarithm of the midpoint of the multiplier range, after multiplication by 359# and addition of the row offset. Use g = 1 + floor(42.540184521013998 × L) for ranking. The [model](../filter5/README.md) assumes independent primality at remaining positions, with probability 1 / (L × ∏(1 − 1/q)) over primes q up to the final sieve bound inside the window or through 359 outside. Write p for this interior probability and F = 1 − p. Let c be the final number of surviving positions. The [ranker](rank.hpp) partitions the qualifying event into three disjoint cases, because g ≥ N for N = 13,600.

1. **No prime inside.** This contributes F^c × C, where C is the modeled probability that the nearest exterior primes are at least g apart. For each possible exterior left prime at −1−i, require the right exterior to be empty at N+j for j < g−N−1−i. Sum over i from 0 to g−N−2 using the probability that this is the nearest exterior left prime, and add the probability that the left exterior has no prime in that range.
2. **A nearest left prime inside, at offset x.** All interior positions on the right must be composite. Also require the exterior right to be empty up to x+g−1. If the probability of that last event is w(x), the term is p × F^(a+b) × w(x), with a nearer left survivors and b total right survivors. Omit x in the original left prefix.
3. **A nearest right prime inside.** Use the same formula with sides exchanged, requiring no exterior left prime strictly above x−g.

For each side the interval moves with the hypothetical endpoint. The exterior weights w(x) are precomputed once. Scan interior survivors outwards, ignoring the initial prefix as endpoint choices. Starting from S = 0, update S = (S + p × w(x)) / F for each remaining survivor on that side. The probability is F^c × (C + S_left + S_right). This recurrence factors out F^c instead of evaluating every interval independently. Its exactness is conditional on the model, whose independence assumptions are unverified. All filters can miss gaps.

## Calibration and evaluation

[Calibration](train.tsv) used row 7 at multipliers 87,745,532 through 88,269,819, deliberately including the [previously proven gap of 10,136](../early359/README.md). Four groups test second-sieve bounds 65,536, 32,768, 131,072 and 196,607 in that order. Each starts with the count baseline, followed by cutoff increases of 2, 4 and 6. The rank thresholds were rounded to 0.01 from the order statistic giving the baseline selection count. The largest measured modeled rate, 1.743 × 10⁻⁹ hits per CPU second, occurred at bound 131,072 and cutoff 566. The small calibration sample and noisy timings make this an exploratory choice. It discarded the known merit 28.684134 candidate, illustrating that favorable aggregate scores can still lose useful hits.

[Held-out timing trials](holdout.tsv) reused multipliers 64,000,000 through 64,524,287 on rows 5–8, with baseline cutoffs 560, 561, 560 and 558 respectively. Each configuration ran twice per row in reversed order. The [combined table](summary.tsv) counts each window once per configuration and gives both CPU totals. The calibration and timing trials replay prior coverage and add no fresh windows.

In both tables, depth 16,384 denotes the count baseline, which still uses the short central second sieve during testing. The common model for each comparison uses the deeper full-window sieve. The three mass columns sum probabilities for the baseline selections, the same number of highest ranked windows, and the actual threshold selections. Swapped counts new members of the equal-size set. The rate column divides the final mass by the measured CPU seconds, excluding the separate evaluation run used to score both methods. Printed ranking thresholds are in units of 10⁻¹³.

## Fresh pilot

We screened **4,194,304 distinct windows** on rows 1–4, multipliers 200,000,000 through 201,048,575. Both methods ran on every window, with execution order alternated across rows. Each window counts once toward coverage. The [separation check](separate.py) establishes disjointness within this pilot and against 58 prior runs in [pursuit](../pursuit/README.md), [aim](../aim/README.md) and [early359](../early359/README.md). Pass additional campaign directories containing counts.tsv and cover/ as arguments to check them too.

| Pilot policy | Selected | Base-2 tests | CPU seconds | Modeled hits above 42.54 per CPU second | Best observed merit |
|---|---:|---:|---:|---:|---:|
| Count, cutoff 560 | 48,745 | 821,064 | 8.2305 | 1.593 × 10⁻⁹ | 18.193542 |
| Sliding, cutoff 566 | 49,085 | 834,614 | 10.2683 | 1.652 × 10⁻⁹ | 18.193542 |

Both policies found the same top gap of **6,444 at merit 18.193541879810** on row 2 at multiplier 200,930,551. [PARI certificates](gap-2-200930551.json) and [6,443 interior witnesses](gap-2-200930551.tsv) prove the primes consecutive. An overall record at the lower endpoint would have required 15,068. The [pilot data](pilot.tsv) show a 3.75% increase in modeled hits per CPU second. The sliding method missed the best count-method result on row 3. The pilot is too short to infer a stable speed gain or validate the absolute probabilities of such rare gaps.

The [pilot script](pilot.py) checks the accelerated candidate set and non-timing log counts against GMP for the 16,384-window block containing each [row maximum](pairs.tsv). The [proof replay](prove.py) independently reconstructs those coordinates and survivor counts, then verifies the winning gap of each policy. There were no hits above 24.

## Independent checks

[Python checks](check.py) rebuild the primorial origin, sieve by direct remainders, and independently sum over the nearest left prime anywhere within g of the midpoint. They enforce both prefix conditions and the required right extent in that sum. The [results](checks.txt) cover 78 scores across three second-sieve depths, with maximum relative disagreement below 6 × 10⁻¹⁵. Accelerated and GMP searches also agreed on candidates, screen counts and rejections for all 1,263 selected windows.

## Reproduction

From this directory, build using Python 3.12, GCC with C++17, GMP and the [host vector requirements](../highengine/README.md). Use a working copy as these commands overwrite the timing tables and results. CPU times and rates vary across machines. The certification script uses [cypari2](../verify/requirements.txt).

```sh
python3 -B build.py -o search
python3 -B build.py --gmp -o reference
python3 -B check.py
python3 -B bench.py --train > train.tsv
python3 -B bench.py > holdout.tsv
python3 -B summarize.py > summary.tsv
python3 -B pilot.py > pilot.tsv
python3 -B separate.py
python3 -B prove.py
```

To regenerate the endpoint and interior proofs, use `make -C ../verify` then `python3 -B prove.py --generate`. To replay the sliding method on one pilot row run

```sh
(cd ../early359 && ../window7/search 13600 1 200000000 64 566 56 131072 2.22)
```

Arguments give window length, one-based cover row, starting multiplier, number of blocks of 16,384, coarse cutoff, early-stop pairs, second-sieve bound and rank threshold. Bound 16,384 switches to the packed central second sieve and keeps ranking at the coarse bound. Threshold zero disables ranking. A negative threshold prints the multiplier, coarse and final survivor counts, and both probability scores in units of 10⁻¹³, without primality screening.
