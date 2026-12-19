# Searching larger primorials

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

The search compared sizes on both sides of the 517-bit limit for the existing vector Fermat test. The 359# family fits that implementation and has a greater modeled chance per window than 331#. The 1277# pilot tests whether a still larger predicted chance per window compensates for a much slower probable-prime test. A symbol such as 359# means the product of all primes through 359.

## Selecting the size

[explore.cpp](explore.cpp) scans prime bounds p from 300 to 2,999 with p mod 25 below 6. A prospective window is centered on a multiple of p#/D congruent to u mod D, with D drawn from 30, 210, 2310 and 30030. It scans u coprime to D up to D/2, capped at 150 for the largest D. For the initial comparison, the natural logarithm L of the center is approximated by ln(p#) + 18. The assumed prime probability at a position coprime to p# is p# / (φ(p#) L). Other positions are struck. Let g = floor(42.5402 L) + 1. The model sums over the nearest left prime, requiring composite offsets in the next g − 1 positions. It includes the probability that every offset among the g − 1 positions to the left of center is composite.

The columns of [explore.txt](explore.txt) are p, L, D, winning u, survivors in the central interval, modeled chance of a sufficient gap, that chance divided by L/330 and that chance divided by (L/330)³. The last two approximations compare linear and cubic cost growth. For p = 1277, D = 2310, u = 643 the model gives 3.97 × 10⁻¹² per unfiltered center. This was the highest cubic-cost score in the sample. The cost assumptions omit differences between implementations and the number of tests per candidate. The following pilot checks those limitations.

## Eight 359# rows

[prepare.py](prepare.py) adapts the [331# optimizer](../covers331/README.md) for 15,200 consecutive integers. The [rows](cover/custom.15200.359) give the survivor count followed by one excluded residue per prime q through 359. For each row choose 0 ≤ B < 359# so that B ≡ −r(q) mod q. The first integer of window m is m × 359# + B. Each pattern starts with one of the reduced residue choices modulo 210 and perturbs one larger prime. We use four multiplier midpoints from 3 billion to 13 billion for the initial ranking. All four are below the 517-bit ceiling. The ranking multiplies the estimated rate above 42.541 by a secondary rate above 30 raised to 0.06. Its output in [rows.txt](rows.txt) gives the row, count, changed prime, nominal central offset, two raw modeled probabilities and minimum separation.

The [audit](audit.txt) checks the residue counts by gcd, confirms that every row fits 517 bits up to m = 12 billion, and checks separation from other selected classes and from catalogued starts with 152 to 157 digits or explicit 359# expressions. It uses circular distance modulo 359# including reflection. The check cannot exclude earlier unpublished searches.

The refined [42.541](merit42.txt) and [30.18803](merit30.txt) estimates average forty multiplier midpoints between 3 and 12 billion. [Cutoffs](cutoffs.txt) target selection fractions of 0.2% and 0.5% after sieving through 16,384. At the tighter cutoff the estimated chance of an overall improvement per window including selection is 7.29 to 7.77 × 10⁻¹⁶, compared with about 5.6 × 10⁻¹⁶ in the prior [331# experiment](../pursuit/summary.tsv). The estimates assume independence at unstruck positions plus a normal approximation for counts conditional on the gap. They omit any early stopping after screening begins. Different multipliers, survivor cutoffs and early stopping require separate estimates.

## Pilot at 1277#

[pilot.cpp](pilot.cpp) centers the interval at (2310m + 2003) × 1277# / 2310, which has residue 643 modulo 2310. It considers m = 63,119,791 through 65,216,942 inclusive in 128 blocks of 16,384. At the upper edge the design target of 42.541 requires a gap of 52,806. A central interval of 52,806 positions leaves 2,791 survivors after the 1277# sieve. The combined sieve strikes multiples of larger primes through 16,384. The program follows the one window with fewest survivors per block, breaking ties toward the lower multiplier.

For each selected window, estimate the chance of a gap over 42.541 as in the initial scan, now using the actual estimated log of that center. Within the core the assumed prime probability at an unstruck position is 1 / (L × δ), where δ is the product of (1 − 1/q) for primes q through 16,384. Beyond the core the model uses only the 1277# sieve. The program then tests the nearest possible positions in each direction using GMP base-2 exponentiation and probable-prime checks. Each reported pair passes two stronger probable-prime checks and a next-prime check. The columns in [pilot.txt](pilot.txt) are merit, gap, multiplier, survivor count, signed left and right offsets, lower endpoint and upper endpoint.

The [pilot](pilot.log) examined 2,097,152 windows and followed 128. It used 16,497 base-2 screens in 32.19 CPU seconds total. The best observed merit was **11.899253529195** for gap 14,770 at m = 63,184,257. [The replay](pilot-audit.txt) recomputed the positions and survivor counts. After the pilot we [certified both endpoints](pilot.json) with PARI ECPP and verified [all 14,769 interior composites](pilot.tsv) with 14,463 proper divisors and 306 strong witnesses. The gap falls short of the overall record. Run `python3 ../verify/replay.py pilot.tsv pilot.json` with the [verification dependency](../verify/requirements.txt) installed to check the proof separately.

The sum of estimated probabilities over selected windows was 1.34e-09. Dividing by measured CPU time gives 4.16e-11 modeled hits per CPU second, about 11.1 times slower than the previous 331# estimate of 4.60 × 10⁻¹⁰. GMP screening and rechecking consumed 30.65 seconds. The comparison uses different sieve and probability estimates and remains heuristic.

## Reproduction

From this directory, use Python 3.11 or newer, GCC with C++17, GMP development headers and an x86-64 CPU with AVX-512 BITALG, F and BW. The first two commands check the rows, reported candidates and counts without a build. The last command recreates all results in a separate directory. Omit the final word to skip the large probable-prime search. CPU times vary.

```sh
python3 select359.py | cmp - audit.txt
python3 checkpilot.py | cmp - pilot-audit.txt
bash reproduce.sh .. pilot
```
