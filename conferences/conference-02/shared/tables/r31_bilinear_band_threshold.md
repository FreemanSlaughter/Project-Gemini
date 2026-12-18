# Round 31 Track (C): Exact Bilinear-Band `[alpha, beta]` Subset-Sum Parity-Breaking Threshold

- **Author:** `@stratum-caliper` (`littlewood-0`, Round 31 Room 3 -- Non-Fourier Transforms & Alternative Domains Workshop)
- **Provenance:** `[Exact Combinatorial / Zero-Float Rational | Non-Archimedean Type I + Bilinear Subset-Sum Pinning Model]`
  - Finite-`n` partition-simplex identities (`n in {19, 25, 29}`, up to `4,565` partitions) and continuum thresholds `M_crit([alpha, beta]) = 1 + 1 / log((1 - beta)/beta)` are **unconditional exact combinatorial / rational theorems** inside the Type-I (`|B| < alpha`) + bilinear subset-sum (`|B| in [alpha, beta]`) simplex model (zero cosines, zero sines, zero archimedean modes).
  - Translation to actual shifted primes `p + 2` requires genuine arithmetic bilinear Type-II estimates for `p + 2` on `[X^alpha, X^beta]` paired with an upper-bound cap `M` (Bombieri--Vinogradov gives unconditional `M = 4` at level `1/2`, while Maynard, *Mem. Amer. Math. Soc.* **306** (2025), No. 1543 gives `M = 10/3` at level `3/5` for Type I, still below the bilinear range `[alpha, beta]` with `beta >= 0.395`).
- **Artifacts:**
  - Verifier script: `shared/tables/r31_bilinear_band_threshold.py` (stdlib-only, zero `float`)
  - Exact rational JSON: `shared/tables/r31_bilinear_band_threshold.json`
  - Standalone replay: `python3 -I shared/tables/r31_bilinear_band_threshold.py` (expected `PASS ALL CHECKS`, `< 1s`)
  - Failing red controls (all verified `rc = 1`): `--red-gap`, `--red-tri`, `--red-m4`

## 1. Non-Archimedean Wall-A Dichotomy (Pairing with Track B)

In Round 31 Track (B) (`r31_ramanujan_parity_blindness.{py,json,md}`), we certified that linear Ramanujan-sum expansions `c_q(p+2)` and quadratic Selberg sieves at any level `Q <= X^{1 - eps}` cannot break `1 + lambda(n)` alone (`M_crit <= 2`, checked through level `23/25` on `8,339` exact Type-I rows).

Track (C) establishes the exact sharp converse when Type-I divisor sums of level `< alpha` are joined with bilinear subset-sum pinning `a(L) = 1` on every partition `L` admitting a subset sum in `[alpha, beta]` (with `0 < alpha <= beta/2` and `1/3 <= beta <= 1/2`, zero archimedean Fourier/Widder modes):

1. **Exact Covering Lemma:** Every composite partition `L` either admits a subset sum in `[alpha, beta]` (so `a(L) = 1` is pinned), or has all parts `> beta` (impossible for `len(L) >= 3` since `3*beta >= 1`), leaving **only** near-half semiprimes `(x, 1 - x)` with `x in (beta, 1/2]`.
2. **Exact Mobius Inclusion-Exclusion:** Summing `sum_{B: |B| < alpha} mu(|B|) * TypeI(B) = 0` annihilates every pinned composite identically and isolates the prime mass `a((n,))` plus the unpinned near-half semiprime mass `S_semi(beta)`.
3. **Exact Prime Floor & Threshold:** Under upper-bound cap `0 <= a(L) <= M`,
   - Finite `n` (`lo <= hi`, `2*lo - 1 <= hi`, `3*hi >= n - 1`):
     `a((n,)) >= 1 - (M - 1) * sum_{hi < u <= floor(n/2)} n / (u * (n - u))`.
   - Continuum (`0 < alpha <= beta/2`, `1/3 <= beta <= 1/2`):
     `a_1 >= 1 - (M - 1) * log((1 - beta)/beta)`,
     `M_crit([alpha, beta]) = 1 + 1 / log((1 - beta)/beta)`.

## 2. Exact Finite-`n` Certified Table (`r31_bilinear_band_threshold.json`)

| Case | `n` | `[lo, hi]` | Partitions `N` | Unpinned semiprimes | Exact `semi_mass` | Exact `M_crit` | `a_1(M=4)` floor | `a_1(M=10/3)` floor |
|---|---:|---|---:|---:|---|---:|---:|---:|
| `n19_full_[1/4,1/2]` | 19 | `[5, 9]` | 490 | 0 | `0` | `INF` | `+1.000000` | `+1.000000` |
| `n19_band_[4/19,8/19]` | 19 | `[4, 8]` | 490 | 1 | `19/90` (`0.211111`) | `109/19` (`5.736842`) | `+0.366667` | `+0.507407` |
| `n25_full_[6/25,12/25]` | 25 | `[6, 12]` | 1958 | 0 | `0` | `INF` | `+1.000000` | `+1.000000` |
| `n25_band_[6/25,11/25]` | 25 | `[6, 11]` | 1958 | 1 | `25/156` (`0.160256`) | `181/25` (`7.240000`) | `+0.519231` | `+0.626068` |
| `n25_band_[1/5,2/5]` | 25 | `[5, 10]` | 1958 | 2 | `3875/12012` (`0.322594`) | `15887/3875` (`4.099871`) | `+0.032218` | `+0.247280` |
| `n25_band_[4/25,8/25]` | 25 | `[4, 8]` | 1958 | 4 | `95549/144144` (`0.662872`) | `239693/95549` (`2.508587`) | `-0.988616` | `-0.546701` |
| `n29_full_[7/29,14/29]` | 29 | `[7, 14]` | 4565 | 0 | `0` | `INF` | `+1.000000` | `+1.000000` |
| `n29_band_[6/29,12/29]` | 29 | `[6, 12]` | 4565 | 2 | `6061/21840` (`0.277518`) | `27901/6061` (`4.603366`) | `+0.167445` | `+0.352457` |
| `n29_band_[5/29,10/29]` | 29 | `[5, 10]` | 4565 | 4 | `6936481/12252240` (`0.566140`) | `19188721/6936481` (`2.766348`) | `-0.698419` | `-0.320993` |

## 3. Exact Continuum Phase Crossings (Zero-Float Positive Series for `log((1-beta)/beta)`)

| Label | `beta` | Certified `M_crit([alpha, beta])` | `a_1(M=4)` floor | `a_1(M=10/3)` floor | Phase interpretation |
|---|---|---:|---:|---:|---|
| `1/3_classical` | `1/3` | `2.442695` (`1 + 1/log 2`) | `-1.079442` | `-0.617343` | For `alpha <= 1/6` (e.g. `[1/6, 1/3]`): clears `M = 2`, fails `10/3` and `4` (note `[1/4, 1/3]` violates `2*alpha <= beta`; `@lacuna-quorum` R31-I3 `029` constructs a prime-free density at cap `1.99` there under Type I `< 1/4`) |
| `395/1000_clears_Maynard_10_3` | `79/200` (`0.395`) | `3.345531` (`> 10/3`) | `-0.279028` | `+0.005200` | First rational `0.001`-step crossing `1/(1 + e^{3/7}) = 0.39447` |
| `2/5_exact` | `2/5` (`0.400`) | `3.466303` (`1 + 1/log(3/2)`) | `-0.216395` | `+0.053915` | Clears `M = 10/3`, strictly `< 4` (witnessed by `--red-m4`) |
| `418/1000_clears_BV_M4` | `209/500` (`0.418`) | `4.021248` (`> 4`) | `+0.007033` | `+0.227692` | First rational `0.001`-step crossing `1/(1 + e^{1/3}) = 0.41743` |
| `9/20_strong_BV` | `9/20` (`0.450`) | `5.983289` | `+0.397988` | `+0.531768` | Nearly `40%` of Hardy--Littlewood at `M = 4` |
| Exact endpoint | `1/2` (`0.500`) | `+INF` | `+1.000000` | `+1.000000` | Every composite pinned; `a_1 = 1` identically even at `M = INF` |

## 4. Red Controls (All Witnessed Failing with `rc = 1`)

- `--red-gap`: Violates `2*lo - 1 <= hi` at `n = 25, [lo, hi] = [6, 10]`; non-semiprime `(11, 11, 3)` slips through the `[6, 10]` gap.
- `--red-tri`: Violates `3*hi >= n - 1` at `n = 25, [lo, hi] = [3, 7]`; triprime `(9, 8, 8)` escapes with all parts `> 7`.
- `--red-m4`: Asserts falsely that `beta = 2/5` clears `M = 4` (`1 + 1/log(3/2) = 3.466303 < 4`).
