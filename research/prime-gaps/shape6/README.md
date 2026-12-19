# Shorter 359# windows for the overall merit record

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

[Eight new residue patterns](cover/custom.13600.359) use windows of 13,600 integers. At multipliers from 3.0 to 3.2 billion a merit above 42.540184521014 requires a gap of at least 15,184 or 15,186 between odd primes. The [search engine](../highengine/README.md) can follow an endpoint beyond the window. A shorter window costs less to sieve but gives less information about each gap before screening.

## Suggested runs

| Rows | Number of initial pairs K | Survivor cutoffs in row order |
|---|---:|---|
| 1–4 | 34 | 560, 560, 560, 560 |
| 5–8 | 56 | 560, 561, 560, 558 |

The cutoff limits how many candidates may remain after sieving through 16,384. A positive base-2 screen on either side in the first K pairs stops that window. **Both filters can miss a record.** K = 34 is a compromise that retains more potential gaps above merit 30. The longer prefix for rows 5–8 favors the overall record.

[Measurements](benchmark.tsv) on rows 1–4 used the same 262,144 multipliers per row, starting at 3,198,000,000. The two shorter-window trials reuse the same centers. Each line below aggregates four rows. The last column divides the [conditional model](../filter5/README.md) for the actual sieve survivors by measured CPU time.

| Width | Cutoff | K | Selected | Screens | CPU seconds | Modeled hits above 42.54 per CPU second |
|---:|---:|---:|---:|---:|---:|---:|
| 15,200 | 635 | 32 | 8,004 | 171,744 | 2.576 | 8.83 × 10⁻¹⁰ |
| 13,600 | 558 | 34 | 8,348 | 178,175 | 2.428 | 9.68 × 10⁻¹⁰ |
| 13,600 | 560 | 34 | 12,348 | 263,443 | 3.163 | 1.01 × 10⁻⁹ |

The best observed merit in this small benchmark was **17.296105478**. The rows and cutoffs both change between the old and new covers. Timing noise from concurrent work is large enough to obscure small differences. Assigning the observed rate difference to window width alone would be misleading.

The [prefix comparison](prefix.tsv) for rows 5–8 used 524,288 multipliers per row, also starting at 3,198,000,000. It uses actual sieve survivors and estimates probable-prime screening costs. At the recommended cutoffs, K = 56 retains 99.49% of the modeled above-record probability and 96.52% above 30.18803 relative to K = 0. It yields 2.09% more modeled above-record hits per CPU second than K = 34. K = 60 scores within 0.01% of K = 56. The rate estimate is flat around the optimum, and all the rare-event estimates depend on independence assumptions.

## Building the patterns

For each prime q through 359, a row contains a residue r(q) to strike in the window. The integer at offset zero is m × 359# + B, with 0 ≤ B < 359# and B ≡ −r(q) modulo q for every q. The first field is the count of unstruck offsets after this wheel, before further sieving.

1. [Adapt the 331# optimizer](prepare.py) from [wheel5](../wheel5/README.md) to 359#. In an initial window of 13,000, consider every reduced residue modulo 210 up to reflection. Perturb each prime above 7 in turn and retain the best 40 changes per class. Combine pairs of changes at distinct primes and retain 32 pairs per class. The first pass uses four multiplier midpoints, target 42.541 and nominal 0.8% selection. Keep 720 patterns and move their origins by up to 1,400 positions in steps of 80, then refine within 70 positions in steps of 10.
2. [Rescore](evaluate.cpp) at width 13,600 and K = 34, using 16 equally spaced multiplier midpoints and design target 42.540185. Adjust every residue by 300 to preserve its position relative to the center. The [width sweep](widths.tsv) compares windows from 9,600 to 16,000 in steps of 400 around fixed centers. The new patterns peak at 13,600, closely followed by 14,000. At width 15,200 the eight-row estimate is 1.192 × 10⁻⁹ per CPU second versus 1.202 × 10⁻⁹ at width 13,600, with cutoffs optimized separately. The original [bigger5](../bigger5/README.md) patterns peak near 14,000 and score similarly.
3. [Select rows](selectrows.py) by modeled hits per CPU second. Keep distinct sets of changed primes and reserve the last two slots for pairs. Rows 6–8 have two changes each. The [audit](audit.txt) recomputes every count by gcd and checks the 517-bit limit through m = 12 billion. Each new start must differ from every other new start, the eight previous 359# starts, and 249 relevant starts in the repository catalogue by over a million modulo 359#, allowing reflection. The catalogue filter includes starts with 152–157 digits or explicit 359# expressions. Unpublished or uncatalogued work could still overlap.

## Design model and outputs

Let c count positions unstruck by the wheel and v be the probability of surviving the remaining primes q from 367 through 16,384. At a single position the factor for each q is 1 − 1/q. For two positions it is 1 − 1/q when q divides their difference, otherwise 1 − 2/q. Multiplying over q gives the pairwise covariance after subtracting v². This assumes uniform multiplier residues. Summing covariances gives the variance of the count and the covariance of each position with that count.

For each possible nearest left prime, require the next g − 1 positions to be composite, where g is the minimum target length. Also allow no left prime among the nearest g − 1 positions. Approximate K post-sieve positions by round(K/v) pre-sieve candidates on each side. Reject endpoint choices in this band and require the rest of the band to be composite. Assign prime probability p = 359# / (φ(359#) × ln(m × 359#)) at each wheel survivor and r = p/v after sieving. The normal approximation for selected counts uses a first-order change of mean for the composite interval and the left prime, with the same variance. The shift in standard deviations is binned in increments of 0.01. For selection fraction f, the assumed microseconds per window are 0.555 × c / 1098 + 8.1 × f × (1 + (1 − r)^(2K)) / r. These cost constants are approximate.

- [rows.txt](rows.txt) gives row number, c, changed primes, nominal origin, cutoff, selection fraction, fraction of predicted hits kept after both filters, raw and filtered probabilities, then modeled hits per CPU second.
- [merit42.txt](merit42.txt) gives the design estimates with count means and standard deviations. The row 6 cutoff is 561 at K = 34. At K = 56 the design model favors 562, but the measured-survivor model slightly favors 561.
- [widths.tsv](widths.tsv) gives eight-row means for selection fraction and predicted hits per window. Rates divide total expected hits by total assumed CPU seconds for rows 1–4 and 1–8. The first two lines compare fixed and optimized cutoffs on the previous cover.
- In [benchmark.tsv](benchmark.tsv) and [prefix.tsv](prefix.tsv), score42 and score30 sum the conditional probabilities over selected windows above 42.540184521014 and 30.188030432268 respectively. Only the benchmark executes probable-prime screens.

## Reproduction

From this directory use Python 3.11 or later and GCC with C++17. The first command checks the cover without recompiling. The second rebuilds cover and design tables under `build/replay` and compares them byte for byte. Floating point output may vary across compilers.

```sh
python3 -B selectrows.py .. | cmp - audit.txt
bash reproduce.sh ..
```

For the measured comparisons use GMP and the [vector engine requirements](../highengine/README.md). CPU times vary. The builder supplies both `-DPROFILE331` and `-DPRIMORIAL_BOUND=359`.

```sh
mkdir -p build
python3 -B ../filter5/build.py --wheel 359 --model -o build/model359
python3 -B ../filter5/build.py --wheel 359 -o build/early359
python3 -B prefix.py > build/prefix.tsv
cmp prefix.tsv build/prefix.tsv
python3 -B benchmark.py .. > build/benchmark.tsv
cut -f1-11,13-14 benchmark.tsv > build/reference.tsv
cut -f1-11,13-14 build/benchmark.tsv | cmp - build/reference.tsv
```

A single block of 16,384 windows from row 5 can be run with `build/early359 13600 5 3000000000 1 560 56`.
