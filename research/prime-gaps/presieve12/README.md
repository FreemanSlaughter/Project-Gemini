# Testing small divisors on demand in the prime-chain search

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

20 December 2026

**The on-demand filter increased measured throughput by 26.14%.** The [paired scans](pairs.tsv) covered 16 disjoint intervals of 500 million integers each at a gap threshold of 1,854. Both implementations produced byte-identical chains, reported gaps and deterministic counters over all eight billion integers. They used 4,418,905 chain links and 13,790,567 candidate screens per pass. No gap exceeded the threshold. The measurements reuse intervals inside the main search and contribute no additional coverage.

The [benchmark](measure.py) ran each pair twice in opposite orders and compared complete chain files. It alternated the initial order between rows. The new filter was faster on all 32 comparisons. The two versions used the same prime tests, span, strip boundaries and chain construction. Only the small-factor sieve changed. These percentages apply to the standalone change, and may differ when combined with other optimizations.

| First scanner | Paired runs | Baseline CPU seconds | On-demand CPU seconds | Throughput gain |
|---|---:|---:|---:|---:|
| Baseline | 16 | 8.482 | 6.901 | 22.91% |
| On demand | 16 | 8.601 | 6.642 | 29.50% |
| Combined | 32 | 17.083 | 13.542 | 26.14% |

## Why fewer sieve writes can help

The [original filter](../speed11/sparse.cpp) clears multiples of every odd prime through 4,093 in an array with 4,194,304 bits. With a gap threshold of 1,854, each prime chain visits a small fraction of the surviving positions. The [new filter](lazy.inc) retains that array and tests divisibility in two stages.

1. Periodic bit masks cover primes through 103 over the entire span. We chose this split after testing several small-prime cutoffs on synthetic sequences of nearby queries.
2. For each position the search visits, AVX-512BW checks the remaining prime divisors through 4,093 in groups of 32. The high-level search receives the same latest eligible position at or below its limit. Unvisited bits in the array only represent the first stage.

For the second stage, write each odd candidate as A + 2i, with A the odd start of the block. Let i = 32,768j + r. For an odd prime p, prepare b = (A/2 + 32,768j) mod p, using the modular inverse of 2. The candidate is divisible by p exactly when x = r + b is divisible by p. Since 0 ≤ x ≤ 32,767 + 4,092, a 16-bit lane is sufficient.

Let v be the multiplicative inverse of p modulo 65,536. Compute y = xv mod 65,536. If p divides x, y is the ordinary integer quotient and y ≤ floor(65,535/p). Conversely, if y satisfies this bound, then py and x are congruent modulo 65,536 and both lie between 0 and 65,535. Therefore py = x. The test is exact. We store bv mod 65,536 for each strip and prime so that the per-query operation uses one packed multiply, add and unsigned comparison. Repeating the final prime fills any unused lanes.

The [independent test](check.cpp) crosses out odd multiples directly in sixteen blocks. It checks all 67,108,864 odd positions and compares 3,145,744 search queries, including queries at each 64-bit word boundary. The [builder](build.py) also adapts the [GMP validation](../speed11/validation.txt) to check the combined mask and on-demand test.

## Reproduction

The recorded [CPU totals](summary.tsv) use the scanner's internal clock. They include per-block preparation, prime searches and chain encoding. The one-time filter initialization, process startup and independent comparisons are excluded. Timing varies by hardware and other workloads.

From the prime-gaps directory, verify the saved paired data with Python 3.12.

```sh
python3 -B presieve12/summary.py | cmp - presieve12/summary.tsv
```

For a full repeat use GCC with C++17, GMP development headers and a machine with AVX-512F, BW, DQ and IFMA. The script compares all deterministic fields against the saved measurements, then prints the new timings.

```sh
bash presieve12/reproduce.sh
```
