# Direct search across 23 residue patterns

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

The [4,266 gap](../record-4266/README.md) raised our highest direct-search merit from [26.703998816685](../rounds/results.tsv) to **30.188030432268**. It beats the listed merit for that length by 1.425289041793. The [2,894 gap](../record-2894/README.md) improved its own entry by 1.742388789748.

| Quantity | Result |
|---|---:|
| Windows examined | 12,026,511,360 |
| Windows selected | 258,425,323 |
| Individual base-2 screens | 3,806,557,176 |
| Consecutive-prime pairs certified | 36 |
| Primality certificates validated | 72 |
| Proper divisors checked | 109,432 |
| Strong compositeness witnesses checked | 3,000 |
| Total interior integers checked | 112,432 |

## Earlier starts

Both record pairs have two independently checkable proofs. The Lucas checkers use standard Python. The ECPP certificates require PARI.

| Length | Run | Multiplier | Proof of both primes | Interior composites |
|---:|---|---:|---|---|
| 4,266 | t7 | 326,884,462 | [Lucas](../record-4266/README.md) · [ECPP](proofs/t7-326884462.json) | [4,265 witnesses](proofs/t7-326884462.tsv) |
| 2,894 | m6 | 336,519,909 | [Lucas](../record-2894/README.md) · [ECPP](proofs/m6-336519909.json) | [2,893 witnesses](proofs/m6-336519909.tsv) |

## Search method

A covering row fixes one forbidden offset modulo each prime q through P. We solve B ≡ −r(q) mod q with 0 ≤ B < P#, where P# denotes the product of all primes through P. Every window begins at B + m × P#. A second sieve through 7,000 screens each window. We test both sides of its midpoint when the count of remaining offsets is at or below the row’s cutoff. The [covering study](../novelcovers/README.md) describes the objective and [the cutoff estimates](../novelcovers/CUTOFFS.md) explain the selection.

| Runs | P | Inclusive m range | Window length | Cutoff | Windows |
|---|---:|---|---:|---|---:|
| d1–d4 | 137 | 15,000,000–711,319,999 | 3,950 | 182, 181, 182, 182 | 2,785,280,000 |
| d5–d6 | 137 | 15,000,000–711,319,999 | 3,950 | 183, 183 | 1,392,640,000 |
| t7–t8 | 137 | 15,000,000–457,367,999 | 3,950 | 181, 182 | 884,736,000 |
| m1–m10, m12–m16 | 97 | 154,761,000–619,018,023 | 2,850 | See [counts](counts.tsv) | 6,963,855,360 |

The eight [137# patterns](cover/custom.3950.137) use the first four rows of `double.3950.137` and the first two rows each of `single.3950.137` and `triple.3950.137`. They change two, one and three additional residue classes respectively, starting from a pattern based on 137#/30. They cover 200- to 205-bit numbers. The [97# patterns](cover/custom.2850.97) are lines 43–58 of [prior.txt](../novelcovers/prior.txt), chosen for 149- to 150-bit numbers. We skipped m11 because its start was within 400 of an earlier class when allowing reflection modulo 97#. The [97#](../novelcovers/audit97.txt) and [137#](../novelcovers/audit.txt) separation checks establish disjointness from the tested classes and listed starts. They cannot exclude previous unpublished searches.

For d1 and d2 we used the previous [205-bit engine](../rounds/search205.cpp). For the remaining runs we used the [optimized 205-bit](../fast205/README.md) and [154-bit](../fast154/README.md) sieves. They group eight offsets into one byte so a block of 16,384 windows fits into 16 KiB per group. We reran each winning block with both implementations. The [comparison](build-check.txt) covers the reported hits, partial histograms, selection counts and screen counts for these blocks.

## What the evidence supports

This is a selective search. A window can miss a gap that lies away from its midpoint. The sieve discards many windows and the base-2 Fermat screen can accept a composite. The software uses GMP to recheck high scores. All pairs in [results.tsv](results.tsv) have two PARI primality certificates and a checked divisor or strong compositeness witness for every interior integer. The proofs establish the pairs independently of this search strategy.

Each run's `.txt` file in [logs](logs/) contains successive bests and hits above merit 24, with columns for merit, gap, both endpoints, covering index, multiplier and both signed offsets from the window start. Endpoints may lie outside the initial window when one side has no prime. Each `.log` gives cumulative counts, best merit and CPU time. Time depends on machine load.

The [results table](results.tsv) includes each run's best, all logged merits at least 24 and any logged improvements on the catalogue. The listed merit and delta are recomputed from the exact start in the [SQL snapshot](../records/allgaps.sql). Some older merits are given to only two decimal places even when the table displays trailing zeros. A positive delta indicates an earlier start. Keep the prime columns as text to avoid losing digits.

## Reproducing the results

Run from `research/prime-gaps` with Python 3.12 and the [verification dependency](../verify/requirements.txt).

```sh
python3 campaign/review.py
```

This checks the logged coordinates, recomputes the CRT solutions and the survivor counts for the certified windows, replays all proofs and compares the tables. The proof check is independent of AVX-512. To repeat the separate check of the two builds, use Linux x86-64 with GMP development headers, a C++17 compiler and AVX-512F/DQ/IFMA/BW/BITALG.

```sh
python3 -B campaign/compare_builds.py
```

To repeat the entire search, use a working copy. The scripts overwrite the logs and require the same instruction sets. They process each specified row in turn. Repeating the search takes substantially longer than replaying the proofs.

```sh
bash campaign/scan137.sh 1 2 3 4 5 6 7 8
bash campaign/scan97.sh 1 2 9 3 6 10 4 5 8 7 12 13 14 15 16
make -C verify
python3 campaign/review.py --generate
python3 campaign/review.py
```
