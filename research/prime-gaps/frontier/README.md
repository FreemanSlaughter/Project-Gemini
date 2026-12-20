# A search for high-merit gaps on 367#, 379# and 401#

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

19–20 December 2026 UTC

We tested **4,019,978,240 fresh windows** and certified **114 consecutive-prime pairs**. The highest merit was **31.645739917120** for a gap of **11,310**. The listed merit for that length was 33.739614035651. The [previous project best](../expansion/README.md) remains 34.305850937076. We found no earlier start for a listed gap length and no new overall merit record.

[All four search groups](overview.tsv) cover 98 runs. We used 367# in 70 of them, contributing 2,468,085,760 windows. Two [additional pilots](../peak8/README.md) covered 9,043,968 windows at 577# and 977#. Their largest proven gap was 16,660 at merit 17.478677988990. These pilots are separate from the totals below.

## Highest merit in this search

```text
P = 163785475974287594786339117554062112313624755624601063434023985299159287748190951532351773040227401525667991484776592699066726363581537616604519063048777957
Q = 163785475974287594786339117554062112313624755624601063434023985299159287748190951532351773040227401525667991484776592699066726363581537616604519063048789267
Q − P = 11310
```

Run k11 used multiplier 13,464,521. Its prime offsets were 2,633 and 13,943 from the start of the window. The upper endpoint lies 144 positions beyond the last integer of the window. The search found it by continuing past the right edge. This window would also have qualified under the original survivor cutoff of 567. There were 544 positions left after sieving through 16,384. At P, the least even gap beating [Seth Troisi’s merit of 42.540184521014](../target42/README.md) was 15,204, a shortfall of 3,894.

The [endpoint certificates](../cascade/proofs/k11-13464521.json) and [interior witnesses](../cascade/proofs/k11-13464521.tsv) establish primality and consecutiveness. The witness file contains 11,019 proper divisors and 290 strong compositeness witnesses. From the parent directory, with cypari2 installed, run

```sh
python3 verify/replay.py cascade/proofs/k11-13464521.tsv cascade/proofs/k11-13464521.json
```

## Results by search method

| Primorial and method | Windows | Selected | Base-2 screens | Proved pairs | Above 24 | Best gap by merit | Best merit |
|---|---:|---:|---:|---:|---:|---:|---:|
| 367# standard | 1,833,435,136 | 24,920,596 | 421,906,043 | 58 | 28 | [10,176](proofs/e8-20295342.json) | 28.440119003484 |
| 367# staged | 634,650,624 | 6,410,911 | 105,975,268 | 20 | 7 | [11,310](../cascade/proofs/k11-13464521.json) | 31.645739917120 |
| 379# standard | 880,803,840 | 10,942,013 | 193,250,636 | 15 | 14 | [10,842](proofs/c8-68621518.json) | 29.233038054210 |
| 401# standard | 671,088,640 | 7,760,138 | 146,028,353 | 21 | 4 | [10,770](proofs/d20-25438785.json) | 27.350372116940 |

We used 867,160,300 base-2 screens and avoided 198,288,196 more using additional sieve strikes. We stopped 49,808,364 of the 50,033,658 selected windows at a positive base-2 test within the first 56 pairs. Across both methods 53 proved gaps exceeded merit 24. The 228 endpoint certificates and 997,316 interior checks include each run’s strongest result and every logged pair above merit 24. The interiors used 971,417 proper divisors and 25,899 strong witnesses.

The [standard results](results.tsv) and [staged results](../cascade/results.tsv) give exact endpoints, comparison starts, merits and strict winning thresholds. See the [standard counts](counts.tsv), [staged counts](../cascade/counts.tsv) and [staged analysis](../cascade/README.md) for details.

## Design and coverage

For prime bound p let A = p#, the product of the primes through p. The first field of a cover row counts the unstruck offsets. For each prime q ≤ p the next field gives a strike r(q). The unique B in [0,A) satisfies B + r(q) ≡ 0 modulo q. Each window starts at mA + B. Multipliers run from 1 through the inclusive limit in this table.

| Runs | Primorial | Width | Rows | Last m | Range of minimum winning gaps |
|---|---|---:|---:|---:|---:|
| a, b | 367# | 13,800 | 40 | 35,258,368 | 14,506–15,246 |
| e, f | 367# | 14,000 | 12 | 35,258,368 | 14,512–15,246 |
| k | 367# | 13,800 | 18 | 35,258,368 | 14,506–15,246 |
| c | 379# | 14,400 | 8 | 110,100,480 | 15,012–15,798 |
| d | 401# | 15,200 | 20 | 33,554,432 | 16,028–16,764 |

- [Forty new 367# patterns](../next8/README.md) use different residues even when the set of altered primes is identical. We used every full multiplier block that fits the 517-bit profile.
- [Every divisor of 17#](../divisors8/README.md) was tested as a denominator at 367#. Among these designs, 210 had the highest model score. Group e uses eight such rows. Group f uses one row each at 2,310, 3,570, 2,730 and 330.
- [Staged 367# selection](../rank8/README.md) uses wider initial cutoffs and three progressively deeper sieves across the full window. We transferred the rule from the earlier search to 18 fresh rows.
- [The 379# designs](../beyond8/README.md) allowed three simultaneous residue changes and uncertainty about the price of a base-2 screen. The strongest designs needed only one change. The [401# study](../covers8/README.md) compared simple perturbations with extra small primes in the denominator. The latter scored lower.
- The [569-bit screen](../wide8/README.md) accommodates the larger primorials. It agreed with GMP and Python on 24,576 test inputs. For every block that produced a certificate we repeated the base-2 screens using GMP. See the [standard replay](build-check.txt) and [staged replay](../cascade/build-check.txt).

All searches begin by sieving through 16,384. The [standard settings](groups.py) give a maximum survivor count per row. Qualifying windows get a second sieve through 196,607 on the central 600 odd positions. The [staged settings](../cascade/groups.py) sieve all odd positions at increasing depths. In both cases, a known composite still consumes a prefix slot. After 56 clear pairs we seek the nearest prime on each side. The scanner can extend past either edge. At least one endpoint of an overall record would have to be outside the window at these widths.

The [threshold checks](targets.tsv) and [staged thresholds](../cascade/targets.tsv) use directed bounds on logarithms. They check that merit 24 is low enough to log any fixed-length improvement in the covered size range. We compared exact lower primes with the [Prime Gap List snapshot](../records/allgaps.sql) and our prior results. The [public merit table](https://primegaps.cloudygo.com/merits.txt) was unchanged between 23:15 UTC on 19 December and 00:01 UTC on 20 December 2026. Its SHA-256 was `fb9843612c074f3e6accbeb46ce6f5871899a956b30619c2005c7040259144c0`.

The [audit](../aim/audit_runs.py) compares the search ranges and residue classes with each other and with the 106 earlier runs in pursuit, aim, early359 and expansion. The [pilot check](pilot-separation.txt) separately compares them with the sliding-window pilot. These tests establish disjoint trial windows in those datasets. They do not rule out a similar search by another researcher.

## What the model predicted

We sampled four groups of eight blocks per row, each near the midpoint of one quarter of the multiplier range. [The standard model](../filter5/README.md) uses measured survivor locations. The [staged model](../window7/rank.hpp) accounts for the deeper strikes on selected windows. Both approximate primality by independent events at allowed positions. The following table scales the sampled probability sums to the full search. The first rate column is expected records per million searches of the indicated size. The second gives expected records per billion CPU seconds at measured speeds.

| Method | CPU seconds | Per million searches | Per billion CPU seconds |
|---|---:|---:|---:|
| 367# standard | 4,343.0 | 6.716 | 1.546 |
| 367# staged | 1,391.1 | 2.433 | 1.749 |
| 379# standard | 2,393.7 | 3.256 | 1.360 |
| 401# standard | 1,848.2 | 2.883 | 1.560 |

The staged 367# method had the highest estimated rate per CPU second. In the [matched pilot](../rank8/README.md), it improved the modeled rate by 6.31% on the same windows. Five of the 20 certified pairs from the new staged runs would have failed the original cutoff. All seven above merit 24 would have passed it. This makes the method worth testing further while leaving its effect on actual record discoveries unresolved.

The expected number above 42.540184521014 was 1.53 × 10⁻⁵ across the four production groups. A Poisson approximation gives about **one chance in roughly 65,000** for the full run. The rate is sensitive to the tail model. The estimates are much too small for this experiment to calibrate the chance of setting a record directly. The groups also differ in width, selection rules, search depth, arithmetic and host contention.

### Calibration on the 80 standard runs

| Merit exceeded | Observed | Model expectation |
|---:|---:|---:|
| 24.000000 | 46 | 46.13 |
| 25.000000 | 19 | 22.36 |
| 26.000000 | 9 | 10.7 |
| 27.000000 | 5 | 5.038 |
| 28.000000 | 3 | 2.348 |
| 29.000000 | 1 | 1.081 |
| 30.188030 | 0 | 0.4252 |
| 32.000000 | 0 | 0.09964 |
| 34.305851 | 0 | 0.01509 |
| 38.000000 | 0 | 0.0006716 |
| 42.540185 | 0 | 1.286e-05 |

[Forecasts](forecast.tsv) also give individual primorials. [Sample totals](sample.tsv) cover 41,943,040 windows within the runs. At 24, 30.188030432268 and 42.540184521014 we checked that the extended model agrees with the original model on each row. The staged runs have a separate [paired estimate](../cascade/estimates.tsv). These samples do not add to coverage.

### Additional 401# checks

After approximately 424 million windows on 401#, we had seen zero gaps above 24, compared with about six expected. The final count was **4** against an expectation of 9.70. We followed up in two ways.

1. The [early-stop comparison](early-check.tsv) counts 50,107 401# windows that reached the end of the first 56 pairs, against 50,202.2 expected. The estimate uses the probability of 112 composite survivors, evaluated near each log segment’s midpoint. The standard deviation assumes independent trials. The estimate describes the first part of the search and cannot establish that the upper tail follows the model. The last row of this comparison uses the original rule as a reference. The [staged analysis](../cascade/README.md) accounts for the deeper selection.
2. We replayed [two consecutive blocks](control.tsv) at the beginning, middle and end of each row, irrespective of where the best results occurred. The packed vector build and a separate GMP build using only the first sieve agreed on 22,694 selections across 1,966,080 windows, 22,547 early stops and all 147 completed pairs. The 425,049 vector screens and 91,044 known composites matched 516,093 GMP screens. Both builds use the same initial sieve. These tests check implementation consistency on a sample and do not identify the cause of the observed count.

**Limits.** The survivor cutoffs and the prefix test can miss long gaps. A composite that passes base 2 can hide part of a gap. We verified all reported pairs independently. We did not establish a first occurrence or a maximal gap.

## Reproduction

Run from the parent directory with Python 3.12 and [cypari2](../verify/requirements.txt). The first commands require no AVX-512. The staged checks need the adjacent cascade folder.

```sh
python3 -B frontier/run.py audit_runs
python3 -B cascade/run.py audit_runs
python3 -B frontier/control.py | cmp - frontier/early-check.tsv
python3 -B frontier/overview.py | cmp - frontier/overview.tsv
python3 -B frontier/run.py aggregate | cmp - frontier/summary.tsv
python3 -B frontier/run.py forecast | cmp - frontier/forecast.tsv
python3 -B window7/separate.py expansion frontier cascade | cmp - frontier/pilot-separation.txt
for group in frontier cascade
do
    python3 -B "$group/run.py" targets | cmp - "$group/targets.tsv"
    python3 -B "$group/run.py" prefixes | cmp - "$group/prefixes.tsv"
done
```

The remaining commands require GCC with C++17, GMP and the [vector instructions](../highengine/README.md). Floating-point results can differ across compilers.

```sh
python3 -B frontier/control.py --blocks | cmp - frontier/control.tsv
python3 -B frontier/run.py compare | cmp - frontier/build-check.txt
python3 -B frontier/run.py estimate | cmp - frontier/estimates.tsv
python3 -B frontier/run.py forecast --sample | cmp - frontier/sample.tsv
```

Use a working copy for a full search. These commands replace logs and result tables. Each group uses four workers. CPU times depend on the host.

```sh
for group in a b c d e f
do
    python3 -B frontier/run.py scan "$group"
done
make -C verify
python3 -B frontier/run.py audit_runs --generate
python3 -B frontier/run.py aggregate > frontier/summary.tsv
python3 -B frontier/run.py forecast > frontier/forecast.tsv
```
