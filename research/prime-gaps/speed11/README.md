# Certifying upper bounds on prime gaps with sparse prime chains

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

20 December 2026

The [scanner](sparse.cpp) finds every gap **strictly greater than** an even threshold T within an interval bracketed by primes. At T = 1,854 the next possible excess is 1,856. The [controls](integration.tsv) recover the published 1,854 gap at T = 1,852 and give no excess there at T = 1,854. They also recover the published 1,550 gap when T = 1,548.

## Coverage argument

Let p be the greatest prime at or below the input lower bound, and q the least prime at or above the upper bound. Each search constructs an increasing chain of primes from p through q. Between two chain primes whose difference is at most T, every pair of consecutive primes has gap at most T. For any longer link the algorithm establishes that the two primes are consecutive and reports their gap. A complete chain therefore bounds every gap contained in the bracketed interval except those explicitly reported. A maximal-gap claim would also require exhaustive evidence for the entire earlier range.

The scanner processes blocks spanning at most 8,388,608 integers. It divides each block into eight strips, choosing a prime at or below each dividing point as the shared endpoint. Consecutive blocks also share their boundary prime. If independent inputs meet at a composite boundary, their brackets overlap across the prime gap containing it. Identical excess reports from adjacent inputs must be counted once.

For the current prime x in a strip ending at y, we finish the strip as soon as y − x ≤ T. Otherwise we seek a prime by descending from x + T. We eliminate multiples of the primes through 4,093 using periodic masks and crossing out remaining multiples. We process the next candidate from each active strip together using an eight-lane Fermat test to base 2. A negative result proves compositeness. Each positive result receives the independent set of twelve strong tests described below. If no prime occurs in (x, x + T], we search upward one odd integer at a time from x + T + 2 for the next prime and report the excess.

The full-prime test uses the first twelve prime bases 2 through 37. [Sorenson and Webster](https://arxiv.org/abs/1509.00864) found the least simultaneous strong pseudoprime to these bases to be 318665857834031151167461. Our entire input range lies below 2^70, so passing all twelve is deterministic in this range.

## Arithmetic

The scanner represents residues with two 52-bit limbs and Montgomery factor R = 2^104. Each reduction adds multiples of the odd modulus n to clear the two low limbs in succession, then divides by R. If the unreduced input is below nR the result is below 2n. The high limb of an operand below 74n is below 2^25 for n below 2^70, so its square fits in 52 bits. The cross terms fit in the 64-bit accumulators. The fast path requires AVX-512F and IFMA.

* The strong tests use two vectors of bases sharing one modulus. They start at R modulo n, multiply by each base and process the remaining bits of the odd part of n − 1. Between successive squares an operand is below 2n × 37. Its square is below nR. At the initial comparison we convert to ordinary residues and accept both possible representatives of either 1 or −1. Subsequent squares are compared with the two possible Montgomery representatives of −1.
* The preliminary Fermat test uses eight nearby moduli. For odd n, the condition 2^(1−n) ≡ 1 modulo n is equivalent to the usual Fermat condition. The signed exponent permits an exact initial power of two in Montgomery form. We choose the length k of the remaining suffix as the top bit index of lane zero minus five. Nearby candidates differ by at most a block, so the exponent prefix floor((1 − n)/2^k) ranges from −65 to −32. The initial power of two is at most 2^72. Even at the lower input limit its square is below 2nR, so the first result is below 3n. Doubling for a set bit gives a value below 6n, well within the later square bounds.

## Measurements

The [matched benchmark](bench.tsv) searched one billion integers starting at 147000000000000000000. The rows cover the same interval and contribute no separate coverage to a larger scan of that region. Recorded CPU times include chain construction and encoding. They exclude the independent verification.

| T | Links | Candidates screened in strips | CPU seconds | Million integers per CPU second |
|---:|---:|---:|---:|---:|
| 900 | 1,165,945 | 3,646,628 | 1.80130 | 555 |
| 1,050 | 991,968 | 3,098,196 | 1.55722 | 642 |
| 1,854 | 552,389 | 1,725,592 | 1.09720 | 911 |

The link count includes shared endpoint connections and reported excess gaps. Candidate counts exclude the separate searches for strip endpoints and excess-gap right endpoints. The timing depends on the host. Every choice of T permits skipping gaps of exactly T and below.

## Running and checking

From this directory on a supported machine with GCC, GMP, OpenSSL development files and Python 3, run `bash reproduce.sh`. For a small example after building, use the following commands.

```sh
build/sparse 147000000000000000000 147000000000000200000 198 build/chain.bin >build/scan.txt
build/native 147000000000000000000 147000000000000200000 198 build/chain.bin build/scan.txt
python3 -B replay.py 147000000000000000000 147000000000000200000 198 build/chain.bin build/scan.txt
```

The lower bound must be at least 10^12 and the upper bound at most 2^70 − 1,000,000. T must be even and between 2 and 65,534 inclusive. A successful scan starts its output with CHAIN, prints one GAP line per excess and finishes with DONE. Reject incomplete outputs. An oversized gap that cannot fit in the optional chain file causes an explicit failure.

Each binary chain step g has a one-byte code (T − g)/2 if the result lies between 0 and 254 inclusive. Otherwise byte 255 precedes an unsigned 16-bit big-endian step. The first prime and T come from the text header. The [native verifier](native.cpp) uses GMP and the [portable verifier](replay.py) uses Python integers. Both check every encoded distance and both anchors. By default they also verify primality at every link. For each reported excess they verify both primes and explicitly test every odd interior position.

For large files, appending `--stride S` with S above one requests a **sampled** independent primality check. The verifier checks each right endpoint with zero-based link index congruent modulo S to the first eight SHA-256 bytes of the entire binary chain interpreted as an unsigned big-endian integer. It also checks the final prime and every excess gap in full. This samples the implementation and cannot by itself prove primality at unsampled positions. The scanner always tests all chain primes. The native verifier prints a tab-separated row with lower bound, upper bound, T, first prime, last prime, link count, number of right endpoints examined, excess count, file size and SHA-256. Retain the stride alongside that row.

## Independent controls

[GMP checks](validation.txt) matched the twelve-base and Fermat decisions on 71,704 inputs. These included 11,205 primes and 31 cases of composites passing the preliminary test. A separate crossing loop agreed at all 4,194,304 odd positions in a complete sieve block. The [integration test](integration.py) checks all links in eight small runs, including two that cross a full block and two that enumerate every prime independently by plain modular exponentiation. Both verifiers agree on full and sampled replays, and the native verifier rejects truncated and malformed chains.
