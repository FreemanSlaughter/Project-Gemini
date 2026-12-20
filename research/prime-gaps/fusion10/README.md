# Combining faster setup and paired masks for 409# through 439#

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

20 December 2026

**The combined scanner increased throughput by 9.36% on short, eight-block searches.** The [original 621-bit scanner](../beyond10/README.md) and the [combined build](compile.py) agreed on every reported pair and deterministic counter over 9,961,472 matched windows. Both selected 103,004 windows, ran 1,953,037 base-2 tests and skipped 566,347 positions with known factors.

Each test used exactly the first eight blocks in the [production plan](../accelerated10/plan.tsv) for each of the 76 patterns in groups c through h. Each block contains 16,384 consecutive multipliers. The 409# sample ran from 114,689 to 245,760. Each higher wheel ran from 262,145 to 393,216. Width was 15,200 in every case. We used the four listed limits and a prefix of 56 pairs without modification. The samples are part of the main campaign and add no further coverage.

| Wheel | Patterns | Windows | Selected | Original CPU seconds | Combined CPU seconds | Throughput gain |
|---|---:|---:|---:|---:|---:|---:|
| 409# | 16 | 2,097,152 | 22,311 | 7.870 | 7.169 | +9.78% |
| 419# | 12 | 1,572,864 | 17,207 | 5.896 | 5.408 | +9.03% |
| 421# | 12 | 1,572,864 | 16,403 | 6.033 | 5.431 | +11.09% |
| 431# | 12 | 1,572,864 | 15,432 | 5.884 | 5.347 | +10.03% |
| 433# | 12 | 1,572,864 | 16,129 | 5.890 | 5.514 | +6.83% |
| 439# | 12 | 1,572,864 | 15,522 | 6.290 | 5.752 | +9.35% |
| All | 76 | 9,961,472 | 103,004 | 37.862 | 34.620 | +9.36% |

The highest reported merit in this timing sample was 20.781233 for a probable-prime gap of 8,724 on 433# row 6, multiplier 378,375. This study checks scanner equivalence. It makes no record claim or independent certification of that pair.

## What the two changes do

* The [409# setup](../opt409/phase.py) finds the modular inverse of each block step by the extended Euclidean algorithm. It then initializes each offset by a fixed-point multiplication. For a sieve prime q, step A, and first window origin B, let h be the residue of −A⁻¹ modulo q. For offset x, multiply the low 32 bits of ceil(2³²h/q) × ((B mod q) + x) by q and take the high 32 bits of that product. The result is the index of the first multiple of q. Rounding the slope upward increases the result before flooring by less than one, since ((B mod q) + 15,200) × q < 2³². The code checks that bound.
* The [paired masks](../fast367/README.md) store the original survivor bits and later strike bits for permitted offsets. Keeping these masks separate preserves the early-stop prefix. A strike from a later sieve consumes a prefix slot and saves a base-2 test. With L permitted offsets, the old snapshot used 7,600 + ceil(L/8) bytes per selected window. The new one uses 4 × ceil(L/16). Across one scan the logical snapshot payload fell from 796,129,016 to 26,729,152 bytes, a 96.64% reduction. This excludes job metadata, scratch buffers and spare capacity.

Both builds use the same run-time wheel selection, compact deep marking, 621-bit Fermat screen and GMP checks on reported pairs. This comparison measures the two changes together. Setup happens once per process, so the percentage gain can shrink on longer runs. The paired masks reduce data movement on every selected window.

## Timing and verification

The [paired runs](paired.tsv) interleave wheels by row number. Within each wheel exactly half of the rows start with each version, and a second pass reverses the order on every row. The [summary](summary.tsv) counts windows once and averages the two CPU times for each method. It reports original CPU seconds divided by combined CPU seconds, minus one, as a percentage. This includes scanner setup, sieving and testing, and excludes separate trace work and process launch overhead.

The two passes gave +9.16% and +9.56%. The combined scanner ran faster on 68 of 76 patterns. Resampling matched rows within each wheel 5,000 times gave a middle 95% range of +7.70% to +11.01%. This describes sensitivity to the observed rows. Shared-host performance can vary.

* The [raw output](output.jsonl) preserves all emitted pairs and progress counters after removing the CPU-time fields. Both builds and both passes must match. The digest in the timing table covers standard output followed by a zero byte and the normalized progress log.
* [Decision traces](trace.tsv) on the first pattern of each wheel matched exactly for 8,431 selected multipliers, 159,258 screened offsets and results, and 46,082 skipped offsets. The combined trace build checked 11,224,992 initial strike indexes by direct substitution into the divisibility condition.
* The [scalar verification](trace.py) reconstructs each first pattern’s strongest reported window by the Chinese remainder theorem. Ordinary division at all four sieve depths and Python modular exponentiation recovered the same two endpoints and the same 1,346 skipped or tested positions in order across those six windows.

## Reproduction

Use Python 3.12, GCC, GMP development headers and an [AVX-512 host](../highengine/README.md). From this directory, the first command recomputes the statistical summary from archived measurements. The second rebuilds both versions, reruns the two passes and all checks, and writes fresh timings under `build/`.

```sh
python3 -B summary.py | cmp - summary.tsv
bash reproduce.sh
```

Compile the combined binary separately with `python3 -B compile.py -o fused`. It accepts the original `GAP_WHEEL` setting and `cascade` mode. For example, the first 409# test runs from this directory as follows.

```sh
(cd ../accelerated10 && GAP_WHEEL=409 ../fusion10/fused 15200 1 114689 8 630 56 cascade 584 544 485)
```
