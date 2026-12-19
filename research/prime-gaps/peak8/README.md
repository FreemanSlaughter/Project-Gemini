# Testing three sieve depths at 577# and 977#

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

We searched **9,043,968 windows** across two primorials. Keeping two windows per block after three rounds of sieving raised the modeled probability of beating merit 42.540184521014 per CPU second by a factor of **1.89** at 577# and **1.81** at 977#, relative to picking two after the first sieve. The strongest modeled rate at either size was 2.835 × 10⁻¹⁰ per CPU second, below the [367# pilot](../larger7/README.md) at 1.483 × 10⁻⁹. The 367# implementation used a faster vectorized Fermat test and a different selection rate. This comparison supports investigating staged selection on faster implementations. It gives no clear evidence that moving the main search to either of these larger primorials would help.

## Results

Each policy tested the same number of windows, 768 at 577# and 336 at 977#. Selections differ across policies and can overlap. The window total counts each initial window once. Changes count replacements relative to policy 0. The hit columns give the sum of estimated record probabilities in billionths and that sum per charged CPU second in ten-billionths.

| Wheel | Policy | Changes | GMP screens | CPU s | Hits × 10⁹ | Hits/s × 10¹⁰ | Best merit |
|---|---:|---:|---:|---:|---:|---:|---:|
| 577# | 0 | 0 | 18,528 | 8.651 | 1.295 | 1.497 | 15.977431 |
| 577# | 1 | 682 | 17,205 | 10.071 | 2.285 | 2.269 | 14.806325 |
| 577# | 2 | 707 | 16,729 | 10.294 | 2.918 | 2.835 | 15.398728 |
| 977# | 0 | 0 | 14,233 | 16.094 | 1.738 | 1.080 | 14.733913 |
| 977# | 1 | 297 | 13,965 | 17.105 | 2.715 | 1.587 | 14.733913 |
| 977# | 2 | 309 | 13,855 | 17.011 | 3.325 | 1.955 | 17.478678 |

As a sensitivity check, we resampled whole blocks 4,000 times with replacement, preserving the pairing across policies. The middle 95% of modeled rate ratios for policy 2 versus policy 0 spanned 1.774–2.021 at 577# and 1.578–2.076 at 977#. We held the total setup and ranking costs and the observed average cost per GMP screen fixed for each policy. These ranges describe block variation only. They omit timing uncertainty and errors in the rare-event model.

### Certified best pair on each primorial

| Wheel | m | Left | Right | Gap | Merit | Listed merit at this gap | Overall record needs at least |
|---|---:|---:|---:|---:|---:|---:|---:|
| 577# | 43,631,563 | -6,702 | 2,268 | 8,970 | 15.977430532210 | 29.6374 | 23,884 |
| 977# | 44,461,832 | -7,386 | 9,274 | 16,660 | 17.478677988990 | 31.3318 | 40,548 |

All 250 distinct completed pairs fell more than 13 merit points short of the [listed merit](../records/merits.txt) at their respective gap lengths. Neither run beat the [overall record](../target42/README.md). The [audit](audit.txt) gives both pairs as decimal integers. PARI ECPP certificates establish the [577# endpoints](proof577.json) and the [977# endpoints](proof977.json). The [577# witnesses](proof577.tsv) and [977# witnesses](proof977.tsv) establish the complete composite interiors. Other completed pairs received probable-prime screening only.

## How the search works

For each primorial A the center is C = mA + r(A/D), chosen to be congruent to U modulo D. The residue pairs come from the [earlier survey](../bigger5/explore.txt). Both runs start at m = 43,040,431. Each block contains 16,384 consecutive multipliers.

| A | D | U | r | Blocks | Last m | Radius H | After wheel | Prefix K |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 577# | 210 | 53 | 67 | 384 | 49,331,886 | 11,941 | 1,533 | 25 |
| 977# | 2,310 | 157 | 17 | 168 | 45,792,942 | 20,273 | 2,294 | 42 |

We set G = 1 + floor(42.540184521014 ln(C)) as a design target and H = floor(G/2) at the first multiplier, then fix H for the run. The [shared sieve](../highengine/sieve.h) counts survivors in [C − H, C + H) through 16,384. Lower counts advance, with ties broken by lower m. Three policies each test two windows per block.

- **0** picks two on this initial count.
- **1** takes 128 into a second sieve through 196,607, then chooses two.
- **2** takes 128 into the second sieve, advances 12 to a third sieve through 1,966,079, then chooses two.

Every finalist receives all three sieves before GMP screening, including finalists chosen on a shallower count. This holds the quality of the final information constant. The policies share the first sieve and a partial sort to 128, which costs the baseline some unnecessary sorting. Policies 1 and 2 share the second sieve and a partial sort to 12. Each policy is charged for every shared stage it uses plus its separate final sieving and screening. All timings are process CPU seconds and include construction of the sieve tables. They exclude model evaluation, log writing and the extra check on the winning pair. The policies run in the same order on all blocks, so cache effects and host load can influence the comparison.

The second and third sieves extend the [fixed-point method](../cheap6/README.md) to 64 bits and use the absolute multiplier, avoiding per-block updates. Write x for the first even offset in [−H,H), so C+x is odd. For each additional odd prime q, a strike at x+2k requires k ≡ ma+b mod q where a ≡ −A/2 and b ≡ −(rA/D + x)/2 modulo q. For F(v) = ceil(2⁶⁴v/q) the low 64 bits t of mF(a)+F(b) satisfy floor(tq/2⁶⁴) = k₀, the least nonnegative solution. Indeed (m+1)q < 2⁶⁴ bounds the rounding error strictly below 1/q, excluding wraparound or a change of residue. The sieve starts at k₀ and repeats by q while k < H. The [independent check](audit.py) uses ordinary remainder operations on the selected multipliers.

The [search](cascade.cpp) tests nearest survivors from the center outward, alternating left and right. Each test uses GMP base-2 Fermat exponentiation and a probable-prime check on positives. As in the [early-stop strategy](../filter5/README.md), any positive among the first K pairs ends the search immediately. Otherwise we follow both sides to a probable prime. The program would halt if either side ran out of survivors, which never happened here. Selection and early stopping can both miss record gaps.

## Estimating opportunity

For each finalist set L = ln(C). A position surviving all strikes inside the window is assigned independent prime probability p = 1/(Lδ), where δ is the product of (1 − 1/q) over primes through 1,966,079. Outside, use only primes through the primorial bound to strike and to compute δ. At the first center we choose K by rounding 1.15/p, so the modeled probability of surviving the prefix is about 10%. For each possible nearest left prime after the prefix, multiply its probability by the chance that all closer positions on that side are composite and the right side has neither a prefix prime nor a prime within G − 1 of that left prime. Add the case where all positions from −G+1 through −1 are composite and the right prefix clears. The [audit](audit.py) recomputes this sum with direct products. This model assumes independence and treats the center logarithm as the lower prime logarithm. It is heuristic, especially this far into the tail.

## Reproduction

From this directory, use Python 3.12 with NumPy, and install [cypari2](../verify/requirements.txt) for checking endpoint certificates.

```sh
python3 -B audit.py | cmp - audit.txt
python3 -B ../verify/replay.py proof577.tsv proof577.json
python3 -B ../verify/replay.py proof977.tsv proof977.json
```

The audit reconstructs every distinct selected window, checks the final survivor counts, endpoint positions, summary totals and model probabilities. To repeat the actual ranking and screening, use GCC with C++17, GMP development headers and x86-64 AVX-512 including DQ, BITALG, BW and F. The [reproduction script](reproduce.sh) compares every selected multiplier, survivor count, test count and endpoint offset, as well as both best pairs.

```sh
bash reproduce.sh ..
```

The [577#](577.tsv) and [977#](977.tsv) logs use 0 for both offsets after an early stop. Their [577#](577.txt) and [977#](977.txt) summaries give configuration, common sieve time, one row per policy, best pair and total CPU time. Policy columns are index, selections differing from policy 0, survivor sum, screens, early stops, modeled hit sum, best multiplier and merit, extra ranking and screening seconds, charged CPU seconds and modeled hits per CPU second. The last CPU line times the entire implementation including evaluation and repeated work across policies.
