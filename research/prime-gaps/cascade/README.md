# Taking the staged sieve to 634,650,624 fresh 367# windows

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

19–20 December 2026 UTC

We applied the [four count limits](../rank8/README.md) to 18 new patterns at 367#. Our best result was **gap 11,310 at merit 31.645739917120** in run k11, multiplier 13,464,521. The [endpoint certificates](proofs/k11-13464521.json) and [interior witnesses](proofs/k11-13464521.tsv) prove that these primes are consecutive. This gap needed 3,894 more positions to exceed the overall merit record at its starting prime.

Of 20 [certified results](results.tsv), **5** would have failed the original survivor cutoff on the same rows. All seven results above merit 24 also passed the original cutoff. The strongest of the five additional results was [gap 8,416](proofs/k2-4685079.json) at merit 23.617998980278 on k2. Its 568 initial survivors exceeded the original maximum of 567. The new first stage accepted up to 574.

## How the new selection worked

We returned to the [367# candidate pool](../larger7/README.md). The [selector](choose.py) excludes all 56 earlier 13,800-wide 367# rows and 12 more 14,000-wide rows. It also excludes the projections of the 28 new 379# and 401# rows, plus earlier 359# patterns and catalogue starts. As in [the preceding selection](../next8/README.md), it checks separation of more than one million including reflections. The [ranking](rows.tsv) uses the original production model, before the new selection rule is applied.

Every row has an original cutoff c. The initial count allows seven more survivors than c. Subsequent limits are the nearest integers to c times 534/569, 497/569 and 450/569. Each count uses all 13,800 positions. The search stops as soon as a count exceeds the corresponding limit.

| Sieve depth | Windows passing |
|---|---:|
| 16,384 | 27,419,852 |
| 32,768 | 15,101,543 |
| 65,536 | 9,288,598 |
| 196,607 | 6,410,911 |

The initial sieve still defines the prefix of 56 pairs. A positive base-2 screen within the prefix stops the window. Strikes from deeper sieves count toward this prefix. Across [18 runs](counts.tsv), the search executed 105,975,268 base-2 screens, skipped 29,905,861 known composites and stopped 6,383,063 windows during the prefix. The method can discard long gaps.

## Matched comparison

We compared both rules on the same [sample of 9,437,184 windows](estimates.tsv). The original cutoff kept 126,149 windows. The staged cutoff kept 95,420, including 39,211 outside the original selection. This reduced selection by 24.36% and increased modeled above-record probability by **5.47%**. These are counts and probability sums on identical windows. We did not rerun both primality searches on all 634,650,624 windows. The [earlier held-out pilot](../rank8/summary.tsv) measured the CPU cost of both rules on six different rows.

### Why the original prefix model missed

The [original prefix model](../frontier/early-check.tsv) predicts 24,751 completions on these rows. Its calculation assigns the same probability to every survivor through 16,384, independent of the deeper counts. That assumption is inappropriate for the staged selections. These windows were chosen because many additional positions had small factors. Of the 112 prefix positions, an average of 87.32 remained after the deeper strikes on 95,420 sampled selections.

We [recomputed the prefix counts](condition.tsv) with the additional strikes. For r remaining positions and L equal to the natural logarithm of the window start, the estimated chance that all r are composite is (1 − A/L)ʳ, where A is the product of q/(q−1) over primes q through 196,607. We averaged this over sampled selections and scaled by the number of actual selections in each row. The resulting expectation was **27,883**, compared with **27,848 observed**. This is a check on short prefixes. The close agreement does not establish the accuracy of an extreme-gap estimate.

The [stage totals](stages.tsv) scale the two sample probability sums to the full runs. The comparison uses measured survivor positions through 196,607 in the window, the fixed wheel outside it and independent prime probabilities. Counts for the certified pairs were checked again by ordinary modular division. The [block comparison](build-check.txt) repeats every block contributing a proof using both the accelerated and GMP screens. For the full experiment, see the [combined report](../frontier/README.md).

## Reproduction

From the parent directory, use Python 3.12 with [cypari2](../verify/requirements.txt).

```sh
python3 -B cascade/run.py audit_runs
python3 -B cascade/run.py checks | cmp - cascade/stages.tsv
python3 -B cascade/run.py targets | cmp - cascade/targets.tsv
python3 -B cascade/run.py prefixes | cmp - cascade/prefixes.tsv
```

These commands require GCC, GMP and [AVX-512](../highengine/README.md). Run them on a copy. The selector regenerates the cover. The numerical model can vary slightly across builds.

```sh
bash larger7/reproduce.sh
(cd cascade && python3 -B choose.py .. ../larger7/build/replay/build | cmp - rows.tsv)
python3 -B cascade/experiment.py compare | cmp - cascade/build-check.txt
python3 -B cascade/experiment.py estimate | cmp - cascade/estimates.tsv
python3 -B cascade/condition.py | cmp - cascade/condition.tsv
```

For a full rerun, these commands replace the logs and regenerate the tables used in verification. The search runs four workers and needs the earlier results including frontier for comparisons.

```sh
python3 -B cascade/experiment.py scan
make -C verify
python3 -B cascade/run.py audit_runs --generate
python3 -B cascade/run.py checks > cascade/stages.tsv
```
