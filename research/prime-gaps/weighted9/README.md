# Weighting the interior of 367# windows

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

**Keep the existing staged sieve for now.** Giving more weight to surviving positions near the midpoint increased the modeled chance of exceeding the overall merit record by 4.71% across the same 3,670,016 windows. It used 6.03% more CPU time. The estimated rate of record hits per measured CPU second fell 1.24%, a difference small enough to be explained by timing variation. Both methods produced the same strongest result, a [certified gap of 6,918](proof.tsv) at merit 19.344245089060. The [listed merit](../records/merits.txt) for this length is 28.7551.

## Why give the center more weight?

A record at these sizes has to extend past at least one boundary of the 13,800-integer window. If its endpoints straddle the midpoint, a potential prime near the midpoint is likely to interrupt the gap. One close to the edge could lie outside it. The [four-stage sieve](../rank8/README.md) treats every remaining position equally. We give a small discount to potential primes closer to the edges while continuing to count them.

For an offset x from 0 through 13,799, write R(x) = |2x + 1 − N|, N = 13,800. Let R̄ be the mean of R among the positions still allowed after excluding primes through 367. For the current survivors S, replace the ordinary count by

    score(S) = |S| − γ × (sum of R(x) over S − |S| × R̄) / N.

A set with average radius R̄ retains its ordinary score. Discounting the edge also raises the weight of the center. We leave the initial sieve through 16,384 unchanged and apply this score after each deeper sieve. To extend the integer decision rule to noninteger scores, allow a score up to the original count limit plus a half, with a possible adjustment to each limit. At γ = 0 and zero adjustments this agrees exactly with the ordinary count. The [vector counter](weighted.hpp) adds the radii of unstruck offsets in the same pass that counts the survivors. It implements the comparison with integer products.

## Training

Use [cascade](../cascade/README.md) rows 1–4 with multipliers 10,000,001 through 10,262,144 inclusive, a total of 1,048,576 windows. We computed the three deeper counts and radii for all 44,650 windows accepted by the first limit. The [conditional model](../window7/rank.hpp) scores the chance of beating merit 42.540184521014 from the actual allowed offsets, assuming independent primes, a fixed 56-pair prefix and the logarithm at the middle multiplier of each row sample. Its scores include the chance of extending past either edge. This model uses the actual offset pattern irrespective of weighting.

The [training grid](training.tsv) considers γ from 0 to 1 by tenths and integer adjustments from −2 to 2 at each of the three deeper cutoffs. The first row for each γ keeps the original limits, and the second reports its most favorable adjustments. The column gamma10 gives 10γ. To rank all 1,375 designs we used the earlier [stage-cost calibration](../rank8/costs.txt). For W initial windows, u, v, w survivors of the first three stages and t final selections, the estimated cost in microseconds is

    255659 × W / 524288 + 2.4u + 4.3v + 12.4w + 126t.

This estimate assumes free weight accumulation. It favored γ = 0.4 and adjustments (0, +1, 0) at 32,768, 65,536 and 196,607. The predicted improvement in modeled record hits per CPU second was only 1.10%. We froze these settings before measuring timing on the other rows.

## Held-out comparison

We replayed cascade rows 5–18 at multipliers 16,777,217 through 17,039,360 (16 blocks per row), a total of 3,670,016 windows already covered by the original search. The [timing log](pilot.tsv) contains four paired trials per row. With A for the ordinary sieve and B for the weighted sieve, the timing order was ABBA BAAB on odd rows, BAAB ABBA on even rows. Both ran actual base-2 screens and searched beyond the window as needed. The counters and results agreed across every repeat of the same method. Timing includes setup and excludes the independent model evaluation. We count each window once per policy and take arithmetic means of CPU times over the four trials.

| Quantity | Original cascade | Weighted cascade |
|---|---:|---:|
| Passing 16,384 | 159,325 | 159,325 |
| Passing 32,768 | 88,105 | 88,005 |
| Passing 65,536 | 54,439 | 59,430 |
| Passing 196,607 | 37,580 | 39,550 |
| Base-2 screens | 623,227 | 654,724 |
| Completed searches | 156 | 175 |
| Probability sum above record | 1.4114 × 10⁻⁸ | 1.4779 × 10⁻⁸ |
| Mean CPU seconds | 8.275 | 8.774 |
| Modeled hits per CPU second | 1.706 × 10⁻⁹ | 1.684 × 10⁻⁹ |

Of the original selections, 2,969 dropped out, and 4,939 different windows entered. The weighted method found a higher maximum on rows 7, 11 and 18, while the original won on row 8. The maxima on the other ten rows were identical. At the observed probability sums, weighting could afford at most 0.390 extra CPU seconds across the 14 rows to break even. The measured increase was 0.499 seconds.

The [summary](summary.tsv) reports ratios of aggregate modeled rate from 0.977 to 1.010 across the four passes. Under 50,000 paired resamples of the 14 rows with replacement, the middle 95% of the ratios was 0.967–1.009. Each resampled unit contains all four timings of both methods on one row. This is a sensitivity check for row-to-row variation on a shared machine. It does not cover systematic differences in performance or uncertainty about actual prime occurrences.

### Separating the weights from the extra survivor

The [four controls](controls.tsv) use the same held-out windows with the training cost formula. Relaxing only the 65,536 limit by one changed modeled rate by −0.03%. Weighting alone changed it by +0.85%, and combining both changes by +0.79%. The latter gain in the simplified cost model vanished when we timed both complete programs. The controls with only one change were scored without running their base-2 screens.

## Checks and limitations

- The [independent check](checks.tsv) reconstructed all four counts and the three weighted sums by ordinary modular division on 39 sampled windows. The original probability sum per window and the independently recomputed score agreed to within 10⁻¹⁰ relative error. The vector implementation and an independent GMP base-2 screen agreed on the output pairs, test counts and early stops in three blocks with 541 weighted selections.
- [Endpoint certificates](winner.json) and [6,917 interior witnesses](winner.tsv) establish consecutiveness for row 15, multiplier 16,974,687. The offsets are 4,193 and 11,111. This is the strongest pair in the held-out timing comparison.
- The [retention replay](retention.tsv) covers all 84 certified results from the 13,800-wide 367# rows in [expansion](../expansion/README.md), [frontier](../frontier/README.md) and [cascade](../cascade/README.md). For earlier rows without a staged search, we applied the same [transfer rule](../rank8/README.md) to the original coarse cutoff. The original cascade accepts 53 of these windows and the weighted version accepts 54. Among the 44 results above merit 24, the counts are 28 and 29. The column max65 is the original limit. The weighted version adds one.
- We [replayed three blocks](historical.tsv) and matched the decimal endpoints. Both methods recovered the earlier 12,246 gap at merit 34.305851 and 11,310 at 31.645740. The sole additional recovery was the [8,964 gap](../expansion/proofs/h1-5364389.json) on h1 at merit 25.146308. Its count of 533 exceeded the 32,768-stage limit of 531. Its weighted score was 531.49823, only 0.00177 below the adjusted decision boundary of 531.5. This illustrates how a small change in the weights could change this result.

These tests add no new search coverage. A sample selected by one of the earlier rules is biased towards that rule. Neither the short timing experiment nor the hypothetical reclassification of older hits establishes the true probability of finding a record.

## Reproduction

From this directory, the following commands use Python 3.12 and NumPy. The proof replay also needs [cypari2](../verify/requirements.txt).

```sh
python3 -B summarize.py | cmp - summary.tsv
python3 -B review.py retention | cmp - retention.tsv
python3 -B review.py proof | cmp - proof.tsv
```

Run `bash reproduce.sh` for the full replay, including training, the matched timing comparison, the program checks and the cost controls. It requires GCC with C++17, GMP and the [AVX-512 extensions](../highengine/README.md). The [builder](build.py) extends the shared staged search. Floating-point results can vary across builds. The script excludes timing from exact comparisons. To replace the saved proof using the frozen pilot table and rebuilt executables, first run `make -C ../verify` and then `python3 -B review.py --generate proof`.
