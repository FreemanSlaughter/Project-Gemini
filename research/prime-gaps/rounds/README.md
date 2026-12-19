# Extended merit search

The [result table](results.tsv) records every hit above the first campaign’s merit of 25.331303097083, plus any hit that beats the catalogue for its gap size. Merit is the integer difference between consecutive primes divided by the natural logarithm of the lower prime. The final column subtracts the four-decimal catalogue value. A negative value means the listed pair starts earlier. Read the endpoint columns as text to preserve every digit.

## Search ranges

A window starts at B + m × P#, where P# is the product of all primes through P. Each cover supplies a different B by the Chinese remainder theorem. The [selection notes](selection/README.md) describe how the covers were chosen. Multipliers in this table include both ends of each range. The cutoff is the maximum number of surviving offsets after sieving through 7,000.

| Runs | P | m range | Window length | Cutoff by row |
|---|---:|---|---:|---|
| p1–p4 | 97 | 2,953,820,000–3,322,459,999 | 2,850 | 136, 135, 136, 137 |
| q5–q8 | 137 | 181,200,000–672,719,999 | 3,950 | 179, 179, 180, 180 |
| r5–r8 | 137 | 976,000–181,199,999 | 3,950 | 181, 181, 182, 182 |

The sieve scores windows heuristically. Only windows below or at the cutoff receive primality screens. Search counts are windows, not claims of exhaustive coverage of a contiguous range. The eight-lane base-2 Fermat screen rejects composites. GMP rechecks high scores. The logs track the current maximum and hits above merit 24. The 137# runs extend the original filter to 205 bits. A [differential test](vector205/README.md) compared 160,000 lanes with GMP.

## Replay the results

Use the parent directory `research/prime-gaps`, Python 3.12 and the dependency in `verify/requirements.txt`. Run

```sh
python3 rounds/review.py
```

This reconstructs B, checks the cover counts, window coordinates and endpoint differences, recalculates merits, and verifies every listed result against its proofs. PARI validates two primality certificates per gap. Each interior number has a checked proper divisor or a failed strong probable-prime test. Replaying needs no AVX-512 processor.

To repeat the search itself, use a working copy because the scripts overwrite the logs. All three scripts use four workers and require a C++17 compiler, GMP and AVX-512IFMA. Allow several minutes on a four-core machine with that instruction set.

```sh
bash rounds/round1.sh
bash rounds/round2.sh
bash rounds/round3.sh
make -C verify
python3 rounds/review.py --generate
python3 rounds/review.py
```

The programs read the frozen covering files in `rounds/cover/`. File prefix p denotes the 97# search. Prefixes q and r denote the disjoint upper and lower multiplier ranges of the 137# search. The number in the filename selects the covering row. Every line of a result log in `logs/*.txt` gives merit, gap, lower and upper primes, cover row, multiplier and both signed offsets from the window start. The corresponding `.log` file records cumulative counts, best merit and CPU time. The first progress line also shows the low end of the survivor-count histogram.
