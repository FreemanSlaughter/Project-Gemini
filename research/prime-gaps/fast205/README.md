# Faster sieve for the 137# prime-gap search

This is a drop-in implementation of the 205-bit search in [rounds/search205.cpp](../rounds/search205.cpp). The search space, survivor cutoff, offset order, Fermat screen and GMP follow-up are unchanged. It uses AVX-512 BITALG and BW in addition to the original AVX-512F/DQ/IFMA requirements. The byte layout and GMP limbs assume x86-64 Linux.

## Reproduce the comparisons

Build from this directory with C++17 and GMP installed.

```sh
g++ -std=c++17 -O3 -march=native ../rounds/search205.cpp -lgmpxx -lgmp -o ref
g++ -std=c++17 -O3 -march=native search205.cpp -lgmpxx -lgmp -o fast
g++ -std=c++17 -O3 -march=native check.cpp -o check
./check
python3 benchmark.py
python3 benchmark.py --reverse
```

The fixed-seed bitset test compares every bit and count of 1,310,720 windows at offset lengths 321, 350, 352, 383 and 384. It covers collisions, exact boundaries, partial bytes and the largest possible guard writes. The search executable itself accepts lengths from 321 to 383 as in the reference. All five bitset tests passed.

The benchmark checks stdout byte for byte and compares stderr after removing elapsed CPU times. The five cases use the original covering file. Each ordering tests 9,437,184 windows, including 2,097,152 at cutoff zero to isolate the sieve. The four nonzero cutoffs together generate 2,686,870 Fermat screens per build. The benchmark compares aggregate counts and reported hits. Run from the `rounds` working directory to pass the original four search arguments directly, for example `../fast205/fast 5 181200000 128 179`.

## Implementation

Each of the 16,384 windows contributes one byte to each group of eight offsets. A group fits in 16 KiB and all of its prime strikes complete before the sieve moves to the next group. The eight starts for a prime advance together in steps of q. A last strike can extend at most q−1 bytes beyond the active group. The next group gets cleared before use and the final group has an allocated tail. Each start advances by subtracting 16,384 modulo q, independent of these discarded strikes.

Two vector subtotals for up to 24 groups each stay below 256. The sieve adds them as 16-bit counts and transposes only those windows that reach the cutoff. The screening loop caches each selected window's center in four limbs and adds the offset with carry propagation. It reuses the [original 205-bit Fermat filter](../rounds/vector205/test.h).


## Measurements

Both [the first run](benchmark.txt) and [the reversed ordering](benchmark-reverse.txt) matched all reference outputs after the removal of timings. The table sums CPU seconds across both orderings. Other computations shared this host, so the speed ratios can vary.

| Cutoff | Original CPU seconds | Optimized CPU seconds | Original / optimized |
|---|---:|---:|---:|
| 0 (sieve only) | 1.036 | 0.753 | 1.38× |
| 179 | 2.128 | 1.555 | 1.37× |
| 180 | 2.059 | 1.578 | 1.30× |
| 181 | 1.984 | 1.843 | 1.08× |
| 182 | 1.943 | 1.568 | 1.24× |
| All nonzero cutoffs | 8.114 | 6.544 | 1.24× |

The first cutoff-181 run took 2% longer than its reference. Summing both orders at this cutoff gives a small improvement.
