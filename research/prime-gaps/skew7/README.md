# Ranking 359# residues by the effect of one extra prime candidate

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

**Group j uses rows 5–8 of the [13,400-position cover](cover/custom.13400.359).** The cutoffs are 549, 550, 549 and 551 after sieving through 16,384. Each run stops on a positive base-2 screen within the first 56 pairs. The [packed sieve](../cheap6/README.md) uses bound 196,607 and radius 600.

The design study found little benefit from shifting the wheel origin away from the midpoint. In the [alignment controls](controls.tsv), the modeled improvement ranged from 0.011% to 0.139% on these four rows. Such small changes are well within the uncertainty of the model. The experiment supplies fresh classes with estimated rates close to the [earlier 359# design](../shape6/README.md).

## Why the residues matter

Consider a gap of at least g crossing between offsets −1 and 0. Model every position coprime to 359# as independently prime with probability p. Put f = 1 − p. For an eligible left endpoint i between 1 − g and −1, let u(i) count eligible positions in the open interval (i, i + g). The chance of a qualifying gap with left endpoint i is p × f^u(i). Summing over i and adding the probability of no prime in [1 − g, −1] gives the modeled gap probability.

How much would making one more offset j eligible hurt?

* For a blocked offset j ≥ 0, only left endpoints with i + g > j contribute to the loss. Take the sum of their probabilities and multiply by p.
* For a blocked offset j < 0, reflect the argument. Sum over eligible right endpoints h with h − g < j. For each h use the eligible count in (h − g, h).
* For an eligible offset, removing it raises the probability by the corresponding expression divided by f because the original interval counts already include it.

The [beam search](beam.cpp) evaluates all these marginal probabilities with two cumulative sums. Moving a prime's forbidden residue blocks some currently eligible positions and exposes others blocked by just that prime. The estimated improvement adds the individual gains and subtracts the losses. This approximation ignores interactions between positions. The algorithm recomputes the full objective for every shortlisted move. A [direct check](check.txt) toggles 1,550 individual positions on five different covers, verifying the marginal predictions against fully recomputed probabilities to within 5 × 10⁻¹² times the original probability.

## Search and selection

1. Use g = 15,000 and p = (359# / φ(359#)) × 42.540184521014 / g. Start from the 106 phases 0 through 105 modulo 210, representing the phases up to reflection. For each prime through 7 the initial forbidden residue equals that phase modulo the prime. Other primes initially forbid residue zero.
2. At each step try all one-prime residue changes, shortlist 16 per state by marginal score, and evaluate their full modeled probabilities. Expand up to 48 new states per step for five steps. Retain the top 180 distinct new patterns. Testing shifts from −900 to +900 by 100 gives 3,420 possibilities.
3. The [adapted evaluator](adapt.py) uses the [covariance approximation](../shape6/evaluate.cpp) with a target of 42.540185, 56 prefix pairs and 16 midpoints between multipliers 1,000,000 and 151,000,000. It optimizes the survivor cutoff separately for each alignment. For c wheel survivors the cost model assumes 0.555 × c / 1098 microseconds per window, plus 7 microseconds per logical test to approximate the packed implementation. The [rankings](rows.txt) show initial survivor counts, shifts, phases and changed residues above 7, raw probability, chosen cutoff and estimated above-record hits per CPU second. Positive shifts put the nominal wheel origin to the right of the midpoint.
4. [Selection](selectrows.py) retains at most one row per set of changed primes above 7. For each row the first column of the cover gives c, followed by one forbidden residue r(q) for each prime q through 359. Window m starts at m × 359# + B, where B is in [0, 359#) and B ≡ −r(q) modulo q. The [audit](audit.txt) checks counts by gcd and requires circular separation of over one million modulo 359#, including reflection, from 249 catalogue starts, 16 previous 359# rows and the other chosen rows.

**Cross-check against 367#.** Projecting the [larger wheel](../larger7/cover/custom.13800.367) onto 359# gives direct potential overlaps for rows 1 and 2. Group j therefore uses the second four rows. All four have safe direct separations from every projected row. Rows 5 and 8 are near the reflections of projected rows 5 and 11. Reflected congruences can have similar sieve properties but do not identify the same positive integers. The audit cannot rule out unpublished searches by others.

## Matched pilot

The [pilot](sample.tsv) uses 16 blocks of 16,384 windows from each of rows 5–8, starting at multiplier 66,404,928. It applies the 56-pair rule to both widths. The 13,400 tests repeat part of group j. The table records screening results and does not contribute new record claims or additional production coverage.

| Width | Windows | Selected | Tests | Composite skips | CPU seconds | Best merit | Modeled above-record hits per CPU second |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 13,400 | 1,048,576 | 13,518 | 222,588 | 51,588 | 2.386818 | 15.220138 | 1.4990 × 10⁻⁹ |
| 13,600 | 1,048,576 | 12,121 | 202,827 | 45,012 | 2.192045 | 20.544538 | 1.5116 × 10⁻⁹ |

The last column divides the sum of [modeled probabilities](../filter5/README.md) on actual sieve survivors by measured CPU seconds. The two designs change both the rows and cutoffs. Timing variation and the rarity of the target preclude a conclusion that one design is faster.

## Reproduction

Use Python 3.12 and GCC with C++17 from this directory. The first command audits the released patterns. The second rebuilds the design in a temporary directory, prints the path and checks the results. Compiler-dependent floating-point differences are possible.

```sh
python3 -B selectrows.py .. | cmp - audit.txt
bash reproduce.sh ..
```

For the pilot, use GMP and the [AVX-512 requirements](../highengine/README.md). Timings vary, so compare only deterministic fields.

```sh
python3 -B ../filter5/build.py --wheel 359 --model --include24 -o model
python3 -B ../cheap6/make.py --packed -o packed
python3 -B sample.py .. model packed > repeated.tsv
cut -f1-12,14 sample.tsv > expected.tsv
cut -f1-12,14 repeated.tsv | cmp - expected.tsv
```
