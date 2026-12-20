# Tuning a staged prime-gap sieve for 401#

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

On 3,145,728 held-out windows, adapting the [367# stages](../rank8/README.md) to 401# raised **modeled record probability per measured CPU second by 11.08%** over the original rule. Directly transferring the 367# thresholds gained 9.89%. The pooled fit’s 1.09% advantage over direct transfer is small enough that CPU timing variation could change the ordering. Both staged rules missed the strongest actual gap in the sample.

| Policy | Selections | Base-2 tests | Mean CPU seconds | Modeled hits above 42.54 per billion CPU seconds | Best actual merit |
|---|---:|---:|---:|---:|---:|
| Original | 36,060 | 674,764 | 8.810 | 1.492 | 23.282820 |
| Direct 367# transfer | 27,282 | 499,293 | 8.366 | 1.639 | 18.470717 |
| Pooled 401# fit | 28,495 | 523,695 | 8.778 | 1.657 | 18.470717 |

The [paired results](summary.tsv) show a 22.39% reduction in base-2 tests with the pooled fit, at a 10.68% increase in estimated record probability. Its wider initial cutoff admitted 13,039 final selections that the original rule would have rejected. The modeled gain per CPU second was 11.55% and 10.61% in the two timing orders. Omitting any one of the twelve test rows gave a range of 9.83–13.13% on this sample. These measures describe the modeled benefit under shared-host timing. They do not establish a higher rate of actual records.

The original method’s [gap of 9,174](../frontier/proofs/d10-32517938.json) had 552 survivors after sieving through 65,536. That exceeded both staged limits. Both staged methods reached [gap 7,278](staged.json) at multiplier 32,669,824 on row 11. It had 617 initial survivors, so the original method also accepted that window. Two PARI endpoint certificates and [7,277 interior witnesses](staged.tsv) establish the staged pair. Neither pair improves a listed merit.

## Translating the four sieve limits

Use the [401# cover](../covers8/cover/custom.15200.401), window width 15,200 and a prefix of 56 pairs. If c is the [original cutoff](../covers8/rows.tsv) after sieving through 16,384, the [new limits](rows.tsv) are **c + 8, c − 37, c − 77, c − 131** at depths 16,384, 32,768, 65,536 and 196,607 respectively. A count equal to its limit passes. Deeper stages retain earlier strikes. The 56 pairs still refer to the positions left after the initial sieve, including composites identified at later depths. Finding a probable prime inside this prefix stops the trial.

The [earlier 401# search](../frontier/README.md) used multipliers 1 through 33,554,432. The 569-bit profile can fit another 843 full blocks starting at 33,554,433 on each of the 20 rows. This gives **276,234,240 fresh windows** through 47,366,144. The training and test data below are subsets of the earlier search. They add no fresh windows to the production totals.

We compared three rules on the same test windows.

| Rule | Through 16,384 | Through 32,768 | Through 65,536 | Through 196,607 |
|---|---:|---:|---:|---:|
| Original | c | none | none | none |
| Direct [367# transfer](../rank8/README.md) | c + 7 | round(534c/569) | round(497c/569) | round(450c/569) |
| Pooled 401# fit | c + 8 | c − 37 | c − 77 | c − 131 |

The original rule still sieves the central 600 odd positions through 196,607 to skip known composites. Both staged rules sieve the full window at each additional depth they reach.

## Choosing limits under uncertain CPU cost

The [fitting script](fit.py) uses multipliers 16,777,217 through 17,039,360 on rows 1–8 of the earlier group d. Among these 2,097,152 windows, 205,910 had at most c + 14 initial survivors. We collected all four counts for these windows. For each row, subtract c − 621 at every depth before pooling. Over the five original cutoff values 619–623, this integer shift also equals rounding the corresponding proportional shift from the 367# rule at each depth.

We tested 386,880 combinations of inclusive limits on these shifted counts. The respective ranges were 621–635, 565–595, 528–553 and 472–503. We summed modeled record probabilities over the selections made by each rule using cumulative histograms. The [probability model](../window7/rank.hpp) considers possible endpoints both inside and beyond the interval. It assumes independent prime events at allowed positions, using all strikes through 196,607 inside and only 401# outside. The target is merit above 42.540184521014 at the logarithm of the sample midpoint.

We charged 0.54 μs per original window, then 2.5, 4.4 and 12.7 μs per window reaching each additional stage. We considered three costs per final selection, 145, 175 and 205 μs. These are design assumptions informed by the [367# stage timings](../rank8/costs.txt) and [prior production counts](../frontier/counts.tsv). For each price we divided a rule’s estimated record rate per second by the best on the grid at that price. We maximized the smallest of the three ratios.

The [best limits](grid.tsv) at c = 621 were 629, 584, 544 and 490, within 0.34% of the optimum at every tested price. They admitted 91,609 training windows to the second stage, 53,567 to the third and 34,383 to the fourth, leaving 19,793 to screen. The grid table gives the best compromise at each fixed initial limit, plus the individual price optima and chosen policy. The fixed-limit lines report rates at the middle price.

## Held-out timing procedure

The [test script](pilot.py) used rows 9–20 at multipliers 32,505,857 through 32,768,000. Each row supplies 16 blocks of 16,384 windows. Each of the six possible orders of the three policies occurs twice in the first pass. A second pass reverses the order on each row. Each method charges its own screening and selection CPU time. A separate scoring pass computes probability sums for all methods and is excluded from timings. The [summary script](summarize.py) requires identical counts, best results and modeled probability sums across repeated passes. It averages CPU times and counts each window once per policy. The new column in [pilot.tsv](pilot.tsv) counts selected windows that failed the original cutoff.

## Which earlier results would pass?

An [independent integer sieve](retention.py) reconstructed the original window and the four survivor counts for each of 21 certified results in the previous 401# search. [Twelve pass](retention.tsv) the pooled rule and eleven pass the transfer rule. Both rules keep three of the four above merit 24. The previous leader, gap 10,770, would fail both at the second stage. Its 587 survivors through 32,768 exceed the new limit of 586 by one. This is a retrospective test on earlier selections. It cannot estimate how many high merits the new rules would find among the previously rejected windows.

The [score check](check.py) independently reconstructs the same windows and integrates over possible nearest left and right primes. It uses the center of the corresponding 16,384-window block for the logarithm, matching the one-block replay. The [comparison](check.tsv) requires identical counts through all four depths and relative score differences below 10⁻¹⁰. Scores in this table are multiplied by 10¹³. This checks computation under the rare-event model. It cannot validate the model’s tail probabilities.

## Reproduction

Run from this directory with Python 3.12 and NumPy. These two checks use the saved tables and ordinary arithmetic.

```sh
python3 -B summarize.py | cmp - summary.tsv
python3 -B retention.py | cmp - retention.tsv
```

To rebuild and rerun, use an x86-64 host with the [vector extensions](../highengine/README.md), GCC supporting C++17 and GMP development headers. The commands below keep generated files under build. The checks allow CPU time to vary. Floating-point formatting may also differ across compilers.

```sh
mkdir -p build
python3 -B ../rank8/compile.py --wheel 401 -o build/search
python3 -B fit.py --exe build/search --out build
cmp build/rows.tsv rows.tsv
cmp build/grid.tsv grid.tsv
python3 -B check.py --exe build/search | cmp - check.tsv
python3 -B pilot.py --exe build/search --out build
cut -f1-19,21- pilot.tsv > build/frozen.tsv
cut -f1-19,21- build/pilot.tsv | cmp - build/frozen.tsv
```

To check the two best pairs against the original windows and verify the endpoints and every interior integer, install [cypari2](../verify/requirements.txt) and run

```sh
python3 -B winners.py
```
