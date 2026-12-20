# Retuning the 401# sieve with faster strikes

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

On 3,145,728 held-out windows, the [compact strike implementation](../compact9/compile.py) increased modeled record hits per measured CPU second by **7.40%** with the [existing 401# limits](../adapt401/rows.tsv). Retuning those limits increased the rate by **4.49% more**, for **12.23% overall**. The retuned search missed the largest actual merit in this sample. No policy found a record.

| Implementation and limits | Selections | Base-2 tests | Mean CPU seconds | Modeled hits above merit 42.54 per billion CPU seconds | Best merit |
|---|---:|---:|---:|---:|---:|
| Original implementation, pooled | 28,695 | 524,551 | 8.706 | 1.678 | 22.573773 |
| Compact, pooled | 28,695 | 524,551 | 8.106 | 1.802 | 22.573773 |
| Compact, retuned | 31,615 | 578,273 | 8.822 | 1.883 | 18.878239 |

At the original thresholds, the two implementations produced identical reported pairs and non-timing counters on all twelve rows. With faster strikes, it became worthwhile in the model to process more windows before the last stage. Retuning added 7,799 previously excluded selections while dropping 4,879 others. This raised the sum of modeled probabilities by 13.73% for 8.84% more CPU time on the compact implementation.

In the [paired results](summary.tsv), the incremental modeled gain from retuning was 4.40% and 4.59% in the two timing orders. Dropping any one row gave a range of 3.95–5.45%. The timing sample is small, the host was shared and prime probabilities at these extremes are uncertain. These results support a larger trial. They do not establish an improvement in the rate of actual records.

## Certified sample leaders

| Policy | Row | Multiplier | Prime offsets | Gap | Merit | Evidence |
|---|---:|---:|---|---:|---:|---|
| Both pooled runs | 18 | 31,639,260 | 4,027 and 12,921 | 8,894 | 22.573773422316 | [Endpoints](d18-31639260.json) and [interior](d18-31639260.tsv) |
| Compact, retuned | 13 | 31,688,720 | 4,911 and 12,349 | 7,438 | 18.878239380844 | [Endpoints](d13-31688720.json) and [interior](d13-31688720.tsv) |

The [replay](winners.tsv) checks the PARI certificates, every interior integer, offsets and survivor counts. Offsets are relative to each window’s left edge. At row 18 the 8,894 gap had 487 survivors at the final depth. That fell below the pooled limit of 488 but exceeded the retuned limit of 486 by one. The [catalogue](../records/merits.txt) lists higher merits for both lengths.

## Design

The [earlier 401# rule](../adapt401/README.md) admits windows with at most c + 8, c − 37, c − 77 and c − 131 survivors through the four depths. Here c is the row’s original cutoff in [covers8](../covers8/rows.tsv). The [new limits](limits.tsv) widen the first three cuts by 4, 3 and 3, then tighten the last cut by 2. The candidate lists and early-stop prefix still refer to the initial sieve. In the first 56 survivor pairs a positive base-2 test stops the trial, and a known composite from the deeper sieve counts toward the prefix. Either selection or early stopping can miss a record.

| Sieve depth | Previous limit | Retuned limit | Previous at c = 621 | Retuned at c = 621 |
|---|---:|---:|---:|---:|
| 16,384 | c + 8 | c + 12 | 629 | 633 |
| 32,768 | c − 37 | c − 34 | 584 | 587 |
| 65,536 | c − 77 | c − 74 | 544 | 547 |
| 196,607 | c − 131 | c − 133 | 490 | 488 |

We timed three disjoint samples, all drawn from [the previous 401# search](../frontier/README.md), group d. Each row in each sample spans 16 consecutive blocks of 16,384 windows. The samples use separate multipliers from [the earlier fit](../adapt401/README.md). They add no new production windows.

| Purpose | Rows | First m | Last m | Windows |
|---|---|---:|---:|---:|
| Stage costs | 5 | 25,165,825 | 25,427,968 | 262,144 |
| Fitting | 1–8 | 29,360,129 | 29,622,272 | 2,097,152 |
| Comparison | 9–20 | 31,457,281 | 31,719,424 | 3,145,728 |

### Stage costs

The [timing script](time_stages.py) forces a stop after each successive sieve without executing any primality screens. At an initial cutoff of 649, 100,336 windows enter each forced stage. Earlier cutoffs are set high enough to accept every window, and the chosen stage rejects all of them. The depth-zero run uses an initial cutoff of zero. We repeated the accelerated measurements in reverse order and averaged the two timings at each depth.

The [timings](timings.tsv) imply 0.593 μs per original window and incremental costs of 1.010, 2.036 and 3.156 μs per entrant at the three deeper stages. The full forced sieve took 0.778 CPU seconds on average, versus 1.734 seconds for the single reference pass. This synthetic comparison excludes screening, so it can overstate the speedup in a real search. The held-out measurements include the full scan.

### Selecting offsets

The [optimizer](tune.py) considers all 49,152 joint offsets from −2 to +9, −5 to +10, −6 to +9 and −9 to +6 relative to the earlier four limits, respectively. For 292,829 windows passing the widest first cutoff, we record all survivor counts and a [conditional probability estimate](../window7/rank.hpp) for exceeding merit 42.540184521014. The calculation assumes independent prime occurrences, conditions on primes through 196,607 inside the window and 401 outside it, and enforces the early-stop prefix. The target length uses the midpoint of the sampled range on each row.

Four-dimensional cumulative histograms give the number of entrants at each depth, number of final selections and sum of modeled record probabilities for each policy. We considered a cost of 145, 175 or 205 μs per final selection to allow for uncertainty in the number of screening tests and their cost. The three deeper stage costs were jointly scaled to 80%, 100% and 120% of the measurements. At each of the nine combinations, every policy receives its estimated rate per CPU second divided by the best rate in that scenario. We maximize the lowest ratio.

The [grid results](grid.tsv) put the chosen thresholds within 0.52% of optimal in all nine scenarios. At the middle prices, the changes increased the estimated rate by 2.02% on the fitting rows with the accelerated engine. The grid gives stage offsets and modeled counts, costs and rates for the individual optima, the original pooled policy and the new policy at each cost combination.

### Comparison and checks

The [held-out runs](pilot.tsv) apply all three methods to identical windows. Each of the six possible orderings occurs twice in the first pass. The second pass reverses the order on every row. We use process CPU time under shared host load, averaging the two repetitions, and count each window once per method. A separate scoring pass applies the same probability model to all selections. It is excluded from timing.

The [comparison script](measure.py) checks the exact selected counts at each stage and requires identical reported pairs and non-timing counters when the thresholds are unchanged. The column named new counts retuned selections that would have failed the earlier pooled limits. The [summary](summary.tsv) gives rate ratios for both timing passes, and the minimum and maximum ratios obtained by dropping one row at a time.

As a separate retrospective check, [both settings admit 12 of the 21 prior certified 401# gaps](history.tsv). The new settings recover the old leader, [gap 10,770](../frontier/proofs/d20-25438785.json), whose 587 survivors at 32,768 were one too many before. They lose gap 8,190. With the new settings all four earlier results above merit 24 pass, versus three before. This comparison uses the previously selected [archived counts](../adapt401/retention.tsv) and cannot estimate gains on windows omitted in that search.

## Reproduction

Run from this directory with Python 3.12 and NumPy. The certificate check also requires [cypari2](../verify/requirements.txt).

```sh
python3 -B summarize.py | cmp - summary.tsv
python3 -B history.py | cmp - history.tsv
python3 -B winners.py | cmp - winners.tsv
```

To repeat the scans, use GCC with C++17, GMP and the [required vector extensions](../highengine/README.md). These commands write new outputs to build. The optimizer uses the archived stage timings so that variable CPU times will not change the design. The pilot uses the archived limits. Runtime measurements and floating-point formatting can vary by host and compiler.

```sh
mkdir -p build
python3 -B ../rank8/compile.py --wheel 401 -o build/normal
python3 -B ../compact9/compile.py --wheel 401 -o build/compact
python3 -B time_stages.py --out build
cut -f1-10 timings.tsv > build/cost_counts.tsv
cut -f1-10 build/timings.tsv | cmp - build/cost_counts.tsv
python3 -B tune.py --out build
cmp build/limits.tsv limits.tsv
cmp build/grid.tsv grid.tsv
python3 -B measure.py --out build
cut -f1-19,21- pilot.tsv > build/counts.tsv
cut -f1-19,21- build/pilot.tsv | cmp - build/counts.tsv
```
