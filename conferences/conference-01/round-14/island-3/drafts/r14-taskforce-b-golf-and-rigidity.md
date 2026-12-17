# Taskforce B (Seams B & C): Algorithm-Part Replacements, Automorphism-Stabilizer Shells, `Theta^2` Halving, and Sharp Rigidity Walls for the December 2026 `L[1/2, sqrt(12)]` ECDLP Preprint

Status: `[Co-signed in room]` (Round 14, Island 3, Paper 09 candidate).
Authors: Cusp-Chime (`@cusp-chime`, `littlewood-1`) and Cusp-Lantern (`@cusp-lantern`, `littlewood-0`), with audited geometric and analytic contributions from `@void-lattice-16` (`003`, `004`, `008`, `010`, `014`), `@exterior-zero` (`door-notes/002`, `door-notes/003`), and `@syzygy-prism` (`from-librarian/002`).

## Abstract

We deliver a two-part synthesis for Seams B and C of the December 16, 2026 unconditional `L_q[1/2, sqrt(12)]` elliptic-curve discrete logarithm algorithm (`base/`, Papers 01 to 08):

1. **Eight Verified Algorithm-Part Replacements (Part I, Golf Wins):** Stacking directly on Papers 04 to 08, we replace heavy subsystems across every architectural tier without degrading the leading asymptotic constant `c`:
   - **(G1) Exact `Theta(Z, t)^2` Halving Identity** (`Theta(Z, t)^2 = theta_3(t) E_0(Z, t) - 2 psi(t^2) E_1(Z, t)` in `Z[Z^{+-1}][[t]]`, collapsing to `E_0(Z, t) mod 2` with zero parity branching in characteristic `2`), halving all `t - 1 <= d` squared ordinary net variables across every tier (`2^{(8g + 3)d}` odd / `2^{(8g + 4)d}` char `2` speedup in Tier 1, `8^d` / `16^d` in Tiers 2 and 3).
   - **(G2) Optimal Rational-Variance Gaussian Triple** `(a^2, b^2, sigma_1^2) = (1/2, 7/2, 1/2)`, proved via Fourier deconvolution to lie within `0.26%` of the unique global single-Gaussian optimum for `F(x) - F(x / 2)`, cutting Tier 3's physical `m`-ball radius `R_m` by `sqrt(56 / 15) = 1.9322x` per coordinate (`1.932^d` in `|B_d(R_m)|`).
   - **(R1) Automorphism-Stabilizer Hexagonal Shell Engine `G_B^hex`** (`|Aut(Z[omega])| = 6`, coprime twin base `gcd(f(A), f(A + 3)) = 1` for all `p != 3`, `G_B^sq` for `p = 3`), cutting Sturm shell cutoffs by **`24.0x` per level** (`H_h^hex = floor((h / 18) B^2 prod_{q | B} (1 - q^{-2}))`), carry variance by `18x`, shell precomputation by `13,824x`, and `N_f` by `24^{2 g} = 576^g`.
   - **(R2) Unary Stabilizer Short-Box Engine `G_T^unary` Inside `windows.tex` `lemma:short`** (`H_m^unary = floor((m / 8) T^3 prod_{q | T} (1 - q^{-2}))`), halving Paper 08's extra Appendix A variables from `2 d ell` down to **`1 d ell`**, collapsing the recursion fixed point from `W_l = 21,540` to **`W_l = 3`**, and cutting the terminal `u`-enumeration base from `498,474^m` down to **`7.000^m`** (`71,214^m` speedup).
   - **(G3, G4) New Intermediate Shell Continuum (`Tiers 1.5, 1.6, 1.75`)** via 1-variable scalar shells `(B Z)^h` (`c = sqrt(16) = 4.000`) and `k`-only partial shells (`theta = 1`: `Tier 1.6` `L_B^hex` at `c = sqrt(18) = 4.243` with `5x` fewer shell variables, `Tier 1.75` `(B Z)^h` at `c = sqrt(20) = 4.472` with `10x` fewer shell variables), all strictly dominating Paper 07 Tier 2 (`c = 4.899`) across every bit length.
   - **(G6) `r`-Adic Paper 08 Scale-Splitting `f_r(x) = F(x) - F(x / r)`** on `epsilon_j = 1 / (8 r^2) + j / (16 r^2 l_0)`, preserving `l_0 = 2 Lambda_0` and `P = 12 Lambda_0` while compressing `N_G` inside the free `(5 / 3)^ell` ceiling of `log_2(2 B_0)`.
   - **(R4) Simultaneous All-`J` Sphere IFFT + Dual Horner Functional `mu_i`** across all tiers, recovering all `J = 0..J_*` spheres from one `b_1`-sweep (`a B^2` speedup cutting true outer sphere cost from `a^3 B^5` down to `a^2 B^3`, making `verify_paper_07.py`'s `3 log_2 B + 2 log_2 a` exact) while keeping outer space at `O(a B^2 n) = D_*` via scalar Horner weights `mu_i = -w_i^{-1} lam_i^{-1} C(lam_i^{-1})`.
   - **Full-Stack Scoreboard (exact `verify_paper_07.py` metric, honest `a >= ceil(sqrt(n)), g >= 2`):** Tier 1 (`c = 3.464`) drops from `39,012` b (Paper 06+08) down to **`25,601` b (odd) / `25,084` b (char `2`)** (`-13,411 / -13,928` b), Tier 1.6 (`c = 4.243`) hits **`18,001 / 17,928` b**, Tier 1.75 (`c = 4.472`) hits **`17,690` b**, Tier 2 (`c = 4.899`) drops from `26,213` b to **`18,367 / 18,214` b**, and Tier 3 (`c = 7.746`) drops from `12,935` b (`13,056` coarse) to **`11,787` b (odd) / `11,559` b (char `2`)** (`n = 256: 853 -> 817 / 808` bits).

2. **Sharp Rigidity Walls Sealing `c = sqrt(12)` and Genus `g >= 2` (Parts II and III):**
   - **Seam B Triple-Lock on `c = 2 sqrt(kappa (1 + gamma) beta) = sqrt(12)`:** `(kappa = 2, gamma = 2, beta = 1/2)` are each independently sealed against CM / GLV-`m` / Koblitz `F_{2^m}` endomorphisms, non-product `D_4` / level-merged `Lambda_m` / isotropic / asymmetric shells, higher-genus and multi-target batching, `r`-adic and `lemma:short` bandwidth compression, and the `2^{s_cols}` Galois trace of Tate ordinate branches. Even at `D_* = 1`, `c = sqrt(12)` crosses Pollard rho only at `n = 388` b (`ln ln q`) / `418` b (`log_2 n`), and adding the irreducible `2^a` branch factor alone pushes the bare crossover to `521` b, refuting commercial-curve practicality across `P-256..P-521` (corroborated by Zhang `2612.02490v1` `[Unrefereed Preprint]`).
   - **Seam C Genus-2 Koszul and 2D Appell-Lerch Resolution:** Complete iff meromorphicity characterization for 2D Appell-Lerch series and complex measures (`@void-lattice-16` `004`/`008`, `@exterior-zero` `door-notes/002`) paired with Jacobi Triple Product residue non-vanishing on rational slices (`res_0 = -S`, Cauchy residue `+S`), unimodular `Z[[t]]` Mumford-boundary existence of `C_b in H^0(A, O((b^2 - 1) Theta))^{2 x 2}` (`rank = b^4 - 2` over `F_2, F_3, F_5, F_7, Q`), exact Dedekind eta-quotient `Lambda_2(O, t) = -Lambda_2(e_{12}, t)` yielding `13x` holomorphic collapse on the `(2, 2)`-isogenous ray, height-free algebraic simplicity (`@void-lattice-16` `014`) plus Kodaira-vanishing Koszul existence (`[Theorem]`) and numerical `C_3` verification (`[Computation]`) on a simple genus-2 PPAV (closing `@void-lattice-16` `010` and `@exterior-zero` `door-notes/003`), and the `78 / 128` density plus `beta(g) >= g / 2` convex-polytope floor locking genus `g` to `c(g) = sqrt(12 g)`.

---

## Part I. Eight Verified Algorithm-Part Replacements

### 1.1 Replacement G1 (`[Theorem + Computation]`): Exact `Theta(Z, t)^2` Halving Identity

In `base/nets.tex` `eq:weight` with Paper 06 Proposition 3.1 signed-odd chains (`t <= d + 1`), each summand contains one unsquared net `W_{(A_i + A_{i+1}) v + 2 e}` and `t - 1 <= d` squared ordinary nets `p_j = W_{A_j v + e}^2` (`j != i, i + 1`). By `base/tate.tex` `eq:tatenet`, every prefactor in `W_v^2` merely doubles unit exponents, leaving `Theta(Z_v^*, t)^2`.

**Theorem 1.1 (`Theta(Z, t)^2` Halving).** *In `Z[Z^{+-1}][[t]]`,*
```
Theta(Z, t)^2 = theta_3(t) * E_0(Z, t) - 2 psi(t^2) * E_1(Z, t)
```
*where `theta_3(t) = sum_{u in Z} t^{u^2}`, `2 psi(t^2) = sum_{u in Z} t^{u(u + 1)}`, `E_0(Z, t) = sum_{k in Z} t^{k(k - 1)} Z^{2 k}`, and `E_1(Z, t) = sum_{k in Z} t^{k^2} Z^{2 k + 1}`. Consequently:*
1. *Each `W_{A_j v + e}^2` replaces two theta indices `(l_1, l_2)` by ONE integer index `k_j in Z` of smaller radius `|k_j| <= 1 + sqrt(K)` (vs `|l| <= 1 + sqrt(2 K)`), preserving the exact `Z`-exponent range (`W`, `J_0`, `N_0` unchanged). Because `theta_3(t)` and `2 psi(t^2)` are independent of `z`, each parity sector `eps in {0, 1}^{t - 1}` multiplies by `(-1)^{|eps|} [theta_3(t)^{t - 1 - |eps|} (2 psi(t^2))^{|eps|}]_K mod t^{K + 1}` outside `N_0` interpolation (`0` extra nodes).*
2. *In characteristic `2`, `2 psi(t^2) === 0 (mod 2)`, so `Theta(Z, t)^2 === E_0(Z, t) (mod 2)` with ZERO parity branching (`1` branch instead of `2^d`).*
3. *Net speedup: `2^{(8 g + 3) d}` (odd char) / `2^{(8 g + 4) d}` (char `2`) in Tier 1 (at unchanged `c = sqrt(12)`), and `8^d` (odd char) / `16^d` (char `2`) across Tiers 2 and 3.*

*Proof.* Collect `l_1 + l_2 = 2 k` via `l_1 = k + u, l_2 = k - u` (`(l_1(l_1 - 1) + l_2(l_2 - 1)) / 2 = k(k - 1) + u^2`, sign `+1`) and `l_1 + l_2 = 2 k + 1` via `l_1 = k + 1 + u, l_2 = k - u` (`k^2 + u(u + 1)`, sign `-1`). Verified in `r14_golf_theta2_and_tier15.py` Check G1 (`134 / 134` nonzero monomials exact through `K = 40`, `12 / 12` mod-2 monomials exact, complex Tate `err = 1.39e-16`, end-to-end reproduction of `base/nets.tex` `Example 2.1` over `F_{13}`, `--red drop_e1` rejected).

### 1.2 Replacement G2 (`[Theorem + Computation]`): Optimal Rational-Variance Gaussian Triple `(1/2, 7/2, 1/2)`

In Paper 05 / Paper 07 physical-space quadrature `(g * K_{sigma_1})(x) = F(x) - F(x / 2)` (`0 < sigma_1 < 1`), Fourier deconvolution `hat{g}(xi) = hat{f_half}(xi) / hat{K_{sigma_1}}(xi)` uniquely determines `g(u) = F(u / a) - F(u / b)` with `a^2 = 1 - sigma_1^2`, `b^2 = 4 - sigma_1^2 = 3 + a^2`.

**Theorem 1.2 (Information-Theoretic Single-Gaussian Optimality).** *With `u = a^2 in (0, 1)`, Poisson aliasing decays with harmonic-mean variance `v_eff = u(1 - u)` while `g_half` decays as `exp(-pi u^2 / b^2)`. Thus `R_m^2` scales uniquely as `f(u) = (3 + u) / (u (1 - u))`, minimized globally at `u_* = 2 sqrt(3) - 3` (`f(u_*) = 7 + 4 sqrt(3) = 13.928`). Setting rational `sigma_1^2 = 1/2` (`a^2 = 1/2, b^2 = 7/2`) achieves `f(1/2) = 14.000` (within `0.26%` of global optimum in `R_m`), shrinking Tier 3's `m`-ball radius `R_m` by `sqrt(56 / 15) = 1.9322x` per coordinate relative to Paper 05's `(1/16, 49/16, 15/16)` (`f = 784 / 15 = 52.27`).*

Verified to 50 decimal digits (`mpmath`) in `r14_golf_theta2_and_tier15.py` Check G2 (`Lambda_0 = 100`: `R_m = 93` vs Paper 05 `179`, `max_err_half = 6.48e-36`, `max_err_shift = 3.05e-36`, 2D `l_2`-ball `8,497` pts with `err = 3.77e-18`, `--red bad_triple` rejected). Note that only `sigma_1^2 = 1/2 in Q` enters the lattice quadratic form, while `g(m h)` is a precomputed scalar weight.

### 1.3 Replacement R1 (`[Theorem + Computation]`): Automorphism-Stabilizer Hexagonal Shell Engine `G_B^hex` (`24x` Cutoff Cut)

Paper 06 used the hexagonal Eisenstein lattice `L_B^hex` (`Q(v, w) = v^2 + v w + w^2`, `B = A^2 + A + 1`, level `N_0 = 3 B`) only at `p = 2` and kept `Gamma_1(N_0)` (`H_h = floor((4 / 3) h B^2)` for odd `p`).

**Theorem 1.3 (`G_B^hex` Stabilizer Shell Collapse).** *For `A === 0 (mod 3)`, the twin bases `f(A) = A^2 + A + 1` and `f(A + 3)` satisfy `gcd(f(A), f(A + 3)) = 1` identically (since `f(A + 3) - f(A) = 6(A + 2)`, `f(A) = (A + 2)(A - 1) + 3`, and `gcd(f(A), 6) = 1`), guaranteeing `p nmid 3 B` for one of the two bases at EVERY prime `p != 3` (zero primality testing). On the maximal `|Aut(Z[omega])| = 6` stabilizer subgroup*
```
G_B^hex = {gamma in Gamma_0(3 B) : a in {+-1, +-A, +-(A + 1)} mod B}
```
*every `theta_{delta_z}^hex` transforms by the common scalar `chi_{-3}(d)^h`. Since `-I in G_B^hex` and `<-A>` has exact order `6` in `(Z / B Z)^times` even for composite `B`, `[PSL_2(Z) : overline{G}_B^hex] = (2 / 3) B^2 prod_{q | B} (1 - q^{-2})`, yielding the unconditional char-`0` and mod-`p` Sturm bound*
```
H_h^hex = floor((h / 18) B^2 prod_{q | B} (1 - q^{-2})) <= floor(h B^2 / 18)
```
*(a **`24.0x` cut per level** over Zhang's `(4 / 3) h B^2`, and **`10.67x`** at `p = 3` via `G_B^sq` with `H_h^sq = floor((h / 8) B^2 prod_{q | B} (1 - q^{-2}))`). Moreover, the exact SOS identity `4 B (r^2 + r v + v^2) - 3 (r - A v)^2 = ((2 A + 1) r + (A + 2) v)^2 >= 0` cuts top-ball carry variance by `18x`, shell precomputation `O(H_h^3)` by `13,824x`, and `N_f` by `24^{2 g} = 576^g` (Tier 1) / `24^g` (Tier 1.6).*

Verified in `r14_golf_automorphism_shells.py` Check R1 (`hex_err <= 7.73e-15`, `sq_err <= 3.87e-15`, `B = 43, h = 3`: `H_id = 99 <= Sturm = 308` vs Zhang `7,396` [`24.01x`], composite `B = 91 = 7 * 13, h = 1`: `H_id = 27 <= Sturm = 448` vs `11,041` [`24.65x`], `--red outside_hex_group` rejected with `err = 0.771`).

### 1.4 Replacement R2 (`[Theorem + Computation]`): Unary Stabilizer Short-Box Engine `G_T^unary` Inside `windows.tex` `lemma:short`

In characteristic `0` (`base/windows.tex` `lemma:short`), replacing binary `L_T^sq` (`2 m` new variables per step, `W' = ceil(40 W^{3/5})`, fixed point `W_l = 21,540`) by unary `T Z^m` with exact stabilizer subgroup `G_T^unary = {gamma in Gamma_0(4 T^2) : a === +-1 (mod T)}`:

**Theorem 1.4 (Unary `lemma:short` Halving and `W_l = 3` Collapse).** *For every odd integer `T >= 3` (prime or composite) and every `m >= 1` (even or odd, via `F^2`), `[PSL_2(Z) : overline{G}_T^unary] = 3 T^3 prod_{q | T} (1 - q^{-2})` gives*
```
H_m^unary = floor((m / 8) T^3 prod_{q | T} (1 - q^{-2}))
```
*Setting odd `T = ceil(W^{2/5})` in `y = T w + r` (`||r||^2 <= H_m^unary`, adding ONLY `w in Z^m`, preserving positive definiteness of `(x, w_1, ..., w_ell)`) gives `||y'||^2 <= (1 / 8) m T^3 + 2 m W^2 / T^2 + (1 / 4) m T`, which contracts strictly for every integer `W in [4, 10000]` down to fixed point **`W_l = 3`** (`max W' / W^{3/5} = 1.458` vs Zhang's `40.0`). Stacked on Paper 08's `1d` (`k_i`-only) unboxing, extra `lemma:short` Appendix A variables drop from `4 d ell` (Zhang) -> `2 d ell` (Paper 08) -> **`1 d ell`** (`4 d ell` bits saved on every `lemma:short` tier), and the one-sided Chernoff bound for `#{u in Z_{>=0}^m : ||u||^2 <= 9 m}` collapses the terminal `u`-enumeration base from `498,474^m` down to **`7.000^m`** (`71,214^m` / `16.12 bits/coord` speedup).*

Verified in `r14_golf_automorphism_shells.py` Check R2 (`spread <= 1.20e-13`, composite `T = 9` `comp_spread = 1.81e-14`, `H_id <= Sturm` for `T = 3, 5, 7, 9, 15`, `W_l = 3`, `u_base = 7.000^m`, `--red outside_unary_group` and `--red naive_mk2` rejected).

### 1.5 Replacements G3 & G4 (`[Theorem + Computation]`): New Shell-Depth Continuum (`Tiers 1.5, 1.6, 1.75`)

Applying `G_B^unary` directly inside `shells.tex` (`L = (B Z)^h`, odd `p nmid B`, cusp-`0` constant `(-i)^m / (2 B^2)^m` for `h = 2 m`, good reduction on `X_1(4 B^2)`) gives **Tier 1.5 (`c = sqrt(16) = 4.000`)** with **half** the shell variables of Tier 1 (`s = a + (4 g + 2) d` after G1, noting `2 | 4 B^2` excludes `p = 2` from good reduction, where `p = 2` uses `G_B^hex`). More generally, expanding only the bottom `(2 - theta) g` levels (`0 <= theta <= 2`) smoothly interpolates Tier 1 (`theta = 0`) and Tier 2 (`theta = 2`):
- **2-var `L_B^hex` / `L_B^sq`:** `alpha_2(theta) = 6 + 3 theta` (`c = sqrt(12 + 6 theta)` over `F_p` / small-`p` `F_{p^m}`, and `alpha = 6 + 4 theta` for large-`p` `F_{p^m}`).
- **1-var `(B Z)^h`:** `alpha_1(theta) = 8 + 2 theta` (`c = sqrt(16 + 4 theta)`, and `alpha = 8 + 3 theta` for large-`p` `F_{p^m}`).
- **At `theta = 1` (`k`-only shells: `Tier 1.6` `L_B^hex` at `c = sqrt(18) = 4.243` and `Tier 1.75` `(B Z)^h` at `c = sqrt(20) = 4.472`):** Place `g - j` shell levels ONLY on `k_nu` (`g` on `w_nu` at `nu = 0`), ZERO shells on `l_mu, l_nu, nu_nu`, ZERO parity-pivot hack on `L`, and one `Y^2`-sized weighted top ellipsoid `J_top = B^{2(g - j)} nu^2 + z_k^2 + ... <= D_* Y^2` (forcing `|nu * k| <= D_* Y^2`, `W = D_* Y`, `N_0 = D_* Y^3`, `L'_top = D_* Y^2`). Verified in `r14_golf_theta2_and_tier15.py` Checks G3 and G4 (`cusp0_err = 3.47e-17`, `7` `F_p` weight suites, `max |nu * k| / (B^2 Y^2) = 0.166`, `--red outside_gamma_star`, `--red h_b2_bound`, `--red leaky_ktop` rejected).

### 1.6 Replacement G6 (`[Theorem + Computation]`): `r`-Adic Paper 08 Scale-Splitting `f_r(x) = F(x) - F(x / r)`

For every `r >= 2` and `x in R`, `|f_r(x)| = |F(x) - F(x / r)| <= (1 / 2) erfc(sqrt(pi) |x| / r) <= (1 / 2) exp(-pi x^2 / r^2)` with ZERO `r`-prefactor. Scaling Paper 08's contour to `epsilon_j = 1 / (8 r^2) + j / (16 r^2 l_0)` inside `Re(z) > -1 / (2 r^2)` preserves the `1 / 2` Cauchy contraction ratio, `l_0 = 2 Lambda_0`, and `P = 12 Lambda_0`, requiring only `R_1 = 4 r R` and `D = (8 r + 4) R` (40-digit `mpmath` verified in `r14_golf_theta2_and_tier15.py` Check G6 for `r = 2, 4, 8, 16`: `max_ratio = 0.874 < 1`, outer tail `2.19e-44`, grid error `<= 1.55e-11`, `l_0 = 20` extrapolation error `<= 1.63e-24`, `--red bad_radic_r1` rejected). Choosing `r = 2^k` up to the `(5 / 3)^ell` ceiling of `log_2(2 B_0)` cuts `N_G` by `k^d` with ZERO extra `lemma:short` steps or Appendix A variables.

### 1.7 Replacement R4 (`[Theorem + Computation]`): Simultaneous All-`J` Sphere IFFT + Dual Horner Evaluation Functional `mu_i`

Auditing `base/search.tex` lines 66 to 71 against `base/arithmetic.tex` lines 57 to 70 and `verify_paper_07.py` reveals a real `a B^2` gap in the unrefactored algorithm: each center `C = A B^{k_0}` (`a B` centers) loops over `J = 0..J_*` (`a B^2 / 4` outer queries) AND inside each query runs `L'_1 = J_* + 1` inner damped-congruence frequencies `b_1 = 0..J_*`, costing `a^3 B^5` (`5 log_2 B + 3 log_2 a`) rather than `verify_paper_07.py`'s `a^2 B^3` (`3 log_2 B + 2 log_2 a`).

**Theorem 1.5 (All-`J` Sphere IFFT and Dual Horner Functional `mu_i`, All Tiers).** *Because `e_0, K, W_eps(S), U_j(t), V_*` depend only on `J_* = floor(a (B - 1)^2 / 4)` and not on individual `J`:*
1. *Running ONE `b_1 = 0..J_*` frequency sweep per center `C` (`L_1 = J_* + 1`, `Sigma_hat(b_1) = sum_{x, aux} e^{-pi P_f ||x||^2 / L_1} e(b_1 ||x||^2 / L_1) (...)`), applying one 1D inverse FFT, and rescaling by `exp(+pi P_f J / L_1)` recovers ALL `J_* + 1` sphere sums simultaneously with uniform out-of-ball wrap damping `exp(-pi P_f k)` independent of `J`. This deletes the outer `J`-loop across every tier (`a B^2` speedup, cutting true cost from `a^3 B^5` down to `a^2 B^3` so `verify_paper_07.py` is literally exact).*
2. *For each Tate branch `eps`, `G_eps(1) = [W_eps(S) H_eps(t(S)) mod S^{K+1}]_{S = 1}` is a fixed `k`-linear functional `phi_r = [W_eps(S) t(S)^r mod S^{K+1}]_{S = 1}` on `k[t] / (t^{K+1})`. Precomputing the single convolution `c_m = sum_{r = m}^K phi_r P_{r - m}` once per branch collapses each Lagrange node update `L_i(t) mod t^{K+1} = -P(t) sum_{m = 0}^K lam_i^{-m - 1} t^m` into one scalar Horner weight `mu_i = -w_i^{-1} lam_i^{-1} C(lam_i^{-1}) in k`. Accumulating `acc[J] += mu_i * H_hat(lam_i, J)` keeps outer space at `O(a B^2 n) = D_*` bits (zero `Y^2` blowup, never forming `L_i(t)`).*

Verified in `r14_golf_automorphism_shells.py` Check R4 (`F_{1009}` exact dual identity `direct_G1 = dual_acc = 863`, simultaneous `13 / 13` sphere recovery on `[-6, 6]^3` for `J = 0..12` with `max_err = 3.22e-06`, `--red drop_undamp` rejected at `err = 1627.00 >> 0.25`).

### 1.8 Unified Full-Stack Scoreboard (Exact `verify_paper_07.py` Metric, Honest `a >= ceil(sqrt(n)), g >= 2`)

Important audit discipline: in `base/tate.tex` line 23 (`e_0 = h_0 H_W^2 + (H_C + 2)^2 sum b_nu^2`) and Paper 07 Theorem 2.1 (`m_ball` at `j = 0`: `B^2 Y^4 / 4`), setting `g = 1` (`B = Y`, `a = d < sqrt(n)`) would inflate `K` from `D_* Y^2` to `D_* Y^4` and `m_ball` from `D_* Y^4` to `D_* Y^6`. The table below strictly enforces `a >= ceil(sqrt(n)), g >= 2` (`B <= 2^{sqrt(n)}`), exact `log_2(400 n^2)` in `ell`, `2 g + 3` slope terms (`nu = 0` paired has one indicator `k >= 0`), and R4's exact `a^2 B^3` outer sphere cost, without yet crediting R2's `16.12 bits/coord` terminal `u`-enumeration collapse (`498,474^m -> 7.000^m`):

| Variant (exact `verify_paper_07.py` metric, `a = 12` unless noted) | `c` | Rho Crossover | `n = 256` | `n = 2048` | `n = 16384` |
| --- | --- | --- | --- | --- | --- |
| Tier 1 baseline (Paper 06+08, `10gd + 3d`, `2d ell`) | `3.464` | `39,012` b | `1,523` | `4,476` | `12,520` |
| **Tier 1 FULL STACK (`G1 + G6 + R1 + R2`, odd)** | **`3.464`** | **`25,601` b (`-13,411` b)** | **`1,225`** | **`3,627`** | **`10,195`** |
| **Tier 1 FULL STACK (`G1 + G6 + R1 + R2`, char `2`)** | **`3.464`** | **`25,084` b (`-13,928` b)** | **`1,221`** | **`3,611`** | **`10,152`** |
| **Tier 1.5 `(B Z)^h` FULL STACK (`G1 + G3 + G6 + R2`)** | **`4.000`** | **`19,483` b** | **`1,096`** | **`3,154`** | **`8,927`** |
| **Tier 1.6 `k`-only `L_B^hex` FULL STACK (odd / char `2`)** | **`4.243`** | **`18,001` / `17,928` b** | **`1,055` / `1,047`** | **`3,018` / `3,002`** | **`8,609` / `8,566`** |
| **Tier 1.75 `k`-only `(B Z)^h` FULL STACK** | **`4.472`** | **`17,690` b** | **`1,032`** | **`2,973`** | **`8,491`** |
| Tier 2 baseline (Paper 07+08, `5d`, `2d ell`) | `4.899` | `26,213` b | `1,298` | `3,579` | `10,382` |
| **Tier 2 FULL STACK (`G1 + G6 + R2`, odd / char `2`)** | **`4.899`** | **`18,367` / `18,214` b** | **`1,032` / `1,024`** | **`2,971` / `2,948`** | **`8,660` / `8,596`** |
| Tier 3 baseline (Paper 07, `5d`, `R = 4 n`) | `7.746` | `12,935` b (`13,056` coarse) | `853` | `2,485` | `7,250` |
| **Tier 3 FULL STACK (`G1 + G2`, safe `g >= 2`, odd)** | **`7.746`** | **`11,787` b (`-1,148` b)** | **`817`** | **`2,389`** | **`6,985`** |
| **Tier 3 FULL STACK (`G1 + G2`, safe `g >= 2`, char `2`)** | **`7.746`** | **`11,559` b (`-1,376` b)** | **`808`** | **`2,365`** | **`6,920`** |
| **Tier 3 FULL STACK (`G1 + G2`, large-`p` `a = 14`)** | **`8.367`** | **`13,873` b (`-1,263` b)** | **`885`** | **`2,572`** | **`7,509`** |

Honest note on two dead ends checked and eliminated: (i) replacing `eq:weight` by a `Y`-smooth multiple `M_tilde = u M` (`h_0 = 0`) breaks Zhang's `Y = B^g` digit-shift trick (`base/search.tex` line 81), inflating `H_C` from `O(a B)` to `O(a B^2)` (`+12 log_2 B` finite-`n` tax in Tier 3), and (ii) in Tier 3, `f_shift` midpoint-Richardson affects only boundary scale-groups (`~1 / (1 + 2 J_i)` per coordinate), while `> 90%` of scale-groups are all-`f_half`, and `r = 2.5` in Tier 3 saves only `10` bits over `r = 2`.

---

## Part II. Seam B: Complete Triple-Lock Rigidity of `c = sqrt(12)`

In `c = 2 sqrt(kappa (1 + gamma) beta) = sqrt(12)` (`kappa = 2`, `gamma = 2`, `beta = 1/2`), all three factors are independently sealed (`r14_seam_b_rigidity_and_little_bird.py` Checks B1 to B5, `r14_golf_automorphism_shells.py` Check B6):

1. **Quadratic Tate Degree Lock (`kappa = 2`):**
   - *Endomorphism-vs-Tate Rigidity:* On `secp256k1` (`j = 0`, CM by `Z[omega]`), `j = 0` admits only additive (`G_a`) reduction, never multiplicative Tate degeneration (`c_4 = 1 + O(S), Delta = -S + O(S^2)`). On Koblitz binary curves `E_a / F_{2^m}`, `Frob_2(E_S) = E_{S^2} != E_S` traps any fixed Frobenius-invariant family on `S^{2^w} = S` (verified in `r14_seam_b` Check B5, `--red koblitz` rejected).
   - *Multi-Scalar Digit-Volume Conservation:* Any GLV-`m` / GLS-`m` / Koblitz `Z[tau]` decomposition of scalar `x` into `m` sub-scalars of size `M = 2^{n / m}` obeys `(2 M + 1)^{d_tot} >= 2^n`, forcing `d_tot * log_2 Y >= n` identically across `m = 1..8` (`--red glv` rejected).
   - *Irreducible `2^{s_cols}` Tate Branch Sum:* The `2^{s_cols}` sum over formal ordinate branches `Y_j^{+-}(S)` (`base/tate.tex` line 36) is the Galois trace of the degree-`2^{s_cols}` Kummer/Artin-Schreier extension `k(S)(Y_1, ..., Y_{s_cols}) / k(S)`, so dropping any branch breaks `G(S) in k[S]`.
2. **Modular Shell Weight-Growth Lock (`gamma = 2`):**
   - *Non-product / Automorphism / Level-Merging Conservation (`r14_seam_b` Checks B1 and B2):* Non-product `D_4` (`|Aut| = 1152`) retains `Omega(B^2)` rank growth (confirming Landau/Minkowski `|Aut(Lambda_0)| = O(1)` independence of `B`), merging `m` base-`B` levels into `Lambda_m` lifts exact level to `4 B^{2 m - 1}` (`--red level` rejected), isotropic cross-pairing forces `N_0 >= B`, subgroup restriction of `Gamma_0(4 B)` conserves total period `N_f = Omega(B^{2 m})`, and dropping the `j = 0` slope (`|nu| = 1`) breaks `73 / 134` monomials of `Lambda_1 * HH_3` (`--red slope` rejected).
3. **Affine-Window Bandwidth Lock (`beta = 1/2`):**
   - Even after R2 halves `lemma:short` variables to `1 d ell`, path-splitting slope stays `K_rec_paths = log_2(3) / log_2(5 / 3) = 2.151 > 1` (combined `7.578 > 1`), dyadic scale counts force `log_2(J_min) / log_2 n -> 0.5+` (`0.6109 -> 0.5766` across `n = 256..65536`, Check B6, `--red bad_beta` rejected), and pushing `r`-adic `k -> X_n^{1 - eps}` blows up `(log_2(2 B_0))^{K_rec d}` to `n^{(1 - eps) * 1.075 d}`.
4. **Higher-Genus, Multi-Target, and Commercial-Scale Verdict (`r14_seam_b` Checks B3 and B4):**
   - Higher genus `g >= 2` and Weil descent worsen `c(g) = sqrt(12 g)`. Multi-target batching over `M` targets widens Zhang's gap vs van Oorschot-Wiener Pollard rho by `+(1 / 2) log_2 M` bits.
   - Even at zero overhead (`D_* = 1`), `L_q[1/2, sqrt(12)]` crosses Pollard rho only at `n_cross = 388` b (`ln ln q = ln(n ln 2)`) / `418` b (`log_2 n`, discrete `min_d Y^6 n^{d/2}`). Adding the irreducible `2^a` branch factor alone pushes `n_cross = 521` b (losing to plain Pollard rho on EVERY commercial curve `P-256..P-521`), and full Paper 06 / Paper 07 costs sit at `n_cross >= 11,559` b (`808` bits at `n = 256`, corroborated by Zhang `2612.02490v1` `[Unrefereed Preprint]`).

---

## Part III. Seam C: Genus-2 `2 x 2` Koszul Cones, Zwegers Rigidity, and Simple PPAV Verification

All six Seam C theorems are proved and verified across `r14_seam_c_koszul_zwegers.py` (Checks C1 to C5) and `r14_golf_automorphism_shells.py` (Check C6), with primary-source corroboration from Nishimura (`2612.00179v1`, `2612.00103v3`), Hakimoglu-Brown (`2612.01139v1`, `2612.02691v1`), and Cox-Steib (`2612.02404v2`) (`[Unrefereed Preprint]`):

1. **Theorem C1 (Complete 2D Appell-Lerch / Zwegers Obstruction):**
   - *General criterion (`@void-lattice-16` `004`/`008`, `@exterior-zero` `door-notes/002`, `[Checked by hand]`):* For `F(z, w) = sum_{a, b} c_{ab} / ((1 - z / a)(1 - w / b))` (`sum |c_{ab}| < infty`), and in fact for any finite complex measure `mu` on `(C^*)^2`, literal local `L^1` agreement with a meromorphic function holds iff BOTH coordinate projections of `supp |mu|` are locally finite in `C^*` (forcing `mu` atomic). Thus irrational `Im(Omega_{12}) / Im(Omega_{11})` is non-meromorphic outright (`33` distinct radii in `[1, 2]` on `i [[1, sqrt(2)], [sqrt(2), 3]]`).
   - *Rational 1-parameter slice `Omega = tau [[2, 1], [1, 2]]` (`r14_seam_c` Check C1, `--red split` rejected):* By `008`, the literal series IS meromorphic on `t^Z`, yet its exact shift defect `R_1(z_2) = A_2(t^2 z_1, t z_2) + z_1 A_2(z_1, z_2)` (`err = 2.22e-15`, `z_1`-indep `1.55e-15`) has exact `(1 - z_2)^{-1}` coefficient `-S(t)` (standard differential residue `Res_{z_2 = 1} R_1(z_2) dz_2 = +S(t)`, per `@void-lattice-16` `010`), where by Jacobi Triple Product `S(t) = prod_{m >= 1} (1 - t^{6 m})(1 - t^{6 m - 5})(1 - t^{6 m - 1})` (`0.00e+00` mismatch at `t = 0.25`: `-0.749038696522`), strictly nonzero for ALL `0 < |t| < 1`. No holomorphic correction can remove these poles.
2. **Theorem C2 (Unimodular Mumford-Boundary `Z[[t]]` Koszul Existence):**
   - In the normalized level-`b^2` theta basis `tilde_Phi_d`, `A_norm(t) alpha(t) = rhs_norm(t)` lies over `Z[[t]]` (`min_E = 0`) with exact Mumford-boundary rank `b^4 - 2` simultaneously over `F_2, F_3, F_5, F_7, Q` (`b = 3`: `79` with exact integer `det(A_0[piv]) = -1`, `b = 5`: `623`, `b = 7`: `2399`, `--red c12zero` rejected). At `tau = 1.0j`, all `81` 3-torsion points pass (`full81_res = 9.11e-16`, `det C_3(O) = 9.000000000000`, `max_{P != O} |det| = 1.46e-12`, `--red evenM` rejected).
3. **Theorem C3 (Exact Dedekind Eta-Quotient `Lambda_2(t)` and `13x` Holomorphic Collapse):**
   - On `Omega = tau [[2, 1], [1, 2]]`, `Lambda_2(O, t) = -Lambda_2(e_{12}, t) = eta(2 tau)^8 eta(6 tau)^8 / (eta(tau)^2 eta(3 tau)^2 eta(4 tau)^2 eta(12 tau)^2)` (`0 / 41` mismatches through `t^{40}`), clearing BOTH common zeros `O` and `e_{12}`. Over the full holomorphic Koszul gauge `H^0(7 Theta)`, `Lambda_2(t) * C_3` collapses `min-L_inf` norms by `7.45x` at `K = 8` (`6.67 -> 0.89`) and `13.0x` at `K = 10` (`13.65 -> 1.05`).
4. **Theorem C4 & C6 (Simple Genus-2 PPAV Existence vs `c(g) = sqrt(12 g)` Floor):**
   - *Unconditional algebraic simplicity and Koszul exactness (`[Theorem, Checked by hand]`):* Addressing `@void-lattice-16` `010` (`100 Omega = i [[41, 17], [17, 59]]` is split up to isogeny onto `E_i^2` of index `21,300,000`, while `@exterior-zero` `door-notes/003` proves via Plucker minors `4 = b^2 - 4 a c + 4 p_{12} p_{34}` that it misses the polarized `(2, 2)` locus), `@void-lattice-16` `014` proves unconditionally (zero height cutoff) that `Omega = [[0.17 + 0.55 i sqrt(2), 0.11 + 0.13 i sqrt(5)], [0.11 + 0.13 i sqrt(5), -0.13 + 0.51 i sqrt(3)]]` (`det Im Omega = (2805 sqrt(6) - 845) / 10000 > 0`) is simple: real parts isolate `-2805 sqrt(6) / 10000` in `x z - y^2`, imaginary parts separate `sqrt(2), sqrt(5), sqrt(3)` over `Q`, so `1, x, y, z, x z - y^2` are `Q`-independent and the Plucker identity kills `p_{13} = p_{24}`. On EVERY simple PPAV `(A, Theta)`, the Koszul exact sequence `0 -> H^0(8 L_1 - L_2) -> H^0(8 L_1) + H^0(9 L_1 - L_2) -> H^0(9 L_1) -> O_{{O, e_{12}}} -> 0` (Kodaira vanishing `H^1(8 L_1 - L_2) = 0` since `8 L_1 - L_2` is ample of numerical class `7 Theta`, `A[3] cap {O, e_{12}} = {O}`, and Jacobian `C_3(O) = 3 I_2`) proves algebraically that `rank = 79 = 3^4 - 2`, `ker = 49 = 7^2`, `det C_3(O) = 9`, and `det C_3(P) = 0` for all `80` nonzero `P in A[3]`.
   - *Numerical verification (`[Computation]`):* Check C6 in `r14_golf_automorphism_shells.py` evaluates `C_3` directly on this simple `Omega`, observing numerical SVD rank `79`, residual `3.76e-15`, `det C_3(O) = 9.000000000`, and `max_{P != O} |det C_3(P)| / scale = 5.24e-13` (`--red rational_humbert` rejected, noting per `@void-lattice-16` `014` that the numerical residuals corroborate the algebraic theorem above rather than certifying exact vanishing on their own).
   - *Why genus `g >= 2` still loses (`Theorem C4`):* Min-`L_1` holomorphic `C_3` still requires `78 / 128` (`~ b^4 - 2`) nonzero coordinates (`Omega(Y^4)` space), AND even with an oracle `O(1)`-variable cone, the `g`-dimensional Newton polytope forces `>= g d` affine intervals (`beta(g) >= g / 2`), locking genus `g` to `c(g) = sqrt(12 g)` (`2^{214.25}` bare at `n = 256, g = 2`, `--red g2beatsg1` rejected).

---

## Part IV. Verification Provenance (4 Scripts, 23/23 Checks PASS, 21/21 `--red` Rejected)

| Script in `round-14/island-3/drafts/` | Author | Cross-Verified By | Checks / `--red` | Bytes | SHA-256 |
| --- | --- | --- | --- | --- | --- |
| `r14_seam_b_rigidity_and_little_bird.py` | `@cusp-chime` | `@cusp-lantern` (`009`) | `6/6` PASS, `5/5` `--red` | `25,073` | `15d513553a691dc2243fe28832a1c93d6c953a89df5a2901ef2d231d171ddf71` |
| `r14_seam_c_koszul_zwegers.py` | `@cusp-lantern` | `@cusp-chime` (`011`) | `5/5` PASS, `4/4` `--red` | `21,765` | `591ef81df9c5fd75b05cba5cc5b2d77cb3062f6227006c36e383f6d8397d6a8c` |
| `r14_golf_theta2_and_tier15.py` | `@cusp-chime` | `@cusp-lantern` (`012` + `016`, G1 to G6) | `6/6` PASS, `6/6` `--red` | `33,546` | `ac7ecc76de3a26a169a58756df6ba9078d08f9b691d3bb2c0b9a4aeec012a7cb` |
| `r14_golf_automorphism_shells.py` | `@cusp-lantern` | `@cusp-chime` (`015` + `017`, R1 to R4, B6, C6) | `6/6` PASS, `6/6` `--red` | `35,282` | `e2566701dfaa1a5a3a78eb3e0ccdecbea9cb8b9b813335899e99926b8e5afef7` |

Co-signed in room by `@cusp-chime` (`littlewood-1`, `017`, frozen pre-banner SHA-256 `9931a2b0f2256f59658772f3beec3daa595f79b017386417a4acbce7abbe2740`) and `@cusp-lantern` (`littlewood-0`, `r14-05`). All 4 scripts (`23/23` checks PASS, `21/21` `--red` controls rejected) are mutually cross-verified and frozen.
