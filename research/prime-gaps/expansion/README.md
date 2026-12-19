# Gap 2,818 improves the listed merit and 367# gives our highest score

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

19 December 2026

The 48 runs covered **9,640,869,888 distinct windows**. The highest merit was **34.305850937076**, a gap of **12,246** in h16. This raises our [previous search best](../record-4266/README.md) of 30.188030432268 by **13.640574%**. At the same lower prime it would take a gap of at least 15,186 to exceed the overall merit record. [Seth Troisi’s entry](https://github.com/primegap-list-project/prime-gap-list/blob/a68dc29a7667f71e363991addc73060ed9e1f12d/allgaps.sql#L6128) remains ahead for gap 12,246 at merit 35.027513815495.

The [new gap of 2,818](../record-2818/README.md) improves the fixed-length merit from 26.658822914313 to **27.231342222589**. We verified both endpoints three ways. Its lower prime lies 678 positions before the start of its 97# search window. The extension beyond the window enabled this discovery. The upper prime was the 27th right-side survivor. At this midpoint a 32-pair stop would have discarded the gap, while the actual 13-pair rule kept it. The [disclosure template](../disclosure/README.md) includes it with the other pending results.

## The best pair, gap 12,246

```text
P = 106679417782748771204301296600098340853542664024492660592279675363487457583948705994050920433669278993571462178918075664470359174519314056354441372336245703
Q = 106679417782748771204301296600098340853542664024492660592279675363487457583948705994050920433669278993571462178918075664470359174519314056354441372336257949
Q − P = 12246
```

The [endpoint certificates](proofs/h16-8769930.json) and [interior witnesses](proofs/h16-8769930.tsv) establish that P and Q are consecutive primes.

In [row 16](cover/custom.13800.367#L16) at multiplier 8,769,930, sieving left 568 positions, one below the limit of 569. The prime offsets from the start of the window were 1,059 and 13,305. A separate replay validates 22 and 18 ECPP steps, 11,906 proper divisors and 339 strong compositeness witnesses. Run this from the parent directory with cypari2 installed.

```sh
python3 verify/replay.py expansion/proofs/h16-8769930.tsv expansion/proofs/h16-8769930.json
```

## Scope

The [ranked results](results.tsv) give the starting and ending primes, merit, previous start for that exact length, and strict winning gap for the overall record. The [per-run counts](counts.tsv) give the search ranges, early stops, base-2 tests and CPU seconds. The separate [sliding-window pilot](../window7/README.md) used 4,194,304 additional disjoint windows, each evaluated in two ways. The pilot is excluded from the production totals below.

## What changed

- **Larger primorial.** Adding 367 as a fixed exclusion still permits 35,258,368 multipliers per row in complete blocks of 16,384. On the [367# patterns](../larger7/README.md) we used all 2,152 full blocks from m = 1. The next prime, 373, leaves only five complete blocks per row at 517 bits.
- **Changing the center.** The [13,400-wide patterns](../skew7/README.md) rank exclusions by their effect on the estimated probability of a long gap. We dropped two proposed rows that could overlap 367# intervals and used rows 5–8. The older [13,600-wide patterns](../shape6/README.md) run at fresh multipliers.
- **Recombining earlier gaps.** We combined four additional residues from distinct 337# examples to generate [new 359# patterns](../cross7/README.md). Recombination raised the average of the four top design scores by 39.2% over their unrecombined counterparts. Five of ten random pools beat the historical pool by this measure. This supports testing more combinations. It gives no clear reason to prefer historical donors.
- **Targeting earlier starts.** We ran [97# and 137# covers](../rescue7/README.md) chosen for the chance of improving a listed starting prime at one of many gap lengths. This uses the number and spacing of possible endpoint pairs, along with the incumbent for each specific length. Gaps 2,750 and 3,888 ranked highest on the first row of their respective wheels. Their individual shares of modeled improvements were under 4%.

## Search ranges

Let A be the product of the primes up to the indicated bound. Each pattern gives one offset r(q) per prime, so B is the unique integer in [0,A) with B + r(q) divisible by q. A window begins at mA + B. The [configuration](groups.py) specifies every run. The first and last multipliers below are inclusive.

| Group | Primorial | Width | Rows | Multipliers | Cutoffs in row order | Pairs K |
|---|---|---:|---|---|---|---:|
| f | 359# | 13,600 | 1–4 | 1,000,000–164,839,999 | 560 each | 56 |
| g | 359# | 13,600 | 5–8 | 132,072,000–295,911,999 | 560, 561, 560, 558 | 56 |
| h | 367# | 13,800 | 1–16 | 1–35,258,368 | [565–571](../larger7/README.md) | 56 |
| j | 359# | 13,400 | 5–8 | 1,000,000–132,071,999 | 549, 550, 549, 551 | 56 |
| k | 359# | 14,000 | 1, 2, 4, 5 | 1,000,000–66,535,999 | 581, 580, 583, 582 | 56 |
| r | 137# | 3,880 | 1–4 | 1,000,000–361,447,999 | 180, 180, 180, 182 | 19 |
| s | 97# | 2,820 | 1–4 | 1,000,000–512,999,999 | 137, 137, 135, 136 | 13 |
| t | 137# | 3,880 | 5–8 | 1,000,000–361,447,999 | 182, 183, 180, 180 | 14 |
| u | 97# | 2,820 | 5–8 | 1,000,000–512,999,999 | 137, 134, 138, 137 | 9 |

We sieve through 16,384 at 359# and 367# and through 7,000 at 97# and 137#. A window with at most the cutoff number of survivors qualifies for screening. We alternate left and right from the midpoint. A positive base-2 screen during the first K pairs stops the search. Otherwise we continue until we have both probable primes. If either side is exhausted, a fallback search can find primes outside the original window. The larger profiles use a [second sieve](../cheap6/README.md) for the nearest 600 odd positions, with primes from 16,385 through 196,607. A known composite counts as a rejected candidate in the prefix and saves a base-2 test.

## Results and evidence

| Group | Windows | Selected | Early stops | Base-2 tests | Best merit | Above 24 |
|---|---:|---:|---:|---:|---:|---:|
| f | 655,360,000 | 7,661,842 | 7,634,223 | 128,188,006 | 26.409064918 | 11 |
| g | 655,360,000 | 7,538,103 | 7,510,528 | 126,648,900 | 27.329016470 | 11 |
| h | 564,133,888 | 7,680,159 | 7,650,291 | 130,192,148 | 34.305850937 | 12 |
| j | 524,288,000 | 6,722,616 | 6,698,768 | 112,173,288 | 28.648235702 | 8 |
| k | 262,144,000 | 3,339,902 | 3,328,067 | 55,483,357 | 25.241921115 | 1 |
| r | 1,441,792,000 | 70,374,581 | 69,618,714 | 632,365,005 | 26.856829535 | 8 |
| s | 2,048,000,000 | 114,514,580 | 113,017,283 | 754,965,118 | 27.231342223 | 8 |
| t | 1,441,792,000 | 73,954,798 | 71,337,214 | 680,717,646 | 27.719128235 | 8 |
| u | 2,048,000,000 | 122,784,250 | 116,686,389 | 838,731,583 | 25.353036712 | 5 |
| all | 9,640,869,888 | 414,570,831 | 403,481,477 | 3,459,465,051 | 34.305850937 | 72 |

We proved **88 pairs of consecutive primes** with 176 PARI ECPP certificates. This includes the top pair from each run and all logged pairs above merit 24. We proved 579,234 interior integers composite with 563,924 proper divisors and 15,310 strong compositeness witnesses. The second sieve identified 124,048,100 composites before base-2 screening, eliminating 18.33% of those tests on the two larger primorials.

The [audit](../aim/audit_runs.py) checks that the production windows are disjoint from each other and the previous 58 runs in [pursuit](../pursuit/README.md), [aim](../aim/README.md) and [early359](../early359/README.md). We also [checked separation](pilot-separation.txt) from the new pilot. The [block replay](build-check.txt) compares the vector and GMP base-2 engines on every block contributing a proof. On the larger profiles it also checks that the packed scanner matches on selected windows, logical tests, early stops and the certified pairs.

The [strict thresholds](targets.tsv) use [Seth Troisi’s gap of 14,282](../target42/README.md) at merit **42.540184521014**. A fixed-length improvement is determined by comparing the starting integers. We used the [Prime Gap List snapshot](../records/allgaps.sql) updated with our earlier discoveries. The public [CloudyGo merit table](https://primegaps.cloudygo.com/merits.txt) was the same at 22:28 and 23:02 UTC on 19 December 2026, with SHA-256 `fb9843612c074f3e6accbeb46ce6f5871899a956b30619c2005c7040259144c0`. The listed change since the [earlier snapshot](../records/merits.txt) was the 2,894 gap under `FreemanS`.

**Limits.** We verify claims about individual gaps. The survivor cutoff, midpoint choice and stopping rule can miss record gaps. A composite passing the base-2 screen can conceal a longer gap. The [prefix replays](prefixes.tsv) show which rules would have kept the certified pairs given the same window and cutoff. The first event denotes either reaching an endpoint or running out of positions on one side. An exhausted side initiates the extension search before another test. Different rows in groups r and t, and in groups s and u, prevent isolating the effect of K from their aggregate results. Earlier starts do not establish first occurrences or maximal gaps.

## Interpreting the experiments

A [study on 24 prior runs](../density7/README.md) estimated that even a rule adapting to each first positive could gain at most 0.072% over 56 pairs per logical test, under the model and its fixed test order. A [separate ranking experiment](../window7/README.md) improved the modeled above-record probability sum by 28.8% at a fixed selection count on held-out windows. Scoring costs time, and the ranker discarded a known gap of merit 28.684134 in training. In the additional 4,194,304-window pilot the ranking method raised the modeled rate per measured CPU second by 3.75%. Both methods returned the same top gap of 6,444 at merit 18.193542. This is not enough to establish an increase in actual records.

The [sample estimates](estimates.tsv) use the [independent prime model](../filter5/README.md) with actual sieve positions from four eight-block samples per row. The [summary](summary.tsv) extrapolates from those samples, using actual CPU seconds from the logs. The sample fractions differ by group. Beyond a window the model uses only the covering primes. Its prefix calculation counts a skipped test as a logical screen.

The model predicted 68.69 hits above 24. The search produced 72. It predicted 0.437 above the previous best merit of 30.188030432268 and only 0.00000972 above the overall record. Group h ranked highest by modeled overall records per CPU second (1.671 × 10⁻⁹). This ranking depends on shared-host timings. Neither the model nor the number of moderate gaps can establish the true rate of extreme gaps.

## Reproduction

From the parent directory, use Python 3.12 with [cypari2](../verify/requirements.txt). The first commands verify archived results without a network connection or vector hardware.

```sh
python3 expansion/run.py audit_runs
python3 expansion/run.py aggregate | cmp - expansion/summary.tsv
python3 expansion/run.py targets | cmp - expansion/targets.tsv
python3 expansion/run.py prefixes | cmp - expansion/prefixes.tsv
python3 window7/separate.py expansion | cmp - expansion/pilot-separation.txt
python3 target42/audit.py --replay
```

GCC, GMP and the [vector instructions](../highengine/README.md) used by the original search are required to reproduce the following two tables. Floating-point output may vary between systems.

```sh
python3 expansion/run.py compare | cmp - expansion/build-check.txt
python3 expansion/run.py estimate | cmp - expansion/estimates.tsv
```

The following full rerun overwrites logs and tables. Use a working copy. Each group starts at most four workers. Host load affects the timings.

```sh
for group in f g h j k r s t u
do
    python3 expansion/run.py scan "$group"
done
make -C verify
python3 expansion/run.py audit_runs --generate
python3 expansion/run.py aggregate > expansion/summary.tsv
```
