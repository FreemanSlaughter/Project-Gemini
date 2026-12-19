# Ranking 359# windows by the positions of sieve survivors

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

The [early-stop search](../filter5/README.md) selects windows by the number of remaining candidates. The same count can hide differences in where a long gap could start or end. This pilot uses the distances of the surviving positions from the center as a second selection criterion.

## Results

We replayed 2,097,152 windows across cover rows 1–4, each at multipliers 3,000,262,144 through 3,000,786,431 inclusive. None exceeded the overall merit target. **The highest modeled rate was 1.068 × 10⁻⁹ improvements per CPU second** with cutoff 641, minimum position score 2.05 and prefix 48. This is 8.03% above the cutoff-635 baseline in the same build. Only four rows and two timing orders were measured on a shared machine. The two aggregate times for the baseline differed by 7%, so a stable speed advantage has yet to be established.

| Count cutoff | Minimum rank | Prefix per side | Selected | Base-2 tests | CPU seconds | Modeled hits > 42.5401845 per CPU s | Best observed merit |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 635 | Off | 32 | 16,072 | 343,397 | 4.626 | 9.883 × 10⁻¹⁰ | 21.9728 |
| 638 | Off | 32 | 27,684 | 591,578 | 6.842 | 1.027 × 10⁻⁹ | 21.9728 |
| 641 | 2.05 | 32 | 25,781 | 553,647 | 6.553 | 1.038 × 10⁻⁹ | 21.9728 |
| 641 | 2.05 | 48 | 25,781 | 536,518 | 6.358 | 1.068 × 10⁻⁹ | 19.8994 |

[holdout.tsv](holdout.tsv) reports two executions of each search per row, reversing the order on the second execution and alternating which order runs first across rows. [summary.tsv](summary.tsv) counts each window once per configuration, averages the measured process CPU seconds, and divides conditional expected hit counts by those times. The independent model calculations are excluded from these timings. Moving from 32 to 48 prefix pairs dropped 0.21% of the modeled target probability among the selected windows but also missed the best actual merit of the replay. No new search coverage or record is claimed here.

At a fixed selection budget, [matched.tsv](matched.tsv) isolates the value of ranking. For each of the four rows, take as many windows as cutoff 635 would choose, from the larger pool with count at most 641. Sorting by position score replaces 3,341 of 16,072 windows. At prefix 32 the summed conditional estimates increase **2.70%** above merit 42.540184521013998, **8.28%** above 30.188030432268305, and **10.09%** above 24. Against cutoff 638 with 27,684 selections the increases are 2.27%, 6.27%, and 7.61%. These are retrospective comparisons at fixed counts. The timed scanner instead uses one threshold fixed before the test.

## How the ranking works

We use the [15,200-position 359# covers](../bigger5/README.md) with an additional sieve through 16,384. Let L be the log of the window start at the midpoint of the run and let g = floor(42.540184521013998 × L) + 1. For this pilot g is 15,183. Assume each unstruck interior position is independently prime with probability p = 1 / (L × ∏(1 − 1/q)), where q ranges over primes through 16,384. For exterior positions use the analogous probability u with q through 359. This is a heuristic about the prime distribution.

Let F = 1 − p, and c be the total number of interior survivors. The left side includes distances 1 through 7,600 and the right side includes 0 through 7,599. For a survivor at distance d, let w(d) = (1 − u) raised to the number of possible **exterior** positions on the opposite side at distances strictly less than g − d. These weights depend on the chosen cover and L, so they can be computed once per run.

* If both sides are empty inside the window, their nearest exterior primes are far enough apart. This contributes F^c.
* If one side's nearest interior prime is the survivor with zero-based index j counting outward and the opposite side has b interior survivors, the case with all b composite contributes p × F^(j+b) × w(d).
* The ranker omits successful pairs with two interior endpoints near opposite edges. It also ignores the loss from early stopping. The slower [conditional evaluator](../filter5/profile.hpp) includes both effects in all reported score and rate columns.

To sum the second contribution, start each side at S = 0 and process each survivor in order from the center outward, setting S = (S + p × w(d)) / F. The score is 10^13 × F^c × (1 + S_left + S_right). [rank.hpp](rank.hpp) precomputes the two affine transforms for each possible byte of strikes at each group of eight offsets. The common path skips the ranking loop when the count exceeds the coarse cutoff. The implementation requires even window length N with N/2 ≤ g ≤ N. The calibration applies only near the tested multiplier range.

## Calibration and checks

[training.tsv](training.tsv) uses row 1 and multipliers 3,000,000,000 through 3,000,262,143. The rank differed from the slower prefix-32 conditional estimate above 42.540184521013998 by at most 0.730% relative across 14,878 windows with count at most 647. At equal selection counts nearly all of the modeled gains came by cutoff 641. With a working cost estimate of 0.64 μs per window plus 178 μs per selected window the best threshold on the tested grid at cutoff 641 was 2.05. Thresholds are in units of 10⁻¹³.

[check.py](check.py) reconstructs the Chinese remainder classes, independently sieves entire columns of multipliers using Python and sums the two terms directly. On the first 16,384 multipliers of each evaluation row, all 1,450 scores through cutoff 641 agreed within 4.55 × 10⁻⁷ relative error and all selection decisions matched. The 839 selected windows gave identical emitted candidates and summary logs after stripping CPU times for the vectorized and GMP base-2 screens at both prefixes. See [check.txt](check.txt). Screened results use probable-prime tests.

## Reproduction

Use Python 3.11+, GCC with C++17, GMP development headers and the x86-64 AVX-512 features used by [highengine](../highengine/README.md). The benchmark used GCC 14.2 on a shared AMD EPYC 9V74. Run these commands here. The final command repeats the timings and replaces the three tables training.tsv, holdout.tsv and summary.tsv. Omit `--measure` to rebuild only summary.tsv from the saved timing log.

```sh
python3 -B build.py -o search
python3 -B build.py --model -o model
python3 -B build.py --gmp -o reference
python3 -B check.py
python3 -B matched.py
python3 -B evaluate.py --measure
```

To replay one block with the positional filter, run the following command here. Its arguments specify the window length, one-based cover row, starting multiplier, block count, coarse count cutoff, prefix pairs and minimum rank. Each block contains 16,384 windows. Setting the minimum rank to zero selects by count alone.

```sh
(cd ../bigger5 && ../weight6/search 15200 1 3000262144 1 641 48 2.05)
```
