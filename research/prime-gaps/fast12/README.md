# Faster deterministic prime chains above 1.47 × 10²⁰

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

20 December 2026

The selected implementation checked a range of **100 billion integers in 58.8602 CPU seconds**, compared with 108.202 seconds on the [original scanner](../speed11/README.md). That is **83.83% higher throughput** in this [single comparison](long.tsv). Both returned the same 55,236,517 steps, 172,470,545 candidate screens and identical chain bytes. This comparison overlaps the first block of the new search. It adds no separate coverage.

The record threshold is 1,854. The primes in a chain need not be consecutive. Any step of length at most 1,854 rules out a larger prime gap between its two primes. A step longer than the threshold requires a consecutive-prime check. That rule is unchanged in this experiment.

## Matched trials

We [timed](benchmark.py) six builds on eight disjoint half-billion-integer intervals in the first 400 billion integers of the continuation. We randomized build order separately within each interval. Every build returned the same reported events and the same SHA-256 digest of each chain. These trials cover 4 billion integers within the main search. CPU time covers the scanner's chain construction and encoding. It excludes compilation and subsequent independent checks.

| Method in the [trial data](pilot.tsv) | Total CPU seconds | Throughput change from original |
|---|---:|---:|
| base | 4.350087 | 0% |
| vec-dual-lazy | 2.531283 | +71.85% |
| vec-dual-mix103 | 2.493454 | +74.46% |
| vec-dual-strong-lazy | 2.475570 | +75.72% |
| vec-dual-tail113 | 2.608346 | +66.78% |
| vec-dual-tail193 | 2.514507 | +73.00% |

The selected build ran faster than the original on all eight intervals. Dropping one interval at a time gave gains between 73.25% and 78.98%. The differences between the faster builds are small enough that the ranking could change with system load. We selected **vec-dual-strong-lazy** for throughput and for its identical divisibility checks through 4,093. The long comparison reuses a production block that contains some of the tuning intervals. It tests the cost of a longer scan and cannot serve as an independent estimate of the tuning gain.

## What changed

The [builder](hybrid.py) applies four separately tested changes in order. The individual speedups cannot be added, since the changes affect some of the same operations.

1. [Vector Fermat test](../vector12/README.md) shortens the sequence of dependent arithmetic operations for the 67-bit candidates. It uses the previous implementation outside the specialized range. A positive Fermat result alone never proves primality.
2. [Paired verification](../batch12/README.md) temporarily accepts Fermat positives and packs the full strong tests for two candidates into three vectors. If any check fails, the scanner discards that entire tentative block and repeats it with immediate verification. It emits no provisional steps.
3. [Strong tests](../strong12/README.md) use subtractive Montgomery reduction for squaring. This also applies to unpaired candidates and the immediate verification path. The twelve prime bases through 37 give deterministic answers at these inputs, as described in the [proof of the coverage rule](../speed11/README.md).
4. [On-demand sieving](../presieve12/README.md) fills the initial bit map through prime 103. It uses 32 simultaneous 16-bit divisibility checks for the remaining primes through 4,093 only when positions are needed. Independent enumeration confirms that the selected positions match full sieving.

Two alternatives tested here work backward in windows of 64 odd candidates. For each prime q a small table maps a remainder r to a mask. Bit i is zero precisely when r − 2i is divisible by q. Each of eight parallel searches [caches its own mask](tail.hpp) as it works down from the offset limit. This avoids building a full bit map.

* The [tail versions](patch.py) use only primes through 113 or 193 for this preliminary filter. They perform more Fermat screens. They have the same deterministic final primality checks.
* The [mixed version](layers.py) follows the mask through 103 with the on-demand divisibility test through 4,093. Like the selected build, this also matches the original number of screens.

## Reliability checks

The combined build passed the original [GMP comparisons](../speed11/validation.txt), the [sieve and position checks](../presieve12/check.txt), [paired arithmetic checks](paired.txt), [known-gap controls](../speed11/integration.tsv) and [three pseudoprime retries](retry.tsv).

We also [deliberately let every active candidate through the first screen](recovery.py) in a separate test build. All eight tentative blocks across seven intervals triggered a retry. For each interval the repaired chain was byte-identical to both the original and the unmodified fast build. We independently checked every resulting prime and excess gap in Python. The [results](recovery.tsv) include a 966 gap and the published 1,854 gap. Each was found when the threshold was two lower and excluded at equality.

## Reproduction

Use Linux, GCC with C++17, AVX-512F/DQ/IFMA/BW, GMP, OpenSSL development headers and Python 3.12 with assertions enabled. Run these from the prime-gaps directory.

```sh
python3 -B fast12/summary.py fast12/pilot.tsv |cmp - fast12/pilot-summary.tsv
bash fast12/controls.sh
bash fast12/reproduce.sh
```

The final script repeats the controls, timing study and long comparison. Timings can vary by host. To build just the optimized scanner and use the original command-line format run the following.

```sh
mkdir -p fast12/build
python3 -B fast12/hybrid.py vec-dual-strong-lazy -o fast12/build/chain
fast12/build/chain 147000004000000000000 147000004001000000000 1854 fast12/build/chain.bin
```
