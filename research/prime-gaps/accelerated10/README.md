# Accelerated four-stage searches from 367# through 439#

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

20 December 2026

The best result was **gap 11,926 at merit 29.915947839257** on 409#. We found no improvement over the [overall record](../target42/README.md), the [project high](../expansion/README.md), or a listed start for a fixed gap length.

The eight main groups searched **4,365,746,176 windows**. Six additional studies contributed **114,556,928** distinct windows for a total of **4,480,303,104**. The [range audit](ranges.txt) counts different screens, timings and widths at the same centers once.

## Highest merit

Row c15 at multiplier 8,116,400 yielded the following consecutive primes. The [PARI primality certificates](proofs/c15-8116400.json) cover both endpoints. The [compositeness witnesses](proofs/c15-8116400.tsv) cover all 11,925 integers between them.

```text
P = 135394975762056296718585066496199708976214933103105966897210486525689570478915492256961618134387952021384759267876653333133100578978047618564044008617913425071854748140735483
Q = 135394975762056296718585066496199708976214933103105966897210486525689570478915492256961618134387952021384759267876653333133100578978047618564044008617913425071854748140747409
Q − P = 11926
(Q − P) / ln P = 29.915947839256821
```

At P, the minimum even gap needed to exceed Seth Troisi’s merit of 42.540184521014 was **16,960**, leaving a shortfall of 5,034. The listed merit for length 11,926 was 35.522756824158.

We fetched the [published merit table](https://primegaps.cloudygo.com/merits.txt) before the scans and again on 20 December 2026 at 02:21 UTC. Both downloads had SHA-256 `fb9843612c074f3e6accbeb46ce6f5871899a956b30619c2005c7040259144c0`. We use [exact starts](../target42/README.md) to compare merits because the public table rounds them. The live table differs from our [archived table](../records/merits.txt) only at gap 2,894, where it already credits FreemanS. The comparison includes the earlier project improvements.

## Production results

The [certified pairs](results.tsv) include the strongest reported pair in each row, every report at or above merit 24 and any improvement over an earlier listed start. We proved **166 pairs**, **57 above merit 24**. The [group totals](summary.tsv) include 1,480,305 interior positions with proper divisors and 38,565 with strong compositeness witnesses.

| Wheel | Windows | Selected | Proved | Above 24 | Best gap | Best merit | Modeled record hits per billion CPU seconds |
|---|---:|---:|---:|---:|---:|---:|---:|
| 367# | 1,692,401,664 | 15,250,295 | 50 | 15 | [10,620](proofs/a28-10595137.json) | 29.735038 | 2.164 |
| 401# | 1,515,716,608 | 15,879,460 | 38 | 20 | [10,746](proofs/b1-14424190.json) | 27.328800 | 2.186 |
| 409# | 402,653,184 | 4,281,338 | 17 | 8 | [11,926](proofs/c15-8116400.json) | 29.915948 | 1.863 |
| 419# | 150,994,944 | 1,639,482 | 12 | 1 | [11,090](proofs/d12-9344785.json) | 27.394279 | 1.744 |
| 421# | 150,994,944 | 1,570,224 | 13 | 4 | [10,544](proofs/e1-2250964.json) | 25.751730 | 1.816 |
| 431# | 150,994,944 | 1,504,792 | 12 | 4 | [10,392](proofs/f12-8975080.json) | 24.926995 | 1.902 |
| 433# | 150,994,944 | 1,548,923 | 12 | 2 | [10,338](proofs/g8-3865191.json) | 24.490334 | 1.833 |
| 439# | 150,994,944 | 1,486,114 | 12 | 3 | [10,508](proofs/h11-4603385.json) | 24.529337 | 1.884 |

The four stages passed 301,887,630, 177,753,337, 116,082,075 and 43,160,628 windows, respectively. The prefix check then stopped 42,863,250 of the selected windows. The search made 771,206,078 Fermat tests and skipped 223,535,747 positions already eliminated by the deeper sieves. Recorded scan time totaled 10,149.7 CPU seconds across the [156 rows](counts.tsv). Design, scoring, replay and proof generation took additional time.

## Which limits made a difference?

Of the retained results, **9 above merit 24** failed the previous four-stage limits or their comparison equivalents. **28 above merit 24** failed the single-cutoff comparison. The two counts can overlap. We [recounted each retained window](retained.tsv) independently. This comparison cannot reveal all the results that the current rules missed.

| Row | Gap | Survivors at the four stages | Previous limits | Current limits |
|---|---:|---|---|---|
| c15 | 11,926 | 622, 586, 533, 475 | 627, 583, 543, 489 | 631, 586, 546, 487 |
| a28 | 10,620 | 577, 529, 498, 441 | 576, 534, 497, 450 | 578, 537, 500, 446 |

The 409# window c15 passed the new second stage exactly. The 367# window a28 exceeded two previous limits by one survivor each. In contrast, the [separate 409# trial](../opt409/README.md) found a control gap of 8,540 that the transferred limits missed by one survivor.

## What the model can tell us

The [calibration](calibration.tsv) compares observed and predicted counts. On an equal sample of 524,288 windows per row, we used four groups of eight blocks spread across the multiplier range. The [forecast](forecast.tsv) accounts for the depth of sieving and the early stopping rule. It assumes independent primality of surviving positions and uses a local logarithm. We scaled counts by the number of blocks in each row.

| Merit exceeded | Modeled count | Observed count |
|---:|---:|---:|
| 24.000000 | 66.067 | 57 |
| 25.000000 | 32.39 | 22 |
| 26.000000 | 15.641 | 12 |
| 27.000000 | 7.4516 | 6 |
| 28.000000 | 3.5131 | 2 |
| 30.000000 | 0.75212 | 0 |
| 32.000000 | 0.15463 | 0 |
| 34.305851 | 0.023795 | 0 |
| 42.540185 | 2.0904e-05 | 0 |

Across 81,788,928 matched windows, the tuned limits admitted 187,640 selections excluded by the previous four-stage rules and lost 161,796 others. After scaling to production, the [predicted count of overall records](comparison.tsv) changed by +8.53% over the previous limits and +19.33% over the [single-cutoff comparison](compare.tsv). These are changes in modeled hits for the same search range. The alternative policies were not timed on the entire production search. Even the tuned estimate amounts to just **2.09043e-05 expected overall records**. The small observed sample at high merits cannot validate the extreme tail.

By wheel, the tuned limits changed projected hits over the same number of windows by **−2.07% at 367#**, **+14.15% at 401#** and **+13.24% at 409#**. The 367# rule sent fewer windows for expensive testing and still found a28. Its performance per unit of time requires a matched timing comparison. On the production timings and model together, 401# and 367# had the two highest projected rates. The small difference between those rates gives little reason to favor one exclusively.

The four-stage comparisons use earlier designs at 367#, 401# and 409#. For 419# through 439# we reverse the tuning shifts to recover the pilot control. For 409# and above, the single cutoff is a comparison threshold 12 below the tuned first limit. The [individual estimates](estimates.tsv) also show what would pass if the third limit alone were relaxed by eight.

The [combined implementation](../fusion10/README.md) measured a 9.36% throughput increase on eight-block tests at 409# through 439#. Setup costs matter more in those short trials. We used it for the [112 additional 409# continuations](../select10/README.md). The main searches used compact marking without this later change. The [449#–509# trials](../broad10/README.md) found a 2.71% modeled gain per measured CPU second from scaling the width. The fastest width and best pattern selection remain uncertain.

## What each group tests

A wheel with prime bound p fixes one excluded residue for each prime through p. Write A = p#, the product of these primes, and let B be the least nonnegative start satisfying the residue constraints. Each interval starts at mA + B. The search tests windows with few surviving positions after sieving through 16,384, 32,768, 65,536 and 196,607. The [search plan](plan.tsv) lists inclusive limits in that order. Every deeper sieve uses all previous strikes.

| Group | Wheel | Width | Patterns | Inclusive m range | Windows |
|---|---:|---:|---:|---:|---:|
| a | 367# | 13,800 | 48 | 1–35,258,368 | 1,692,401,664 |
| b | 401# | 15,200 | 32 | 1–47,366,144 | 1,515,716,608 |
| c | 409# | 15,200 | 16 | 114,689–25,280,512 | 402,653,184 |
| d | 419# | 15,200 | 12 | 262,145–12,845,056 | 150,994,944 |
| e | 421# | 15,200 | 12 | 262,145–12,845,056 | 150,994,944 |
| f | 431# | 15,200 | 12 | 262,145–12,845,056 | 150,994,944 |
| g | 433# | 15,200 | 12 | 262,145–12,845,056 | 150,994,944 |
| h | 439# | 15,200 | 12 | 262,145–12,845,056 | 150,994,944 |

* The [367# selector](choose.py) takes the next 48 unused classes in the [original ranked pool](../larger7/README.md), excluding earlier patterns and projections through [the preceding accelerated run](../sprint9/README.md). The [ranking](rows.tsv) is from the single-cutoff design. We used the [compact marking implementation](../compact9/README.md) and shifted the four original limits by +2, +3, +3 and −4.
* The [401# pattern search](../fresh401/README.md) modified large-prime residues and transferred the [accelerated limits](../boost9/README.md). With c the original single cutoff, we used c + 12, c − 34, c − 74 and c − 133. The 569-bit input bound permits 2,891 full blocks per row.
* We continued the first 16 [409# designs](../opt409/README.md) immediately after their seven-block pilot. The [621-bit scanner](../beyond10/README.md) made this extension possible. We used compact marking and added +4, +3, +3 and −2 to the four initial 409# limits. We measured the setup shortcut separately.
* Each of the [419#–439# pilots](../beyond10/README.md) supplied twelve more patterns. We continued after their first sixteen blocks with the same retuned limits. The 443# pilot already exhausted all four complete blocks that fit its 621-bit input bound.

The scanner visits the surviving positions alternately to the left and right of the midpoint. A positive base-2 Fermat screen among the first 56 pairs of coarse survivors stops the window. A position eliminated at a deeper stage still uses a prefix slot but costs no Fermat test. The search can extend past a window boundary to locate a prime. Both count filters and early stops can miss gaps, and a pseudoprime can shorten an apparent gap. These searches cannot establish maximal gaps or first occurrences.

## Which windows count

The [coverage check](ranges.py) compares the entire interval of possible coordinates for each pair of runs. If these ranges intersect, an actual overlap requires the difference of their starts modulo the greatest common divisor of their wheel products to be small enough for the windows to touch. This also handles the pilots with selected primes omitted. We count repeated timing passes, changes of method and matched widths only once per center. For paired widths the check uses the full extent of the wider interval.

The [audit](ranges.txt) checks 654 new ranges, including six pilot studies, against one another and 492 earlier ranges. During planning, we found that 401# row 2 can visit the same intervals as 409# row 1. Their multipliers satisfy m₄₀₁ = 409m₄₀₉ + 105. We replaced the entire 401# row with row 33. All **47,366,144** windows from row 2 are excluded from the totals, including those outside the intersection.

The common 115,809 windows supplied a separate [control comparison](control/shared.txt). We compared the 401# rule against the original 409# rule over the seven pilot blocks and the transferred rule over the next 1,121 overlapping windows. Both methods accepted 1,102 windows, and 401# alone accepted 955. The [control log](control/b2.log) and [reported pairs](control/b2.txt) are kept separately. The [certified control leader](control/verified.txt) had gap 8,888 at merit 22.556879460521.

## Related experiments

* [367# memory use](../fast367/README.md) tested a smaller representation of the same sieving decisions.
* [401# pattern selection](../fresh401/README.md) tried a more expensive score for windows near a count limit.
* [409# optimization](../opt409/README.md) separated the cost of setup from the effects of changing the four limits.
* [419# through 443#](../beyond10/README.md) extended the input range and tested the limits on larger full primorials.
* [Omitting primes](../swap409/README.md) traded a small reduction in wheel coverage for cheaper arithmetic.
* [Swapping primes](../high10/README.md) tested nonconsecutive wheel factors through 541.
* [449# through 509#](../broad10/README.md) paired two window widths with a common midpoint on full primorials.
* [Combined speedups](../fusion10/README.md) used the smaller snapshots and faster setup on the 621-bit path.
* [409# rankings](../select10/README.md) evaluated four ways of choosing patterns against 112 fresh continuations.

## Checking candidate blocks

We compared every block containing a retained pair against the original strike loop with GMP screening. The [367#](blocks-a.txt), [401#](blocks-b.txt) and [larger-wheel](blocks-c.txt) outputs include checks on the selected counts and candidate lines. The [prefix audit](prefixes.tsv) covers each retained pair. The [target table](targets.tsv) lists the relevant gap and reporting thresholds.

## Verification and reproduction

From the parent directory, use Python 3.12 with [cypari2](../verify/requirements.txt). The audit replays the endpoint proofs and all interior compositeness witnesses. The checks also recompute the four counts of every retained pair by direct modular division.

```sh
python3 -B accelerated10/plan.py | cmp - accelerated10/plan.tsv
python3 -B accelerated10/ranges.py | cmp - accelerated10/ranges.txt
python3 -B accelerated10/control.py | cmp - accelerated10/control/verified.txt
python3 -B accelerated10/run.py audit_runs
python3 -B accelerated10/run.py targets | cmp - accelerated10/targets.tsv
python3 -B accelerated10/run.py prefixes | cmp - accelerated10/prefixes.tsv
python3 -B accelerated10/run.py checks | cmp - accelerated10/stages.tsv
python3 -B accelerated10/run.py checks --hits | cmp - accelerated10/retained.tsv
python3 -B accelerated10/comparison.py | cmp - accelerated10/comparison.tsv
for t in summary compare calibration
do
    python3 -B accelerated10/run.py summary "$t" | cmp - "accelerated10/$t.tsv"
done
```

Use a working copy with GCC, GMP and an [AVX-512 host](../highengine/README.md) for these checks. Each block comparison reruns the accelerated scanner against the original strike loop and GMP in place of the vectorized Fermat screen. It checks all reported pairs and all deterministic counters. The last digits of floating-point measurements can vary across hosts.

```sh
bash larger7/reproduce.sh
(cd accelerated10 && python3 -B choose.py .. ../larger7/build/replay/build | cmp - rows.tsv)
python3 -B accelerated10/run.py compare a | cmp - accelerated10/blocks-a.txt
python3 -B accelerated10/run.py compare b | cmp - accelerated10/blocks-b.txt
python3 -B accelerated10/run.py compare c d e f g h | cmp - accelerated10/blocks-c.txt
python3 -B accelerated10/survey.py accelerated10/build
cmp accelerated10/build/estimates.tsv accelerated10/estimates.tsv
cmp accelerated10/build/forecast.tsv accelerated10/forecast.tsv
python3 -B beyond10/compile.py -o accelerated10/build/wide
python3 -B accelerated10/control.py --binary accelerated10/build/wide | cmp - accelerated10/control/shared.txt
```

For a full rerun on a copy, use `python3 -B accelerated10/run.py scan`. Pass one or more group letters after `scan` to restrict the run. This replaces the logs for the selected groups. Use `make -C verify` followed by `python3 -B accelerated10/run.py audit_runs --generate` to rebuild missing proofs and the two primary tables.
