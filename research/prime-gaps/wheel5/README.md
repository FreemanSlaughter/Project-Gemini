# Searching 331# classes with a shorter sieve

The [eight rows](cover/custom.12000.331) target merit above 42.541 near multiples of 331#, the product of the primes through 331. The design range is 2,500,000,000 ≤ m < 2,700,000,000. Each row begins with the number of uncovered offsets, followed by one excluded residue r(q) per prime through 331. Let B be the integer in [0, 331#) satisfying B ≡ −r(q) mod q for each prime. The sieve window starts at B + m × 331#.

The strongest candidate classes at the [earlier width](../covers331/README.md) covered 13,900 integers. The new width of 12,000 reduces the sieve cost. A record here requires a gap of roughly 13,930, so at least one endpoint must lie outside this window. The [search engine](../highengine/README.md) can extend either side. For each row, use the following maximum count of survivors after sieving through 16,384.

| Row | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Cutoff | 489 | 490 | 488 | 488 | 488 | 486 | 489 | 490 |

## Selection

1. Start from the 24 reduced residues modulo 210 up to reflection. For each of these, try all single changes of an excluded residue for a prime from 11 through 331. Combine the leading 48 changes in pairs on different primes, retaining 24 pairs in addition to the singles.
2. For the leading 1,000 patterns move the nominal center up to 900 places in steps of 60. Then test all shifts within 59 positions of the best coarse alignment. This stage uses four multiplier midpoints and an approximate variance proportional to the number of uncovered offsets.
3. Reassess each chosen alignment at 40 multiplier midpoints with the [refined model](eval.cpp). Retain at most one pattern per set of changed primes and exclude classes within one million of the catalogue starts, prior classes, already selected classes or their reflections modulo 331#. Rows 6 and 7 change two primes in addition to 2, 3, 5 and 7.

The [ranking table](rows.txt) gives row, uncovered count, changed primes, nominal center, cutoff, selection fraction, predicted retention of high-merit hits, raw probability, probability of selection and a hit jointly, then modeled hits per CPU second. The [refined table](merit42.txt) includes cutoffs targeting 0.2% and 0.3% selection. Rounding the cutoff to an integer changes these fractions.

## Interpreting the model

For each possible nearest left prime in the last g − 1 positions before the midpoint, the model requires the following g − 1 positions to be composite. If there is no such left prime, that alone suffices for gap length at least g. The model sums these mutually exclusive events, using independent prime probabilities at uncovered offsets. It adjusts their weights for the sieve cutoff via a normal approximation with a continuity correction. The unconditional survivor variance accounts for pairwise covariance under uniform sampling modulo the product of the sieve primes. The conditional mean shifts with the covariance between interior survival and total survivors. The conditional variance stays fixed.

The cost in microseconds per window is modeled by 0.58 × uncovered count / 1,030 plus 313 × selection fraction. The latter coefficient corresponds roughly to 38 tests at about 8.2 microseconds each. These are estimates for ranking designs. Neither the extreme tail probabilities nor the cost model establish a search result.

The [width comparison](widths.txt) applies the same cost and probability model to rows 1–4 of both sets. Columns ending in 002 and 003 use target fractions of 0.2% and 0.3%. The units are modeled hits per CPU second.

| Design | Width | Target fraction | Modeled rate |
|---|---:|---:|---:|
| Previous rows and original settings | 13,900 | 0.2% | 4.765 × 10⁻¹⁰ |
| Previous rows with a looser cutoff | 13,900 | 0.3% | 5.306 × 10⁻¹⁰ |
| Previous rows with both settings changed | 12,000 | 0.3% | 5.425 × 10⁻¹⁰ |
| Fresh rows at the chosen settings | 12,000 | 0.3% | 5.402 × 10⁻¹⁰ |

The projected 13.4% gain over the original settings comes from the cutoff and width. At matched settings, the new rows score about 0.4% below the earlier rows and provide separate search regions. The small modeled differences need experimental validation.

## Checks

The [audit](audit.txt) checks the counts by direct greatest common divisors and verifies separation between classes. It compares against [396 catalogue starts](excluded.txt) of 141 through 144 digits, all 22 explicit 331# expressions in the frozen SQL, the [eight earlier 13,900 classes](previous.txt) and the two [pilot classes](../othermerit/README.md). This cannot exclude independent unpublished searches.

From this directory, run `python3 -B audit.py ../records/allgaps.sql` to repeat the audit. Run `bash reproduce.sh` on Linux with Python 3 and a C++17 compiler to regenerate and compare the rows, rankings and width comparison in a separate staging directory. The optional commands measure properties of the input classes only. Actual gaps require endpoint and interior verification.
