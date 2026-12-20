# Trading fixed primes to reach 409 and 419 with 569-bit screens

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

20 December 2026

We tested **20,971,520 disjoint windows** on 20 families of patterns. Replacing one fixed prime in 401# with 409 raised modeled hits above merit 42.540184521014 per measured CPU second by **4.31%** in the first comparison. A second swap to also include 419 gave the strongest actual gap in the first comparison. The strongest result across both samples was the [certified gap of 9,042](w55-31721648.json) at merit 22.949259279737. No retained gap improved an earlier listed start.

## Three matched searches

Each arm searched 5,242,880 windows. Replacing a prime means that the omitted prime varies with the multiplier and still participates in the initial sieve. Every step below has the same number of fixed prime factors.

| Fixed step | Selected | Base-2 tests | Mean CPU seconds | Modeled records per billion CPU seconds | Best certified merit |
|---|---:|---:|---:|---:|---:|
| 401# | 55,715 | 1,022,039 | 16.055 | 1.621 | [21.208413](w52-31561987.json) |
| 409#/q | 57,000 | 1,029,630 | 15.867 | 1.690 | [18.939905](w47-31619626.json) |
| 419#/(p q) | 57,296 | 1,055,911 | 16.050 | 1.644 | [22.418457](w18-31525755.json) |

The [one-swap result](summary.txt) combines a 3.09% higher sum of modeled record probabilities with a 1.17% decrease in CPU time. The rate gains for the two timing orders were 6.15% and 2.49%. The middle 95% of paired resamples ranged from +0.90% to +7.66%. The prime q omitted most often was 373, in 11 of the 20 families, followed by 401 in six. Including both 409 and 419 raised the modeled rate only 1.47% over the ordinary wheel, with a paired range of −0.90% to +3.88%.

An [exploratory comparison](policy.txt) asks whether to choose a different wheel in each family based on its model before sieving. This picked the control five times and the one-swap design 15 times. The resulting rate gain over 401# was 3.30%. Choosing the one-swap design for every family gave a higher rate in this sample.

The strongest pair in this comparison came from row 18 with step 419#/(373 × 397) and multiplier 31,525,755. Its [endpoint certificates](w18-31525755.json) and [8,835 interior witnesses](w18-31525755.tsv) establish **gap 8,836 at merit 22.418457218576**. The previous merit for this length was 29.631876888338. At the lower prime the least winning even gap was 16,768.

## Testing the single swap again

We repeated the 401# and 409#/q comparison on the same 20 parents at **31,719,425 through 31,850,496**. Each row contributed eight fresh blocks. The [second sample](repeat-scans.tsv) therefore covered 5,242,880 additional windows. The prime choices and all four cutoffs stayed fixed. We alternated which arm went first, then reversed the order within each pair for the second pass.

The [replication](repeat-summary.txt) gave the single swap a 4.53% higher sum of modeled record probabilities and 3.49% higher CPU cost. Its estimated increase per CPU second was **1.00%**, with paired resamples from −3.07% to +5.01%. The model favored it on 16 of 20 families by probability sum. Pooling the two samples gives 1.673 versus 1.621 modeled hits per billion CPU seconds, a **3.18% gain** from exchanging a prime. The second sample leaves substantial uncertainty about the gain per unit of time. All timing comparisons are with 401# on these same families. They do not establish superiority over a full 409# search.

This second comparison found our strongest result on the ordinary 401# wheel, row 55 and multiplier 31,721,648. The [certificates](w55-31721648.json) and [interior witnesses](w55-31721648.tsv) establish **gap 9,042 at merit 22.949259279737**. Its listed merit was 31.145220651516. It needed at least 16,762 for an overall win. The strongest [one-swap result](w5-31772162.json) was gap 8,346 at merit 21.177722294008. The two searches combined selected 226,766 windows, stopped 225,017 early and performed 4,151,755 base-2 tests while skipping 1,200,561 known composites.

## Why swap a prime?

The full [409# pilot](../lift9/README.md) could fit seven blocks per pattern under a 569-bit input ceiling. Here the step is 419# divided by two primes. Every pattern admits the chosen interval of 16 blocks at multipliers **31,457,281 through 31,719,424**, with room for many more blocks. This is the first comparison interval. The logarithms of the starting numbers differ slightly across designs. Every score uses its own scale.

The [selector](design.py) starts with the 20 [401# patterns](../covers8/rows.tsv). First pick a new residue for 293, maximizing a wheel model on the original 401# step and excluding earlier patterns and near reflections. Keep the same choice in all three arms. Extend the original anchor residues to 409 and 419, then compare these rules.

* **401** uses the ordinary 401# step. It omits 409 and 419.
* **409** replaces one fixed prime q in {373, 379, 383, 389, 397, 401} with 409. The step is 409#/q.
* **419** keeps this q variable and replaces one more distinct fixed prime p from that set with 419. The step is 419#/(p q).

For each replacement, compare every available choice using the estimated chance of a record at the new step, retaining the best. This is a greedy search. The two-swap arm inherits the first swap. For a proposed wheel with fixed primes F and log scale L, give each permitted position independent probability product(q/(q−1) for q in F) / L of being prime. We estimate the early-stop prefix length in wheel positions by dividing 56 by the survival factor to 16,384 and rounding. The model sums over possible nearest left primes with sufficient empty distance on the right, including a left tail where all positions out to the target distance are composite. The target length is one plus the floor of 42.540184521013998 × L.

The [patterns](patterns.txt) begin with the count of open offsets, the smaller omitted prime and the larger omitted prime, followed by residues for all primes from 2 through 419. The two omitted entries are placeholders. For each fixed prime q and residue r, we impose B ≡ −r modulo q. Each window starts at B + mA, with A the product of the fixed primes, 0 ≤ B < A, and length 15,200. The arms for each parent share the same m values. Their numerical windows are disjoint because the ratio between steps exceeds the spread of these multipliers. Across different parents we check separation exceeding one million positions modulo 359#, including reflections. The [audit](audit.txt) also checks the input bound, recounts offsets with gcd and excludes older large-wheel projections. The [cross-check](separate.py) tests the concurrent designs.

## Sieve and timing

The [builder](build.py) extends the [accelerated four-stage sieve](../compact9/README.md) to use the two omitted primes in the ordinary initial sieve through 16,384. Their strike positions therefore vary with the multiplier. They count toward the interior sieve depth, while only fixed primes determine the modeled strike pattern outside the window. The [verification build](build.py) uses ordinary deep marking and GMP modular exponentiation.

We transfer the [retuned 401# limits](../boost9/limits.tsv) from the 1,050-offset reference. At depths 16,384, 32,768, 65,536 and 196,607 the corresponding limits t are 633, 587, 547 and 488. For a pattern with n open offsets, let v be the product of (1 − 1/q) over primes through the stage depth outside the fixed wheel. Let v₀ be the corresponding value for 401#. Use round(t + nv − 1050v₀). The [rows](rows.tsv) list the actual limits. As in earlier runs, stop a window on a positive base-2 screen among the first 56 survivor pairs defined by the initial sieve. Deep strikes still occupy slots in that prefix. Early stopping, count cutoffs and possible pseudoprimes can discard gaps.

We [shuffled the 20 parents](scan.py), cycled the six arm orders and reversed the order for a second timing pass. The [raw data](scans.tsv) require deterministic outputs and counters to agree in both passes. A third pass uses the [positional model](../window7/rank.hpp) with actual strike locations and the early-stop prefix for each selected window. It reproduces the stage counts. Scoring adds no new windows and its timing is excluded. Each reported rate is the sum of these modeled probabilities divided by total CPU seconds averaged over the two passes. It includes per-run setup. The [summary](summary.txt) reports sensitivity by timing order and the middle 95% of 10,000 paired resamples of the 20 parents. Resampling does not account for model errors, parent selection or systematic timing differences. The model assumes independent prime occurrences at eligible positions. The runs cannot measure the actual frequency of overall records.

## Verification and reproduction

The retained hits from the [first comparison](hits.tsv) and [replication](repeat-hits.tsv) include the strongest gap per row and every reported merit of at least 24. Separate verification tables for the [first comparison](verified.tsv) and [replication](repeat-verified.tsv) give their merit, previous listed merit for that length, least winning even gap, four actual survivor counts, and how many additional positions survived the initial sieve if both omitted primes were ignored. The [checker](verify.py) recovers each origin independently, repeats every sieve by direct modular division, verifies the base-2 prefix and compares scores on the retained blocks. The [control](control.txt) compares one block from each ordinary 401# row with the existing unchanged accelerated search. Both builds gave identical candidates and deterministic counters.

With Python 3.12 and [cypari2](../verify/requirements.txt), run these commands in this directory to check the saved summaries and certificates.

```sh
python3 -B design.py | cmp - audit.txt
python3 -B summary.py | cmp - summary.txt
python3 -B verify.py | cmp - verified.tsv
python3 -B verify.py --repeat | cmp - repeat-verified.tsv
python3 -B summary.py --repeat | cmp - repeat-summary.txt
python3 -B policy.py | cmp - policy.txt
python3 -B separate.py ../accelerated10 ../fresh401 ../opt409 ../beyond10 ../high10
```

To regenerate the designs and scans, run `bash reproduce.sh` with GCC, GMP and the [AVX-512 features](../highengine/README.md) of the staged search. The script writes to `build/`, compares every deterministic candidate and counter and allows small numerical differences in the probability sums. It rechecks all retained pairs with GMP, 16 strong bases per endpoint and interior compositeness witnesses. For the leaders it compares complete blocks against the GMP build. New timings vary with processor and load. The summary uses the archived timings.
