# Four-stage prime-gap search from 367# through 409#

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

20 December 2026

**The best result was a gap of 10,230 at merit 28.911532032571.** The [overall record](../target42/README.md) remains Seth Troisi’s 42.540184521014. The [project high](../expansion/README.md) remains 34.305850937076. No result improved an earlier listed starting prime for its gap length.

The [two production searches](combined.tsv) covered **4,472,635,392 windows** across 116 rows. A separate [409# pilot](../lift9/README.md) added 19,267,584 windows across 168 rows. We checked [all 4,491,902,976 windows for overlap](coverage.txt) by comparing multiplier ranges and congruences. The method comparisons below reuse search intervals and add no further coverage to this total.

## Best result

Run e9, multiplier 384,438, found the following pair. Its [endpoint certificates](proofs/e9-384438.json) and [interior witnesses](proofs/e9-384438.tsv) establish consecutive primes.

```text
P = 4676391324303137570719836879884962554050868160996561898488027364577219542761024505416252096522185879542851448326047051797370015209744697766061583008939953
Q = 4676391324303137570719836879884962554050868160996561898488027364577219542761024505416252096522185879542851448326047051797370015209744697766061583008950183
Q − P = 10230
Merit = 28.911532032570798
```

At P, the least even gap that would exceed the overall merit record is 15,054. The observed gap fell short by 4,824. The previous merit for this particular length was 30.804933798194.

## Results by design

| Group | Runs | Windows | Selected | Base-2 tests | Proved pairs | Over 24 | Best gap | Merit |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| a · 367# | 56 | 1,974,468,608 | 20,237,302 | 334,456,816 | 64 | 26 | 9,742 | 27.194432 |
| b · 379# | 8 | 838,860,800 | 7,915,369 | 136,202,471 | 16 | 14 | 10,062 | 27.053239 |
| c · 397# | 8 | 536,870,912 | 5,312,057 | 95,510,109 | 11 | 8 | 10,678 | 27.606568 |
| d · 401# | 20 | 276,234,240 | 2,551,381 | 46,706,227 | 20 | 3 | 10,572 | 26.818977 |
| e · 367# wide | 12 | 423,100,416 | 4,205,479 | 69,526,420 | 14 | 8 | 10,230 | 28.911532 |
| f · 367# fast | 12 | 423,100,416 | 3,790,180 | 62,601,777 | 13 | 3 | 9,768 | 27.388942 |
| Total | 116 | 4,472,635,392 | 44,011,768 | 745,003,820 | 138 | 62 | 10,230 | 28.911532 |

The [first five groups](results.tsv) and the [accelerated group](../sprint9/results.tsv) retain the best result per row, all reported pairs above merit 24 and any catalogue improvements. We verified 276 prime endpoints with PARI ECPP certificates. The 1,200,644 intervening integers have 1,169,747 proper divisors and 30,897 strong compositeness witnesses. The pilot is reported separately. Its highest certified merit was 21.683836755172 for gap 8,540.

**The staged search recovered 61 certified pairs outside the single-cutoff selection, including 25 above merit 24.** The strongest of these was [gap 10,678](proofs/c7-9424715.json) at merit 27.606567527673 on c7. The first sieve left 617 positions. The old limit was 612, and the new first limit was 620. The next three counts were 572, 529 and 462, within the respective limits of 575, 535 and 484. These are gains among the pairs we retained. The staged cutoffs can also discard windows that the old rule would have searched. We did not run both rules over the entire range.

## Methods and evidence

Each pattern fixes the starting offset B modulo A, the product of all primes through the wheel bound. We consider the interval starting at mA + B. The [configuration](groups.py) and [count limits](stages.tsv) specify the widths, multipliers and exact thresholds. Every stage counts all remaining positions after sieving through its prime bound.

| Sieve bound | Windows passing |
|---:|---:|
| 16,384 | 198,690,672 |
| 32,768 | 112,728,267 |
| 65,536 | 69,707,898 |
| 196,607 | 44,011,768 |

The scanner alternates left and right from the midpoint. A positive base-2 screen in the first 56 pairs of coarse survivors stops the window. Composite positions identified at later stages still occupy prefix slots. This avoided 210,761,026 tests. The search stopped 43,791,293 windows in the prefix and continued on 220,475. It can extend beyond the window to locate either endpoint. Early stopping, count cutoffs and possible pseudoprimes can all hide gaps. These searches cannot establish a first occurrence or a maximal gap.

* **367#** used [56 fresh patterns](rows.tsv) from the [768-pattern pool](../larger7/README.md). With original cutoff c, the four limits were c + 7 and the nearest integers to c times 534/569, 497/569 and 450/569. We also searched 12 rows at [width 14,400](../width9/README.md) and 12 more with [faster marking and new limits](../sprint9/README.md). All used multipliers 1 through 35,258,368, for 2,820,669,440 production windows at 367#.
* **379#** continued the earlier 14,400-wide rows from multiplier 110,100,481 through 214,958,080. [Proportional transfer](../transfer379/README.md) improved modeled record hits per measured CPU second by 7.48% in a matched trial.
* **397#** used [variance-adjusted limits](../higher397/README.md) at width 15,000 and multipliers 1 through 67,108,864. The fitted method gained 13.22% over a single cutoff by the same measure.
* **401#** continued the previous 15,200-wide rows from multiplier 33,554,433 through 47,366,144. The [pooled rule](../adapt401/README.md) uses c + 8, c − 37, c − 77 and c − 131. It gained 11.08%. The coarse rule found the strongest actual gap in each of these three transfer trials.
* **409#** fit only seven full blocks per pattern under the 569-bit ceiling. On 56 matched parent patterns, the [anchor choice](../lift9/results.txt) raised modeled hits per CPU second by 12.61% over a random choice for the residue of 409. Its advantage over the best non-anchor strategy tested was 4.81%.

The strongest engineering improvement was [compressing strike locations in vector registers](../compact9/README.md). At unchanged limits the faster implementation reproduced the original selections, screens and reported pairs. Throughput increased 10.34% at 367# and [7.40% at 401#](../boost9/README.md). Retuning increased the combined modeled gains to 13.88% and 12.23% respectively, with different selected windows. At 401# retuning missed the best actual gap in its sample by one survivor. The production 401# runs used the pooled rule.

Other trials tested [position weights](../weighted9/README.md), [looser third-stage limits](../slack9/README.md) and [a selective fifth stage](../deep9/README.md). The fifth stage’s small gain on 367# [did not replicate](../edge9/README.md) on 379# or 401#. We kept the simpler four stages.

## Checking the probability estimates

We sampled four groups of eight blocks around the midpoints of each multiplier quarter. Each row contributed 524,288 windows to the [original](estimates.tsv) or [accelerated](../sprint9/estimates.tsv) sample. Among 60,817,408 sampled windows, the single cutoff selected 786,377. The staged rules selected 597,408 including 257,360 that the single cutoff excluded. Scaling the modeled probability sums separately by the size of each row gives an estimated 7.42% gain for the four-stage rules over the single cutoff at fixed coverage. This comparison excludes timing.

The [forecast](forecast.hpp) evaluates nine thresholds using the surviving positions after all four sieves. For each possible nearest left prime, it multiplies its probability by the chance that no closer left position is prime and no right prime is too close to reach the target. It also includes the tail where there is no left prime within the target distance. Both sides must clear the prefix. Inside the window, the model assigns each survivor probability H/L, with H the product of q/(q−1) over primes through 196,607 and L the logarithm near the sample midpoint. Outside the window, the product only goes through the primorial bound. The code checks the highest threshold against the [earlier calculation](../window7/rank.hpp) and periodically repeats the calculation with the two sides exchanged.

| Merit strictly above | Estimated hits | Observed hits |
|---:|---:|---:|
| 24 | 59.04 | 62 |
| 25 | 28.847 | 30 |
| 26 | 13.888 | 14 |
| 27 | 6.5902 | 6 |
| 28 | 3.0923 | 1 |
| 30 | 0.6566 | 0 |
| 32 | 0.13398 | 0 |
| 34.305851 | 0.020505 | 0 |
| 42.540185 | 1.7758e-05 | 0 |

The near-center check uses the actual number r of prefix survivors after the four sieves. We multiplied the mean of (1 − H/L)ʳ in each sample by the number selected in its production row. The sum predicted 220,153 prefix completions against 220,475 observed. The threshold table instead scales whole-window probabilities by the ratio of production to sample windows on each row. It assumes that the samples represent their rows and prime events are independent after sieving. Lower thresholds provide a check on the scale of predictions. They cannot validate the extreme tail. Even the modeled count for an overall win is far below one.

We compared the results with the [frozen catalogue](../records/allgaps.sql) and earlier project results. The [CloudyGo merit table](https://primegaps.cloudygo.com/merits.txt) matched before and after this run on 20 December 2026, SHA-256 `fb9843612c074f3e6accbeb46ce6f5871899a956b30619c2005c7040259144c0`. The [target bounds](targets.tsv) and [accelerated bounds](../sprint9/targets.tsv) show that every completed pair capable of a length improvement exceeds the reporting threshold. The [three pending disclosures](../disclosure/pending.txt) are unchanged.

## Reproduce the checks

From the parent directory with Python 3.12 and [cypari2](../verify/requirements.txt), verify all proofs and the exact tables. Run the [accelerated verification](../sprint9/README.md) for group f as well.

```sh
python3 -B staged9/run.py audit_runs
python3 -B staged9/run.py prefixes | cmp - staged9/prefixes.tsv
python3 -B staged9/run.py targets | cmp - staged9/targets.tsv
python3 -B staged9/run.py checks | cmp - staged9/stages.tsv
for task in summary compare calibration
do
    python3 -B staged9/summary.py "$task" | cmp - "staged9/$task.tsv"
done
python3 -B staged9/combined.py | cmp - staged9/combined.tsv
python3 -B staged9/coverage.py | cmp - staged9/coverage.txt
python3 -B window7/separate.py expansion frontier cascade staged9 | cmp - staged9/separation.txt
```

Use a working copy, GCC, GMP and an [AVX-512 host](../highengine/README.md) for the next steps. The block checks run both the vector screen and GMP on every block contributing a certified result. The two builds agreed on emitted pairs and counters in all 138 blocks. The selector regenerates the cover. The last few digits of floating-point calculations may vary across machines.

```sh
bash larger7/reproduce.sh
(cd staged9 && python3 -B choose.py .. ../larger7/build/replay/build | cmp - rows.tsv)
for g in a b c d e
do
    python3 -B staged9/experiment.py compare "$g" | cmp - "staged9/build-$g.txt"
    python3 -B staged9/experiment.py estimate "$g" > "est-$g.tsv"
done
(head -n1 est-a.tsv && tail -q -n+2 est-a.tsv est-b.tsv est-c.tsv est-d.tsv est-e.tsv) | cmp - staged9/estimates.tsv
python3 -B staged9/forecast.py | cmp - staged9/forecast.tsv
```

To repeat the full search on a copy, run the following commands. They replace the logs and regenerate the primary tables. The scanner uses four workers per group. Timings will differ.

```sh
for g in a b c d e
do
    python3 -B staged9/experiment.py scan "$g"
done
make -C verify
python3 -B staged9/run.py audit_runs --generate
```
