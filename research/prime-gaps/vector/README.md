# Eight parallel base-2 Fermat tests

The header provides `unsigned fermat8(const uint64_t a[8][3])`. Each row is a positive odd integer greater than 1 and strictly below 2^154, stored in three little-endian 64-bit words. Bit i of the return value is set when 2^(n−1) ≡ 1 mod n for row i. A zero bit proves compositeness. Follow positive results with a stronger test or primality proof. The code needs C++17 and a CPU with AVX-512F, AVX-512DQ and AVX-512IFMA.

Build and run the differential test from this directory on a supported machine.

```sh
g++ -std=c++17 -march=native -O3 bench.cpp -lgmpxx -lgmp -o bench
./bench 40000
```

The seed is fixed. The argument counts groups of eight. The run compared 320,000 inputs against GMP modular exponentiation and found 74,626 passing inputs with zero disagreements. The sample includes primes, odd composites, inputs near powers of two, and mixed bit lengths.

## Arithmetic

Write B = 2^52 and R = B³. A value x represents x/R modulo n. Since n is odd, base 2 is invertible and one can evaluate the exponent 1−n instead of n−1. The signed prefix h = floor((1−n)/2^147) lies in [−128,−1]. To initialize, use x = 2^(156+h), an exact power of two representing 2^h. Append the 147 low bits of 1−n, one at a time. Each step replaces x by the Montgomery reduction of 2^bit x². The six columns are formed from 52-bit low and high products, with off-diagonal products doubled.

Each cancellation of a low column a chooses q ≡ −a/n mod B, 0 ≤ q < B. Adding qn makes the low column divisible by B. The carry from a plus the low product is ceil(a/B). After three cancellations the new value lies between 0 and 2^bit x²/R + n, exclusive of the upper bound.

For n < R/8 the initial value is at most R/4 or exactly R/2. An exact R/2 remains unchanged on a one bit and becomes R/4 on a zero bit. Once x ≤ R/4, the upper bound remains R/4. For the larger range n < R/4, the invariant x ≤ R/2 gives the upper bound R/2 + n. Subtracting n when the result reaches R/2 preserves the invariant. A final Montgomery reduction divides x by R modulo n, returning an integer between 0 and n inclusive. Consequently equality to 1 suffices.
