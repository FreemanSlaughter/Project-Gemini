# Testing two concurrent Fermat vectors

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

20 December 2026

The isolated Fermat test ran **30.70% faster** when processing two eight-candidate vectors together. The full scanner gained **3.84%** in aggregate over the [optimized scanner](../fast12/README.md). The complete program was faster on 10 of 16 intervals. Its measured change ranged from −1.54% when the baseline ran first to +9.98% when the trial ran first. System load and run order could account for much of the difference. This is an experimental variant. The trials overlap the main search and add no coverage.

## Paired measurements

| Operation | Pairs | Base CPU seconds | Trial CPU seconds | Throughput change |
|---|---:|---:|---:|---:|
| [Sixteen-candidate Fermat screen](timing.tsv) | 12 | 1.307020 | 1.000000 | +30.70% |
| [500 million integers per interval](pilot.tsv) | 12 | 3.722991 | 3.527754 | +5.53% |
| [2.5 billion integers per interval](long.tsv) | 4 | 6.645070 | 6.457210 | +2.91% |
| [All 16 billion integers](summary.txt) | 16 | 10.368061 | 9.984964 | +3.84% |

The [screen comparison](compare.cpp) checked every bit of the two-vector mask against two calls to the [single-vector code](../vector12/README.md) for 49,152 batches of 16 random odd inputs near the search range. It also tested both single-vector paths. Each timed pass repeated the same input set 20 times, for 983,040 batches per implementation overall. The trial won all 12 timing pairs.

The [scanner comparison](benchmark.py) used disjoint intervals in the first two trillion integers of the continuation starting at 147000004000000000000. Both experiments reversed the order in pairs two and three of each group of four. We report total baseline CPU seconds divided by total trial CPU seconds, minus one. Dropping any one of the 16 scanner pairs gave gains from 1.66% to 6.71%. Among just the four longer pairs, dropping one gave changes from −1.05% to +7.60%. Timings exclude compilation and independent verification.

A [clean rebuild](repeat/summary.txt) on the same 16 intervals confirmed that the faster screen did not reliably improve total running time. The isolated screen gained 44.57%, while the full scanner ran 0.97% slower, winning seven of the sixteen pairs. Both sets of measurements ran alongside the main search. All deterministic checks matched. We kept the original fast12 build in production.

## How the scanner works

The [builder](build.py) starts with the vec-dual-strong-lazy configuration of fast12. It computes the usual eight strip boundaries of the first block, then uses that block's last prime as the start of the next block. Each block has a separate sieve. Once both sets of candidates are available, the [interleaved loop](interleave.inc) alternates one Montgomery square from each vector for 61 rounds. The arithmetic is unchanged. This gives the processor independent work while waiting for the preceding square in the other vector. When one block finishes early the scanner reverts to one vector. Inputs outside the specialized range use the existing Fermat code. The full program still pays for sieving, strong primality tests, partially filled vectors and chain output.

The scanner checks tentative primes before emitting any steps. Failure of a strong test discards both tentative blocks and forces an immediate-verification replay, so a rare base-2 pseudoprime could increase the number of screens. The order of the final chain remains unchanged. The baseline and trial agreed on all 8,837,879 links, 27,595,143 screens and every chain byte in these timed intervals. Neither reported a gap above 1,854.

## Additional checks

The trial passed the original [integration cases](../speed11/integration.tsv) and [three base-2 pseudoprime tests](../fast12/retry.tsv). In a separate [fault injection test](controls.py), every active candidate passed the tentative screen. All seven groups across six intervals then required a retry. The [recovered chains](controls.tsv) were byte-identical to the clean hybrid and interleaved runs. The independent [GMP verifier](../speed11/native.cpp) checked every link of each recovered chain. These cases include an unpaired final block and two known gaps, 966 and 1,854, each in the second block of a pair. The scanner reported each gap with a threshold two below its width and excluded each at equality.

## Reproduction

Measurements used GCC 14.2.0 on an AMD EPYC 9V74. Run from the prime-gaps directory with Bash, Python 3 with assertions enabled, GCC with C++17, AVX-512F/DQ/IFMA/BW, GMP and OpenSSL development libraries. The first command verifies the saved summary. The second rebuilds the programs, repeats the checks and timings, compares deterministic fields with the saved data and prints new timings.

```sh
python3 -B lanes12/summary.py | cmp - lanes12/summary.txt
python3 -B lanes12/summary.py lanes12/repeat | cmp - lanes12/repeat/summary.txt
bash lanes12/reproduce.sh
```
