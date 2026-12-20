# Screening 367# windows in stages

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

The staged sieve increased **modeled hits above merit 42.540184521014 per measured CPU second by 6.31%** relative to the original selection rule. It reduced base-2 screens by 25.99%, while choosing windows with 5.71% more total modeled record probability. Aggregate gains were 6.56% and 6.05% in the two timing orders. All methods found the same best gap of 7,392 at merit 20.669538345015. No record was found.

We replayed 1,572,864 windows on [367# patterns](../larger7/README.md) 1–6 at multipliers 16,777,217 through 17,039,360. All were part of [expansion group h](../expansion/README.md), so this pilot adds no new coverage. Each method ran twice on identical intervals. This small shared-host comparison cannot establish a stable performance advantage or validate probabilities of extreme gaps.

| Method | Shortlisted | Selected | Base-2 screens | Mean CPU seconds | Modeled hits per CPU second |
|---|---:|---:|---:|---:|---:|
| Coarse count | 21,480 | 21,480 | 362,749 | 4.324 | 1.385 × 10⁻⁹ |
| Sliding probability | 36,560 | 17,070 | 279,976 | 4.722 | 1.336 × 10⁻⁹ |
| Staged counts | 69,506 | 16,258 | 268,482 | 4.300 | 1.472 × 10⁻⁹ |

[The aggregate results](summary.tsv) show 38,047 of the 69,506 staged candidates passed the second count and 23,278 passed the third. This removed 66.51% of the initial shortlist before the expensive last sieve. Of the 16,258 final selections, 6,711 had too many survivors for the original rule. Column replaced counts these additions to the original set. The cascade missed the best original gap on row 1, but found a gap of 7,366 at merit 20.596961 on row 3, where the original rule reached only 17.297485.

The [highest held-out result](proof.txt) came on row 6 at multiplier 17,008,405, with offsets 4,187 and 11,579. [PARI certificates](winner.json) and [7,391 interior witnesses](winner.tsv) establish that the endpoints are consecutive primes. The [independent checks](check.txt) reconstructed all four counts and the sliding score on 40 sample windows, with maximum relative score disagreement below 5 × 10⁻¹⁵. Vector and GMP replays agreed on emitted candidates and screen counts for 1,674 selections across three blocks and three methods.

## How the cascade works

The [expansion search](../expansion/README.md) uses an initial sieve through 16,384. On row 16, it would test a window with at most 569 survivors. It applies a [second sieve](../cheap6/README.md) only to the central 600 odd positions for skipping known composites. This is the baseline.

The cascade admits more windows to an inexpensive first stage. It then counts survivors across all 6,900 odd positions at increasing prime bounds, stopping as soon as the count exceeds the current limit. Each stage keeps the exact strikes of all earlier stages. A window that reaches screening can reuse every one of these strikes to skip known composites.

| Upper bound on sieve primes | 16,384 | 32,768 | 65,536 | 196,607 |
|---|---:|---:|---:|---:|
| Maximum survivors on row 16 | 576 | 534 | 497 | 450 |
| Actual counts at multiplier 8,769,930 | 568 | 519 | 479 | 427 |

[The builder](compile.py) splits the existing AVX-512 prime groups at these bounds. [The counter](stages.hpp) gathers the new strike bits at possible positions and intersects their complement with the original survivor masks. It counts a position once regardless of the number of divisors. The initial 16,384 sieve defines the early-stop prefix of 56 pairs in all three methods, including strikes that skip base-2 tests.

For another row with original cutoff c, use c + 7 at the first stage. At each deeper bound multiply the corresponding cutoff from row 16 by c/569 and round to the nearest integer. This rule transfers the calibration between similar 367# patterns.

We also retuned the [sliding probability method](../window7/README.md) at the same final depth of 196,607. It admits windows with at most c + 3 coarse survivors, completes all deep strikes immediately, and requires a modeled chance of at least 2.16 × 10⁻¹³ to screen. Its score accounts for each possible endpoint inside the window and both endpoints outside, with the prefix enforced. It assumes independent prime events at unstruck sites. Inside the window it uses the full sieve bound, outside only 367#. The target length uses the log of the midpoint of each run, with strict merit above 42.540184521014. These small probabilities describe the model only.

## Choosing and checking thresholds

[Training](train.tsv) covered row 16 at multipliers 8,507,786 through 9,032,073. This deliberately includes the known merit 34.305851 hit. Both new gates recovered it. [The measurements](costs.txt) vary the number of stages reached by forcing either acceptance or rejection. Differences in CPU time across 47,382 shortlisted windows suggest incremental costs of 2.4, 4.3 and 12.4 μs per window entering the respective stages, or 20 μs for the full sliding score. Allow 255,659 μs for the initial scan and approximately 126 μs per selected window for screening. The latter is a working estimate, about 10 μs below the per-selection cost including a central second sieve in the baseline.

[Optimization](optimization.txt) divides modeled record probability sums by modeled CPU time. The count grid covers all integer combinations in 569–581, 526–544, 488–506 and 441–456 respectively. At each first cutoff, the sliding method optimizes over all observed probability thresholds. We rounded its winning threshold to 0.01 in units of 10⁻¹³. The initial model assumptions can affect the chosen point. The [held-out timings](pilot.tsv) use measured process CPU seconds and exclude the separate common scoring run. Each of six rows has a distinct ordering of the three methods, followed by the reverse. Counts and modeled probabilities include each window once per method.

[Retrospective checks](retention.tsv) use the actual log of each archived window start. Of the twelve earlier 367# hits above 24, the cascade admitted eight and the sliding method nine. All three above 28 passed both. The prior count cutoff selected these examples, so this comparison cannot estimate the gains on previously discarded windows.

## Reproduction

Run from this directory on a host meeting the [engine requirements](../highengine/README.md). The grid optimizer uses NumPy. Proof replay uses [cypari2](../verify/requirements.txt). To recompute the archived summaries, check the known hits and verify the held-out winner, run

```sh
python3 -B summarize.py | cmp - summary.tsv
python3 -B retention.py | cmp - retention.tsv
python3 -B prove.py | cmp - proof.txt
```

To rebuild the two screens and rerun the calculation, use a working copy. Search times will differ. The final two commands replace the winner proofs.

```sh
python3 -B compile.py -o search
python3 -B compile.py --gmp -o reference
python3 -B check.py
python3 -B optimize.py > optimization.txt
python3 -B pilot.py --train > train.tsv
python3 -B pilot.py > pilot.tsv
python3 -B summarize.py > summary.tsv
make -C ../verify
python3 -B prove.py --generate
```

The following example replays the cascade calibration. Arguments give width, cover row, first multiplier, blocks of 16,384, initial cutoff, prefix pairs, method and three deeper limits. Use base with three zeros for the central sieve, slide with two zeros and a score threshold for sliding selection, or dump with three zeros to print counts and scores for every shortlisted window.

```sh
(cd ../expansion && ../rank8/search 13800 16 8507786 32 576 56 cascade 534 497 450)
```

## Larger primorials

The [builder](compile.py) now accepts `--wheel` with any prime bound from 367 to 409. The default is still 367. Use even window lengths from 4,000 to 32,768 that fit the model’s target gap, with 56 initial pairs. A build above 367# uses the [569-bit screen](../wide8/README.md). For example, from the parent directory, run the first two new blocks of the first 401# row with the [pooled limits](../adapt401/README.md).

```sh
python3 -B rank8/compile.py --wheel 401 -o rank8/search401
(cd covers8 && ../rank8/search401 15200 1 33554433 2 630 56 cascade 585 545 491)
```

The optional `--prefix-counts` switch adds the number of prefix survivors left after the last sieve to each line from dump mode. Earlier strikes still consume a prefix slot. All staged modes depend on the same initial sieve, so a replay with GMP changes the arithmetic used for candidate tests while preserving selection.
