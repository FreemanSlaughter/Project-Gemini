# Swapping fixed primes above 439#

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

20 December 2026

This trial used the [621-bit search](../beyond10/README.md) to compare three ways of fixing the same number of congruences. We searched **15,728,640 fresh windows** on 20 matched families of patterns. Each family used three different products of primes. All searches covered multipliers 10,485,761 through 10,747,904 with 15,200 positions per window. We used the same four sieve depths and a prefix of 56 pairs.

The four-prime exchange increased the estimated probability sum by 1.67% over 439# and modeled hits per measured CPU second by **1.44%**. The gain in rate ranged from 0.17% to 2.68% across the two timing passes. The central 95% range after resampling anchor groups ran from a 1.18% loss to a 4.12% gain. The two-prime exchange lost 0.53% in rate. These results support a larger replication before choosing the four-prime method over a full primorial.

| Fixed-prime set | Selected | Base-2 tests | Mean CPU seconds | Modeled records per billion CPU seconds | Best proved gap | Merit |
|---|---:|---:|---:|---:|---:|---:|
| 439# | 52,623 | 1,051,279 | 18.678 | 1.611 | [8,338](base.json) | 19.425983 |
| 449# with two omissions | 53,447 | 1,069,288 | 18.983 | 1.603 | [9,300](pair.json) | 21.663869 |
| Four exchanges from 439# | 52,422 | 1,056,252 | 18.722 | 1.635 | [10,318](beam.json) | 24.016157 |

Each arm covered 5,242,880 distinct windows. The four-prime selection increased estimated probability for 14 of 20 matched parents. The small sample cannot establish how often any of these methods breaks the overall merit record.

## Strongest gap

The four-prime exchange produced the best result. [Row 51](rows.tsv#L52) in family 17 removes 409, 419, 421 and 439 from the fixed product and adds 443, 449, 461 and 521. The product is about 1.50836 times 439#. At multiplier 10,571,995 this gave a **gap of 10,318 at merit 24.016156862939**. The endpoints were at offsets 1,557 and 11,875. Its [PARI certificates](beam.json) and [10,317 interior witnesses](beam.tsv) established consecutive primes. We used 10,070 proper divisors and 247 strong compositeness witnesses. The listed merit for this length was 33.903964546556. At this lower prime, the least even gap for an overall record was 18,278.

| Sieve depth | 16,384 | 32,768 | 65,536 | 196,607 |
|---|---:|---:|---:|---:|
| Row 51 limit | 621 | 576 | 536 | 478 |
| Best window’s survivors | 601 | 572 | 531 | 465 |

The [verified table](verified.txt) gives the lower prime and the required overall gap for all three leaders. Across all 60 rows the search reached 158,492 selections, stopped 156,666 in the prefix, performed 3,176,819 base-2 tests and skipped 922,023 tests because of known divisors. Row 51 was the only result above merit 24. No row leader improved the listed merit for its gap length.

## Choosing the fixed primes

The control uses 439#, the product of all primes through 439. In the [pattern table](patterns.txt), each line gives the offset count and one value for each prime through 541 in ascending order. A fixed prime q has a residue r. For the product A of fixed primes, choose B in [0, A) satisfying B ≡ −r modulo q for each such q. The search window starts at mA + B. When the table shows −1, q is a variable prime. It stays out of A and enters the initial sieve through 16,384. Every prime above 541 is also variable.

We started with 20 [401# patterns](../covers8/rows.tsv). The added residues are the original pattern’s anchor reduced modulo each new prime. We changed the residue for 211 to create a new class. The [design search](order.cpp) ranked every non-anchor choice for 211 on the 439# control. It used the highest-ranked option still separated from earlier patterns and from already chosen families. This step favors the control.

| Arm | Design |
|---|---|
| base | Keep all primes through 439. |
| pair | Add 443 and 449. For every pair of old primes from 373 through 439, try removing both and keep the best-scoring product. |
| beam | Retain the best eight products from the pair step. From each, try all ways of dropping one more old prime and adding a prime from 457 through 541. Retain the best twelve intermediate designs and repeat for one further exchange, excluding already-used primes. Keep the best design with A/439# between 1.48 and 2.85. |

This last search can recover a design whose first two exchanges alone scored below the best pair. It does not enumerate every possible four-prime swap. All three arms share the new 211 residue within each family. The [design audit](audit.txt) checks the actual multiplier ranges by integer arithmetic. The three intervals of absolute window locations within each family are disjoint. Different families are separated by over a million positions modulo 359#, even allowing reflection. The [concurrent search check](disjoint.txt) also compares each new family with 678 distinct prior and concurrent projections modulo 359#.

## Why compare these scores?

Let L be the logarithm of the approximate window location at the midpoint of the multiplier range. The [design model](order.cpp) gives every unstruck position prime probability p equal to the product of q/(q−1) over fixed primes q, divided by L. It uses target g = 1 + floor(42.540184521014 × L). It approximates the early stop by requiring k initial positions per side to be composite, where k is 56 divided by the survival fraction for variable primes through 16,384, rounded to the nearest integer.

For each possible nearest prime to the left of the midpoint, let i count the left candidates closer to the midpoint. Let j count the positions on the right that must be composite to reach length g and pass the prefix test. We count only i ≥ k and require j ≥ k. This left endpoint contributes p(1 − p)^(i+j). The tail includes the chance that no left candidate is prime within the target length and the first k candidates on the right are composite. Summing gives the design score. This score determines which patterns enter the trial. It does not use the later measured survivor counts.

We [transferred the limits](design.py) from the accelerated 401# policy. At each sieve bound d, let v denote the product of 1 − 1/q over variable primes through d. Let v₀ denote the corresponding product for 401#. For n offsets surviving the new fixed congruences, the limit is the nearest integer to

    t + nv − 1050v₀,

where t takes the values 633, 587, 547 and 488 at d = 16,384, 32,768, 65,536 and 196,607. This adjusts for the expected count shift at each depth while preserving the original distance from the mean in units of positions. A count above the limit ends a trial. Once all counts pass, the search alternates left and right from the midpoint. A positive base-2 screen in the first 56 pairs of initial sieve survivors stops the search. Later sieve strikes still count toward this prefix. These filters and pseudoprimes can hide long gaps.

The [pilot](pilot.py) ran all 60 patterns through the [compact sieve](../compact9/README.md). A separate diagnostic pass scored the selected windows. The [conditional probability calculation](../window7/rank.hpp) uses exact surviving positions and the exact 56-pair prefix in each selected window. The interior uses the product of q/(q−1) through 196,607 in its prime probability. The exterior uses only the fixed primes, including the nonconsecutive set for each arm. The [builder](build.py) changes both the strikes and the probability model to reflect the same set of primes. All estimates assume independent primes after sieving. Neither these samples nor the model establish actual record frequencies.

## Checks and reproduction

The [first timing pass](pilot.tsv) shuffled parent patterns and cycled through the six permutations of arm order. The [second timing pass](reverse.tsv) reversed this schedule. It required identical reported pairs, stage counts, test counts, skipped tests and stop counts. CPU timings exclude the diagnostic scoring pass. Each window contributes once to the probability sum. The denominator is the mean CPU time for the two search passes.

The [summary](summary.txt) groups parents by their 11 distinct anchor values. We resampled these 11 groups with replacement 10,000 times, preserving the pairing of all methods for an anchor. The reported range contains the central 95% of the resulting rate ratios. The last columns omit each anchor in turn. Both checks measure sensitivity to the chosen patterns and timings. They do not quantify uncertainty in the prime model.

The [verification script](verify.py) reconstructs all 60 row leaders, independently sieves their windows by modular division at the four depths and checks the prefix positions. The full replay also tests each pair’s endpoints using GMP and 16 fixed strong tests and checks the interior with [gapcheck](../verify/gapcheck.cpp). We saved PARI certificates and full witnesses for the three arm leaders. The [winning blocks](checks.txt) were repeated using GMP and the original marking loop instead of the accelerated implementation. All printed pairs and counters agreed. A scalar probability calculation for each of these three leaders agrees with the scoring implementation to relative error below 10⁻¹⁰.

From this directory use Python 3.12 and [cypari2](../verify/requirements.txt) to regenerate the summaries and verify the proofs.

```sh
python3 -B design.py | cmp - audit.txt
python3 -B design.py --other ../accelerated10 ../fresh401 ../opt409 ../beyond10 ../swap409 ../broad10 | cmp - disjoint.txt
python3 -B summary.py | cmp - summary.txt
python3 -B verify.py | cmp - verified.txt
```

Run `bash reproduce.sh` for the full search and proof replay. It needs GCC, GMP and the [AVX-512 extensions](../highengine/README.md) on x86-64 Linux. New timings remain in the build directory.
