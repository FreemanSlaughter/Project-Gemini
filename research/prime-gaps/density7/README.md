# How much could smarter early stopping buy at 359#?

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

**Keep 56 pairs when the sole objective is exceeding merit 42.540184521014.** An adaptive rule that sees the actual first positive and the surviving positions on the other side can improve modeled yield per logical test by only 0.065% over 56 pairs here. Even granting free recovery of every possible success beyond 128 pairs, the modeled gain is below 0.08%. The added logic could easily cost more than this. New coverings, better window selection and cheaper testing deserve priority. A shallower prefix still makes sense for retaining more moderate gaps.

## Calibration of the outliers

We reexamined 3,670,016,000 windows across 24 completed 359# runs. Of 33,522,068 selections, 926,672 cleared the actual early prefixes, close to the independent model’s 927,682. The best gap was [10,136 at merit 28.684134](../early359/README.md). The table compares certified results with model expectations conditional on those selections.

| Merit exceeded | Hits | Expected hits | Runs with hits | Expected runs |
|---:|---:|---:|---:|---:|
| 24 | 28 | 33.34 | 17 | 17.92 |
| 25 | 13 | 16.01 | 10 | 11.64 |
| 26 | 6 | 7.64 | 5 | 6.53 |
| 27 | 2 | 3.58 | 2 | 3.33 |
| 28 | 1 | 1.67 | 1 | 1.61 |
| 29 | 0 | 0.77 | 0 | 0.75 |
| 30.188030 | 0 | 0.30 | 0 | 0.30 |
| 42.540185 | 0 | 0.00000931 | 0 | 0.00000931 |

Seven runs produced at least two hits above 24, compared with 9.67 expected. The 95% Poisson interval for the rate above 24 is 0.56 to 1.21 times the modeled rate. The observed per-run maxima sit at an average modeled percentile of 45.3%, compared with 50% under ideal calibration. This sample provides little reason to increase the estimated extreme tail.

The [matched 20,971,520 windows](matched.tsv) tell a cautionary story at lower thresholds. With the prefix turned off there were 254 screened gaps above 14 compared with 212.65 modeled, a difference of 2.84 Poisson standard deviations. Above 18 there were 13 versus 15.50. At K = 56 there were 46 above 16 versus 37.93 and 13 above 18 versus 11.29. These are overlapping counts on identical windows. The prefix preserves the larger gaps better than the smaller ones, and a single rescaling from a lower threshold can mislead.

## Data and assumptions

The [four 359# runs in aim](../aim/counts.tsv) and the [20 runs in early359](../early359/counts.tsv) cover distinct windows. We used the actual count cutoffs and stopping prefixes. Each run reports its best gap and all retained gaps above 24. The [per-run table](rows.tsv) gives clear prefixes, logical tests, counts above 24, maximum merit and a modeled percentile for that maximum. Logical tests count known-composite skips under the second sieve. They do not include idle lanes or the cost of fallback primality checks.

For a selected window let p be the probability of primality at each sieve survivor, independently, as in [filter5](../filter5/README.md). Write f = 1 − p. Clearing the first K pairs has probability f^(2K), and the expected logical test count is (1 + f^(2K)) / p with an unlimited supply of survivors. [assess.py](assess.py) averages those two quantities over 1,024 uniformly spaced midpoint multipliers within each run. This approximates the multiplier distribution among selected windows.

For extreme-gap predictions, [sample.py](sample.py) takes the same four samples of eight blocks as [aim/estimate.py](../aim/estimate.py), totalling 524,288 windows per row. The [calculator](tails.hpp) uses the actual surviving offsets and incorporates possible endpoints outside the window with the weaker 359# sieve there. It assigns the log at each eight-block midpoint to that sample. The selected counts and probability sums at 24, 30.188030432268 and 42.540184521014 are cross-checked against both prior tables at K = 0 and at the actual K. We scale sums by the full selected count divided by the sample selected count, which differs slightly from the earlier use of all-window counts. The mid profile in [samples.tsv](samples.tsv) uses exactly the 64 blocks in each [matched replay](../early359/retention.tsv) without scaling.

The [tail table](tails.tsv) assumes the number of exceedances in each run is Poisson with mean μ from its sample. The expected number of runs containing any hit is the sum of 1 − exp(−μ). A run’s highest merit has modeled cumulative distribution exp(−μ(m)) where μ(m) counts expected exceedances above m. Under a continuous calibrated model, these values at the observed maxima would be uniform on [0,1]. They are descriptive here because gap lengths are discrete and probabilities are sampled. The observed maximum itself is a retrospective threshold. The reported Poisson interval for the normalization at 24 treats the predicted mass as fixed and inverts the two exact count tails. Simulation error, selection effects, dependence across positions and modeling error at other thresholds are excluded. These tables cannot establish the true probability of beating 42.54.

## Bound on adaptive stopping

This compares ways to decide whether to continue **at the first positive screen**, keeping the selected windows, alternating order, sieve and success model fixed. If a policy continues, it must finish the search on the other side. The cost here is logical tests only. An implementation must also pay for the initial sieve, filtering and decision logic.

For target merit M set g = floor(M log x) + 1 at the sample midpoint x. Precompute Q_s(j), the probability that the first j candidate positions on side s are all composite. The full success probability sums over the nearest left prime and requires the right prime to be far enough away. Include the case where no left prime occurs within distance g − 1.

Consider a first positive at zero-based survivor index i, side s = 0 for left, 1 for right. There were i earlier failures on its own side and i + s on the opposite side. If its distance is d, let h count opposite candidates at distances strictly below g − d. The unconditional success mass lost by rejecting this event is

    gain = p × Q_s(i) × Q_other(max(i + s, h)).

This construction counts each first positive once even when the two prefix regions together exceed the target gap. It therefore supports shorter calibration thresholds. For i < 128 the samples have enough candidates on both sides for all prefix screens. The model charges 1/p additional tests after continuing, so the unconditional cost of this event is Q_s(i) × Q_other(i + s).

Choose a test price λ = 1.314 × 10⁻¹⁴ near the rate estimated for the actual prefixes. The [adaptive rule](adaptive.tsv) continues whenever gain exceeds λ times cost and always continues after clearing 128 pairs. The **relaxed** calculation allows all success mass from those later decisions at zero additional cost. It maximizes the modeled surplus G − λT across the first 128 pairs by choosing each decision separately, giving an upper bound D on this surplus across all first-positive policies. Here G is aggregate expected hits and T is aggregate expected tests, weighted by each sample’s production exposure.

Every policy must spend at least B = Σ 1/p tests in expectation to obtain the first positive in each selected window, and at most 2B. For D ≥ 0 the best possible modeled hit rate is therefore bounded by λ + D/B. If D is negative use λ + D/(2B). This envelope is specific to the independent model, the nominal 1/p continuation cost and the measured sample. A change to the cover, window selection, order of testing or work per test lies outside it.

## Reproduction

Run from this directory using Python 3.12. The [small independent check](check.py) enumerates all 2,048 occupancy patterns of an asymmetric window at 12 thresholds and checks the bound for 1,536 policy and threshold combinations. The second command regenerates [summary.txt](summary.txt) and rewrites the derived tables using the saved samples. The remaining commands resieve the windows using GCC, GMP and the [required AVX-512 extensions](../highengine/README.md). Floating-point differences across builds are possible.

```sh
python3 -B check.py
python3 -B assess.py | cmp - summary.txt
python3 -B sample.py > replay.tsv
cmp replay.tsv samples.tsv
```
