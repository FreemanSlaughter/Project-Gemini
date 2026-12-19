# Base-2 Fermat filter for odd integers up to 205 bits

In `test.h`, the function `unsigned fermat8(const uint64_t a[8][4])` takes eight odd integers 1 < n < 2^205. Each row has four 64-bit words with the least significant first. Bit i of the return value is set if and only if row i satisfies 2^(n−1) ≡ 1 modulo n. A zero bit proves compositeness. Positive tests require additional verification.

Build the differential test and benchmark from this directory on an AVX-512F/DQ/IFMA machine with GMP.

```sh
g++ -O3 -march=native -std=c++17 bench.cpp -o bench -lgmpxx -lgmp
./bench 20000
```

The fixed-seed sample mixes inputs up to 205 bits, with a focus on 198–205 bits. It includes probable primes, odd composites, mixed bit lengths, and values adjacent to powers of two. All 160,000 lanes agreed with GMP modular exponentiation, including 35,471 positive tests. Measured CPU time per input was 0.601 µs at 198 bits and 0.607 µs at 205 bits on the test machine.

## How the filter works

Put B = 2^52 and R = B⁴. An integer x encodes x/R modulo n. For odd n, testing 2^(1−n) ≡ 1 is equivalent to testing 2^(n−1) ≡ 1. The signed exponent 1−n has prefix h = floor((1−n)/2^198) in [−128,−1]. The Montgomery representation of 2^h is therefore simply the integer 2^(208+h). Append each of the remaining 198 bits by computing 2^bit x² followed by Montgomery reduction.

The four-limb square uses ten products with off-diagonal terms doubled. Each of four cancellation steps picks q in [0,B) with q ≡ −a/n mod B, where a is the low column. Adding qn and shifting down one limb gives an exact division by B. The carry from a and the low product is ceil(a/B). The four steps together turn a value T into (T + Qn)/R with 0 ≤ Q < R.

When x ≤ R/4, the next residue is below 2x²/R + n ≤ R/4, since n < R/8. The only other initialization is x = R/2, for which the next residue is R/4 or R/2 exactly. Thus all four-limb results fit without a corrective subtraction. A final reduction divides out R and returns an integer between 0 and n inclusive. Testing that integer for equality to one is sufficient.
