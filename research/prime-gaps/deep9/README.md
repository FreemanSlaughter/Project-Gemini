# Does a fifth sieve pay at 367#?

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

**A selective fifth stage merits another trial.** In a separate test it improved modeled hits per measured CPU second by 2.51%, but this was within the spread of the two timings. Applying a fifth stage to every window surviving the fourth cutoff offered no clear advantage. A fifth stage through 262,143 used 7.08% fewer base-2 tests, but modeled chances of a record per measured CPU second fell by 0.94%. The comparison reversed between timing orders, from a 1.97% loss to a 0.11% gain. The stronger sieve through 1,966,079 saved 28.42% of screens and lowered modeled record chances per CPU second by 16.94%.

## Paired results

The [benchmark](paired.tsv) used the same 2,097,152 windows on [previously searched 367# rows](../cascade/README.md) 5 through 12. Each row used multipliers 23,592,961 through 23,855,104. The four methods rotated through the four timing positions, then ran in reverse order on each row. The [summary](summary.tsv) counts each window once for each method, averaging CPU seconds across the two passes. Modeled rates use the same deep-sieve information for all methods. The target was a merit above 42.540184521014.

| Last sieve bound | Maximum at 196,607 | Last cutoff at d = 450 | Selected | New selections | Base-2 screens | CPU s | Modeled hits per billion CPU seconds |
|---|---:|---:|---:|---:|---:|---:|---:|
| 196,607 | d | 450 | 21,777 | 0 | 361,404 | 4.791 | 1.699 |
| 262,143 | d + 1 | 440 | 20,723 | 641 | 335,830 | 4.730 | 1.683 |
| 524,287 | d + 2 | 417 | 19,946 | 1,193 | 304,527 | 4.962 | 1.601 |
| 1,966,079 | d | 381 | 18,531 | 0 | 258,682 | 5.478 | 1.411 |

Here d is the original row’s [cutoff at 196,607](../cascade/stages.tsv). New selections count windows that would have exceeded that cutoff. On the held-out rows, two of eight favored 262,143 in modeled hits per second, one favored 524,287 and none favored 1,966,079 over the four-stage control. Several CPU timings differed visibly between the two passes on a shared host. Small differences do not reliably predict future performance.

**When could the extra layer help?** Charge every actual base-2 test in both programs an extra time t, holding the sieve costs and estimated probabilities fixed. Let r be the candidate’s modeled probability sum divided by the control’s. With CPU seconds T and test counts N the break-even t is (T₅ − rT₄)/(rN₄ − N₅). This gives an additional 2.52 µs per test at 262,143, 5.95 µs at 524,287 and 10.97 µs at 1,966,079. More expensive arithmetic could justify testing an extra layer. Changing the primorial also changes the rates, counts and probabilities, so this cost calculation alone cannot establish an advantage for a different primorial.

## Sieve only at the margin

The fourth-stage limit d already admits the strongest windows. Spending another sieve pass on every one of them may be unnecessary. We [calibrated a selective rule](bypass.py) for the cheapest new bound of 262,143. We let the direct acceptance limit vary from d − 24 to d, the upper admission limit from d to d + 12, and z from 425 to 455 under the same cost model described below. The highest-scoring [combination](bypass.txt) gave three cases.

- With at most d − 2 survivors, send the window directly to screening using the first four sieves.
- With d − 1, d or d + 1 survivors, sieve through 262,143. Send the window to screening only if the count falls to at most round(440d/450).
- With more than d + 1 survivors, discard the window.

This [implementation](border.py) marks one borderline window at a time, preserving the original handling of directly accepted windows. On a further 1,572,864 windows at multipliers 4,194,305–4,456,448 on rows 13–18, 13,711 went directly to screening. The extra sieve admitted 1,984 of the 3,343 borderline windows. The rule reduced base-2 screens from 262,435 to 257,588. Both selection rules were scored with the same strikes through 262,143. The estimated sum of record probabilities fell by 0.31%, and the fixed-price model predicted a 0.25% gain per CPU second.

The [timed comparison](edge.txt) measured 3.832 CPU seconds for the original and 3.726 for the selective method, averaged across two passes with reversed order. The resulting [modeled rate per measured second](border.txt) increased by 2.51%. The two passes showed gains of 0.27% and 4.79%. This small shared-host trial is inconclusive. More extensive matched tests are warranted before adopting the extra sieve.

## Actual gaps

All four methods in the main paired test found the same highest merit, **16.7781878886** for a gap of 6,006 on row 6 at multiplier 23,825,141. [Endpoint certificates](winner.json) and [interior witnesses](winner.tsv) establish that these primes are consecutive. The [published merit table](../records/merits.txt) lists 30.9130 for this length. This pilot found no new record.

On a separate [retrospective check](retained.tsv), the three fifth-stage settings would have kept 17, 17 and 20 of the 20 certified results from the original 367# cascade. Among the seven results above merit 24, they would have kept six, five and seven respectively. Each retained the [11,310 gap](../cascade/proofs/k11-13464521.json) at merit 31.645739917120. This check is conditional on earlier discoveries. It does not measure the number of gaps missed by both searches.

## Fifth-stage arithmetic

At the left edge of trial m, let the tested odd offsets be h+2j, with h equal to 0 or 1. Write the left edge as B + mA where A = 367#, B includes the starting multiplier of the run and m starts at zero. A prime q > 196,607 can strike at most one of the 6,900 odd positions. Its strike index is

    j = (am + b) mod q
    a = −A/2 mod q
    b = −(B + h)/2 mod q

Here division by two uses the inverse modulo the odd q. Strike only when j < 6,900. The [extra layer](fifth.h) divides the primes into tiles of 8,192, running each tile across the fourth-stage survivors in a block of 16,384 windows. It processes eight primes per vector instruction.

Let R = 2⁵². Store the two integers ceil(Ra/q) and ceil(Rb/q). The low 52 bits of their linear combination represent (am+b)/q modulo one with an upward error below (m+1)/R. We enforce q(m+1) < R, so the error cannot reach the next multiple of 1/q. Multiplying the low 52 bits by q and taking the high part recovers j exactly. This takes a low multiply-add followed by a high multiply-add using AVX-512IFMA. The fifth layer marks composites in the original strike buffer. The 56-pair stopping prefix remains defined by the first sieve through 16,384. A deeper strike skips a base-2 test and still consumes its position in that prefix.

## Calibration and comparison

The [calibration](profile5.py) reused [367# rows](../cascade/rows.tsv) 1, 3 and 4, with 16 blocks each starting at multiplier 11,534,337. All cutoffs through 65,536 remained fixed. For each of six candidate bounds, we allowed the 196,607 cutoff d to vary by −4 through +16 positions. The last cutoff is the nearest integer to zd/450, rounding ties upward. We considered z from floor(450 ln(196607)/ln(bound)) − 26 through that floor plus 23. [The grid summary](grid.tsv) gives the four-stage reference followed by the best modeled combination at each bound. A zero final cutoff in this table indicates the four-stage reference.

For calibration we charged 0.49 µs per starting window, then 2.4, 4.3 and 12.4 µs for each candidate entering the deeper stages through 196,607. The first estimate is an approximate fixed sieve cost. The three variable costs follow [the earlier calibration](../rank8/optimize.py). The fifth stage costs its measured average strike time plus a 1 µs allowance for counting. A selected window costs 126 µs at the original 196,607 depth, scaled by ln(196607)/ln(bound) for the fifth stage. These are rough prices for ranking designs. They omit extra buffering and startup costs.

The [paired benchmark](paired.py) uses measured CPU seconds including startup, copying, sieving and screening. The control runs the original [four-stage program](../rank8/compile.py). The proposed [fifth-stage program](compile.py) stores the fourth-stage shortlist in a temporary buffer, adds the extra strikes and evaluates a final count limit. The two builds share the same first four sieves. We tested the best cutoffs at the cheapest, an intermediate and the deepest bound. Calibration and comparison sets are disjoint. Both reuse previously searched windows and add no fresh search volume.

For each policy the score is the sum of estimated probabilities of finding a gap above merit 42.540184521014 after early stopping. To keep the comparison consistent we rescored every selection, including those of the original program, using the same strikes through 1,966,079. This diagnostic work is excluded from timing. Within a window the [scorer](../window7/rank.hpp) uses the inverse logarithm at the sample midpoint adjusted for all sieved primes. Outside the window it adjusts for the fixed 367# wheel. It assumes independent prime occurrences. These rare-event probabilities are model estimates. The paired workload cannot establish an actual record hit rate. The separate selective test uses the same scorer with a 262,143 bound for both methods.

## Checks and reproduction

[Direct tests](strikes.cpp) compare every new strike with ordinary modular division at both origin parities, four block indices including the largest allowed for the test bound, and sixteen within-block indices. [The results](strikes.txt) report the total checked marks. [The replay](replay.py) uses a separate full-interval sieve to compare counts and scores on selected origins from the block containing the certified 11,310 gap. It compares the accelerated and GMP builds and checks all 20 previously certified pairs directly. [Screen checks](replay.txt) and [retention data](retained.tsv) record the results.

Use Python 3.12 with GCC, GMP and the [required AVX-512 extensions](../highengine/README.md). From this directory, regenerate the timing summary with `python3 -B summary.py | cmp - summary.tsv`. To rebuild the search, compare the deterministic outputs and repeat the paired experiment, run `bash reproduce.sh`. This writes temporary files under `build/`. The calibration comparison uses frozen mark timings. Omit `--timings grid.tsv` when running `profile5.py` to retune on a new host. The held-out benchmark uses the fixed cutoffs in `paired.py`. Measured CPU times and floating-point results can vary by platform.

With [cypari2](../verify/requirements.txt) installed, run `python3 -B winner.py | cmp - winner.txt` to check the strongest held-out gap. To generate new certificates in a working copy, first build the four-stage control as above, run `make -C ../verify`, then run `python3 -B winner.py --generate`.
