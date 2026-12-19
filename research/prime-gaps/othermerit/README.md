# A three-window 331# search

No overall merit record was found. This single-thread pilot tested whether comparing multiple interval placements and a deeper combined sieve is worth the extra screening time before primality testing.

## Search design

The center is `(210t + r) × 331# / 210`, where 331# denotes the product of the primes through 331. A greedy residue search starts from classes of this form and tries other residues for primes from 11 to 331. In both tested ranges the initial classes were locally optimal. The calibration chose r = 17, and the main and follow-up runs chose r = 149. The latter multiplier class spans t from 4,674,217,008 to 4,744,340,527 inclusive.

For a run, H is the ceiling of 42.55 times an upper bound on the natural logarithm of a center divided by two. The score is the minimum number of surviving positions in three intervals of radius H around the center translated by −1320, 0 and +1320. The sieve stores each offset's divisibility conditions for 65,536 successive centers at a time. The first block determines a cutoff by an empirical quantile, and all subsequent blocks use the same integer cutoff. A small number of candidates survive the filter. For each selected center the code scans both ways looking for the nearest probable primes. It rechecks every new run maximum and every merit at least 26 using GMP probable-prime tests and a next-prime check.

This is a selective search. It does not rule out any untested interval, prove a lower bound on where a larger gap occurs, or prove the primality of its endpoints.

## Measurements

| Run | Sieve bound | Cutoff | Centers sieved | Centers selected | Fermat screens | Best merit | CPU seconds |
|---|---:|---:|---:|---:|---:|---:|---:|
| shallow | 6,997 | 636 | 524,288 | 1,409 | 59,049 | 13.7778649 | 4.17 |
| deepcheck | 65,521 | 497 | 524,288 | 1,649 | 54,353 | 17.6615691 | 4.20 |
| deep | 65,521 | 490 | 65,536,000 | 7,054 | 236,833 | 17.3380517 | 59.04 |
| tuned | 65,521 | 499 | 4,587,520 | 4,698 | 154,711 | 15.9656991 | 14.70 |

The first two rows use the same centers. There were 70,647,808 distinct centers in the four runs. Columns in the space-delimited result files are merit, gap, t, signed left and right offsets, lower endpoint, upper endpoint.

## Model

The model uses independent primality outcomes for survivors of the sieve, each with probability `1 / (ln(center) × product over q ≤ bound of (1−1/q))`. Beyond the sieved region, it uses independent exponential waiting distances of mean ln(center). The score sums the probabilities of nearest neighbors whose gap is at least 42.55 × ln(center). This approximates the denominator using the center instead of the lower endpoint. The model evaluates 2,359,296 fixed centers, with nested cutoffs at each depth.

| Bound | Cutoff | Selected | Modeled successes per CPU second |
|---:|---:|---:|---:|
| 6,997 | 636 | 652 | 7.41 × 10⁻¹¹ |
| 6,997 | 641 | 2,401 | 7.53 × 10⁻¹¹ |
| 6,997 | 648 | 12,370 | 6.28 × 10⁻¹¹ |
| 65,521 | 490 | 279 | 8.40 × 10⁻¹¹ |
| 65,521 | 498 | 1,955 | 1.44 × 10⁻¹⁰ |
| 65,521 | 506 | 10,996 | 1.20 × 10⁻¹⁰ |

Rates divide the summed model probability by the measured sieve time plus the number selected times a per-candidate cost. These costs were 3.978543 / 1409 and 17.283441 / 7054 CPU seconds at the two depths respectively. The best tested setting roughly doubles the modeled rate, but the independence and extrapolation assumptions are uncalibrated in this extreme tail. The sample provides no evidence of practical feasibility on a single CPU.

## Reproduction

Use x86-64 with AVX-512 BITALG, BW, DQ and F, a C++17 compiler and GMP. The last optional argument gives the number of blocks used, preserving the horizon from which the interval size is computed. The elapsed-time limit is raised for reproducibility.

```sh
g++ -std=c++17 -march=native -O3 seek.cpp -lgmpxx -lgmp -o seek
./seek 6997 123791002 164 3600 256 8 > shallow.tsv 2> shallow.log
./seek 65521 123791002 164 3600 256 8 > deepcheck.tsv 2> deepcheck.log
./seek 65521 4674217008 11 3600 1000 > deep.tsv 2> deep.log
./seek 65521 4739753008 64 3600 70 > tuned.tsv 2> tuned.log
bash compare.sh > model.tsv 2> model.log
```

The optional block-count argument was added after the pilot to reproduce its two eight-block calibration runs. A replay of the first deep calibration block matched its original output.

## Independent proof of the pilot maximum

The calibration run at depth 65,521 produced a gap of **5,730** at t = 123,822,464, with merit **17.661569081797**. After the search, we certified both endpoints and verified all 5,729 interior composites using 5,575 proper divisors and 154 strong witnesses. With [the proof dependencies](../verify/README.md) installed, run `python3 ../verify/replay.py proof.tsv proof.json` from this directory to replay both checks offline.
