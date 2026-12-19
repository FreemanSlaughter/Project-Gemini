# Eight-lane Fermat screening through 517 bits

The [header](test.h) provides `unsigned fermat8(const uint64_t a[8][9])`. Each row holds one odd integer n with 1 < n < 2^517, least significant word first. Fill unused words with zeros. Bit i is one when row i satisfies 2^(n−1) ≡ 1 modulo n. A zero bit establishes compositeness. A positive result requires a stronger check. For example, the composite 341 passes this filter.

Compile callers with C++17, optimization and AVX-512F/DQ/IFMA. A supported host can use `-O3 -march=native`. The header uses fixed-size loops for ten 52-bit limbs.

## Reproduce the tests

The [validation harness](bench.cpp) uses GMP. A generic x86-64 GCC build checks CPU support before running the AVX-512 kernel. On an unsupported host, the benchmark exits with status 77. The `--vectors` option still emits GMP reference cases. The portable [Python replay](replay.py) verifies them with integer modular exponentiation.

```sh
g++ -std=c++17 -O3 bench.cpp -lgmpxx -lgmp -o bench
./bench
./bench --vectors | python3 replay.py
```

The native build on the test machine used

```sh
g++ -std=c++17 -O3 -march=native bench.cpp -lgmpxx -lgmp -o bench-native
./bench-native
```

The [generic](generic.txt) and [native](native.txt) builds agreed with GMP on all 16,384 validation lanes, including 767 positives. The validation includes base-2 pseudoprimes, values adjacent to powers of two, mixed bit lengths and prime-rich samples. The four timed sets added 16,384 lanes with no disagreement. Each set uses 4,096 odd integers of exactly the indicated bit length. The vector code operates on nine-word arrays. GMP takes prepared `mpz_class` inputs and exponents, avoiding repeated input conversion. Timings are CPU microseconds per input, and may vary with the host and workload.

| Bits | Native vector | GMP base-2 power | Speedup |
|---:|---:|---:|---:|
| 480 | 8.051 | 60.246 | 7.48× |
| 496 | 8.291 | 61.134 | 7.37× |
| 510 | 8.158 | 74.343 | 9.11× |
| 517 | 8.347 | 73.628 | 8.82× |

## Arithmetic

Let B = 2^52 and R = B¹⁰. An integer x encodes x/R modulo n. Because n is odd, the Fermat condition is equivalent to 2^(1−n) ≡ 1 modulo n. The signed prefix h = floor((1−n)/2^508) lies between −512 and −1, so initializing with x = 2^(520+h) exactly represents 2^h.

Append each of the 508 low bits by computing T = 2^bit x². The square uses the 45 off-diagonal products twice and ten diagonal squares once. Each Montgomery cancellation adds qn to remove a low column a, with 0 ≤ q < B and q ≡ −a/n modulo B. The low carry is ceil(a/B). After ten cancellations the result y equals (T + Qn)/R for some 0 ≤ Q < R. Hence if x ≤ R/4, then y < 2x²/R + n ≤ R/4, since n < R/8. The only larger initialization is R/2. Its next value is exactly R/2 or R/4. Finally a single Montgomery reduction decodes x to an integer between zero and n inclusive. Testing this value for equality to one is sufficient.
