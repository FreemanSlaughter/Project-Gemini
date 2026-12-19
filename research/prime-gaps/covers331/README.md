# Cover selection for 331#

[The eight rows](cover/custom.13900.331) each specify a progression of windows containing 13,900 consecutive integers. The first entry is the number of offsets left after sieving through 331. The 67 entries after it give an excluded residue r(q) for each prime q through 331 in ascending order. Solve B ≡ −r(q) modulo q with 0 ≤ B < 331#. The window at multiplier m starts at B + m × 331#. Every offset excluded by q has that prime as a divisor.

We optimized over multipliers from 2.5 billion through 6 billion. They yield 473–474 bit centers and gap thresholds from 13,930 to 13,968 for merit above 42.541. The estimates guide search order. Only an actual search and verification can establish a gap.

## Choosing the residues

The search starts with all 24 reduced residues modulo 210 up to reflection. Each pattern initially aligns all primes above 7 at the nominal center. It then changes one residue for a prime between 11 and 317. The optimizer ranks the alternatives by the modeled probability that a gap straddling the middle reaches the target. It keeps the leading 96 changes per starting pattern, reranks the best 1,152 overall and moves the nominal center by up to 800 offsets in steps of 40. The final score multiplies the merit 42.541 score by the merit 30 score raised to 0.18, giving the lower target a secondary role. The final eight classes use different changed primes.

The model gives each remaining offset an independent prime probability p = 331# / (φ(331#) ln(m × 331#)). For a required length g, no prime in the g − 1 positions directly to the left of the middle is sufficient. For each possible nearest left prime x inside those positions, add p times the probability of no prime strictly between x and x + g. The ranking adjusts for approximate survival under the later sieve and for the number of offsets to screen.

[The selection table](rows.txt) gives row, survivor count, survivor count in the central 9,900 offsets, changed prime, nominal center, estimated full-window probabilities for merit above 42.541 and 30 before the later sieve, and the minimum separation from earlier rows and frozen catalogue starts at selection time. Separation is measured modulo 331# including reflections.

## Sieve cutoffs

[The suggested cutoffs](cutoffs.txt) target screening about 0.2% or 0.5% of all windows after sieving by primes 337 through 16,384. The calculation uses exact first and second moments for a multiplier uniformly distributed modulo the product of these primes. A sieve prime q removes a given survivor with probability 1/q. It leaves two offsets together with probability 1 − 1/q if q divides their difference and 1 − 2/q otherwise. We multiply those probabilities across primes and apply a normal approximation with continuity correction. The actual proportion may differ over a finite range.

The [higher target](merit42.txt) and [secondary target](merit30.txt) calculations average over forty multiplier midpoints. For each possible gap the conditional estimate shifts the mean of the sieve count using its covariance with the interior count, leaving the variance fixed. In each file, `raw` is the modeled probability per window before the cutoff, `fraction` the proportion selected, `retained` the fraction of target hits retained, and `selected` the joint probability of a hit and selection. These are approximations under the independence model and have no statistical guarantee.

## Audit and reproduction

[The audit](audit.txt) confirms independent counts using greatest common divisors, the residue conditions, and separation from 396 [frozen starting residues](excluded.txt) for catalogue entries with 141–144 digits. It also checks all 22 explicit 331# expressions in the [Prime Gap List Project catalogue](https://github.com/primegap-list-project/prime-gap-list/tree/a68dc29a7667f71e363991addc73060ed9e1f12d). This does not rule out unpublished searches.

From this directory run `python3 audit.py` to check the saved classes, or `python3 audit.py /path/to/allgaps.sql` to include the external catalogue check using the same SQL snapshot. Run `bash reproduce.sh` with Python 3 and a C++17 compiler to regenerate and compare the covering rows and cutoffs in a staging directory. These scripts do not run the subsequent primality search.
