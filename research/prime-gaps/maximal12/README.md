# Searching 20 trillion more integers for a maximal prime gap

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

20 December 2026

**No prime gap exceeded 1,854** in the new half-open interval [147000004000000000000, 147000024000000000000). The interval is five times the width of the [previous scan](../maximal11/README.md). Together the two runs span 24 trillion consecutive integers from the [reported public boundary](../frontier11/README.md) at 147000000000000000000.

The [final cut](joins.tsv) lies inside the gap of 54 between 147000023999999999987 and **147000024000000000041**. Assuming completeness of the earlier published work, the next strict maximal gap must start at this latter prime or later and have length at least 1,856. A gap of exactly 1,854 would tie the record. This search leaves the exact largest gap in the new interval undetermined.

At 04:01 UTC we rechecked the [public search ledger](https://docs.google.com/spreadsheets/d/1y0OWkPbf8dvg6cpNqGNawhIykAlAWAtI8vqUA4KPiQ8/edit?gid=2081297818#gid=2081297818) and [OEIS A005250](https://oeis.org/A005250/b005250.txt). Both source digests matched the [archived audit](../frontier11/README.md). The project still listed this block as reserved. The two local runs cover 0.024% of that block of 10¹⁷ integers. We made no changes to the public ledger.

## Coverage and checks

We split the extension into 200 intervals of 100 billion integers. The [scan manifest](scans.tsv) records coordinates, anchors, link counts, independent sample counts, excess counts, encoded sizes, SHA-256 digests and preliminary candidate counts. Adjacent searches overlap at their bracketing primes. An [independent calculation](joins.py) established both consecutive primes at each of the 201 cuts, including the join to the previous run. The largest gap across any cut was 312.

Each pair of chain primes at distance no greater than 1,854 bounds all consecutive-prime gaps between them. The [scanner](../speed11/README.md) would test for consecutiveness and report any longer step. Its twelve strong primality tests are deterministic for these inputs by [Sorenson and Webster](https://doi.org/10.1090/mcom/3134). Preliminary Fermat positives in the optimized build must pass all twelve tests before any chain is saved.

* Across 34,494,173,631 preliminary candidate screens, the scanners produced **11,047,320,739 chain steps**. The [independent GMP verifier](../speed11/native.cpp) decoded every step, checked each file digest, established both nearest-prime anchors and retested 10,788,608 right endpoints. This includes the final endpoint and every 1,024th step from a file-specific offset derived from its digest. The primary scanner tested all chain primes. The independent primality pass was sampled.
* The [sample archive](samples.tsv) includes the first and last 128 steps of every chain and 128 steps around each large gap recovered below. The [Python checker](samples.py) retests every prime in those windows. The full binary chains occupy 11,074,871,013 bytes and can be regenerated using the instructions below. The saved manifest and excerpts alone cannot independently establish all unsampled primality results.

## Speed and replication

| Intervals | Scanner | New width | Total CPU seconds | Billion integers per CPU second |
|---|---|---:|---:|---:|
| 0–19 | [Original](../speed11/README.md) | 2 trillion | 2,108.34 | 0.949 |
| 20–199 | [Optimized](../fast12/README.md) | 18 trillion | 11,071.95 | 1.626 |

The [recorded CPU times](times.tsv) measure chain construction and encoding. They exclude verification. Different intervals and varying system load make these production rates approximate. On the [matched block 0](../fast12/long.tsv) the optimized scanner took 58.8602 CPU seconds versus 108.202 for the original, an 83.83% throughput increase. The block contains some tuning intervals. A further [two-vector variant](../lanes12/README.md) gave inconsistent results across repeats and was left out of production.

We also chose [block 100](holdout.tsv), ten trillion integers past the start, for an independent comparison outside the tuning intervals. The original scanner took 115.209 CPU seconds and the optimized scanner took 62.1291 seconds under different concurrent loads. The two full files matched byte for byte across all 55,236,854 steps. Neither repeated block contributes extra coverage.

## Recovering smaller gaps from a threshold search

The [secondary pass](shortfall.cpp) uses information already present in the chain. Suppose a greedy search from prime x started at x + 1,854 and reached prime p after moving back at least 510. If d = p − x, then d ≤ 1,344. The next genuine prime gap after p must exceed 1,854 − d, since there was no prime from p + 2 through x + 1,854. The following chain step provides an upper bound. Short steps caused by an enforced strip endpoint do not imply the same lower bound. We reconstruct the strip boundaries from the block geometry and skip the anchors.

The [short-step counts](shortfalls.tsv) show 66,912 such interior steps. For each, the secondary pass checked p and tested odd numbers upward until the first prime, independently with GMP. It found [these 62 gaps of length at least 900](gaps.tsv). This subset favors gaps that happen to contain a greedy search limit well past the lower prime. It cannot determine how many other smaller gaps were present. The table shows the five largest recovered examples.

| Lower prime | Upper prime | Gap | Certificate |
|---:|---:|---:|---|
| 147000021868245776333 | 147000021868245777391 | 1058 | [Proof](proofs/147000021868245776333.json) |
| 147000008124388393207 | 147000008124388394251 | 1044 | [Proof](proofs/147000008124388393207.json) |
| 147000016690759008269 | 147000016690759009307 | 1038 | [Proof](proofs/147000016690759008269.json) |
| 147000012568713056671 | 147000012568713057707 | 1036 | [Proof](proofs/147000012568713056671.json) |
| 147000011218314963257 | 147000011218314964291 | 1034 | [Proof](proofs/147000011218314963257.json) |

Each saved [certificate](verified.txt) establishes both primes and the compositeness of every number between them. The [recovery controls](controls.txt) put the search limit inside known gaps of 966 and 1,854. The original and optimized variants recovered them exactly. The GMP checker tested every link in those controls, and the extraction tool rejected both digest corruption and a newly hashed invalid step.

## Reproduction

Run these checks in this directory with Python 3.12. They replay the saved evidence using only the standard library.

```sh
python3 -B joins.py |cmp - joins.tsv
python3 -B verify.py |cmp - summary.txt
python3 -B samples.py |cmp - samples.txt
python3 -IBSO ../check11/gap.py verify proofs/*.json |cmp - verified.txt
```

For the full search use Linux, GCC with C++17, AVX-512F/DQ/IFMA/BW, GMP and OpenSSL development libraries, and allow at least 13 GB of free space. Run `bash reproduce.sh` here. It defaults to four workers, configurable with THREADS. This reruns the arithmetic controls, original and optimized scans, independent verification, block 100 comparison and short-step recovery. It compares deterministic outputs and uses the archived times only for the summary. To generate new certificates the optional `--proofs` switch to recover.py additionally uses SymPy.

To recheck **every** right endpoint with GMP in a regenerated block, omit the stride argument. For example, after running the script use the following command for block 0. This full secondary check costs considerably more time than the sampled production audit.

```sh
build/native 147000004000000000000 147000004100000000000 1854 build/work/0000.bin build/work/0000.txt
```

The next unsurveyed coordinate in this local series is 147000024000000000000. Running `python3 -B search.py build/fast build/native build/work 200 203 >build/continuation.tsv` will check the next four intervals. Keep the raw outputs for any excess step and verify the earliest candidate against all earlier coverage before making a maximality claim.
