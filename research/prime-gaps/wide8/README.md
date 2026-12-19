# Eight-lane base-2 Fermat screening through 569 bits

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

[The header](test.h) extends the [517-bit screen](../prime517/) to eleven 52-bit limbs. Call `unsigned fermat8(const uint64_t a[8][9])` with eight odd integers in the range `1 < n < 2^569`. Each row holds nine native 64-bit words in order from least to most significant. Zero unused high words and the top seven bits of the ninth word. Fill unused lanes with a valid odd number such as 3 and ignore their result bits. Input bounds are the caller's responsibility.

Bit i of the returned mask is one if and only if row i satisfies 2^(n−1) ≡ 1 modulo n. A zero bit proves compositeness. A one bit still requires a stronger test before treating a value as a probable prime. For example, 341 passes this filter.

Compile the caller for AVX-512F, AVX-512DQ and AVX-512IFMA using GCC with `-std=c++17 -O3 -march=native` on a supported host. Select only one version of the header per binary. Both versions expose the same public function. The standalone header has no GMP dependency.

For searches around m × p# / d, check the bounds on the whole interval including both offsets. For scale, 367#, 379# and 401# have 492, 510 and 544 bits respectively. The 569-bit limit accommodates all three with m up to 32,000,000 and offsets up to 36,000 in absolute value, provided the lower bound and integrality requirements hold.

## Validation and timings

Run these commands in this directory with GMP development headers, GCC and Python 3.

```sh
g++ -std=c++17 -O3 bench.cpp -lgmpxx -lgmp -o bench
./bench
./bench --vectors > vectors.txt
python3 replay.py < vectors.txt
g++ -std=c++17 -O3 -march=native bench.cpp -lgmpxx -lgmp -o bench-native
./bench-native
```

The generic GCC x86-64 build checks CPU support before entering the vector kernel. On unsupported hardware it exits with status 77 in benchmark mode. Its `--vectors` mode still emits GMP references, comparing the kernel only when available.

The [harness](bench.cpp) uses seed 981317. Both the [generic](generic.txt) and [native](native.txt) builds agreed with GMP on all 24,576 validation inputs, including 3,066 positives. The [Python replay](replay.py) recomputed the masks with `pow(2, n-1, n)` and [agreed](replay.txt) on all cases. These checks include

* Odd values adjacent to powers of two through 2^569, pseudoprimes and random mixed widths
* Every signed exponent prefix from −512 through −1 with a probable prime in a rotating lane
* All 256 lane masks using a pair of 569-bit inputs
* Small signed offsets around multiples of 367#, 379# and 401#

Separately, the harness compares every digit of 4,096 square, optional double and Montgomery reduction results with exact GMP arithmetic. These include x = 0, 1, R/4 and R/2, values close to R/4, and moduli near the upper bound. The benchmark also compares all 20,480 timed input lanes with GMP.

Native timings below were measured on an AMD EPYC 9V74 with GCC 14.2.0 and GMP 6.3.0. Each row uses 4,096 randomly generated odd integers at the indicated bit length. Figures are CPU microseconds per input with full batches of eight. The harness times four vector passes and one GMP pass over prepared inputs. It excludes data generation, sieving, and downstream primality checks. Results vary with host load and compiler.

| Bits | Vector | GMP base-2 power | Speedup |
|---:|---:|---:|---:|
| 517 | 8.874 | 52.917 | 5.96× |
| 528 | 8.539 | 56.586 | 6.63× |
| 540 | 8.527 | 60.669 | 7.12× |
| 552 | 8.024 | 58.126 | 7.24× |
| 569 | 8.060 | 56.873 | 7.06× |

## Arithmetic and bounds

Let B = 2^52 and R = B¹¹ = 2^572. A Montgomery integer x represents x/R modulo n. For odd n, 2 is invertible, so testing 2^(1−n) ≡ 1 modulo n gives the same result as testing 2^(n−1) ≡ 1. The signed prefix h = floor((1−n)/2^560) lies in [−512, −1]. Arithmetic right shift of the highest word by 48 bits extracts h. Initializing x = 2^(572+h) represents 2^h exactly. The remaining 560 bits are the low 48 bits of the highest word followed by eight full words.

For each bit b compute T = 2^b x². The square uses 55 off-diagonal products twice and 11 diagonal products once. Each low-column cancellation adds qn, with 0 ≤ q < B and q ≡ −a/n modulo B for the current column a. The combined carry from a and the low part of qn is ceil(a/B). After eleven cancellations, y = (T + Qn)/R for 0 ≤ Q < R. Before carry propagation a column receives fewer than 44B from the optionally doubled square and fewer than 22B from the cancellation products. The additional carry fits comfortably in the spare 12 bits of each 64-bit word.

For x ≤ R/4, y < 2x²/R + n ≤ R/4 because n < R/8. The only larger initial x is R/2, whose next result is exactly R/4 or R/2. A final Montgomery reduction of x decodes to an integer in [0,n], where equality to one suffices.
