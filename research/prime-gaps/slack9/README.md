# Recovering missed 379# windows at the third sieve

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

One of the [older 379# gaps](../frontier/results.tsv) exposed a specific failure of the [four-count rule](../transfer379/README.md). The gap of 10,842 at multiplier 68,621,518 had 526 survivors at depth 65,536. The third limit was 518. At depth 196,607 it would have had 464 survivors and passed the final limit of 469.

We tested two ways to recover cases like this on 379# rows 1–8. **Both recovered the same 10,842 gap, but neither clearly improved the modeled record rate per measured CPU second.** The calibration case motivated the change and is excluded from the following comparison.

- **Cascade** uses the [four limits](../transfer379/limits.tsv) without modification.
- **Loose** increases the third limit by eight. The other limits stay fixed.
- **Rescue** takes the additional windows from Loose only if their [positional model](../window7/rank.hpp) estimates at least 2.5 × 10⁻¹³ probability of exceeding merit 42.540184521014. This threshold comes from the earlier 379# study. Only windows failing the original third count require the extra calculation.

We replayed 16 consecutive blocks per row starting at multiplier 67,108,865, totaling 2,097,152 distinct windows within the previous 379# search. Two runs in opposite orders measure timing variability. We checked that each logged stage count and each emitted multiplier agreed with the decisions made on separately dumped survivor counts. These trials add no fresh coverage.

| Method | Selected | Screens | Mean CPU seconds | Modeled record hits per billion CPU seconds |
|---|---:|---:|---:|---:|
| Cascade | 19,936 | 346,396 | 5.448 | 1.505 |
| Loose | 23,294 | 403,117 | 6.148 | 1.503 |
| Rescue | 22,671 | 392,252 | 6.042 | 1.505 |

Loose added 3,358 windows and 12.73% in modeled probability, with 16.37% more screens. Rescue added 2,735 and 10.97% in modeled probability with 13.24% more screens. Their modeled rates per CPU second differed from Cascade by −0.11% and +0.06%, respectively. For both, the sign depends on the timing order. We retained the original limits for production. All three reached the same highest merit of 19.106795 on the comparison sample, a probable-prime gap of 7,086. These tiny samples cannot establish record frequencies.

[Raw timings](paired.tsv) include the separate single-block check of the [certified 10,842 gap](../frontier/proofs/c8-68621518.json) at the start. [Aggregates](summary.tsv) use only the separate 16-block samples. From this directory, use Python 3 to check the summary. Repeating the measurements requires GCC, GMP and the [vector instruction set](../highengine/README.md).

```sh
python3 -B summary.py | cmp - summary.tsv
python3 -B paired.py > replay.tsv
cut -f1-16 replay.tsv > values.tsv
cut -f1-16 paired.tsv | cmp - values.tsv
```
