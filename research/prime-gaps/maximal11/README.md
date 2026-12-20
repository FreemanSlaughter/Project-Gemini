# Searching for the next maximal prime gap beyond 1.47 × 10²⁰

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

20 December 2026

**No gap exceeded 1,854 in the four trillion integers we checked beyond the published search boundary.** The [published maximum](../frontier11/README.md) stands. The search covered consecutive integers from 147,000,000,000,000,000,000 up to but excluding 147,000,004,000,000,000,000. The last gap crossing the end boundary is 154. Taking the previously published coverage as complete, the next strict maximum can start **no earlier than 147000004000000000061**, the first prime above this interval.

| Distance above the published boundary | Method | Conclusion |
|---|---|---|
| 0 to 100 billion | Complete segmented sieve | Largest gap 906 |
| 100 billion to two trillion | Prime chains with threshold 900 | Largest gap 966, occurring twice |
| Two trillion to four trillion | Prime chains with threshold 1,854 | No gap above 1,854. The exact largest gap here is undetermined. |

In the first two trillion integers, [17 gaps exceeded 900](gaps.tsv). The two equal leaders are consecutive-prime pairs. They fall short of the global record.

| Lower prime | Upper prime | Gap | Proof |
|---:|---:|---:|---|
| 147000000481702744573 | 147000000481702745539 | 966 | [Certificate](proofs/147000000481702744573.json) |
| 147000000612486962981 | 147000000612486963947 | 966 | [Certificate](proofs/147000000612486962981.json) |

The [summary](summary.txt) covers one continuous range. The 156 [chain searches](scans.tsv) after the initial sieve used 3,319,939,276 steps. The independent [GMP replay](replay.tsv) decoded every step and retested 6,484,427 right endpoints, including both fixed-stride samples and required checks. Full chain files total 3,324,191,144 bytes before compression. The archived digests let another run check them byte for byte.

This covers 0.004% of the next 10¹⁷-integer block. The next coordinate after this run is **147000004000000000000**. This is a local search result. The [public ledger](../frontier11/README.md) and [OEIS list](https://oeis.org/A005250/b005250.txt) were unchanged when we rechecked them at 03:00 UTC. The project still listed this block as reserved.

## Why this range

A strict maximal prime gap is longer than every gap with a smaller lower prime. The [published record](../check11/README.md) is 1,854 between 101412319996363309069 and 101412319996363310923. A tie does not count. A candidate must have length at least **1,856**. The [published coverage audit](../frontier11/README.md) reconciles all 85 record lengths with OEIS and 470 contiguous blocks reported complete above 10²⁰. We independently verified 565 distinct reported pairs. We rely on the earlier searches for the completeness of those blocks.

We began at B = 147000000000000000000. The first gap crossing B has [length 152](boundary.json). Starting here lets us compare a candidate with all preceding gaps under the published coverage assumption. The first 10¹⁷-wide block beyond B was marked reserved in the [source ledger](../frontier11/blocks.tsv). We made no reservation and do not claim priority or that another searcher had never checked any part of this range.

The [catalogued gap of 1,858](../check11/listed1858.json) at 39422251630462640179641871 bounds how late the next maximum can occur. Its endpoints and interior prove a genuine gap. The intervening range has incomplete public coverage. There may be a larger gap before it.

## Two ways to cover an interval

### Complete sieve over the first 100 billion integers

We generated [552,324,312 primes below 12,250,000,000](base.cpp), beyond the square root of the upper bound. The three counts split at 2³² and 2³³ agree with independent prime counts. The [full sieve](sieve.cpp) uses one byte per 30 consecutive integers. Each bit represents one residue coprime to 30. Primes through 131,072 strike in cache-sized tiles. For the larger primes the code estimates the first multiple with floating-point division, corrects it with integer arithmetic and checks that the remainder is less than the prime. At our bound, the quotient is below 2⁵¹, so binary64 conversion and division give an error below one unit. The residual fits in a signed 64-bit word. Only cofactors coprime to 30 can hit a stored position.

Every composite has a prime divisor no larger than its square root. All surviving bits therefore represent primes. A 64-bit word spans 240 integers. Within one word every gap is shorter than 240. Comparing the last and first primes of consecutive nonempty words suffices to find a local maximum once a gap of at least 240 is observed. The code requires this condition for each section. We also [checked all 165 boundaries](joins.tsv) of the full and sparse searches, including both ends. The largest gap crossing any of them was 316.

The [eight sections](full.txt) include 320 extra integers for word alignment. We removed that overhang from the prime count and counted the shared range only once. The first 100 billion integers contain **2,153,449,089 primes**. The largest internal gap is [906](full.json). The first four sections gave identical results with and without buffered writes. As an independent check we ran the second algorithm between the first and last prime of each section at a threshold of 700. It found 174 gaps above 700 and [matched the length and location](overlap.txt) of all eight section maxima.

### Prime chains across the remainder

For each [25-billion-integer interval](scans.tsv), the [scanner](../speed11/README.md) begins at the greatest prime at or below its left boundary. It ends at the least prime at or above its right boundary. These brackets ensure that gaps crossing a division between intervals are covered. If two primes in a chain are at most T apart, every consecutive-prime gap between them is at most T. When no next prime is available within T, the scanner finds the nearest prime beyond T and reports the excess. We certify such pairs separately.

Each chain endpoint must pass strong primality tests to the first twelve prime bases. The first simultaneous strong pseudoprime to those bases is 318665857834031151167461, by [Sorenson and Webster](https://doi.org/10.1090/mcom/3134). This makes the test deterministic for these inputs. A separate, cheaper base-2 test only rejects composites. The [controls](../speed11/integration.tsv) include the published gaps of 1,550 and 1,854 and exact ties at the cutoff.

We used T = 900 to determine the largest gap over the first two trillion integers. For the last two trillion we set T = 1,854 to cover more integers per CPU second. The second half can rule out a record even if it contains larger gaps than the first half's leader.

## Checking the results

Each scan writes a compact chain file and its SHA-256 digest. A [separate implementation](../speed11/native.cpp) decoded every link, checked each step and endpoint of the covered range, and checked every excess gap with GMP. For the other right endpoints the independent GMP pass used every 512th link, choosing the offset from the chain digest. The [verification table](replay.tsv) lists the counts. The original scanner performed the deterministic prime test at **every** chain prime. Its full coverage relies on the correctness of that computation.

The [gap proofs](proofs/) use Lucas primality certificates for the endpoints. Proper divisors or failing strong primality tests establish compositeness for every interior integer. These proofs can be checked with the Python standard library. They prove individual gaps. Reproducing the interval bound also requires the scans.

For a smaller independent check, the [chain excerpts](excerpts.tsv) give 1,024 steps on either side of each of the 17 gaps above 900. Sixteen are taken from the original chain files at the stated byte offsets. We generated the other chain around the fully sieved gap of 906. The [portable checker](excerpts.py) retests **all 34,850 chain primes** in these excerpts, confirms every step length and checks the interior of each long gap. This covers 29,862,216 integers already included in the total.

Run these checks from the prime-gaps directory using Python 3.12. Use Python with assertions enabled.

```sh
python3 -B frontier11/audit.py | cmp - frontier11/audit.txt
python3 -IBSO check11/gap.py verify check11/record1854.json check11/listed1858.json | cmp - check11/verified.txt
python3 -B maximal11/joins.py | cmp - maximal11/joins.tsv
python3 -B maximal11/excerpts.py | cmp - maximal11/excerpts.txt
python3 -B maximal11/verify.py | cmp - maximal11/summary.txt
python3 -IBSO check11/gap.py verify maximal11/boundary.json maximal11/full.json maximal11/proofs/*.json
```

The [full reproduction script](reproduce.sh) regenerates the prime table, full sieve, overlapping checks, chain files, hashes and independent sample. The chain files and base prime table are regenerated locally to avoid storing several gigabytes in the repository. Use Linux on x86-64 with GCC, OpenMP, AVX-512F/DQ/IFMA, GMP and OpenSSL development headers, four threads, 8 GiB or more of RAM and at least 7 GB free on disk. The complete independent replay with stride 1 costs substantially more CPU time than the sampled verification.

```sh
bash speed11/reproduce.sh
bash maximal11/reproduce.sh
python3 -B maximal11/chains.py maximal11/build/native maximal11/build/work --stride 1 >maximal11/build/all-primes.tsv
```
