# Testing 367# near the 517-bit limit

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

The new [16 covering patterns](cover/custom.13800.367) fit 564,133,888 distinct windows into the existing 517-bit probable-prime profile. Every window is 13,800 integers wide. Its left edge is m × 367# + B for m from 1 through 35,258,368. For each prime q through 367 the pattern gives a residue r such that B + r is divisible by q, with 0 ≤ B < 367#. The first field is the number of unstruck offsets.

## Why stop at 367?

[Exact size checks](audit.txt) give the following ceilings. The last column counts complete blocks of 16,384, allowing for B and the scanner’s upper bound check.

| Primorial A | Bits | floor((2⁵¹⁷ − 1) / A) | Full blocks starting at m = 1 |
|---|---:|---:|---:|
| 359# | 484 | 12,944,621,319 | 790,076 |
| 367# | 492 | 35,271,447 | 2,152 |
| 373# | 501 | 94,561 | 5 |
| 379# | 510 | 249 | 0 |
| 383# | 518 | 0 | 0 |

Going up one prime from 359 gives 367 as a fixed strike in every window of a row and preserves enough multipliers to test millions of windows per row. A complete 2,153rd block would overflow the profile. The omitted tail has at least 13,078 multipliers per row. Near the first and last centers the minimum even gaps needed for an overall record range from 14,508 through 15,246. The [threshold calculation](../target42/threshold.py) uses the exact 14,282 gap and lower prime of the incumbent.

## Cover design

The [generator](prepare.py) adapts the [331# optimizer](../wheel5/README.md) and the [359# evaluation](../shape6/README.md). It starts from all reduced residues modulo 210 up to reflection and tests one change to each prime above 7. For each starting class it keeps the strongest 60 changes and up to 48 combinations at distinct primes. Of these it keeps 768 candidates and shifts each center by up to 1,400 integers in steps of 70, then refines in steps of five. The initial screen assumes a 1.2% selection fraction and estimates the gap probability at four multiplier midpoints.

The final scoring pass uses 16 multiplier midpoints, target merit 42.540185 and an early-stop depth of 56 pairs. It uses a normal approximation to the distribution of survivors after sieving through 16,384, with covariance terms from offsets sharing primes. The cost estimate in microseconds is 0.555 × c / 1,098 for a cover with c unstruck offsets, plus 7.0 per expected logical base-2 test, an allowance for the [second sieve](../cheap6/README.md). These costs are estimates. The model describes rare events by assuming independent prime occurrences at surviving offsets.

The [selected rows](rows.txt) use different sets of perturbed primes. The [checker](rows.py) independently counts unstruck offsets by gcd and verifies separation from 254 catalogue starts of 148–157 digits, from 16 previous 359# patterns modulo 359# and from the other new rows modulo 367#. It requires over one million positions of separation, including reflections. This only checks overlap against the listed data.

| Rows | Candidate count cutoffs in row order |
|---|---|
| 1–4 | 566, 567, 568, 566 |
| 5–8 | 566, 569, 569, 570 |
| 9–12 | 569, 569, 571, 566 |
| 13–16 | 565, 568, 569, 569 |

## Evaluation

The [boundary replay](edge.tsv) compares the packed scanner with the original survivor search using GMP modular exponentiation. Rows 1, 5, 9 and 13 agree at the first and final blocks on selected counts, early stops, logical test counts, best merits, lengths and multipliers. Entries with merit zero had no completed pair. A request for 2,153 blocks was rejected. These comparisons check implementation consistency. Probable-prime screens still require separate proof of any reported discovery.

The [matched comparison](bench.tsv) uses a 16-block sample on each row, for 4,194,304 windows at each of two depths K. The packed search sieves the nearest 600 odd positions for factors in (16,384, 196,607]. Those strikes count toward K. Each selected window stops on the first positive base-2 screen among the first K candidate pairs. Both selection and early stopping can discard record gaps. The scanner can follow an endpoint beyond the window. It meets the same 517-bit bound for all sampled positions.

| Pairs K | Selected | Early stops | Base-2 screens | Sieve skips | CPU seconds | Modeled records per CPU second |
|---:|---:|---:|---:|---:|---:|---:|
| 32 | 56,242 | 53,874 | 994,986 | 212,948 | 11.337937 | 1.388 × 10⁻⁹ |
| 56 | 56,242 | 56,032 | 950,819 | 212,669 | 10.570879 | 1.483 × 10⁻⁹ |

Raising K from 32 to 56 removed 4.44% of actual base-2 tests. It reduced modeled above-record probability by 0.37% and modeled probability above merit 30.18803 by 2.31%. Both settings recovered a gap of 7,066 at merit 19.7358873383 on row 11, m = 25,380,157. This was the pilot’s best result. The model favors K = 56 for this sample. The strongest 359# group in the [earlier study](../early359/summary.tsv) scored 1.588 × 10⁻⁹ with different windows and timings, so the pilot alone cannot establish an advantage for 367#.

The [summary](summary.tsv) counts each sample once per setting. The [conditional model](../filter5/README.md) computes estimated probability sums above 42.540184521014 and 30.188030432268 using the actual sieve survivors. It uses the logarithm near the middle of each sample. Timings alternate the first setting across rows and exclude model evaluation. The benchmark uses a shared host. A small difference in modeled hits per measured CPU second could arise from timing variation. The samples overlap the 367# production runs, so they add no separate search volume.

## Reproduction

Use Python 3.12, GCC with C++17, GMP and the [AVX-512 features](../highengine/README.md). From this directory the following commands check the cover, regenerate the design, and summarize the saved pilot timings.

```sh
python3 -B rows.py .. | cmp - audit.txt
bash reproduce.sh ..
python3 -B summarize.py | cmp - summary.tsv
```

The [local build helper](build367.py) reuses the shared early stopping, packed sieve and conditional scorer. Run these commands for a fresh measurement. The final comparison omits CPU seconds. Floating point scores may vary across compilers.

```sh
mkdir -p build
python3 -B build367.py --packed -o build/packed
python3 -B build367.py --gmp -o build/gmp
python3 -B build367.py --model -o build/model
python3 -B pilot.py build --check | cmp - edge.tsv
python3 -B pilot.py build > build/bench.tsv
cut -f1-15 bench.tsv > build/reference.tsv
cut -f1-15 build/bench.tsv | cmp - build/reference.tsv
```

For a single production row, use `build/packed 13800 1 1 2152 566 56 196607 600`. The arguments are width, one-based row, first multiplier, block count, survivor cutoff, prefix pairs, upper sieve bound and radius. The second sieve checks a radius of 600 on each side of the midpoint.
