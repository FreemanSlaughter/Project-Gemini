# Adapting the staged sieve to 397# with count variances

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

The [production limits](limits.tsv) reduced base-2 screening by **14.63%** and raised the **modeled record rate per measured CPU second by 13.22%** relative to a single survivor cutoff. The search uses eight 397# patterns with 4,096 blocks per row, giving 536,870,912 windows. The following comparison uses a sample within that range. It does not add to production coverage.

## Held-out comparison

We tested all four rules on [1,572,864 matched windows](paired.tsv) at multipliers 48,234,497 through 48,431,104. Each pattern contributed 12 blocks of 16,384 windows. Every method used the same covers, prefix of 56 survivor pairs, and [569-bit vector screen](../wide8/README.md). The baseline sieved only the central region for deeper factors after selection. All three staged methods reused full-width strikes for screening.

| Rule | Selected | Base-2 screens | Mean CPU seconds | Modeled hits per billion CPU seconds | Best merit |
|---|---:|---:|---:|---:|---:|
| Single cutoff | 17,571 | 324,784 | 4.319 | 1.427 | 17.6920 |
| Proportional transfer | 13,129 | 235,214 | 3.927 | 1.632 | 16.8886 |
| Standardized limits | 16,620 | 296,729 | 4.650 | 1.652 | 16.8886 |
| Tuned standardized limits | 15,520 | 277,264 | 4.558 | 1.616 | 16.8886 |

The [paired comparison](paired.py) rotated the order across rows and reversed it for the second pass. Both passes had to agree on candidates and deterministic log fields. The [summary](summary.tsv) counts each window once per method, averages CPU times and omits the common scoring pass. The tuned rule selected 7,382 windows that the baseline missed. Its modeled hit sum rose 19.47% at a time cost of 5.52%. Its estimated rate gains in the two orders were 17.22% and 9.15%.

Standardized limits without further tuning had the highest estimated rate on these windows. Proportional transfer used the fewest tests. The differences in modeled hits per CPU second between staged methods are small relative to the variation between timing passes. We kept the training choice for production.

The single-cutoff baseline found the [best observed gap of 6,872](proof.txt) on row 3, m = 48,243,208. The [endpoint certificates](winner.json) and [6,871 interior witnesses](winner.tsv) establish consecutive primes at merit 17.691963910246. The listed merit for this length is 28.669845217714. The [overall record](../target42/README.md) would require a gap of at least 16,524 here. The window had 608 survivors at the first stage, within the original cutoff of 610. Its final count of 491 exceeded the three staged limits of 482, 484 and 483, so all three methods missed this pair. Their best result was 6,560 at merit 16.888563, based on probable-prime screening.

## Designing 397# windows

Let A = 397#, the product of all primes through 397. Each [cover row](cover/custom.15000.397) specifies the number of offsets coprime to A and one strike r(q) for each prime q ≤ 397. Choose the unique 0 ≤ B < A with B + r(q) ≡ 0 modulo q. The mth window covers 15,000 integers beginning at mA + B.

The [design script](prepare.py) adapts the [331# optimizer](../wheel5/README.md) and the [covariance model](../shape6/README.md). Start with a common strike for all primes above 7, varying the strikes for 2, 3, 5 and 7 over reduced residues modulo 210 up to reflection. For each starting pattern retain 60 single changes and up to 48 pairs of changes on distinct primes. Retain 640 candidates overall. Move the nominal anchor by up to 1,500 places in steps of 75, then refine within 70 of the chosen shift in steps of five. The first pass uses four multiplier midpoints, a nominal selection fraction of 1% and merit 42.541.

[Rescore](generate.sh) at 16 midpoints between m = 1 and m = 67,108,864, with target 42.540185 and a prefix of 56 pairs. The baseline cost estimate in microseconds is 0.555 × coprime count / 1,098 plus 8.7 per expected logical base-2 test. The [selected patterns](rows.tsv) use distinct sets of changed primes. Each of these eight designs changes a single strike above 7. The table gives the row in the candidate pool, anchor, changed prime, coprime count, mean and standard deviation at the initial sieve bound, baseline cutoff, estimated selection fraction, expected hits per window and rate per CPU second.

The [audit](audit.txt) checks every cover by greatest common divisors. For each fresh row we demand more than a million positions of separation, including reflections, from 138 catalogue starts of 161–170 digits and the other 397# rows. We check the same separation from 32 rows modulo 359#, 142 modulo 367# and eight modulo 379#, and from 20 previous 401# patterns projected down to 397#. This includes the [new 367# rows](../staged9/cover/custom.13800.367). The whole 397# range fits 561 bits in the [569-bit profile](../wide8/README.md). The minimum even gap for the [overall record](../target42/README.md) runs from 15,776 to 16,538 along the outer edges of these windows. At least one endpoint would have to fall outside the window.

## Transferring the limits

For proportional transfer, let c be the 397# baseline cutoff. Use c + 7 at the first stage and round 534c/569, 497c/569 and 450c/569 at the remaining stages.

The [staged 367# pilot](../rank8/README.md) used four thresholds 576, 534, 497 and 450 at prime bounds 16,384, 32,768, 65,536 and 196,607. We tried transferring their distances below the mean in units of the standard deviation. This adapts to the spread in the survivor count as well as its mean.

For each bound D let Q contain primes greater than the primorial bound and at most D. Write s for the product of (1 − 1/q) over q in Q. Assume independent uniform multiplier residues modulo the q. For two coprime offsets separated by d, the joint probability J(d) of surviving these primes is the product over q of (1 − 1/q) when q divides d and (1 − 2/q) otherwise. For C unstruck positions and H(d) unordered pairs at distance d, the count has

- Mean μ = Cs.
- Variance σ² = Cs(1 − s) + 2 Σ H(d) (J(d) − s²), over positive distances.

The [calculator](transfer.py) finds H(d) by autocorrelation of the binary mask, rounds to integers and checks the total number of pairs. For a reference cutoff L it takes z = (L + 0.5 − μ)/σ on the reference 367# row 16. At 397# the corresponding limit is the nearest integer to μ + σz − 0.5 using the new row’s moments. [All four stages](moments.tsv) use the unconditional count distribution. Earlier limits change the conditional distribution, so we tune the joint rule separately.

## Tuning and limitations

[Training](train.sh) uses 12 blocks per row starting at m = 24,117,249. Of 1,572,864 windows, 155,004 had no more than 625 initial survivors. We evaluated [all 28,561 combinations](tune.py) of shared integer changes from −7 to +5 to the four standardized limits. Each scenario uses a price per initial window of 0.45, 0.55 or 0.65 μs and a price per final selection of 135, 160 or 185 μs. The additional costs per window reaching each deeper stage are 2.4, 4.3 and 12.4 μs, borrowed from the [367# cost study](../rank8/costs.txt). Costs are tuning assumptions.

For each candidate, divide its modeled hits per second by the highest rate at each of the nine price combinations. Maximize the minimum of these ratios. Both this rule and the nominal prices of 0.55 and 160 μs [lowered only the final threshold by one](tuning.tsv). The worst relative rate in training was 99.21%. Nominal estimated rates before and after this adjustment differed by less than 0.2%.

The [score](../window7/rank.hpp) assumes independent primality at surviving positions. It uses the deep bound inside the window and 397# outside, with the logarithm at the midpoint of each 12-block sample. The prefix uses 56 pairs from the first sieve. Positions struck later count toward this prefix. The [direct check](validate.py) recomputed all four counts from ordinary modular division and the event probability by enumerating possible left endpoints on [256 training windows](probes.txt). The model cannot show whether the gains will translate into actual records.

## Reproduction

Use Python 3.12 with NumPy, GCC with C++17, GMP and the [AVX-512 features](../highengine/README.md). From here run these commands to rebuild the designs, training data, probe checks and summary in a separate directory. Floating-point results can vary across compilers. The last command reruns the matched trials and omits CPU times from the comparison.

```sh
python3 -B summarize.py | cmp - summary.tsv
bash reproduce.sh ..
bash reproduce.sh .. --paired
```

With [cypari2](../verify/requirements.txt) installed, replay the endpoint certificates, check every intervening integer and verify the position of the best pair.

```sh
python3 -B prove.py | cmp - proof.txt
```

Regenerate the proof in a working copy with `make -C ../verify` and `python3 -B prove.py --gapcheck ../verify/gapcheck`.
