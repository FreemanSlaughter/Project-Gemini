# Stopping a gap search after a prime near the midpoint

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

A gap straddling the midpoint is unlikely to beat the overall merit record if one endpoint lies very near that midpoint. In that case the other endpoint would have to lie far beyond the edge of the carefully sieved interval. The new search stops on the first positive base-2 screen among the first K candidate pairs, trying the nearest left position, nearest right, second left, second right, and so on. The original search continues if all 2K tests are negative. This saves many tests on ordinary gaps. **It may discard record gaps.** The original fallback still applies when a side runs out of positions.

## Measurements

The [summary](summary.txt) uses the same multiplier ranges in both [forward](timings.txt) and [reverse](timings-reverse.txt) run orders. Each row below uses mean CPU time of the two executions. Counts and timings are observations. The last two columns are model estimates relative to the same cutoff with K = 0.

| Wheel and window | Cutoff | K | Selected | Screens | CPU s | Retained above 42.54 | Retained above 30.19 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 331# × 13,900 | 582 | 0 | 4,925 | 184,828 | 2.121 | 100% | 100% |
| 331# × 13,900 | 582 | 30 | 4,925 | 95,891 | 1.412 | 99.79% | 98.35% |
| 137# × 4,450 | 212 | 0 | 57,490 | 1,030,961 | 0.986 | 100% | 100% |
| 137# × 4,450 | 212 | 9 | 57,490 | 576,185 | 0.629 | 99.87% | 99.37% |

The 331# benchmark used 1,048,576 windows from row 1. The 137# benchmark used 1,572,864 windows from row 4, including the [previously found gap of 3,844](../record-3844/README.md), which both configurations recovered. These are calibration runs over previously searched ranges. No overall record appeared in the benchmarks. With K = 30 at cutoff 582, the estimated number of hits above the overall record per CPU second increased by a factor of 1.50. At cutoff 585 it rose to 1.00 × 10⁻⁹, compared with 4.59 × 10⁻¹⁰ for the old cutoff 578 and K = 0. Changing both parameters contributes to this second comparison. The absolute rates depend on unverified assumptions about rare events. Machine load also affects the comparisons.

## Conditional model

The [scorer](profile.hpp) uses the actual survivor coordinates for each window. Let L be the logarithm of the midpoint of the range, and take the target gap g = floor(ML) + 1 for M equal to the overall record 42.540184521014 or the previous search best 30.188030432268. It approximates prime occurrences as independent, with probability 1 / (L × product of (1 − 1/q)) at every unstruck position. The product covers primes q through the last sieve bound inside the window and only through the primorial bound outside it. All other positions are composite. These approximations are for search selection, unsuitable for deciding whether an actual gap qualifies.

Let x ≥ 1 and y ≥ 0 be distances of the nearest left and right primes from the midpoint. For each possible x < g, sum the probability that the left prime is exactly x away times the probability that all right distances below g − x are composite. Add the probability that all left distances below g are composite. The same sum in reverse must agree. To evaluate early stopping, subtract the contribution from the first K left positions and the contribution from the first K right positions. These two sets of qualifying gaps are disjoint when the sum of the Kth candidate distances is below g. The scorer checks that condition and that both sides contain at least K candidates.

For independent per-screen prime probability p and unlimited survivors on each side, expected screens are (1 + (1 − p)^(2K)) / p. This includes testing up to the first positive among 2K positions and a full two-sided search if none is positive. The [137#](estimate137.txt) and [331#](estimate331.txt) tables give cumulative selected counts, expected screens, then sums of modeled event probabilities at both thresholds.

## Reproduction

Use the hardware and GMP requirements in [highengine](../highengine/README.md). The [builder](build.py) adds the filter to that source and rejects unexpected changes to the parts it modifies. From this directory run

```sh
python3 -B build.py --wheel 331 -o early331
python3 -B build.py --wheel 137 -o early137
python3 -B check.py | cmp - check.txt
python3 -B bench.py > timings.txt
python3 -B bench.py --reverse > timings-reverse.txt
bash evaluate.sh
python3 -B summary.py
```

The scripts overwrite benchmark and estimate files. The [independent Python checks](check.txt) rebuild the sieve offset by offset, repeat the base-2 tests with Python integers, and verify all printed pairs and the counts of selections, screens and early rejections for the four blocks. No external network is needed.

The command-line arguments of a search build are LENGTH, one-based ROW, first multiplier, BLOCKS of 16,384, CUTOFF, and K. Use a working directory containing the file `cover/custom.LENGTH.WHEEL`. For example, from this directory run

```sh
bin=$(pwd)/early331
(cd ../pursuit && "$bin" 13900 1 2568339840 64 582 30)
```

The final count after `rejected` in each progress line counts early stops. The output has the same candidate format as the base search. The builder also accepts 97, 131, 359, 367 and each prime from 373 through 409. See [highengine](../highengine/README.md) for the corresponding arithmetic limits. Add `--gmp` for the GMP reference screen or `--model` to produce the probability table. A model build takes the same arguments, using the cutoff as an upper limit and evaluating a range of K regardless of the last argument. Add `--include24` to `--model` to also score the lower calibration threshold of 24. Use the model's standard output for counts, since the search loop in this build does no endpoint screening.
