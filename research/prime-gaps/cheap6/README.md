# A second sieve for the 359# early-stop search

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

The main sieve and the selection cutoff are unchanged. For each selected window, a second sieve checks the 600 odd numbers nearest its midpoint for divisors in (16,384, 196,607]. A strike can replace a Fermat test with a known composite. Even when a test is skipped, it counts toward the early-stop prefix and the scanner switches sides. This keeps the prefix defined in terms of the original sieve survivors. An exceptional composite passing a base-2 Fermat test can be identified by its divisor, so an exact replay need not always give identical decisions.

The packed build copies the original sieve bits for the selected windows into a small buffer and screens up to 16 blocks at a time. It screens the first block immediately, then every 16 blocks and at the end. This fills the eight Fermat lanes more often. The search still uses the original running maximum and merit-above-24 reporting rule, with GMP checks on emitted pairs. The order of lower running maxima can change.

## Build and use

Use a host with AVX-512, IFMA, GCC, Python 3 and GMP development headers. From this directory, build the optimized engine and run it from a directory containing the corresponding `cover/custom.LENGTH.359` file. The paths below use a known 9,026 gap to verify the installation.

```sh
python3 -B make.py --packed -o packed
(cd ../aim && ../cheap6/packed 15200 4 3031521523 32 635 32 196607 600)
```

The arguments are length, one-based cover line, first multiplier, number of 16,384-multiplier blocks, cutoff, prefix pairs, largest prime to sieve through, and radius. Use even lengths through 32,768, bounds from 16,384 through 262,144 and a positive radius. The defaults for the final two arguments are 262,144 and 1,100. Pass 196607 and 600 explicitly to match the measurements. The inherited search checks a 517-bit limit through 367# and a [569-bit limit](../wide8/README.md) at the supported primes from 373 through 401. The default build uses 359#. Add `--wheel 367` to the builder for the [367# profiles](../larger7/README.md). Logs retain the existing field positions and add `skipped N` after the rejection count, before the initial histogram. `tests` counts real candidates sent to the Fermat screen, excluding filler lanes. Adding `skipped` recovers the logical test count.

## Why the additional sieve is exact

Let A be 359#, B the window origin at the start of the current block, and L the first offset in the central strip such that B+L is odd. The strip has R odd numbers. For each added prime q, solve

```text
B + i*A + L + 2*k = 0 mod q
k = i*a + b mod q,   a = -A/2 mod q,   b = -(B+L)/2 mod q.
```

Here division is modular. Since R ≤ 16,384 < q there is at most one strike for that q. Set F(x) = ceil(2^32 x/q). Compute the low 32 bits t of i F(a) + F(b) in parallel for 16 primes. The error in t/2^32 relative to k/q is nonnegative and strictly below (i+1)/2^32 ≤ 1/262,144 ≤ 1/q. Thus there is no wrap across the next residue, floor(t q/2^32) equals k, and t < F(R) identifies exactly the desired strikes. The next block updates b by 16,384 a modulo q and recomputes its phase to prevent accumulation of rounding errors.

## Reproduce the checks

```sh
g++ -std=c++17 -O3 -march=native check.cpp -lgmpxx -lgmp -o check
./check
python3 -B ../filter5/build.py --wheel 359 -o early359
python3 -B make.py -o deep359
python3 -B make.py --packed --gmp -o packedgmp
python3 -B bench.py
python3 -B smoke.py
```

`check.cpp` compares the vector marks to direct GMP remainders for three lengths, four bounds and selected block positions including both boundaries. `bench.py` replays three 524,288-window samples from `../aim` in both orders and checks the selected, rejected and logical test counts, best pair and all reported results above merit 24. `smoke.py` uses the 13,600 and 15,200 covers from `../shape6` and `../aim` respectively. Optionally pass a directory containing both covers. It compares a packed build with the original search and a GMP modular-exponentiation variant. The [arithmetic checks](check.txt) cover 2,243,484 residues and 1,302,120 positions. The [search checks](smoke.tsv) exercise prefix sizes 32, 34 and 56.

## Measured replay

The timings in [timings.tsv](timings.tsv) cover rows 1, 3 and 4 with length 15,200, cutoff 635 and 32 prefix pairs. These samples deliberately include old high-merit hits to test correctness. Counting both repetitions, the engines process 3,145,728 windows each. All reproduce the same top pairs (gaps 8,756, 9,014 and 9,026), rejection counts, logical tests and reports above merit 24.

| Engine | Fermat screens | Known composite skips | CPU seconds | Relative throughput |
| --- | ---: | ---: | ---: | ---: |
| Original filter5 | 503,742 | 0 | 6.853270 | 1.000 |
| Second sieve | 414,348 | 89,394 | 6.257109 | 1.095 |
| Second sieve with packed batches | 414,348 | 89,394 | 5.787145 | 1.184 |

These are short runs on a shared machine. The exact reduction in screens was 17.75%. The observed 18.4% throughput gain includes lane occupancy and is sensitive to machine load, selection density and run length. Applying the measured ratio to the earlier group e estimate in [aim/summary.tsv](../aim/summary.tsv) would give roughly 1.39 × 10⁻⁹ expected hits per CPU second under that model. This extrapolation is uncertain. No new search volume or record claim comes from these replays.
