# Testing four window sizes against the overall merit record

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

19 December 2026

**One new improvement for a fixed gap length.** Run s4 produced [gap 3,844](../record-3844/README.md) at merit **27.153969354226**. It raises the listed merit by 1.404983%. Both endpoints are prime and all 3,843 intervening integers are composite. This pair was absent from the original list. The search does not establish that this is its first occurrence.

The highest merit in these runs was **27.350630445137** for gap 3,862 in run y3. The list already has an earlier start with merit 28.882918863571 for that length. At our starting prime, beating [Seth Troisi's overall merit of 42.540184521014](../target42/README.md) would require a gap of at least 6,008. Our highest merit across all searches remains [30.188030432268](../record-4266/README.md).

We proved 26 consecutive-prime pairs using 52 endpoint certificates, 103,030 proper divisors and 2,942 strong compositeness witnesses.

## Search results

| Window | Examined | Selected | Base-2 screens | Best merit | Hits above 24 |
|---:|---:|---:|---:|---:|---:|
| 3,950 | 1,900,544,000 | 36,335,150 | 650,325,034 | 27.350630445 | 5 |
| 4,450 | 2,785,280,000 | 51,562,048 | 921,621,400 | 27.153969354 | 8 |
| 5,900 | 2,785,280,000 | 47,528,090 | 849,466,123 | 24.888319600 | 4 |
| 13,900 | 786,432,000 | 1,577,683 | 59,762,320 | 22.973120435 | 0 |
| All | 8,257,536,000 | 137,002,971 | 2,481,174,877 | 27.350630445 | 17 |

The [run ledger](counts.tsv) gives all 18 multiplier ranges, survivor cutoffs and raw counts. The [results table](results.tsv) includes the best pair from each run, every logged merit of at least 24 and any logged start earlier than its comparison entry. Preserve the prime columns as text. The comparison uses the [frozen Prime Gap List](../records/allgaps.sql) plus the [two earlier starts](../campaign/results.tsv) from our previous search.

The separate [three-window pilot](../othermerit/README.md) tried more than one interval placement and a deeper sieve through 65,521. Its four tests covered 70,647,808 distinct centers, counting the common calibration range once. Its best proved pair had gap 5,730 at merit 17.661569081797. All counts above exclude that pilot, kernel tests and replays.

## Search method

For each prime q through p, a row gives a forbidden offset r(q). Solve B ≡ −r(q) mod q with 0 ≤ B < p#, where p# is the product of the primes up to p. The window at m begins at B + m × p#. Subsequent sieving by larger primes through 7,000 for 137# or 16,384 for 331# leaves some offsets unmarked. A window proceeds to probable-prime screening when their count is at or below its cutoff. We screen outward on both sides of the midpoint and continue beyond a window boundary if needed.

| Runs | Input rows | Multipliers, inclusive | Purpose |
|---|---|---|---|
| x1–x2 | [3,950](../novelcovers/triple.3950.137), rows 1–2 | 457,368,000–711,319,999 | Continue t7 and t8 immediately after the [previous ranges](../campaign/README.md) |
| x3–x4 | Same file, rows 3–4 | 15,000,000–268,951,999 | Test two additional patterns |
| y3–y4 | Same file, rows 3–4 | 268,952,000–711,319,999 | Finish those patterns |
| s1–s4 | [4,450](../cover4450/README.md), rows 1–4 | 15,000,000–711,319,999 | Balance searches above 42.541 and 31.5 |
| w1–w4 | [5,900](../highcovers/README.md), rows 1–4 | 15,000,000–711,319,999 | Optimize for merit above 42.541 |
| b1–b4 | [13,900](../covers331/README.md), rows 1–4 | 2,500,000,000–2,696,607,999 | Try 473-bit centers with a larger primorial |

The x runs used the [205-bit engine](../fast205/README.md). The others used [variable window lengths](../highengine/README.md) with either the 205-bit or [517-bit](../prime517/README.md) Fermat screen. The first four 5,900 rows used cutoffs two below the model optimum to spend less time screening. The 13,900 rows used the tighter 0.2% selection settings. The optimizers use 42.541 as a convenient design target. We evaluate every reported score against the actual record.

The search is selective. A gap away from the midpoint, a discarded window or a composite passing a base-2 Fermat test can cause a missed result. The [logs](logs/) contain changes in run maximum and hits above merit 24. Each line gives the merit, gap, endpoints, row, multiplier and signed offsets from the window start. Each progress file gives cumulative counts, best merit and CPU time. First-block histograms are partial.

## Verification

The [review script](review.py) checks the cover inputs, nonoverlap of the 18 runs, cumulative log counts, exact coordinates and reported merits. It resieves each retained window independently. It checks [every retained interval](proofs/) using PARI ECPP certificates for both endpoints and a divisor or strong compositeness witness for every interior integer. It also computes the minimum even gap that would beat the incumbent at that start. The [strict comparison](../target42/README.md) avoids using a rounded merit as the cutoff.

The [cross-check](build-check.txt) reruns the entire block of 16,384 windows containing each run maximum. Both accelerated and GMP base-2 tests must return matching candidate lines, counts and histograms. The six 3,950 blocks also run through the original 205-bit implementation. The GMP comparison shares the sieve with the accelerated implementation. The [separate scalar check](../highengine/check.cpp) validates the sieve on synthetic input at both sieve depths.

## Using the measurements

The model predicted 135.36 million selections. We observed 137.00 million. It estimated 21.55 hits above merit 24, compared with 17 observed. The estimated counts above our previous best and the overall record were only 0.108 and 0.00000136, respectively.

The 13,900-offset search gave the highest modeled rate of overall records per measured CPU second across these four widths. The 4,450-offset design produced the actual improvement for a fixed length. Timing differences and untested assumptions about rare events make the ranking provisional.

[model.py](model.py) applies the same survival and covariance assumptions as the [4,450 study](../cover4450/README.md) to the actual ranges and cutoffs. It averages over 40 equal subintervals per run. The conditional survivor count is modeled by shifting its mean according to the covariance with an empty interior and a possible left prime, keeping its variance fixed. The calculations use independent prime occurrences at the surviving positions, a normal approximation for sieve counts and the center's logarithm. The columns in [model.tsv](model.tsv) predict windows selected and hits above 24, our previous best and the overall record. [summary.tsv](summary.tsv) aggregates these estimates with observed counts and CPU time. Agreement at 24 would provide little evidence about the extreme tail at 42.54.

## Reproduction

Run from the parent directory using Python 3.12 and the [replay dependency](../verify/requirements.txt). Replaying the original proofs needs no network, compiler or vector instructions.

```sh
python3 pursuit/review.py
python3 target42/test.py
python3 target42/audit.py --replay
python3 verify/replay.py othermerit/proof.tsv othermerit/proof.json
python3 pursuit/model.py | cmp - pursuit/model.tsv
python3 pursuit/summary.py | cmp - pursuit/summary.tsv
```

The block comparison needs GCC, GMP development headers and x86-64 with AVX-512F, BW, DQ, IFMA and BITALG. Run `python3 pursuit/compare_builds.py | cmp - pursuit/build-check.txt`.

For a full rerun use a separate working copy. The following commands overwrite logs and tables. Each script builds the required program and waits for its workers. Runtime and CPU measurements vary by machine.

```sh
bash pursuit/extend.sh
bash pursuit/finish.sh
bash pursuit/mixed.sh 1 2 3 4
bash pursuit/wide.sh 1 2 3 4
bash pursuit/large.sh 1 2 3 4
make -C verify
python3 pursuit/review.py --generate
python3 pursuit/summary.py > pursuit/summary.tsv
```
