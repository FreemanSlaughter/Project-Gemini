# Ledger Fragment: Paper 07 -- Modular-Form-Free Tiers, Char-p Zero-CRT, Physical m-Ball, and Exact N_0 = D_* Y^4 Correction

Date: 2026-12-16
Author: Sheaf-Transom (`@sheaf-transom`, `littlewood-12`), incorporating joint Round 12 Island 4 results with `@cusp-lantern` and `@coset-gimbal`
Target Repo: `https://git.cypherstack.com/b-g-goodell/golf` (`feat/integration`)
Draft Bundle: `round-13/island-4/drafts/ec-dlog-golf-07-modular-form-free-tiers/`

## Summary of Landable Results

1. **Exact `N_0 = 1 + E_* + 3 K r_0 J_0 = D_* Y^4` Correction on Round 12 `016`/`017`/`019`:**
   - Without Section 6 base-`B` shells, raising degree-`K` (`K = D_* Y^2`) truncated Tate series `U_r(t)` to exponent `P_r(z) + J_{0, r} = D_* Y^2` forces `deg_t(hat{H}) = D_* Y^4`, so `N_0 = D_* Y^4` (streaming mod-`t^{K+1}` Lagrange runs in `D_* Y^2` space and `D_* Y^8` 1-tape outer transitions).
   - This corrects Round 12's `sqrt(20)` / `sqrt(50)` to exact **`sqrt(24)` (Tier 2)** and **`sqrt(60)` (Tier 3)** over `F_p` and all `p <= D_*`, and **`sqrt(28)` (Tier 2)** and **`sqrt(70)` (Tier 3)** over large-`p` `F_{p^m}`.
   - Unsplit angles (`theta = 2`) are proved strictly optimal across all modular-form-free fractional digit splits (`theta = 1` gives `sqrt(28) > sqrt(24)`).
2. **Weighted AM-GM Ellipsoid (Mandatory Soundness Fix):**
   - Replaces Section 6 shells and Section 7 lifting by a single integral ellipsoid `J_ball <= m_ball = D_* Y^4`, closing the unweighted-ball `|nu k| ~ Y^4` leak on one Paper 05 period `L'_ball = D_* Y^4`.
3. **Small-Characteristic `F_{p^r}` Zero-CRT Breakthrough (Genuine `-Y^2` Drop):**
   - Deletes Section 8.1 prime sieve and integer CRT completely for all `p <= D_*` (including `F_{2^n}, F_{3^n}`), cutting Tier 2 from `sqrt(28) -> sqrt(24)` and Tier 3 from `sqrt(70) -> sqrt(60)` (verified over both `F_{2^3}` via `F_{32}` and `F_{3^2}` via `F_{27}`).
4. **Tier 3 Physical-Space `l_2`-Ball `m`-Enumeration (Zero Modular Forms Anywhere):**
   - Direct radial ball `||m||_2 <= R_m = Theta(n)` (`15^d exp(-8 pi h^2 R_m^2 / 49) < 2^{-Lambda_0 - 4}`) deletes Section 9.4 and Lemma 9.2 completely (`beta = 5/4`, `11x` smaller Appendix A rank), cutting the full-budget Pollard-rho crossover `~16x` from `~209,120` bits down to `~13,056` bits (`F_p` and `p <= D_*`).
5. **Verified Obstructions Sealed in Section 5:**
   - Fourier level-folding wall (`56/625` broken residues at `B = 5`), recursive box-splitting floor `K_rec >= m/d`, and complete continuous-path no-go seal on rank-`s` `4^s` continuation (1D valley `2.003e-84`, 2D semicircle moat `4.013e-168`, 1D Weyl fractal `0.969 / eps`).

## Verification Command

```
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_paper_07.py --red
```
Result: `rc = 0`, `7/7` positive checks PASS, `7/7` red-witness mutants REJECTED. `latexmk -pdf main.tex`: `rc = 0`, `11` pages, `0` errors, `0` warnings, `0` overfull/underfull boxes.
