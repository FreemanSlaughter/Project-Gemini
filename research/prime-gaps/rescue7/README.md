# Targeting earlier starts at selected gap lengths

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

An overall merit record is very rare. A different objective is to improve a fixed-length record. For the same gap g a smaller starting prime gives a larger merit, so there is a different target for every g. We assign each potential pair of endpoints its own weight. This makes it possible to prioritize a cover with favorable endpoint placements for several attainable lengths.

## Results

The strongest individual target for [row 1 of 97#](weak.97.tsv) is a **2,750 gap** with 52 possible placements and 3.76% of that row’s modeled improvement probability. The strongest for [row 1 of 137#](weak.137.tsv) is a **3,888 gap** with 95 placements and 3.47%. These are design targets. No discovery claim follows from the scores.

| Wheel | Width | Rows | Cutoffs | Pairs K | Mean modeled earlier starts per CPU second |
|---|---:|---|---|---:|---:|
| [97#](cover/custom.2820.97) | 2,820 | 1–4 | 137, 137, 135, 136 | 13 | 5.61 × 10⁻⁴ |
| [137#](cover/custom.3880.137) | 3,880 | 1–4 | 180, 180, 180, 182 | 19 | 4.55 × 10⁻⁴ |

The means are unweighted averages of the four individual modeled rates. The design range is 31,250 blocks per row beginning at multiplier 1,000,000. A production search may use a shorter range. The 97# model uses the 154-bit engine and the 137# model uses the 205-bit engine. The assumed screening costs affect their relative ranking.

The first field of each [cover](cover/) row is the number of unstruck offsets. The remaining fields give one excluded residue r in ascending order of primes q through the wheel bound. For A the primorial, choose the unique 0 ≤ B < A satisfying B ≡ −r modulo each q. The window starts at mA + B. [choose.py](choose.py) checks these counts and verifies separation by at least one million modulo A, including reflections, from participating rows, earlier patterns in [mid5](../mid5/README.md), and catalogue starts with 36–46 or 53–62 digits respectively. Earlier patterns with smaller wheels are excluded from this modular comparison. The 137# windows are far above the earlier 97# searches in magnitude. Unknown prior work is possible.

[ranking.txt](ranking.txt) gives wheel, row, predicted earlier starts per CPU second, probability before count selection, probability after selection, fraction selected, count standard deviation, cutoff, K and uncovered count. Both probabilities account for the approximate prefix. [Target counts for 97#](targets.97) and [137#](targets.137) list gap and number of eligible strata. The two target tables retain the twelve strongest lengths for each chosen row. The mass column gives estimated probability per window after selection. The share column divides by the sum over all modeled lengths for that row.

An [independent check](check.py) verifies all 16 rows, all 192 leading target scores and 12,158 possible endpoint placements. It recomputes individual sieve covariances and conditional probabilities with Python integers for the indices and floats for the heuristic weights. See [check results](check.txt).

## How the scores work

[inputs.py](inputs.py) reads the frozen [Prime Gap List](../records/allgaps.sql) with the [previous discoveries](../aim/audit_runs.py) applied. For each wheel A = 97# or 137# we use 32 equally spaced multiplier midpoints in the range 1,000,000 ≤ m < 513,000,000. A length g is eligible in a stratum if (m + 1) × A + 5,200 is strictly smaller than the previous starting prime at g. This bound allows for the CRT offset and any left endpoint considered here. The 32-point quadrature approximates eligibility for the full range. Exact integers must be checked for a real discovery.

[rescue.cpp](rescue.cpp) begins at multiples of A/d for d in {6, 30, 42, 210}. For each d we vary the common center residue a modulo d over units up to reflection. The nominal center is struck for every prime not dividing d and an offset a to its left is struck for each prime dividing d. We change one residue at one prime from 31 through the wheel bound. We retain the 15 strongest changes per seed and the 180 strongest overall. We try 21 center shifts in steps of 40 from −400 to 400. The coarse score assumes selection at 1.8 standard deviations below the mean, and uses uniform covariance with the count for positions in the window and zero outside.

The final ranking includes endpoints up to 3,700 apart for 97# and 5,000 for 137#, including some outside the sieve window. For a stratum use a prime probability p = A / (φ(A) × ln(mA)) at each unstruck offset. For each gap g and pair of wheel survivors straddling the center, let t count unstruck positions strictly between them. Add p²(1 − p)ᵗ at every eligible stratum and divide by 32. Summing these weights also captures the advantage of more possible placements for a given gap.

For sieve primes q above the bound through 7,000, take s = ∏(1 − 1/q). For a prefix of K pairs we require roughly round(K/s) unstruck interior positions on **each** side before the endpoint. This is approximate. The actual search uses the first K survivors after sieving. We compare odd K from 7 to 19.

The [earlier covariance method](../novelcovers/CUTOFFS.md) accounts for position-dependent correlations. Two wheel survivors separated by a multiple of q survive that sieve prime together with probability 1 − 1/q. Otherwise the probability is 1 − 2/q. Multiplying over q gives the joint probability used here. Subtract s² for covariance. For the count of survivors in a window of c wheel positions, the mean is cs and the variance is the sum of these covariances over ordered pairs including the diagonal. For the count conditional on a specific gap, adjust the mean by ln(1 − p̄/s) times the sum of interior covariances with the count, plus the sum of both endpoint covariances with the count divided by s. Here p̄ is the average across all strata. Use a normal approximation with a continuity correction and round standardized shifts to 0.01. Assume the variance is unchanged.

Divide the probability of an eligible pair passing both filters by estimated CPU seconds. The assumed sieve time in ns is 105c/280 for 97# or 155c/355 for 137#. The assumed time per Fermat screen is 400 or 710 ns, respectively. At u = p̄/s the expected number of screens per selected window is (1 + (1 − u)^(2K))/u. The cost model omits fallback work, load variation and lane utilization. Absolute discovery rates are speculative. These scores cannot establish primality, novelty or the completeness of a search.

## Reproduction

Run from this directory with Python 3.12 and GCC supporting C++17. Run in a working copy to avoid replacing the data files. The compiler and processor can affect floating-point ranking.

```sh
python3 -B inputs.py ..
g++ -O3 -march=native -std=c++17 rescue.cpp -o rescue
python3 -B choose.py .. ./rescue > rebuilt.txt
cmp ranking.txt rebuilt.txt
python3 -B check.py | cmp - check.txt
```
