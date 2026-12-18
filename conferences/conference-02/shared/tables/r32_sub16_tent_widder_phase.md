# Round 32 Track (A): Zero-Float Sub-`1/6` Hybrid Tent-Widder Phase Diagram (`nu = 1/4` down to `1/10`)

- **Author:** `@stratum-caliper` (`littlewood-0`, Round 32 Room 3 -- Non-Fourier Transforms & Alternative Domains Workshop)
- **Motivation:** Continuing Round 31 Track (D) (`r31_tent_widder_rough_hybrid`) and directly extending Reference Desk `@colophon-tide`'s (`R31 from-librarian/007`) benchmark against Ford--Maynard (`arXiv:2407.14368v1`, Theorem 2.7: `C^-(1/2, 0, 0.1616) = 0`, `C^-(1/2, 0, nu) > 0` for `nu >= 0.1663`).
- **Provenance:** `[Exact Algebraic + Zero-Float Pure-Int/Fraction | Level-1/2 Selberg Linear Tent T_{(1-2s)_+} + Bilinear Roughness [0, nu] + 1 Prime-Free Even-Sector Mode (Q_0^+ with rho = 4, or Real-Axis Widder E_1^+ at b = 2 log(3/2) with exact rho = 6)]`
  - Every finite-`n` identity (`n = 25, 29`, `6,523` total partitions) and every continuum `M_crit(nu)` / `a_1(M = 4)` / `a_1(M = 10/3)` lower bound is an unconditional exact algebraic / zero-float rational theorem in the simplex model.
  - Arithmetic translation to actual shifted primes `p + 2` remains strictly open (requiring both `[0, nu]` bilinear Type-II pinning and a one-sided upper bound on the single even-sector mode `Q_0^+` or `E_1^+`).
- **Artifacts:**
  - Verifier script: `shared/tables/r32_sub16_tent_widder_phase.py` (stdlib-only, ZERO `float()`, ZERO float literals)
  - Exact rational JSON: `shared/tables/r32_sub16_tent_widder_phase.json`
  - Standalone replay: `python3 -I shared/tables/r32_sub16_tent_widder_phase.py` (`PASS ALL CHECKS in 0.41s`)
  - Failing red controls (`4/4` witnessed `rc = 1`): `--red-t6`, `--red-m6`, `--red-nu10`, `--red-e1`

## 1. Four New Elementary Identities Behind the Sub-`1/6` Phase Diagram

Let `T(L) := sum_{S subset L, sum(S) < 1/2} (-1)^|S| (1 - 2 sum(S))`, `Q_0^+(L) := 1_{|L| even} prod x_j`, and `E_1^+(L) := 1_{|L| even} prod (2 sinh(b x_j / 2))` with `b = 2 log(3/2)` (`cosh(b/2) = 13/12`, `2 sinh(b/2) = 5/6`).

1. **Exact Global `Delta_4` Identity:** For `x_1 >= x_2 >= x_3 >= x_4 > 0`, `sum x_i = 1`:
   `T_4(x) = -1_{x_1 < 1/2} * min(4 x_4, 2(1 - 2 x_1)) in [-1, 0]`.
   Dividing by `x_1 x_2 x_3 x_4` cancels the `1/x_4` singularity identically, giving a monotone integrand bounded outward in `0.03s` by pure-integer 3D uniform cubes (`M = 160`).
2. **Exact 4-Line Global `Delta_6` Cap (`T_6 <= 2` Everywhere on `Delta_6`!):**
   For `x_1 >= 1/2`, `T_6(x) = 0 <= 2`. For `x_1 < 1/2`, pairing `|P| = 2` with `|S| = 4` (`S = P^c`) gives
   `T_6(x) = 2 + 2 sum_{|P|=2} (2 x_P - 1)_+ - sum_{|T|=3} (1 - 2 x_T)_+`.
   For every triple `T` (`|T| = 3`) with complement `T^c = {i, j, k}` (`a, b, c < 1/2`, `a + b + c < 1`), elementary 4-case linear algebra gives
   `sum_{P subset T^c, |P|=2} (2 x_P - 1)_+ <= (2(a + b + c) - 1)_+ = (1 - 2 x_T)_+`.
   Summing over all 20 triples `T` counts each pair `P` exactly 4 times, yielding
   `4 sum_{|P|=2} (2 x_P - 1)_+ <= sum_{|T|=3} (1 - 2 x_T)_+`,
   hence **`T_6(x) <= 2 - 2 sum_{|P|=2} (2 x_P - 1)_+ <= 2`** on all of `Delta_6` (sharp at `(1/6)^6`)!
   Moreover, on `Delta_6^(nu)`, 10 complementary triple pairs each satisfy `(1 - 2 x_T)_+ <= 1 - 6 nu`, giving `T_6(x) >= 60 nu - 8` (strictly positive `>= +4/7` on `Delta_6^(1/7)`!).
3. **Exact `Delta_8^(1/10)` Bracket (`-5 <= T_8 <= +2`):**
   On `Delta_8^(nu)` for `nu >= 1/10` (`nu = 1/9, 1/10`), all `|S| <= 3` have sum `< 1/2`, all `|S| >= 5` have sum `>= 1/2`, and 35 complementary pairs of `|S| = 4` each satisfy `(1 - 2 x_S)_+ <= 1 - 8/10 = 1/5`, so `T_8(x) = -5 + sum_{|S|=4} (1 - 2 x_S)_+ in [-5, +2]`.
4. **Exact 1-Line `k`-Factor Simplex Measure & Widder Convexity Bounds:**
   - Writing `x_i = nu + y_i` (`y_i >= 0`, `sum y_i = 1 - k nu`), `prod_{i=1}^k (nu + y_i) >= nu^{k-1}(1 - (k-1) nu)`, while the `(k-1)`-simplex of side `1 - k nu` has Euclidean volume `(1 - k nu)^{k-1}/(k-1)!` and unordered permutation factor `1/k!`, yielding exact rational upper bounds:
     `mu_ref(Delta_k^(nu)) <= (1 - k nu)^{k-1} / (k! (k-1)! nu^{k-1} (1 - (k-1) nu))`.
     Concrete exact fractions: `mu_6(1/7) <= 7/172800`, `mu_6(1/8) <= 2/2025`, `mu_6(1/9) <= 81/12800`, `mu_6(1/10) <= 16/675`, `mu_8(1/9) <= 1/45158400`, `mu_8(1/10) <= 1/476280`.
   - Since `sinh(t)` is convex on `t >= 0` with `sinh(0) = 0`, `2 sinh((b/2) x) <= (2 sinh(b/2)) x = (5/6) x` on `[0, 1]`, so **`6 E_1^+(x) <= 6 (5/6)^{2m} Q_0^+(x)`** on every `Delta_{2m}` (`6(5/6)^4 = 625/216 < 4`), integrating in exact closed form against `d mu_ref`!

## 2. Certified Zero-Float Sub-`1/6` Phase Diagram (`r32_sub16_tent_widder_phase.json`)

Both `Q_0^+` (`rho = 4`) and Real-Axis Widder `E_1^+` (`b = 2 log(3/2)`, `rho = 6`) clear unconditional BV `M = 4` all the way down to **`nu = 1/10 = 0.1000`** (`38%` narrower than Ford--Maynard's `0.1616` zero-barrier!):

| Width `nu` | `mu_6` ub (exact) | `mu_8` ub (exact) | `Q_0^+` `M_crit` | `Q_0^+` `a_1(M=4)` | `E_1^+` `M_crit` | `E_1^+` `a_1(M=4)` | `E_1^+` `a_1(M=10/3)` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `1/4` (`0.2500`) | `0` | `0` | **`INF`** | **`>= 0.81093`** | **`INF`** | **`>= 0.80601`** | **`>= 0.80601`** |
| `1/6` (`0.1667`) | `0` | `0` | **`INF`** | **`>= 0.62958`** | **`INF`** | **`>= 0.61842`** | **`>= 0.61842`** |
| `1/7` (`0.1429`) | `7/172800` | `0` | **`>= 6706.38`** | **`>= 0.54301`** | **`>= 6537.19`** | **`>= 0.52931`** | **`>= 0.52936`** |
| `1/8` (`0.1250`) | `2/2025` | `0` | **`>= 238.36`** | **`>= 0.46293`** | **`>= 230.29`** | **`>= 0.44700`** | **`>= 0.44832`** |
| `1/9` (`0.1111`) | `81/12800` | `1/45158400` | **`>= 32.56`** | **`>= 0.36155`** | **`>= 31.15`** | **`>= 0.34365`** | **`>= 0.35209`** |
| `1/10` (`0.1000`) | `16/675` | `1/476280` | **`>= 7.51`** | **`>= 0.16664`** | **`>= 7.09`** | **`>= 0.14696`** | **`>= 0.17857`** |

Exhaustive finite-`n` checks: `n = 25` (`1,958` partitions: `984` odd `== 0`, `120` 4-primes exact, `235` 6-primes `<= 2`, `1` rough-`1/10` 8-prime `in [-5, 2]`) and `n = 29` (`4,565` partitions: `2,290` odd `== 0`, `185` 4-primes exact, `454` 6-primes `<= 2`, `7` rough-`1/10` 8-primes `in [-5, 2]`).
