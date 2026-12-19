# Testing 137#, 331# and 359# for an overall merit record

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

19 December 2026

We examined **7,536,640,000 windows**. The best result was a gap of **8,862** at merit **27.060941292984** from run d4. At this starting prime, a gap of at least 13,932 was needed to beat the overall record. The listed merit for this length is 29.553447222841. None of the logged pairs improved on the listed starts or our three previous discoveries.

```text
P = 16752827005017393488768067141881030151502168173407280274010921922983678225881376568845096097746857754342233485023149365943667003678948420543959
Q = 16752827005017393488768067141881030151502168173407280274010921922983678225881376568845096097746857754342233485023149365943667003678948420552821
Q − P = 8862
```

The [endpoint certificates](proofs/d4-2614108759.json) and [interior witnesses](proofs/d4-2614108759.tsv) establish that these primes are consecutive.

## What we tested

Merit is (q − p) / ln(p) for consecutive primes p and q. We compared against [Seth Troisi’s verified gap of 14,282](../target42/README.md) at merit **42.540184521014**. The comparisons use the actual starting integers and the [strict winning cutoff](../target42/threshold.py). The source is the [frozen Prime Gap List](../records/allgaps.sql), supplemented by our [first two improvements](../campaign/results.tsv) and [third improvement](../pursuit/results.tsv).

We compared the [CloudyGo merit table](https://primegaps.cloudygo.com/merits.txt) at 20:26 and 20:46 UTC on 19 December 2026. Both copies had SHA-256 `fb9843612c074f3e6accbeb46ce6f5871899a956b30619c2005c7040259144c0`. The only change from the frozen merit table was acceptance of the 2,894 result under `FreemanS`.

A covering row fixes one excluded offset r for each prime up through a given bound. If A is the product of those primes, called the primorial, choose B in [0,A) congruent to −r modulo each prime. We sieve intervals beginning at mA + B. The 137# runs sieve through 7,000. The larger profiles sieve through 16,384. We screen outwards from the midpoint when at most the cutoff number of positions remain. Either endpoint may lie outside the interval.

| Group | Cover and row numbers | Inclusive m range | Cutoffs in row order | Early pairs |
|---|---|---|---|---:|
| b | [331#, width 13,900](../covers331/README.md), 5–8 | 2,500,000,000–2,696,607,999 | 580, 580, 586, 580 | 0 |
| s | [137#, width 4,450](../cover4450/README.md), 5–8 | 15,000,000–711,319,999 | 208, 212, 213, 213 | 0 |
| d | [331#, width 12,000](../wheel5/README.md), 1–4 | 2,500,000,000–2,647,455,999 | 492, 493, 491, 491 | 30 |
| e | [359#, width 15,200](../bigger5/README.md), 1–4 | 3,000,000,000–3,147,455,999 | 635, 635, 635, 635 | 32 |
| m | [137#, width 4,400](../mid5/README.md), 1–4 | 15,000,000–711,319,999 | 206, 209, 210, 210 | 14 |

Groups b and s extend the [previous campaign](../pursuit/README.md) with fresh residue classes. The d group uses a shorter sieve than the gap required to win. The e group uses a larger primorial within the 517-bit arithmetic limit. The m group perturbs a residue for a prime above 97. Testing separation modulo 137# allows new classes that would have been excluded using only 97#. The d, e and m runs use looser cutoffs than in their design studies because the [new stopping rule](../filter5/README.md) reduces the average cost of a selected interval.

## Results

| Group | Windows | Selected | Early stops | Base-2 screens | Best merit | Above 24 |
|---|---:|---:|---:|---:|---:|---:|
| b | 786,432,000 | 1,582,340 | 0 | 59,881,573 | 25.441556756 | 3 |
| s | 2,785,280,000 | 52,597,643 | 0 | 940,220,035 | 25.224313841 | 7 |
| d | 589,824,000 | 3,788,591 | 3,642,341 | 74,466,169 | 27.060941293 | 3 |
| e | 589,824,000 | 4,498,247 | 4,311,942 | 96,501,545 | 25.289603002 | 4 |
| m | 2,785,280,000 | 86,618,455 | 83,490,878 | 802,335,862 | 26.645142311 | 11 |
| all | 7,536,640,000 | 149,085,276 | 91,445,161 | 1,973,405,184 | 27.060941293 | 28 |

The [run ledger](counts.tsv) includes each cutoff, multiplier range, count and CPU time. Each [candidate log](logs/) lists successive maxima and scores above 24. The columns are merit, gap, endpoints, covering row, multiplier and signed offsets. The [results table](results.tsv) retains each run’s best, all logged scores of at least 24 and any logged improvements over the comparison entries. Keep the endpoint columns as text. Windows may be discarded by the cutoff, a short gap near the midpoint can hide a long one elsewhere, and a composite can pass a base-2 test. The methods are selective. The proofs establish the retained pairs, without establishing first occurrence or maximality.

We established **33 pairs of consecutive primes** with 66 PARI ECPP certificates. The 187,343 interior integers were verified using 182,370 proper divisors and 4,973 strong compositeness witnesses. The [auditor](audit_runs.py) reconstructs the windows from their residues, checks separation within this search and against the previous 18 runs, and repeats the early-stop tests for retained results. The [block comparison](build-check.txt) checks every contributing block of 16,384 windows against GMP, including the reported endpoints, screen counts and early stops.

Separately, a [1277# pilot](../bigger5/README.md) sieved 2,097,152 windows and followed the one with fewest surviving positions in every 16,384-window block. It found a certified gap of 14,770 with merit 11.899253529195. Its lower endpoint has 540 digits. The gap is longer than Troisi’s, but the substantially larger logarithm reduces its merit. The main totals exclude this pilot, calibration samples and replays.

## What early stopping cost

For K early pairs, a positive base-2 test on the first K surviving positions on either side usually ends the search immediately. If a side is exhausted, the fallback can take over first. A near-midpoint endpoint makes a record less likely because the far endpoint would have to lie much farther away. This can still discard real high-merit gaps.

We [repeated](paired.py) a 64-block section of each of the 12 filtered runs with the rule both on and off. Across the same 12,582,912 windows the cutoff selected 189,830 trials. The rule reduced the number of individual base-2 screens from 4,698,867 to 2,439,162, a **48.1% reduction**. These counts describe one stage of the search. The [timing benchmark](../filter5/summary.txt) measures the speed change separately.

| Merit threshold | Full screening | Early stopping |
|---|---:|---:|
| Above 8 | 5,227 | 2,548 |
| Above 12 | 467 | 335 |
| Above 14 | 131 | 109 |
| Above 16 | 39 | 36 |
| Above 18 | 4 | 4 |
| Above 20 | 0 | 0 |

The [paired data](paired.tsv) count screened candidates before certification. Neither method found a score above 20 in this calibration sample. The sample cannot establish the retention rate at the overall record.

## Model and limits

[The model](estimate.py) takes four samples of eight consecutive blocks per run, centered at one eighth, three eighths, five eighths and seven eighths of the range. For each selected interval it uses the actual survivor locations and models primality independently at those locations. Beyond the window it uses the initial primorial cover alone. It sums the probabilities of a qualifying gap over possible nearest endpoints and deducts the cases lost to early stopping. The [model description](../filter5/README.md) gives the equations.

The [sample estimates](estimates.tsv) compare thresholds of 24, the previous best of 30.188030432268 and the overall record. The [aggregate table](summary.tsv) scales the sample estimates by the ratio of full to sampled windows and divides by measured CPU seconds for the final column. Retention is relative to the same cutoff with no early stop.

The model predicts 31.45 results above 24, versus 28 observed. It predicts only 0.184 above our previous best and 0.00000342 above the overall record across this whole search. Group e scored highest for modeled overall records per CPU second. The independence assumption and extrapolation to extremely rare gaps make those rates uncertain. We cannot infer the time needed to set a record from this sample.

## Replay

Use Python 3.12 with [cypari2](../verify/requirements.txt) and run from the parent directory. The first three commands need no vector instructions or network access once dependencies are installed.

```sh
python3 aim/audit_runs.py
python3 aim/aggregate.py | cmp - aim/summary.tsv
python3 verify/replay.py bigger5/pilot.tsv bigger5/pilot.json
```

The following commands need GCC, GMP and the [AVX-512 features](../highengine/README.md) used by the original search. The first compares the accelerated and GMP implementations. The remaining commands regenerate the model and paired data. Small floating-point differences may occur across machines.

```sh
python3 aim/compare.py | cmp - aim/build-check.txt
python3 aim/estimate.py | cmp - aim/estimates.tsv
python3 aim/paired.py | cmp - aim/paired.tsv
```

For a full rerun use a working copy. The [group definitions](groups.py) specify all inputs. The following commands replace logs and tables. Each group runs four workers. CPU times vary with the host and workload.

```sh
for group in b s d e m
do
    python3 aim/scan.py "$group"
done
make -C verify
python3 aim/audit_runs.py --generate
python3 aim/aggregate.py > aim/summary.tsv
```
