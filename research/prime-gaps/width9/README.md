# Holding the 367# midpoint fixed while changing the sieve width

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

20 December 2026

**The original width of 13,800 led this trial.** We kept it for 56 new [production rows](../staged9/rows.tsv). For a separate test of the strongest alternative, we selected [12 other patterns](rows.tsv) at width 14,400. Their search covers 423,100,416 windows at multipliers 1 through 35,258,368.

## Matched test

We used rows 1 through 8 of the earlier [staged sieve](../cascade/README.md), starting at multiplier 24,641,537 for 12 blocks of 16,384 per row. Each width used the same 1,572,864 centers. For width n we added (n − 13,800)/2 to every excluded residue modulo its prime. The [test](align.py) checks the exact origin shift using the Chinese remainder theorem. These centers are within the earlier run.

| Width | Selected | Base-2 tests | Modeled records per billion CPU seconds |
|---:|---:|---:|---:|
| 12,000 | 16,646 | 277,272 | 1.648 |
| 13,200 | 16,123 | 266,968 | 1.646 |
| 13,800 | 15,906 | 265,807 | 1.709 |
| 14,400 | 15,790 | 265,341 | 1.680 |

Let c and c′ count the offsets that survive the wheel before and after changing width. At each stage, let v be the product of 1 − 1/q over primes q above 367 through that stage. We transferred each original cutoff t to the nearest integer to

    c′v − 0.5 + (t + 0.5 − cv) √(c′/c).

This approximation preserves the standardized distance from the mean under a binomial model. The coarse comparison cutoff in rows.tsv uses the same transformation. Every rule used a prefix of 56 pairs.

The [raw timings](bench.tsv) rotate the order and then reverse it on each row. The [summary](summary.tsv) divides the sum of [conditional probabilities](../window7/README.md) by mean CPU seconds for the two passes. The low and high rates omit one row at a time. The leading widths were close. Timing and probability model errors could change the order. The strongest probable gap in this test was 6,408 at merit 17.899466, at width 14,400.

## Reproduce

Use Python 3, GMP, GCC and a machine supporting the [vectorized sieve](../highengine/README.md). From this directory on a working copy, run the following commands. The selection uses the saved timings to fix the alternative width. It reads the old 768-row pool, removes overlaps including the new 409# projections and writes the [cover](cover/custom.14400.367).

```sh
python3 -B summarize.py | cmp - summary.tsv
python3 -B align.py .. > fresh.tsv
cut -f1-16 bench.tsv > expected.tsv
cut -f1-16 fresh.tsv | cmp - expected.tsv
bash ../larger7/reproduce.sh ..
python3 -B choose.py .. ../larger7/build/replay/build | cmp - rows.tsv
```
