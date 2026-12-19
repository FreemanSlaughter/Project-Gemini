# Choosing 379# windows under uncertain testing costs

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

**Eight [new patterns](cover/custom.14400.379) give 880,803,840 windows of width 14,400.** The [row table](rows.tsv) gives cutoffs of 591, 593, 591, 591, 590, 592, 593 and 593 at a prefix of 56 pairs. These windows span multipliers 1 through 110,100,480 in 6,720 blocks per row. The scanner needs up to 536 bits. The [minimum even gap for the overall record](../target42/threshold.py) rises from 15,012 near the first window to 15,798 near the last. The search can follow an endpoint outside the window.

We tried changing three residues at a time and selecting windows for resilience to uncertain costs. **Neither change showed a clear advantage.** The strongest designs all changed just one residue. Choosing cutoffs that tolerate uncertainty in test cost increased the number of selections by 9.62% in a sample of 8,388,608 sieved windows. It increased modeled probability of beating the record by 7.57%. The estimated yield per CPU second barely changed.

## Design

1. [Adapt the previous optimizer](prepare.py) to 379#. For each reduced residue modulo 210 up to reflection, start with a common origin for primes above 7. Try every single change at those primes. Keep the best 48, combine changes at different primes and keep the best 32 pairs. Extend these with each single change at a third prime and keep 24 triples. The initial [ranking model](../wheel5/base.h) uses four multiplier midpoints, merit 42.541 and a nominal selection fraction of 1%. Keep 600 candidates across all classes and align each by shifting up to 1,350 positions in steps of 90, then up to 80 more in steps of ten.
2. Exclude close matches to earlier searches. Of 600 candidates, 460 passed. The [change counts](changes.tsv) show 360 singles, 87 pairs and 13 triples. At width 14,400 the best modeled rates for these groups were 1.349, 1.318 and 1.318 × 10⁻⁹ hits per CPU second, respectively. The groups had unequal sizes and the search covered only a fraction of the possible pairs and triples.
3. [Recompute rates](../shape6/README.md) at five widths, from 13,600 to 15,200 by 400. Use 16 multiplier midpoints, merit 42.540185 and 56 prefix pairs. The covariance model for primes 383 through 16,384 estimates the distribution of survivor counts. Consider cutoffs from the mean minus 2.70 standard deviations to the mean minus 1.95 standard deviations, rounding both endpoints down. For c offsets coprime to 379#, charge 0.555 × c / 1,098 microseconds per window plus 6.5, 8.5 or 10.5 microseconds per expected logical test. These costs are assumptions.
4. [Compare two rules](choose.py) for choosing rows and cutoffs. The nominal rule ranks by expected hits per CPU second at 8.5 microseconds per test. The robust rule divides each rate by the best rate at that cost among all eligible candidates, widths and cutoffs. It ranks by the minimum relative rate across all three costs and the proposed cutoff shifted by −1, 0 and +1. Both rules consider center cutoffs with both neighbors available. Both keep eight rows with distinct sets of changed primes, subject to separation checks.
5. The [width comparison](sweep.tsv) favored 14,400 by both criteria. The two rules picked the same eight patterns at that width. Their cutoffs differed in four rows. We fixed the robust choices for the search. The row table reports the fraction of selected windows, fraction of modeled hits kept, predicted hits per window and estimated hits per CPU second at 8.5 microseconds per test.

Each cover line gives the initial count c followed by one forbidden residue r(q) for each prime through 379. The left edge is m × 379# + B with 0 ≤ B < 379# and B + r(q) divisible by q. The [audit](audit.txt) checks every c by direct gcd. It requires more than a million positions of separation, including reflection, from 11 catalogue starts of 154–162 digits and all other new starts modulo 379#. It also checks 32 previous rows modulo 359# and 56 rows modulo 367#, including the [additional 367# classes](../next8/cover/custom.13800.367). This checks only the listed data.

## Testing the cutoff decision

The [sample](holdout.tsv) used 32 blocks per row centered at one quarter and three quarters of the multiplier range. The [conditional model](../filter5/README.md) evaluates actual sieve survivors using the logarithm near each batch midpoint. These windows also belong to the production runs. They add no extra search volume.

| Cutoff rule | Selected | Expected logical tests | Expected hits above 42.540184521014 | Hits per CPU second at 6.5 µs | At 8.5 µs | At 10.5 µs |
|---|---:|---:|---:|---:|---:|---:|
| Nominal | 94,950 | 2,043,196 | 2.882 × 10⁻⁸ | 1.640 × 10⁻⁹ | 1.330 × 10⁻⁹ | 1.119 × 10⁻⁹ |
| Robust | 104,088 | 2,239,837 | 3.100 × 10⁻⁸ | 1.644 × 10⁻⁹ | 1.329 × 10⁻⁹ | 1.115 × 10⁻⁹ |

The [sensitivity table](summary.tsv) shifts every cutoff together by up to two. The table uses total modeled hits divided by total estimated CPU time. At the chosen cutoffs, the robust rule's advantage ranged from −0.41% to +0.28%. Under shifts of at most one and all three costs, its worst rate relative to the best aggregate rate in the table at each cost was 98.02%, compared with 98.51% for the nominal rule. These tiny differences can easily be explained by model or sampling error. Both estimates assume independent prime occurrences among eligible positions. Both cutoff rules and the early stop can miss record gaps. The sample only evaluates probabilities and does not certify any primes.

## Reproduction

Use Python 3.12 and GCC with C++17 from this directory. The first two commands verify the cover and regenerate the design in an isolated build directory. Floating point output may differ across compilers.

```sh
python3 -B choose.py .. | cmp - audit.txt
bash reproduce.sh ..
python3 -B summarize.py | cmp - summary.tsv
```

To repeat the survivor comparison, use GMP and the [vector engine requirements](../highengine/README.md).

```sh
mkdir -p build
python3 -B ../filter5/build.py --wheel 379 --model -o build/model
python3 -B sample.py build/model | cmp - holdout.tsv
```

For one production row, build and run the [packed second sieve](../cheap6/README.md).

```sh
python3 -B ../cheap6/make.py --wheel 379 --packed -o build/packed
build/packed 14400 1 1 6720 591 56 196607 600
```
