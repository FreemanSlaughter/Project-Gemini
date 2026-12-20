# Can a short 409# pilot identify the most productive patterns?

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

20 December 2026

The original design score gave the highest modeled yield per CPU second on new multipliers. Its top quarter beat the mean of the full pool by **4.80%**. With a fixed cost per stage the advantage decreased to **1.71%**. The three rankings that used the pilot scans showed smaller gains. None includes the cost of obtaining the ranking.

The actual strongest result was **gap 11,040 at merit 27.930295** on row 57, multiplier 276,198. Only the ranking based on total modeled probability in the pilot retained it in the top quarter. Its [endpoint certificates](proofs/r57-276198.json) and [interior witnesses](proofs/r57-276198.tsv) establish consecutive primes. This result and the [other retained pairs](verified.txt) fell below both the overall record and earlier merits for their lengths.

| Predictor | Gain per measured CPU second | Gain with fixed stage costs | Best observed merit |
|---|---:|---:|---:|
| Original design score | +4.80% | +1.71% | 21.864662 |
| Pilot probability sum | +1.00% | +0.47% | 27.930295 |
| Pilot probability per CPU second | +2.25% | +0.75% | 26.035580 |
| Pilot probability per predicted second | +3.11% | +1.35% | 21.304935 |

All four rankings had weak positive rank correlations with the measured-time continuation score, ranging from 0.21 to 0.32. The probability model assumes independent primality at eligible positions. With far fewer than one record expected across the pool, we cannot infer actual record frequencies from this test. The original score remains a reasonable first choice when new pilot scans would cost extra.

## The test

The first sixteen 409# designs already had long continuations in the [main search](../accelerated10/README.md). We took all remaining 112 patterns from the [409# pilot](../opt409/README.md). We constructed [four rankings](plan.tsv) from the designs and the original seven blocks, then searched the next sixteen blocks for **every** pattern, m = 114,689 through 376,832. This added 29,360,128 windows. The designs share parents, so individual rows need not behave independently.

Each ranking selects its top 28 patterns, breaking ties in favor of the lower row number. A pattern may appear in multiple groups. The four rules use different information.

* **Original** uses the design score computed before scanning any multipliers.
* **Mass** uses the sum of the estimated chances of beating the overall record in the pilot’s selected windows.
* **Rate** divides that sum by the pilot’s reported CPU time.
* **Adjusted** divides it by a predicted cost based on counts and a separate [409# calibration](../opt409/README.md). The costs in microseconds are 0.4986 per initial window, 1.5730, 1.2655 and 3.0155 per entrant to the three deeper stages, and 226.1915 per selection.

The [continuation](search.py) uses the [combined acceleration](../fusion10/README.md), the transferred four limits and a prefix of 56 pairs. We shuffled the order with a fixed seed. For scoring, a second pass uses the original strike loop and the [conditional gap model](../window7/rank.hpp). We require exact agreement on the number of windows surviving each stage. We exclude the scoring pass and checks from timing.

The [summary](summary.tsv) compares the projected number of record hits per measured CPU second of each selected subset to that of the full pool on the **new blocks only**. The adjusted comparison substitutes the predicted cost in both numerator and baseline. The omission range recomputes the measured-time comparison after dropping one source family at a time, without reranking. The range measures sensitivity to the choice of families. The rank correlation is Spearman’s coefficient between the original ranking variable and modeled hits per measured CPU second on all 112 continuations.

## Verification

The [verifier](verify.py) checks all reported pairs against the residue patterns, multiplier ranges and prior starts. We retained the best merit for each rule and the full pool, all reported results of merit 24 or greater and any improved starts. The verifier recounts survivors at each of the four depths and checks the 112 initial positions for each retained pair. The certificates establish primality at the endpoints and compositeness at every interior position. The early stopping rules can miss records.

Use Python 3.12 with [cypari2](../verify/requirements.txt) from the prime-gaps directory.

```sh
python3 -B select10/plan.py | cmp - select10/plan.tsv
python3 -B select10/summary.py | cmp - select10/summary.tsv
python3 -B select10/verify.py | cmp - select10/verified.txt
```

For a full replay use GCC, GMP and an [AVX-512 host](../highengine/README.md). The pilot rankings use the archived CPU times. Rerun CPU times and the last digits of floating-point results can vary. The block comparison uses GMP for the Fermat screens and checks every output line and deterministic counter.

```sh
mkdir -p select10/build
python3 -B fusion10/compile.py -o select10/build/fused
python3 -B beyond10/compile.py --gmp -o select10/build/reference
python3 -B select10/search.py select10/build/fused select10/build/reference >select10/build/search.tsv
diff -r select10/build/logs select10/logs
cut -f1-12 select10/build/search.tsv >select10/build/replay.tsv
cut -f1-12 select10/search.tsv | cmp - select10/build/replay.tsv
python3 -B select10/verify.py --blocks select10/build/fused select10/build/reference | cmp - select10/verified.txt
```
