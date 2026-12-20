# Saving only the survivor and strike masks at 367#

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

20 December 2026

**The paired masks reduced the sieve state copied for selected windows by 96.47%.** On 7,864,320 windows from the completed [accelerated 367# search](../sprint9/README.md), the two versions made identical selections and reported identical gaps. The measured throughput increased by 3.84%. The paired version was faster on nine of the 12 patterns. The two timing orders gave increases of 5.22% and 2.45%. The middle 95% of 10,000 paired resamples of the 12 rows ranged from +0.62% to +6.88%. This range measures sensitivity to the observed rows. Concurrent workloads and processor differences can affect timings.

## What the scanner stores

The [compact scanner](../compact9/README.md) batches selected windows from up to 16 blocks before running the eight-lane base-2 screen. For each selected window it copies 6,900 strike bytes covering odd positions after the deep sieve. It also revisits the coarse sieve to save one bit for each offset permitted by the 367# pattern.

The [paired version](compile.py) reuses two masks that the search already computes. It stores consecutive sets of 16 offsets, with two bits per offset.

1. The first mask marks survivors of the sieve through 16,384. It preserves the order and number of prefix slots on each side of the midpoint.
2. The second marks strikes by primes above 16,384 through 196,607. It comes from the final vector gather in the [staged counter](../rank8/stages.hpp).

The cursor chooses the next position using the first mask. The second tells it whether to skip a base-2 test. A skipped position still consumes a prefix slot. Combining the masks into a single set of survivors would change which positive tests can trigger early stopping. Both builds use [the same four limits](../sprint9/stages.tsv), the same 56 pairs and the same order of jobs and lanes.

For L permitted offsets, the original payload is 6,900 + ceil(L / 8) bytes. The new payload is 4 × ceil(L / 16) bytes. The final group is padded, with any invalid bits cleared in the first mask. The tested patterns have 976 to 979 permitted offsets. This means 7,022–7,023 bytes originally and 244–248 bytes with the paired masks. The largest batch required 17,641,776 bytes originally and 622,976 bytes with the new masks. These are logical payload sizes. They exclude job metadata, vector capacity and scratch space used during sieving.

## Matched comparison

Each of the 12 patterns used multipliers 25,165,825 through 25,821,184. Each row ran in both orders, alternating the first version across rows. The [timing table](paired.tsv) records all four scans per row. The [summary](summary.txt) counts each center once, averages both timings per method and divides the original CPU time by the new CPU time to estimate the throughput ratio. Timings cover scanner setup, sieving, screening and internal checks. The separate tracing and proof checks are excluded.

| Measurement | Compact scanner | Paired masks |
|---|---:|---:|
| Selected windows | 70,265 | 70,265 |
| Base-2 screens | 1,159,753 | 1,159,753 |
| Skipped screens | 336,659 | 336,659 |
| Snapshot bytes copied | 493,465,335 | 17,402,680 |
| Mean CPU seconds | 15.359505 | 14.791675 |

The strongest timing-sample result was a [certified gap of 7,750](winner.txt) at merit 21.645609522414 on row 1, multiplier 25,693,989. We verified the [two PARI certificates](winner.json) and [7,749 interior witnesses](winner.tsv). The catalogue merit for that length was 29.853411946346. A gap of at least 15,232 here would exceed the [overall merit record](../target42/README.md). All timed and validation intervals were already searched. These tests add no new coverage or record claims.

## Independent checks

We compared all emitted pairs and counters after excluding timing fields. We then [traced](check.py) the selected multipliers, every skipped offset, every screened offset and its base-2 result. The two traces agreed byte for byte on every timed interval. The [digests and checks](checks.tsv) include an additional 13 separate blocks containing the [certified results](../sprint9/results.tsv). On these blocks a third build using GMP confirmed all 34,671 base-2 tests.

For the 13 certified pairs, a scalar replay reconstructs each origin by the Chinese remainder theorem. It strikes the full 13,800-position interval by ordinary modular arithmetic, checks all four cutoffs, then tests the remaining positions with Python modular exponentiation. All 4,142 skipped or tested offsets agreed in order, and the same endpoints were recovered. The original endpoint and interior certificates remain in [sprint9](../sprint9/README.md).

## Reproduction

From this directory run the following commands with Python 3.12, GCC, GMP development headers and a host supporting the [AVX-512 scanner](../highengine/README.md).

```sh
python3 -B summary.py | cmp - summary.txt
bash reproduce.sh
```

The [reproduction script](reproduce.sh) compares deterministic columns and full trace digests, then writes new timings and their summary under `build/`. The paired binary accepts the standard 367# `cascade` command. Other scoring and diagnostic modes continue to use the original scanner.

With [cypari2](../verify/requirements.txt), run `python3 -B winner.py | cmp - winner.txt` to verify the timed sample’s strongest gap.
