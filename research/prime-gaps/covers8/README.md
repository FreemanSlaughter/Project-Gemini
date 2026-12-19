# Covering intervals with 401#

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

[Twenty residue patterns](cover/custom.15200.401) support windows of 15,200 integers starting at m × 401# + B. The first value on a line counts offsets left unstruck. Each remaining value gives a residue r for the next prime q through 401, in order. The canonical start B lies in [0, 401#) and satisfies B + r ≡ 0 modulo q.

The [integer checks](audit.txt) give 544 bits for 401# and room for 2,891 complete blocks of 16,384 windows per pattern from m = 1 with a 569-bit profile. Across all these windows, the [minimum gap for a strict win](../target42/threshold.py) at a lower endpoint inside the window ranges from 16,028 to 16,778. Even the low end exceeds the width, so the scanner has to follow an endpoint outside the covered interval to detect an overall record.

## Design experiment

Two generators each kept 768 patterns. Both started from an origin of 7,600 and shifted it in steps of 75 up to 1,500 places either way, then refined the best shift within 70 positions in steps of five. The first pass used four multiplier midpoints, a nominal 1% selection fraction and target merit 42.541.

- **210** uses [adapted source](prepare.py) from the [331# optimizer](../wheel5/README.md). For each reduced residue modulo 210 up to reflection, it tests one changed strike above 7 at a time. It retains 60 changes, then up to 48 pairs of changes at different primes.
- **210r** [adds a prime factor](alternative.cpp) to the denominator to explore more small-prime configurations. For each prime r from 11 through 41 it tests every reduced residue a modulo 210r up to reflection. At primes dividing 210r the initial strike is the origin minus a, and elsewhere it is the origin, all modulo the corresponding prime. For each other prime above 7 it finds a replacement strike that removes the largest weighted count of survivors. Positions at distance d ≤ 10,800 from the center have weight min(4,096, 10,800 − d). The generator scores the original configuration and the ten single changes with greatest net weight saved, accounting for positions uncovered.

The [second pass](../shape6/evaluate.cpp) estimates the chance of exceeding 42.540185 at 16 multiplier midpoints between 1 and 33,554,432. It models sieving from 409 through 16,384 with pairwise covariances, then applies the [survivor-count approximation](../shape6/README.md) and a 56-pair early stop. The assumed cost in microseconds is 0.555 × unstruck offsets / 1,098 plus 8.7 per expected logical base-2 test. These constants are estimates. The candidate count cutoff is optimized separately for each pattern.

| Pool | Mean of the 20 highest modeled record rates per CPU second |
|---|---:|
| 210 | 1.52755 × 10⁻⁹ |
| 210r | 1.14657 × 10⁻⁹ |

The [comparison](comparison.tsv) favors 210 under this search budget. The generators explored different numbers and kinds of changes, so the 24.9% deficit for 210r does not rule out other strategies for larger denominators. Rescoring the first 128 patterns of the 210 pool at ten widths gave the highest mean at 15,200. The mean at 15,600 was only 0.031% lower. Those patterns were chosen at 15,200 before varying width.

## Selection and checks

The [selection table](rows.tsv) gives the source pool and row, shifted origin, changed primes above 7, initial unstruck count, cutoff after sieving, estimated selection fraction, predicted hits per window after both filters and predicted hits per CPU second. The [selector](rows.py) keeps distinct sets of changed primes and requires a separation of more than one million positions, allowing reflections. It checks 141 catalogue starts with 164–172 digits and the other selected rows modulo 401#, 32 earlier start classes modulo 359#, and 56 start classes modulo 367# including [the new 367# patterns](../next8/README.md). It recomputes all unstruck counts by gcd. These exclusions only cover the specified data.

At 2,048 blocks per row there are 671,088,640 windows. Summing estimated hit probabilities gives about 2.84 × 10⁻⁶ expected overall records at that volume. This is a design estimate based on independent prime occurrences and an approximate count distribution. Both the count cutoff and early stop can miss a record. A base-2 hit still needs independent verification.

## Reproduction

Use Python 3.11 or later and GCC with C++17. The first command audits the saved patterns. The second rebuilds the generators, rescoring tables and selected patterns under `build/replay`, then compares them byte for byte. Floating point output can differ across compilers and hardware.

```sh
python3 -B rows.py .. | cmp - audit.txt
bash reproduce.sh ..
```
