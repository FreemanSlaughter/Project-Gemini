# Accelerated prime-gap searches at 419# through 443#

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

20 December 2026

We searched **16,515,072 fresh windows** at six full primorials beyond 409#. A 419# window gave the strongest result, **gap 10,278 at merit 25.766225599483**. On row 8, multiplier 24,724, the retuned sieve accepted 626 survivors at the first stage. The control limit of 625 excluded this window. The remaining counts were 575, 537 and 484. The limits were 584, 544 and 485. The [endpoint certificates](proofs/419-8-24724.json) and [10,277 interior witnesses](proofs/419-8-24724.tsv) prove the primes consecutive.

At this lower prime, an overall record required a gap of at least 16,970. The previous merit for this length was 31.078419663573. No result improved a listed start.

The best estimated record rate per CPU second was at **439#**. The retuned rule there reached 1.819 modeled hits per billion CPU seconds. Across all six wheels the new cutoffs increased modeled hit probability by 13.38% and CPU time by 11.16%, for a **2.00% rate gain**. The middle 95% of paired bootstrap draws ranged from −0.07% to +3.75%, so this trial does not clearly establish a gain. The retuned method also missed the 431# control's gap of 8,870. We used a new ten-word base-2 screen, independently validated against GMP.

| Wheel | Windows | Control rate | Retuned rate | Change | Control best gap | Retuned best gap |
|---|---:|---:|---:|---:|---:|---:|
| 419# | 3,145,728 | 1.571 | 1.578 | +0.44% | 9,102 | 10,278 |
| 421# | 3,145,728 | 1.591 | 1.665 | +4.69% | 8,730 | 8,730 |
| 431# | 3,145,728 | 1.618 | 1.634 | +0.97% | 8,870 | 7,202 |
| 433# | 3,145,728 | 1.674 | 1.669 | -0.33% | 8,738 | 8,738 |
| 439# | 3,145,728 | 1.747 | 1.819 | +4.11% | 10,068 | 10,068 |
| 443# | 786,432 | 1.422 | 1.471 | +3.43% | 7,100 | 7,692 |
| Overall | 16,515,072 | 1.627 | 1.659 | +2.00% | 10,068 | 10,278 |

Rates are modeled hits above merit 42.540184521014 per billion measured CPU seconds. Both methods used the same windows. They selected 194,987 distinct windows between them, of which 41,373 were unique to the retuned rule and 25,999 unique to the control.

## Experimental design

A 569-bit screen permits only seven complete 16,384-multiplier blocks at 409#. Even the first complete block at 419# exceeds this capacity. The [621-bit screen](screen621.h) allows full primorials through 443# at the same block size. The [audit](audit.txt) checks the conservative high endpoint including the entire window and one more multiplier. At 443# four full blocks fit and a fifth exceeds the limit. At 449#, even one full block exceeds the limit.

Each prime bound uses twelve [patterns](rows.tsv) derived from the first twelve [401# designs](../covers8/rows.tsv). The [selector](design.py) preserves the original residue through 401# except at one prime. The new primes above 401 all use the pattern's original alignment, called its anchor. This choice follows the [409# comparison](../lift9/README.md). To create fresh classes, we change one prime from the set {227, 229, 233, 239, 241, 251}. A cyclic assignment places every change on exactly two rows of each wheel. Each source row uses all six changes over the six wheels. The [last-residue scorer](../lift9/rank.cpp), adapted to each new primorial and multiplier interval, chooses the highest scoring non-anchor residue among all choices for this prime. This score is a design heuristic computed before the sieve.

Every pattern defines a window of width 15,200. Its lower edge is mA + B, with A the full primorial and B the least nonnegative solution of B ≡ −r modulo each wheel prime for the chosen residue r. All 72 patterns are separated by over one million positions modulo 409#, including reflections. The [audit](audit.txt) also checks earlier classes from 359# through 409# by projection. For 419#, 421#, 431#, 433# and 439#, we took m from 1 through 262,144. For 443# we used 1 through 65,536. Continuing on the first five wheels should start at 262,145. These pilot windows are separate from subsequent searches.

### Transferring the thresholds

At depths 16,384, 32,768, 65,536 and 196,607, the [401# retuning](../boost9/README.md) gives limits 633, 587, 547 and 488 at a reference count of 1,050 surviving offsets. The [original limits](../adapt401/README.md) are 629, 584, 544 and 490. For wheel P#, let c count the surviving offsets after the wheel. Let v be the product of (1 − 1/p) for primes 401 < p ≤ P. At each stage let s be the corresponding product for P < p ≤ the stage bound. Transfer each reference limit t to the nearest integer to

    t + (c − 1050v)s.

The retuned rule admits more survivors initially and tightens the final cutoff by two. Both rules stop a window as soon as a count exceeds its limit. Candidates are taken from the middle in alternating directions. A positive base-2 test among the first 56 pairs of survivors at the first depth stops that window. Deeper strikes consume a prefix position and save a screen. These filters can miss large gaps, and a positive base-2 test is only a probable-prime indication.

### Comparing the two rules

The [pilot](pilot.py) shuffles rows with a fixed seed and alternates which rule is timed first. Both policies use the [compact marking code](../compact9/README.md). We count the windows once. The [measurements](pilot.tsv) give process CPU seconds for each search, including setup. A separate diagnostic pass forces all deep counts on every entrant to the wider first gate. It reproduces all stage counts under both policies and scores their selections at the same depth. The sum of the estimated chances of exceeding [merit 42.540184521014](../target42/README.md) divided by the CPU time gives the modeled rate. The [model](../window7/rank.hpp) uses the logarithm near the midpoint of the multiplier interval. It treats prime events as independent on eligible positions, using measured sieve survivors inside the window and only the wheel outside. It cannot establish the rate of actual records.

In the [summary](summary.tsv), `added` counts selections exclusive to that rule. The last three percentage fields compare retuned yield per CPU second with the control and give the middle 95% of 6,000 paired bootstrap draws. We resampled the twelve source rows together across all wheels. These ranges measure sensitivity to the sampled rows. They do not capture systematic model errors or all sources of timing variation. The 443# runs also carry more setup cost per window. The design preserves source balance across wheels but does not hold every residue fixed, so the measured differences include pattern effects.

## Implementation and checks

The [compiler](compile.py) reuses the four-stage engine and substitutes a ten-word extension of the [569-bit prime screen](../wide8/README.md). The build selects its primorial via `GAP_WHEEL` and checks the input range before each scan. Eight lanes each accept an odd integer n with 1 < n < 2⁶²¹ in ten little-endian 64-bit words.

With R = 2⁶²⁴, a Montgomery integer x represents x/R modulo n. Since n is odd, 2^(1−n) ≡ 1 if and only if 2^(n−1) ≡ 1. The signed prefix h = floor((1−n)/2⁶¹²) lies between −512 and −1. The highest input word of the exponent is shifted right by 36 bits to recover h. We initialize x = 2^(624+h) and consume 36 more bits from that word and nine complete words. The same reduction as in the previous screen now uses twelve limbs of 52 bits each. A square uses 66 cross terms twice and 12 diagonal terms once. The extra bits per column cover the additional partial products. Since n < R/8, a step from x ≤ R/4 satisfies y < 2x²/R + n ≤ R/4. Starting at R/2, the only larger initial value, gives R/2 or R/4 exactly.

The [differential test](validate.cpp) compares every eight-lane mask to GMP modular exponentiation over 24,576 inputs. It covers all 512 signed prefixes, all 256 result masks, boundary values, primes, pseudoprimes and mixed lengths. The [results](validation.txt) include 5,420 positive tests. The independent build with `--gmp` uses both GMP exponentiation and the previous marking code.

The [verification script](verify.py) reconstructed windows and all four counts independently and checked the 56-pair early prefix. It tested all 87 distinct retained pairs with [GMP and independent interior checks](../verify/gapcheck.cpp). It then verified PARI certificates and compositeness witnesses for the 9 distinct [winners](winners.tsv) of the twelve wheel-policy combinations, including all results above merit 24. We repeated every winning block with both builds. All CPU-independent counters and emitted candidates agreed. A separate [calculation](probes.py) checked the full conditional record score and the four survivor counts for each winner. The maximum [relative score difference](probes.tsv) was below 6 × 10⁻¹³.

## Reproduction

Run from this directory with Python 3.12 and [cypari2](../verify/requirements.txt) to audit the design, reproduce the summary and replay the proofs.

```sh
python3 -B design.py | cmp - audit.txt
python3 -B summarize.py | cmp - summary.tsv
python3 -B verify.py | cmp - winners.tsv
```

For a full rerun use `bash reproduce.sh`. This requires GCC with C++17, GMP, the [AVX-512 extensions](../highengine/README.md) and the Python environment above. Outputs go under `build/`. The script compares the designs, outputs and counters. It allows new timings and small differences in model scores. For a single replay, the following commands run the first 419# row with its saved retuned cutoffs.

```sh
mkdir -p build
python3 -B compile.py -o build/search
GAP_WHEEL=419 build/search 15200 1 1 16 631 56 cascade 585 545 486
```
