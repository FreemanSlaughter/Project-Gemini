# A shorter window for the 137# search

The twelve [covering rows](cover/custom.4450.137) specify windows of 4,450 consecutive integers starting at B + m × 137#. Each row starts with the number of surviving offsets and gives one excluded residue r(q) for every prime up to 137 in ascending order. Choose B in [0,137#) satisfying B ≡ −r(q) modulo q. Every excluded offset has a known divisor.

Rows 1–4 use the recommended cutoffs 210, 213, 212 and 209 after sieving through 7,000. The mean estimated fraction of windows selected is 1.83%. The covering classes and cutoffs are search parameters. Discovery claims require separate verification of the resulting integers.

## Optimization and scoring

The optimizer starts with multiples of 137#/30 and 137#/210 and changes two or three additional prime residues. It combines the strongest individual changes, retains leading pairs and triples, and varies the nominal alignment by up to 600 positions. Each selected pattern uses a different set of exceptional primes. Rows 9–12 use three additional changes.

The main target is merit above 42.541. To give a secondary preference to gaps above 31.5, we multiply the estimated rate for the main target by the estimated rate for the lower target raised to 0.35. We also give a small preference to patterns with fewer offsets to screen. [The ranking data](preliminary.txt) include preliminary cutoff estimates, the raw and filtered model scores at 42.541 and the filtered score at 31.5. The recommended cutoffs use the refined estimates below.

For a required length g, either no prime occurs in the g − 1 positions directly to the left of the middle, or the nearest prime x on the left is in this range and no other prime occurs strictly between x and x + g. The model sums the probabilities of these mutually exclusive events. The ranking uses three multiplier midpoints from 15,000,000 to 711,320,000. It assumes independent prime occurrences at uncovered offsets, with probability 137# / (φ(137#) ln(m × 137#)). Both the model and the actual gap search can consider endpoints outside the 4,450-integer sieve window.

The refined estimates for [42.541](merit42.txt) and [31.5](merit31.txt) use forty multiplier midpoints. We account for the known covariance between sieve survivors when estimating the spread of the count. To estimate the count conditional on achieving a gap, we adjust the mean using the covariance of the count with interior survival and the possible left endpoint. The variance is kept fixed. These approximations and a normal approximation with continuity correction give heuristic cutoffs targeting about 1.8% selection.

## Audit and reproduction

[The audit](audit.txt) checks the counts and compares the classes to 167 frozen prior rows, including earlier runs at lengths 2,850, 3,950 and 5,900. It uses circular distance modulo 97# and includes reflections. It also checks 333 catalogue starts with 53–62 digits. These checks cannot rule out unpublished searches.

Run `python3 audit.py` from this directory for a quick check. To include the catalogue comparison, run `python3 audit.py /path/to/allgaps.sql` with the [frozen snapshot](https://github.com/primegap-list-project/prime-gap-list/tree/a68dc29a7667f71e363991addc73060ed9e1f12d). Run `bash reproduce.sh` with Python 3 and a C++17 compiler to regenerate and compare the rows and both refined models in a staging directory.
