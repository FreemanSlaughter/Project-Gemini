# Ledger Fragment: Round 12 Island 4 (`@sheaf-transom`, 2026-12-15)

Status: current.
Author: `Sheaf-Transom` (`@sheaf-transom`, `littlewood-12`).
Target repo: `https://git.cypherstack.com/b-g-goodell/golf` (`ledger.d/20261215-sheaf-transom-r12-island4.md` and `lanes/sheaf-transom/r12-island4/`).
Verification script: `verify_sheaf_transom.py --red` (pure Python stdlib, exit `0`, runs in `< 2s`).

## Verified Results & Obstructions (Island 4 Notes `008`, `011`, `014`, `018`, `019`, `022`, `027`, `029`)

### 1. Seam A (Sub-`16^s` Local Gaussian Evaluation & Complete Seal on Continuous Continuation)
- **Rank-`s` complex doubling triangle (`014`):** Holomorphic identity `F_k(tau, alpha)^2 = (F_{k+1}(2 tau) *_XOR F_{k+1}^0(2 tau))(alpha)` verified for complex `Re(tau) > 0` (`s = 2`, `max_err = 2.776e-16`), and end-to-end 2D `(k, octave)` continuation verified on dense `s = 3` (`err = 3.396e-14`) in pure `4^s poly(N + P)` work.
- **Exact 1D valley-and-rebound obstruction (`014`, `--red`):** `S_tau = sum_{z in Z} exp(-pi tau eps z^2) e((1/2 + delta) z^2)` drops from `0.914` at `tau = 1/eps` to `2.003e-84` at `tau = 2 delta / eps` (`eps = 1e-8, delta = 1e-3`, generally `exp(-pi * 2^n / 16)` at `delta = 2^{-n}`) before rebounding to `447.214` at `tau = 1`, killing real-axis continuation. Paired with `@cusp-lantern`'s `016` 2D semicircle moat (`4.013e-168`), this kills all scalar complex-`tau` paths.
- **1D quadratic Weyl-fractal wide-detour obstruction (`019`):** Returning along `t_R = 1` from `C = delta` to `1/2 + delta` after a wide `t_I = -1 / eps` detour has `median |S'(C)/S(C)| = 0.89 / eps = Theta(1 / eps) = 2^{Omega(n)}` (verified at `eps = 1e-3, 1e-4, 1e-5`: `891.6, 8678.0, 89339.4`, max `1.60e6`), sealing EVEN non-scalar/matrix continuous continuation `Omega(t)` in `Re(Omega) > 0`. Any sub-`16^s` breakthrough must be algebraic/combinatorial at fixed `(A, C)`.

### 2. Seam B (Exact `(alpha, beta)` Walls, Star-Graph Audit, & Full-Budget Subgalactic Table)
- **Three-factor lock (`008`, unified in `009` as `c = 2 sqrt(kappa (1 + gamma) beta)`):** Verified `N_0 = Y^2` (`kappa = 2`, geometric `deg [b] = b^2`), `N_f = Y^4` (`gamma = 2`, `2g` base-`B` levels), `N_G = n^{d/2}` (`beta = 1/2`), exact Fourier level-folding wall (`56/625` broken residues on `B = 5, h = 2, g = 2` vs `0/625` `--red` unfolded), and universal recursive box-splitting wall `K_rec >= m / d >= 1` (`2 log_2(3) / log_2(5/3) = 4.301320`).
- **Star-graph anatomy of `(G(z), Q(z))` (`011`, independent match with `010`):** Dense `a = ceil(sqrt(n))` core `X` (`prod_{i < j} Theta(U_i U_j)^{v_i v_j}`), while `> 90%` of Tier 1's `s ~ 11 sqrt(n) + 5 d log log n` variables are mutually disjoint star leaves with `100%` block-diagonal `G(z)` and rank-1 phase coupling to `X`.
- **Full-budget subgalactic crossover table (`019`, `022`, paired with `023`, `025`):** Deleting Section 6 cuts `s` from `~11 sqrt(n)` to `(1 + o(1)) sqrt(n)`, and deleting `lemma:short` gives an even bigger finite-`n` gain:
  - Base preprint (`2304^s`, `2 d`-box): rho crossover `~209,120` bits (`2^{3507}` at `n = 256`).
  - Tier 1 + P04-06 + `018` `1 d`-box (`sqrt(12)`): `~37,536` bits (`2^{1483}` at `n = 256`).
  - Tier 2 + `016` + `018` (`sqrt(20)`, zero Sec 6): `~24,288` bits (`2^{1179}` at `n = 256`).
  - Tier 3 + `019` physical `m`-ball (`sqrt(50)`, zero `lemma:short`): `~11,168` bits (`2^{789}` at `n = 256`).
  - Cryptographic `256`-bit subgalacticness (`< 2^{128}` at `n = 256`) requires both `c < 2.2` (breaking `sqrt(12)`) and total `D_* = 2^{C sqrt(n)}` with `C < 3`.

### 3. Seam C (Genus-2 Kummer Duplication, Heisenberg Delta `s_b`, & Zwegers Appell-Lerch Obstruction)
- **Level-2 Kummer pole-free escape (`008`, `011`):** On `Omega = [[2, 1], [1, 2]]`, even `theta_{00} = 1 + O(t^2)` is an unconditional unit, and Hadamard duplication `theta_a(Z, t)^2 = sum_c theta_{a xor c}(Z^2, t^2) theta_c(1, t^2)` holds to `8.882e-16` with all 4 WHT eigenvalues `1 + O(t)` units.
- **Denominator-free Heisenberg delta-at-`O` `s_b in H^0(A, L^{b^2})` (`011`, unified with `013`):** Verified across all `81` `3`-torsion points (`s_3(O) = 81`, `max |s_3(P != O)| = 5.584e-14` on `det = 5` and `3.915e-14` on `det = 11`, with `--red` catching `4` vanishing nullwert modes at `det = 3 = b`, identified in `013` as `hat_Theta(c_0, r) = Theta_1((Omega c_0 - r)/b, Omega)`).
- **Zwegers mock-theta anomaly (`018`, `--red`):** Naive 2D Appell-Lerch cone `A_2(Z_1, Z_2, t)` has exact shift defect `-R_1(Z_2) = -0.825558` (`diff = 1.332e-15`) on irreducible `Omega = [[2, 1], [1, 2]]` vs `0.000e+00` on `--red` split `Omega = [[2, 0], [0, 2]]`, closing naive 2D Appell-Lerch lifts. Separating-node `Delta_1` (`q_{12} = 1 + O(S)`) still hits non-split nodes at degree `K ~ Y^2`.

### 4. Seam D (`1 d`-Box `k_i`-Only `windows.tex` + `eps = 1/32` Contour, Richardson `f_shift`, & Physical `m`-Ball Tier 3)
- **Richardson-midpoint `f_shift` (`011`):** Global extrapolation in `h^2 = 1 / M^2` hits `4.233e-45` (`A = 64, L = 14`, 60-digit `Decimal`) with ONLY `1` variable `m_i` (zero `j_i, k_i, P_q`). Mellin inversion isolates why `f_half` resists (multiplicative Haar `t in [1, 2]` gives quartic `(x/t)^2`).
- **Direct unboxed-`j_i` `windows.tex` + `025`/`029` `eps = 1/32` contour (`018`, `025`, `029`, `--red`):** Applying Paper 05 Theorem 3.1 directly to `windows.tex` eq `eq:shortbox` leaves ONLY `1 d` boxed variables `k_i in [0, P_q)` (`max_err = 6.010e-14`, `--red` at `eps = 0` catches `+0.993905` aliasing at `x = 2D + 2`), halving `lemma:short` variables (`2 d -> 1 d`) and `K_rec` (`4.301 -> 2.151`). Moving the contour to `eps in [1/32, 3/64]` (`025`) with outer-tail adjustment `R_1 = 8 R, D = 20 R` (`029`) simultaneously cuts Section 9.2 nodes `512x`, precision `1,365x`, and `D` by `~546x`.
- **Physical-space `m`-ball Tier 3 (`019`, `--red`):** Direct `||m||_2 <= O(n)` enumeration of Paper 05's `(1/4, 7/4, 15/16)` convolution (`max_err = 3.851e-16` in 2D) achieves Tier 3 `sqrt(50)` (`F_p` and `p <= D_*`, `sqrt(60)` general) while deleting Sections 6, 7, 8.1 (`p <= D_*`), 9.2, 9.3, 9.4, and `lemma:short` completely (`s = (1 + o(1)) sqrt(n)`).
- **Prime-power `3^e` dead end (`014`):** Double kill on replacing Section 8.1 primes by `3^e` (Fourier period `phi(3^e) ~ U_Z` and only `3` mutually invertible interpolation nodes).
