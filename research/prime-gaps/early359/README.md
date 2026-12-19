# Searching 359# with early stopping

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

19 December 2026

We examined **3,080,192,000 windows**. Run d7 found the best result of this batch, a gap of **10,136** at merit **28.684133967494**. At this lower prime it would take a gap of at least 15,034 to beat the overall record. The best listed merit for this gap length was 30.588991391974. None of the results improved a listed start or our previous best of 30.188030432268.

```text
P = 2917017029342942152828466210837495585571214763063118294882171791151209672824734558886009177048948607463118842718330260383036844034130565910265296013974781
Q = 2917017029342942152828466210837495585571214763063118294882171791151209672824734558886009177048948607463118842718330260383036844034130565910265296013984917
Q − P = 10136
```

The [endpoint certificates](proofs/d7-88007676.json) and [interior witnesses](proofs/d7-88007676.tsv) establish that these primes are consecutive.

Run d7 used the new 13,600-wide cover at multiplier 88,007,676. The nearest primes were at offsets 2,162 and 12,298, on opposite sides of the midpoint at 6,800. After sieving, 169 candidates to the left and 228 to the right lay between the midpoint and those primes. The gap therefore survived all eight prefix settings in the [comparison](prefixes.tsv).

The [results](results.tsv) are ordered by merit. Each line gives the multiplier, offsets, prime endpoints, previous start for that gap length and the minimum even gap needed to beat the overall record at that particular prime. The [counts](counts.tsv) give measured CPU seconds and test counts for all 20 runs.

## How the search works

Merit is (q − p) / ln(p) for consecutive primes p and q. Our target was [Seth Troisi’s gap of 14,282](../target42/README.md) at merit **42.540184521014**. We checked the [frozen list](../records/allgaps.sql) and our results in [campaign](../campaign/results.tsv), [pursuit](../pursuit/results.tsv) and [aim](../aim/results.tsv).

We checked the [CloudyGo table](https://primegaps.cloudygo.com/merits.txt) at 21:04 and 21:30 UTC on 19 December 2026. The two copies had SHA-256 `fb9843612c074f3e6accbeb46ce6f5871899a956b30619c2005c7040259144c0`. The only change from the earlier [frozen merit table](../records/merits.txt) was the acceptance of the 2,894 gap under `FreemanS`.

Let A = 359#, the product of all primes through 359. Each row of a cover supplies one residue r for each of these primes. The start of the window is mA + B, with 0 ≤ B < A and B ≡ −r modulo each prime. These congruences remove many offsets before we choose m. We sieve through 16,384, then keep windows with at most the stated number of surviving positions. Each row below runs on four distinct covers.

| Group | Width and cover rows | Inclusive multiplier range | Cutoffs in row order | Pairs K | Second sieve |
|---|---|---|---|---:|---|
| a | [15,200](../bigger5/README.md), 5–8 | 3,000,000,000–3,196,607,999 | 635 each | 32 | No |
| b | [15,200](../bigger5/README.md), 1–4 | 3,147,456,000–3,344,063,999 | 635 each | 32 | No |
| c | [13,600](../shape6/README.md), 1–4 | 3,000,000,000–3,131,071,999 | 560 each | 34 | No |
| d | [13,600](../shape6/README.md), 5–8 | 1,000,000–132,071,999 | 560, 561, 560, 558 | 56 | Yes |
| e | [15,200](../bigger5/README.md), 1–4 | 1,000,000–115,687,999 | 637 each | 56 | Yes |

Group b starts immediately after the previous [359# search](../aim/counts.tsv) on those rows. The [new covers](../shape6/README.md) change one or two residues and optimize the alignment. The [target bounds](targets.tsv) give the smallest and largest winning thresholds across the campaign. For groups d and e the overall threshold starts at 14,842. In groups a through c it ranges from 15,184 to 15,188. The first length at which an earlier start could improve **any** listed gap is at least 10,852 throughout these runs. Longer gaps may also fall below their own published merit. The [bounds check](targets.py) verifies the merit-24 reporting rule has enough margin to report every completed pair that could improve a listed start.

We test the nearest candidates on the left and right of the midpoint alternately. A positive base-2 screen in the first K pairs stops the window. If all 2K tests fail, we continue until we find the nearest probable primes on both sides. If one side runs out of candidates, we extend the search beyond the window. This allows a gap longer than 13,600 to be found using the shorter cover. **The cutoff and early stopping can both miss records.** A pseudoprime passing a screening test can also hide a longer gap. We prove the retained results separately.

## Observations

| Group | Windows | Selected | Early stops | Base-2 screens | Best merit | Above 24 |
|---|---:|---:|---:|---:|---:|---:|
| a | 786,432,000 | 5,827,749 | 5,585,065 | 125,235,946 | 27.593347974 | 6 |
| b | 786,432,000 | 5,995,765 | 5,746,446 | 128,862,931 | 26.866591673 | 4 |
| c | 524,288,000 | 6,128,091 | 5,919,354 | 130,694,441 | 26.812504419 | 8 |
| d | 524,288,000 | 6,027,778 | 6,006,106 | 100,877,657 | 28.684133967 | 4 |
| e | 458,752,000 | 5,044,438 | 5,026,483 | 84,300,146 | 24.507238600 | 2 |
| all | 3,080,192,000 | 29,023,821 | 28,283,454 | 569,971,121 | 28.684133967 | 24 |

We proved **30 pairs of consecutive primes** using 60 PARI ECPP certificates. This includes each row’s best and every logged hit above merit 24. We verified the 264,950 interior integers with 257,942 proper divisors and 7,008 strong compositeness witnesses. The [audit](../aim/audit_runs.py) reconstructs the windows, proves they are disjoint within this campaign and from the previous 38 runs, repeats the prefix tests for retained pairs, and checks the proof files. The [block comparison](build-check.txt) repeats every block contributing a proof with both vector and GMP base-2 tests and, where applicable, with the second sieve. It checks the reported pairs, logical screen counts and early exits.

The [second sieve](../cheap6/README.md) checks 600 odd numbers near each selected midpoint for divisors between 16,384 and 196,607. It counts an identified composite toward the prefix without spending a base-2 test on it. Batching up to 16 blocks keeps more lanes occupied. In groups d and e this eliminated **41,432,430 of 226,610,233 potential base-2 tests (18.28%)**. That percentage describes screens saved. The measured throughput gain of 18.4% comes from a separate short [matched benchmark](../cheap6/timings.tsv) on previously searched windows.

## What did the longer prefix miss?

[Matched trials](retention.tsv) reran the middle 64 blocks from each cover row with early stopping disabled. We recorded the index of the first positive screen and the final gap for every selected window. This gives the result of applying any tested prefix to the same windows. The [trial script](retention.py) checks the selected count, early exits, logical screen count and top pair against the actual scanner at the prefix used for each run. Logical tests include positions eliminated by the second sieve. We count these windows once in the search totals. Sample hits here are screening results.

| Pairs | Logical tests | Above 12 | Above 16 | Above 20 | Above 24 | Best merit |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 8,451,790 | 784 | 69 | 4 | 0 | 20.72131273 |
| 24 | 4,625,964 | 613 | 60 | 4 | 0 | 20.72131273 |
| 32 | 4,408,053 | 529 | 55 | 4 | 0 | 20.72131273 |
| 34 | 4,377,229 | 514 | 55 | 4 | 0 | 20.72131273 |
| 40 | 4,313,093 | 471 | 54 | 4 | 0 | 20.72131273 |
| 48 | 4,271,774 | 403 | 49 | 4 | 0 | 20.72131273 |
| 56 | 4,253,268 | 339 | 46 | 4 | 0 | 20.72131273 |
| 64 | 4,243,221 | 236 | 37 | 4 | 0 | 20.72131273 |

Of the 20,971,520 matched windows, 206,310 passed the count cutoff. K = 32 saved 47.84% of tests compared with full screening and kept 55 of 69 hits above merit 16. Moving from 32 to 56 saved another 3.51% of the remaining tests and kept 46 of those 69 hits. Both rules kept all 13 hits above 18, including the four above 20. No sample hit reached merit 22. The [complete comparison](depths.tsv) cannot establish how often either rule would keep a gap above 42.54.

A [separate replay](prefixes.tsv) uses only the certified pairs. Of the 18 above 24 found at K = 32 or 34, 16 would also have survived K = 56 at the same cutoff. This comparison is conditional on discovery. It omits any pairs already lost at the original setting.

The [historical replay](../independent6/README.md) places centers within 228 published high-merit gaps. This shows how strongly placement and the count cutoff affect recovery. None of those entries used the exact 359# family. A [separate positional ranking experiment](../weight6/README.md) scores survivor distances within a window. At matched selection counts it increased modeled above-record probability by 2.70% relative to the 635 cutoff. The measured speed advantage was uncertain. We used the simple count cutoff for all five groups.

## Choosing a multiplier range

A [six-range study](tuning.tsv) compared the two widths, 13 consecutive survivor cutoffs and eight prefix lengths. For each width and starting multiplier the study sampled the first eight blocks on each of rows 1–4, 524,288 windows in total. The [grid search](tuning.py) assumes 0.55 and 0.49 microseconds per window at widths 15,200 and 13,600, plus 8.2 microseconds per modeled base-2 test. It omits the second sieve. The highest modeled above-record rates on this grid used K = 56 at all six starting multipliers for both widths. The first sample at one million scored highest for each width. The samples near 100 million scored lower than the samples near one million. The small pilot rates should not be applied to a whole group. The d cutoffs follow the [row-specific study](../shape6/prefix.tsv).

[Production estimates](estimates.tsv) use a different sample of four eight-block intervals per run centered at one eighth, three eighths, five eighths and seven eighths. The [model](../filter5/README.md) treats primality as independent at measured surviving positions. It uses the 359# cover outside the window. It accounts for early stopping and treats skipped tests as ordinary screens. The [summary](summary.tsv) scales modeled probability sums to each run and uses the actual CPU seconds. Retention compares to the same cutoff with K = 0.

The model predicts 28.87 results above 24, versus 24 observed. It predicts only 0.262 above our previous best and 0.00000806 above the overall record across this search. Group d scored highest at 1.588 × 10⁻⁹ modeled overall-record hits per CPU second. These groups differ in several settings. The timing variation, independence assumption and extrapolation to extremely rare gaps make the absolute rates uncertain.

## Reproduce the checks

Run from the parent directory with Python 3.12 and [cypari2](../verify/requirements.txt). The [launcher](run.py) loads this directory’s [settings](groups.py) for the shared tools in [aim](../aim/README.md). These checks work without vector instructions after dependencies are installed.

```sh
python3 early359/run.py audit_runs
python3 early359/run.py aggregate | cmp - early359/summary.tsv
python3 early359/run.py targets | cmp - early359/targets.tsv
python3 early359/run.py prefixes | cmp - early359/prefixes.tsv
python3 early359/run.py retention --summary | cmp - early359/depths.tsv
python3 target42/audit.py --replay
```

The remaining checks use GCC, GMP and the [vector engine requirements](../highengine/README.md). Small floating-point differences are possible on other systems.

```sh
python3 early359/run.py compare | cmp - early359/build-check.txt
python3 early359/run.py estimate | cmp - early359/estimates.tsv
python3 early359/run.py tuning | cmp - early359/tuning.tsv
python3 early359/run.py retention | cmp - early359/retention.tsv
```

For a full rerun, use a working copy. These commands overwrite logs and result tables. Each group runs four workers. Timings depend on machine load.

```sh
for group in a b c d e
do
    python3 early359/run.py scan "$group"
done
make -C verify
python3 early359/run.py audit_runs --generate
python3 early359/run.py aggregate > early359/summary.tsv
```
