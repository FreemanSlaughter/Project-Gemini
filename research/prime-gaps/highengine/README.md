# Searching with primorials through 401#

The [builder](../filter5/build.py) supports 97#, 131#, 137#, 331#, 359#, 367# and each prime bound from 373 to 401. With 97# the search uses the [154-bit engine](../vector/test.h). The 131# and 137# searches use the [205-bit engine](../rounds/vector205/test.h). The profiles from 331# to 367# use [517-bit arithmetic](../prime517/README.md). Above 367# the same nine input words feed the [569-bit screen](../wide8/README.md). Use `-DPROFILE331` together with `-DPRIMORIAL_BOUND=401` to select 401# directly. Each build rejects a multiplier range if its conservative upper bound is too large.

This search accepts variable window lengths, including the 5,900-integer windows used to look for high-merit gaps. The default wheel is 137#. Build with GMP and C++17 on x86-64 Linux supporting AVX-512F/DQ/IFMA, BW and BITALG.

```sh
g++ -O3 -march=native -std=c++17 search.cpp -lgmpxx -lgmp -o fast
cd ../highcovers
../highengine/fast 5900 1 160000000 96 295
```

The arguments give the window length, one-based cover row, starting multiplier, block count and survivor cutoff. The program reads `cover/custom.<length>.137` from the working directory. Each line holds the count of uncovered offsets followed by one residue for each prime through 137 in ascending order. For every prime q with residue r, the lower edge B satisfies B ≡ −r modulo q. Window m starts at B + m × 137#. Each block has 16,384 successive integer multipliers. The requested length must be 2 to 1,000,000 inclusive and the endpoint bound must fit 205 bits.

An eight-offset group contributes one byte per window. Adjacent groups begin 16,448 bytes apart to spread accesses across cache sets. The sieve marks divisibility by primes from 139 to 7,000 and widens population counts after at most 24 groups. It evaluates only windows with a survivor count at most the cutoff. The screening loop keeps two cursors per selected window, reading the bitsets outward from the midpoint. It extends a side through GMP if that side has no surviving probable prime in the window.

The program reports improving merits and hits above merit 24. Each line gives merit, gap, lower and upper endpoints, cover row, multiplier and both offsets from the window start. For every reported pair it checks both endpoints via GMP probable-prime tests and compares the upper endpoint with GMP's next probable prime after the lower one. These checks do not certify primality. A Fermat pseudoprime can shorten a candidate gap, and the cutoff also excludes many windows. Finding an example does not establish a first occurrence.

## Reproduce the tests

Run in this directory with Python 3 and the original [reference source](../rounds/search205.cpp) available.

```sh
g++ -O3 -march=native -std=c++17 check.cpp -o check
./check
python3 benchmark.py --build
python3 benchmark.py --reverse
```

Pass `--covers DIRECTORY` if the frozen rows are in a directory other than `../highcovers`. The [direct checks](check.log) exercised 20 different initial counts from zero to 1,234. Every bitset and count in 1,638,400 windows matched a separate scalar row sieve. The tests also sampled both cursors against scalar scans with varying splits. The benchmark adjusts the reference's fixed length, array dimensions, input filename and mask for a ninth word to accept the same 5,900-integer windows. Both the [first run](benchmark.txt) and the [reversed run](benchmark-reverse.txt) matched its candidate lines, best merits, counts and partial histograms. Wall time may vary with concurrent searches.

Each run processed 10,223,616 windows per build, including a cutoff-zero sieve test. Nonzero cutoffs selected 138,907 windows for 2,463,280 Fermat screens. The table combines both run orders and uses millions of windows per CPU second.

| Cover | Cutoff | Reference | Dynamic | Speedup |
|---|---:|---:|---:|---:|
| 1 | 0 | 2.244 | 3.986 | 1.78× |
| 1 | 295 | 1.401 | 2.114 | 1.51× |
| 2 | 294 | 1.381 | 1.996 | 1.45× |
| 3 | 294 | 1.312 | 1.994 | 1.52× |
| 4 | 295 | 1.464 | 2.073 | 1.42× |
| 5 | 294 | 1.487 | 2.116 | 1.42× |
| 9 | 294 | 1.521 | 2.005 | 1.32× |
| All | Nonzero | 1.415 | 2.047 | 1.45× |

## Larger centers and reference builds

Compile from this directory with `-DPROFILE331` to read `cover/custom.<length>.331` instead. Each row follows the same convention through prime 331. This version stores the input in nine 64-bit words, enforces a 517-bit ceiling, sieves through 16,384 and uses the [larger Fermat screen](../prime517/README.md). To replace the accelerated base-2 test in either profile with GMP modular exponentiation, add `-DREFERENCE_GMP`. Both versions share the sieve and candidate selection. For example, run one block at the larger size as follows.

```sh
g++ -O3 -march=native -std=c++17 -DPROFILE331 search.cpp -lgmpxx -lgmp -o large
cd ../pursuit
../highengine/large 13900 1 2500000000 1 578
```

The [block comparison](../pursuit/compare_builds.py) builds both profiles and rechecks candidate lines, selection counts, screen counts and one-block histograms. The [proof replay](../pursuit/review.py) checks primality and consecutiveness separately.

For a scalar check including the larger strike offsets, compile `check.cpp` with `-DPROFILE331` and the same flags as above. The [extended test](check331.log) passed all 1,638,400 windows using moduli through 16,384.

## Alternate prime bounds

The optional `-DPRIMORIAL_BOUND=p` overrides the bound used for the input filename and prime residues. The upper sieve bound stays fixed. In the PROFILE331 build, a prime bound above 367 switches the arithmetic limit to 569 bits. The [359# search](../bigger5/README.md) uses `-DPROFILE331 -DPRIMORIAL_BOUND=359` for a 517-bit screen and a sieve through 16,384. The default builds still use 137# and 331#. The [early-stop variant](../filter5/README.md) accepts the new profile as well.
