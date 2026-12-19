# Selecting new classes against the catalogue

The files ending in `.3950.137` describe search windows of length 3,950. Each row gives the count of surviving offsets followed by one excluded residue per prime through 137. To reconstruct the start, solve B ≡ −r(q) modulo each prime q for 0 ≤ B < 137#. The windows start at B + m × 137#. Every excluded offset has a known small divisor.

We varied the residue classes of individual primes and pairs of primes from 11 through 131. Starting from multiples of 137#/30, the `single` and `double` files respectively change one and two more residues. The `other` file uses a baseline divisor of 42. For `triple`, we combined a further change with the stronger pairs and varied the alignment of the window by up to 480 positions.

## Scoring

For each eligible pair of surviving offsets straddling the center, we ask if the gap improves the merit listed in [the frozen table](../records/merits.txt). We use the upper rounding limit on the listed value and model the log of the lower endpoint by ln(m × 137#). We average over the midpoints of twelve equal subranges of 976,000 ≤ m < 672,720,000 and consider lengths through 4,800. These choices are for ranking only.

The estimated prime probability p at a surviving offset is 137# divided by φ(137#) and by ln(m × 137#). Under an independence assumption the chance of two prime endpoints with k intervening survivors is p²(1 − p)ᵏ. We sum this expression over the eligible pairs. To estimate the fraction passing the later sieve through 7,000, we use a normal approximation to a sum of Bernoulli variables. Endpoint primes pass with certainty. The conditional probability of an interior composite surviving is approximated by (s − p)/(1 − p), where s is the unconditional survival fraction and p here is averaged across the multiplier range. For other offsets we use s. Sieve dependencies and any previous mining of a class can affect the actual success rate.

In [candidates.txt](candidates.txt) the columns give the filename, row number, cost-adjusted ranking score, estimated probability of improving a catalogue entry per center before and after the cutoff, suggested cutoff, survivor count and list of primes whose residue differs from the common alignment. The cost adjustment assigns equal weight to relative sieve work and relative screening frequency. These estimates do not establish that a gap exists.

## Disjointness

[prior.txt](prior.txt) freezes 58 earlier rows, including all earlier rounds and unused candidates. The validation script checks all 21 selected rows against these earlier rows, each other and 333 catalogue starts with 53 to 62 digits. For a given covering row every translated window has the same starting residue modulo 97#, since 97# divides 137#. The smallest circular distance between projected starts, even allowing reflections, exceeds one million in each comparison. This excludes overlap with the specified windows and starts. It does not establish novelty against other searches. [audit.txt](audit.txt) gives the exact minima.

The [cutoff model](CUTOFFS.md) refines the ranking by estimating correlations among the remaining offsets. It also tests the 97# selections.

## Reproducing the selection

Run `python3 validate.py` in this directory to check survivor counts and modular separation. For the full deterministic covering search run `bash reproduce.sh` with a C++17 compiler and Python 3. It uses the two frozen files `../records/merits.txt` and `../records/allgaps.sql`. The script regenerates the covers in a staging directory and compares them with the supplied rows. There are no primality tests in this selection step.

[Cutoff comparison](CUTOFFS.md) uses a covariance model to refine the screening estimates.
