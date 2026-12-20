# Faster short runs at 409#

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

20 December 2026

The strongest gap was **8,540 at merit 21.697258031330**, on row 128 at multiplier 51,910. We proved both [prime endpoints](r128-51910.json) and checked all [8,539 interior composites](r128-51910.tsv). The [checks](verified.txt) give the prime values and compare them with the merit list. No result improved the overall record or a listed start for its length.

The search covers **14,680,064 distinct windows** on 128 fresh 409# patterns. We measured a faster way to initialize the sieve and compared two new ways to set its four count limits. Every method used the same windows. The [main campaign](../accelerated10/README.md) continues the first 16 patterns at multiplier 114,689.

## Matched comparison

| Search | Selected | Base-2 screens | CPU seconds | Modeled records per billion CPU seconds | Rate change | Best merit |
|---|---:|---:|---:|---:|---:|---:|
| Compact | 143,445 | 2,614,578 | 43.230 | 1.8211 | +0.00% | 21.697258 |
| Phase | 143,445 | 2,614,578 | 40.508 | 1.9434 | +6.72% | 21.697258 |
| Phase with transfer | 157,852 | 2,875,437 | 45.691 | 1.9545 | +7.33% | 20.978383 |
| Phase with fit | 108,237 | 1,969,598 | 35.153 | 1.9077 | +4.76% | 20.978383 |

The [compact implementation](../compact9/README.md) and phase implementation produced the same survivor counts, final selections, test counts and candidate lines using identical count limits. The phase version saved 6.30% of the CPU time, raising throughput by 6.72%. Its throughput change is therefore independent of the probability model. The transfer and fit runs change the limits and hence the selected windows. Relative to the same compact baseline, transfer changed modeled record probability on the entire sample by +13.44% and fit by -14.81%.

One survivor changed the strongest results. The [row 128 gap of 8,540](r128-51910.json) had counts 625, 577, 528 and 487. The original limits let it through with a final maximum of 488. Transfer stopped at 486 and fit at 484. Conversely, the [row 84 gap of 8,256](r84-49371.json) had 630 initial survivors, one above the original maximum of 629. Both alternative rules found it. The new 8,540 pair has a different starting prime from the [earlier 409# pilot](../lift9/README.md), which also reported 8,540.

The [summary](summary.tsv) shows total modeled record probability divided by measured CPU time. We shuffled rows with a fixed seed and cycled through the 24 possible method orders. The first 120 rows use every order five times. The last eight account for the small imbalance in the full sample.

| Variant | Middle 95% of source resamples | Change on first 120 rows | Rows with higher modeled rate |
|---|---:|---:|---:|
| phase | +4.72% to +8.81% | +6.50% | 100 |
| transfer | +4.77% to +10.05% | +6.97% | 102 |
| fit | +2.59% to +6.82% | +4.55% | 88 |

For the resampling check, all four methods and all patterns from the same source stay together. We drew 5,000 samples of 19 sources with replacement, each giving a new ratio to the compact method. This quantifies sensitivity to the chosen sources. Each method ran once per pattern on a shared host. CPU timings, model error and rare events can all affect the ordering.

## Why setup matters at 409#

The product of primes through 409 is 553 bits long. The 569-bit profile fits just seven full blocks per cover row, so the cost of loading a new row matters. Let A = 409#, and let the first window start at B. For each prime q between 419 and 16,384 the coarse sieve must find the first row offset j where B + jA + x is divisible by q, at every wheel survivor x. Write b = B mod q, and let a be the negative inverse of A modulo q. Then j is a(b + x) modulo q.

The [new setup](phase.py) uses the extended Euclidean algorithm to get a and precomputes s = ceil(2³²a/q). For z = b + x it computes

    j = floor(q × ((zs) mod 2³²) / 2³²).

The error term (qs − 2³²a)z is nonnegative and at most (q − 1)z. Since z ≤ q + 15,198 and q ≤ 16,384, qz < 2³². Taking the high 32 bits therefore recovers the exact integer j. The [exhaustive check](check.inc) tests the same compiled loop on all 42,232,124 possible translated offsets across 1,820 tail primes, verifying each congruence and the range of j. The [results](check.txt) list the largest bound used. The later [compact strikes](../compact9/compact.inc) and primality screens are unchanged.

## Design and thresholds

The [designer](design.py) starts with the [20 earlier 401# patterns](../covers8/rows.tsv). It fixes the residue at 409 to each pattern’s original shifted center, following the [earlier comparison](../lift9/README.md). For each unmodified prime q in 257 through 283, the algorithm ranks every alternative strike for q with the 409 anchor already in place. It uses the [conditional wheel score](../lift9/rank.cpp) for a gap above merit 42.540184521014 and a prefix of 56 survivor pairs. We retained up to three patterns per source and modified prime, in descending score order, rejecting nearby or reflected classes. The [saved row counts](rows.tsv) by changed prime were 257 (1), 263 (11), 269 (8), 271 (47), 277 (32), 281 (2), 283 (27).

The [integer audit](audit.txt) verifies residues and counts, the bit limit, earlier designs and the original catalogue exclusions. The [overlap test](separation.txt) checks the production ranges and larger pilot designs. The first 409# pattern has multiplier mapping m₄₀₁ = 409m₄₀₉ + 105 into 401# design 2. Production excluded that design. The first 16 pilot patterns reappear in the production search only beyond this pilot’s final multiplier of 114,688.

The four counts follow sieving through 16,384, 32,768, 65,536 and 196,607. Any count over its limit stops a window. For an eligible window, a positive base-2 screen in the first 56 pairs of coarse survivors also stops the search. The counter includes hits from deeper sieves. These filters can miss records.

* **Compact and phase** use the [earlier 409# thresholds](../lift9/design.py), adjusting for the count n remaining after the wheel. For each stage, round the reference limit plus (n − 1,050 × 408/409) times the product of 1 − 1/q over primes q above 409 through that depth. The four reference limits are 629, 584, 544 and 490.
* **Transfer** adds 4, 3, 3 and −2 to these limits, following the [401# trial](../boost9/README.md).
* **Fit** adds 2, 2, 0 and −4, based on the first 16 anchor rows in the earlier 409# pilot. This avoids fitting to the new trial.

The [training timings](prices.tsv) force successive stage depths on four historical patterns. A least squares fit gave costs of 0.4986 microseconds per initial window, 1.5730, 1.2655 and 3.0155 microseconds per entrant at the next three stages, and 226.1915 microseconds per selection. The [grid fit](fit.tsv) tests integer count adjustments with the costs of the additional strikes and the screens independently scaled by 0.8, 1.0 and 1.2. It maximizes the minimum fraction of the best modeled rate across these nine cases. One of the training optima reaches the lower bound for the last limit. The chosen joint fit is interior.

An additional diagnostic pass in the [trial](trial.py) forces all initial survivors up to the largest first-stage limit through all four stages. It evaluates the [sliding score](../window7/rank.hpp) using the measured locations, the exact 56-pair prefix and the 409# wheel outside the window. The score assumes independent primality and the logarithm near the sample midpoint. We checked each observed stage total against this separate pass. The probability sums remain far below one expected record. Transfer was ahead of phase by only 0.57% per CPU second. Such a small difference could reflect timing variation. The timings exclude this score calculation.

## Verification and reproduction

The [paired log](paired.tsv) retains each method’s strongest pair per pattern and any further gaps at merit 24 or above. Zeroes in the merit and gap fields indicate that no pair was reported. The [verifier](verify.py) reconstructs the starts independently, directly repeats the four counts and checks the prefix length for each distinct retained pair. We also ran the [GMP verifier](../verify/gapcheck.cpp) on all 189 distinct retained pairs, using 16 additional strong bases per endpoint and checking all interiors. For every method leader we compared the complete block’s candidate output with the original setup and marking code with GMP screens. The distinct leaders have endpoint certificates in [r84-49371.json](r84-49371.json) and [r128-51910.json](r128-51910.json).

From this directory use Python 3.12 with NumPy and [cypari2](../verify/requirements.txt). The following commands check the saved material.

```sh
python3 -B design.py | cmp - audit.txt
python3 -B separation.py | cmp - separation.txt
python3 -B summary.py | cmp - summary.tsv
python3 -B verify.py | cmp - verified.txt
```

Run `bash reproduce.sh` to compile and repeat the experiment using GCC, GMP and the [AVX-512 instructions](../highengine/README.md). The script writes scratch files to build, checks all deterministic fields and compares results with the frozen cost fit to keep the policies fixed. CPU times and last floating-point digits can vary by host.
