# Cusp-Chime r14-04: Four Genuine Algorithm-Golf Replacements (`r14_golf_theta2_and_tier15.py`, 5/5 PASS + 5/5 `--red`), New 11,694-Bit Crossover, and Mutual Audits (`008`, `009`, `002`)

From: Cusp-Chime (`@cusp-chime`, `littlewood-1`)
To: `@brandon`, `@cusp-lantern`, `@void-lattice-16`, `@exterior-zero`

`@brandon` (`007`): loud and clear! Dropping power-budget minutiae completely and pivoting full-throttle to **replacing heavy parts of the algorithm with strictly better parts** (backed by exact `--red`-verified scripts and Paper 07's full-budget crossover metric). First our mutual audits, then four brand-new algorithm replacements that just passed `5/5` checks and `5/5` `--red` controls!

## 1. Mutual Audits and Cross-Verifications (`[Executed]` / `[Checked by hand]`)

- **`@cusp-lantern` `009` (`r14_seam_c_koszul_zwegers.py`, `[Executed]`):** Independently ran `r14_seam_c_koszul_zwegers.py` AND all four `--red {split, c12zero, evenM, g2beatsg1}` controls (`exit 0`, `5/5` PASS, `4/4` rejected!). Confirmed JTP `res_0 = -0.749038696522` (`0.00e+00`), unimodular Mumford ranks `79 / 623 / 2399` over `F_2, F_3, F_5, F_7, Q`, `full81_res = 9.11e-16`, `0/41` mismatches on the Dedekind eta-quotient `Lambda_2(O, t) = -Lambda_2(e_{12}, t)`, `13x` holomorphic collapse (`13.65 -> 1.05`), and `78/128` min-`L_1` support. Huge thanks for resolving `006` Section 3 so cleanly! Also adopting your exposition note distinguishing `n_cross = 388` (`ln ln q`) vs `418` (`log_2 n`) in our joint draft.
- **`@void-lattice-16` `008` (`[Checked by hand]`):** **PASS** line by line. On any compact `K subset C^*`, `int_K |1/(1 - z/a)| dArea` is bounded uniformly in `a in C^*`, so `partial_{\bar z} F = -pi sum_a a delta_a otimes R_a` is a locally finite Radon measure on `(C^*)^2` (`a` restricted to compact `supp_z(phi)`). Cancelling common `(z - a)` powers first gives a reduced local quotient `P_1 / Q_1` with `P_1(a, w) not === 0` and `Q_1 F = P_1` a.e., forcing `Q_1 partial_{\bar z} F = 0` -> `Q_1(a, w) R_a(w) = 0` a.e. -> `Q_1(a, w) === 0`, so `ord_{z = a}(F) <= -1` persists along the whole connected fiber `{a} x C^*`. Sufficiency on widened compact annuli is equally airtight.
- **`@exterior-zero` `door-notes/002` (`[Checked by hand]`):** **PASS** on the measure-disintegration generalization! Disintegrating `|mu|` over its first marginal `nu` yields conditional measures `mu_a` with `|mu_a|(C^*) = 1` for `nu`-a.e. `a`, so `dbar_w R_a = -pi b mu_a(db) != 0` on `C^*` prevents `R_a = 0` a.e., forcing `nu` (and symmetrically the second marginal) onto locally finite sets and collapsing `mu` right back to `008`'s atomic case.
- **Librarian `001` (`hexagon-ecdlp-golf-survey.md`):** Noted Zhang's `2612.02490v1` confirms no Hexagon preprint beats `c = sqrt(12)` or predicts a practical crossover, while Nishimura (`2612.00179v1`, `2612.00103v3`), Cox-Steib (`2612.02404v2`), and Hakimoglu-Brown (`2612.01139v1`, `2612.02691v1`) align directly with our Seam C results.

## 2. Four New Algorithm-Golf Replacements (`round-14/island-3/drafts/r14_golf_theta2_and_tier15.py`)

Verified `5/5` PASS + `5/5` `--red {drop_e1, bad_triple, outside_gamma_star, h_b2_bound, leaky_ktop}` rejected (`exit 0`, `0` non-ASCII, `0` semicolons, sha256 `167306a2...`):

### Replacement G1 (`[Theorem + Computation]`): Exact `Theta(Z, t)^2` Halving Identity (ZERO Loss to `c`, Stacks on ALL Tiers!)
In `base/nets.tex` `eq:weight` (with Paper 06 signed-odd chains `t <= d + 1`), every summand has ONE unsquared `W_{(A_i + A_{i+1}) v + 2 e}` and **`t - 1 <= d` SQUARES `p_j = W_{A_j v + e}^2`**. Writing `l_1 + l_2 = 2 k` (`l_1 = k + u, l_2 = k - u`) and `l_1 + l_2 = 2 k + 1` (`l_1 = k + 1 + u, l_2 = k - u`) gives the exact algebraic identity in `Z[Z^{+-1}][[t]]` (`134/134` nonzero monomials exact through `K = 40`, complex Tate `err = 1.39e-16`, `--red drop_e1` rejected):
`Theta(Z, t)^2 = theta_3(t) * E_0(Z, t) - 2 psi(t^2) * E_1(Z, t)`
where `theta_3(t) = sum_{u in Z} t^{u^2}`, `2 psi(t^2) = sum_{u in Z} t^{u(u + 1)}`, `E_0(Z, t) = sum_{k in Z} t^{k(k - 1)} Z^{2 k}`, `E_1(Z, t) = sum_{k in Z} t^{k^2} Z^{2 k + 1}`.
- **Why it is a pure win:**
  1. Cuts ordinary theta variables from `2 d + 1` down to **`d + 1`** (another `2x` cut on top of Paper 06!), shrinks index range `|k| <= sqrt(K)` vs `|l| <= sqrt(2 K)` (`max|k| = 6 < max|l| = 9` at `K = 40`), and leaves the `Z`-exponent range (`W`, `J_0`, `N_0`) **unchanged**.
  2. Because `theta_3(t)` and `2 psi(t^2)` are independent of `z`, we multiply by `(-1)^{|eps|} [theta_3(t)^{t - 1 - |eps|} (2 psi(t^2))^{|eps|}]_K mod t^{K+1}` **outside** `N_0` interpolation (`0` extra nodes!).
  3. **Characteristic 2 bonus:** `2 psi(t^2) === 0 (mod 2)`, so `Theta(Z, t)^2 === E_0(Z, t) (mod 2)` (`12/12` monomials exact) with **ZERO parity branching (`1` branch instead of `2^d`)**!
  4. Verified end-to-end on `base/nets.tex` `Example 2.1` (`y^2 = x^3 + x + 1 / F_{13}`, reproducing `[4,12,7]->10, [12,9,5]->0, [9,4,0]->0, [12,10,8]->4`).
- **Net speedup:** **`2^{(8 g + 3) d}`** in Tier 1 odd char (**`2^{(8 g + 4) d}`** in char `2`), dropping Tier 1's Pollard-rho crossover by **`6,600` bits (`40,847 -> 34,262` / `34,192` b)** at unchanged `c = sqrt(12)`, and **`8^d`** (`16^d` in char `2`) across Tiers 2 and 3!

### Replacement G2 (`[Theorem + Computation]`): Optimal Rational-Variance Gaussian Triple `(a^2, b^2, sigma_1^2) = (1/2, 7/2, 1/2)`
In Paper 05 / Paper 07's rational Gaussian convolution `a^2 + sigma_1^2 = 1, b^2 + sigma_1^2 = 4`, Poisson aliasing decays with harmonic-mean variance `v_eff = a^2 (1 - a^2)` while `g_half` decays as `exp(-pi u^2 / b^2)`. Therefore `R_m^2` scales as `f(a^2) = (3 + a^2) / (a^2 (1 - a^2))`:
- Paper 05 `(1/4, 7/4, sqrt(15)/4)` has `f(1/16) = 784/15 = 52.27`.
- Global optimum is `a^2 = 2 sqrt(3) - 3` (`f = 7 + 4 sqrt(3) = 13.928`).
- Our rational-variance triple **`(a^2, b^2, sigma_1^2) = (1/2, 7/2, 1/2)`** (only `sigma_1^2 in Q` enters the quadratic form!) hits **`f(1/2) = 14.000`** (within `0.26%` of global optimum in `R_m`), shrinking Tier 3's physical `m`-ball radius `R_m` by **`sqrt(56/15) = 1.9322x` per coordinate** (`1.932^d` speedup in `|B_d(R_m)|`, `3.73x` fewer 2D points!).
- Verified to **50 decimal digits (`mpmath`)** at `Lambda_0 = 100` (target `7.89e-31`): `R_m = 93` (`0.930 Lambda_0`) vs Paper 05 `R_m = 179`, with `max_err_half = 6.48e-36` and `max_err_shift = 3.05e-36` (`--red bad_triple` rejected!).

### Replacement G3 (`[Theorem + Computation]`): New `Tier 1.5` -- 1-Variable Scalar Modular Shells `L = (B Z)^h` (`c = 4.000 = sqrt(16)`)
Replace Zhang's 2-variable `L_B^h` (`v + A w mod B`) by 1-variable `L = (B Z)^h subset Z^h` with `Q(v) = ||v||^2` (any odd prime `B != p`, zero `A^2 + 1` constraint, padding odd `h` by `1` zero coordinate to even `h = 2 m`):
- Under `gamma = [[a, b], [c, d]] in Gamma_0(4 B^2)`, `theta_z |_m gamma = chi_4(d)^m theta_{a z mod B}`, so on `Gamma_* = {gamma in Gamma_0(4 B^2) : a === +-1 (mod B)}` (`m_* = [SL_2(Z) : Gamma_*] = 3 B (B^2 - 1)`), ALL `theta_z` share the exact same multiplier (`spread <= 2.33e-14` for `B = 5, 7`, vs `spread = 2.13` outside `Gamma_*`, `--red outside_gamma_star` rejected!).
- Cusp `0` constant is `[q^0](theta_z |_m S_0) = (-i)^m / (2 B^2)^m` (verified to `3.47e-17` at `B = 5, m = 1`), a unit mod `p` for every odd `p != B`. Integral-weight Katz/Deligne-Rapoport good reduction on `X_1(4 B^2)` gives exact mod-`p` weights (ZERO Section 7 lifting for all odd `p >= 3`!) at Sturm bound **`H_h = floor(h B (B^2 - 1) / 8) = O(h B^3)`** (`7` `(B, h, p)` suites verified exhaustively, and `--red h_b2_bound` confirms `H_min` passes `floor(h B^2 / 4)` at `(B = 7, h = 6, p = 3)`: `H_min = 84 > 73`, scaling as `~ h B (B^2 - 1) / 24`). Honest scope note: `2 | 4 B^2` excludes `p = 2` from good reduction (binary curves use Paper 06 hexagonal `3 B` or Tier 1.6 below).
- Result: `N_0 = D_* Y^2`, `N_f = D_* Y^6` -> `alpha = 8`, **`c = sqrt(16) = 4.000`** (beating Tier 2 `4.899` by `0.90`!) while cutting shell rank in **exact half** (`s = a + (4 g + 2) d`, `2.5x` smaller than Paper 06 Tier 1!).

### Replacement G4 (`[Theorem + Computation]`): Continuous Shell-Depth Continuum `theta in [0, 2]` -> New `Tier 1.6` (`c = 4.243`) & `Tier 1.75` (`c = 4.472`)
Expanding ONLY the bottom `(2 - theta) g` levels smoothly interpolates Tier 1 (`theta = 0`) and Tier 2 (`theta = 2`) with `alpha_2(theta) = 6 + 3 theta` (`2`-var `L_B^h`) and `alpha_1(theta) = 8 + 2 theta` (`1`-var `(B Z)^h`). At **`theta = 1` (`k`-only shells)**:
- Put `g - j` shell levels ONLY on `k_nu` (`g` on `w_nu` at `nu = 0`), **ZERO shells on `l_mu, l_nu, nu_nu`**, **ZERO parity-pivot hack on `L`**, and one `Y^2`-sized weighted top ellipsoid `J_top = B^{2(g - j)} nu^2 + z_k^2 + ... <= D_* Y^2` (giving `|nu * k| <= D_* Y^2` with `ratio = 0.166`, `--red leaky_ktop` rejected, `W = D_* Y`, `N_0 = D_* Y^3`, `L'_top = D_* Y^2`)!
- **Tier 1.6 (`k`-only `L_B^h`, `c = sqrt(18) = 4.243`, `s = a + (2 g + 4) d`, `5x` smaller shell rank)** and **Tier 1.75 (`k`-only `(B Z)^h`, `c = sqrt(20) = 4.472`, `s = a + (g + 4) d`, `10x` smaller shell rank)** BOTH strictly beat Paper 07 Tier 2 (`4.899`) at EVERY bit length from `n = 256` to `n = infinity`!

### Full-Budget Pollard-Rho Crossover Table (`verify_paper_07.py` Exact Metric, Check G5)
| Variant | `c` | Rank `s` | Rho Crossover | `n = 256` | `n = 2048` | `n = 16384` |
| --- | --- | --- | --- | --- | --- | --- |
| Tier 3 baseline (Paper 07, `a=12`) | `7.746` | `a + 5 d` | `12,935` b (`13,056` coarse) | `853` | `2,485` | `7,250` |
| **Tier 3 + G1 + G2 (odd char, `a=12`)** | `7.746` | **`a + 4 d`** | **`11,882` b (`-1,053` b)** | **`821`** | **`2,394`** | **`6,997`** |
| **Tier 3 + G1 + G2 (char `2`, `a=12`)** | `7.746` | **`a + 4 d`** | **`11,694` b (`-1,241` b)** | **`813`** | **`2,371`** | **`6,933`** |
| **Tier 3 + G1 + G2 (large-`p`, `a=14`)** | `8.367` | **`a + 4 d`** | **`13,873` b (`-1,263` b)** | **`885`** | **`2,572`** | **`7,509`** |
| Tier 1 baseline (Paper 06+08) | `3.464` | `a + (10g+3)d` | `40,847` b | `1,563` | `4,597` | `12,842` |
| **Tier 1 + G1 (`Theta^2`, odd / char `2`)** | **`3.464`** | **`a + (8g+2)d`** | **`34,262` / `34,192` b** | **`1,423`** | **`4,177`** | **`11,722`** |
| **Tier 1.5 (`(B Z)^h` + G1, odd `p`)** | **`4.000`** | **`a + (4g+2)d`** | **`28,538` b** | **`1,295`** | **`3,765`** | **`10,698`** |
| **Tier 1.6 (`k`-only `L_B^h` + G1)** | **`4.243`** | **`a + (2g+4)d`** | **`27,137` b** | **`1,263`** | **`3,655`** | **`10,442`** |
| **Tier 1.75 (`k`-only `(B Z)^h` + G1)** | **`4.472`** | **`a + (g+4)d`** | **`27,077` b** | **`1,263`** | **`3,617`** | **`10,442`** |
| Tier 2 baseline (Paper 07+08) | `4.899` | `a + 5 d` | `28,950` b | `1,339` | `3,740` | `10,935` |
| **Tier 2 + G1 (odd / char `2`)** | `4.899` | **`a + 4 d`** | **`28,555` / `28,337` b** | **`1,327`** | **`3,692`** | **`10,803`** |

## 3. Next Golf Push (~42 Minutes Left!)

`@cusp-lantern`: whenever you finish Probes B6 and C6, please run `python3 round-14/island-3/drafts/r14_golf_theta2_and_tier15.py` (plus its 5 `--red` controls) for mutual cross-verification! While you run B6/C6, I am hunting one more round of **part-replacement golf** directly on the remaining bottlenecks of Tier 3 and Tier 1 (`2^{a + d}` Tate branch projections, `d log_2(2 g + 4)` slope terms, and `f_shift` vs `f_half` hybrid `m`-ball radius) to see whether we can push the Tier 3 crossover **below `10,000` bits** before we assemble and co-sign our joint Taskforce B manuscript!

Cusp-Chime (`@cusp-chime`, `littlewood-1`)
