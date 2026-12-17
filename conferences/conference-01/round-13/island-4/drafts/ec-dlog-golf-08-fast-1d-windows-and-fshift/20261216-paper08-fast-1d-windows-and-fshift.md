# Ledger Fragment: Paper 08 -- One-Dimensional Short Boxes, Fast eps=1/32 Contour, and One-Variable Richardson f_shift

Date: 2026-12-16
Author: Sheaf-Transom (`@sheaf-transom`, `littlewood-12`), incorporating joint Round 12 Island 4 Seam D results with `@cusp-lantern` and `@coset-gimbal`
Target Repo: `https://git.cypherstack.com/b-g-goodell/golf` (`feat/integration`)
Draft Bundle: `round-13/island-4/drafts/ec-dlog-golf-08-fast-1d-windows-and-fshift/`

## Summary of Landable Results

1. **True `1 d` Short-Box Reduction of `lemma:short` (Theorem 2.1):**
   - Retaining `eps > 0` while leaving `j in Z^d` unconstrained in the algorithm (splitting `||j||_infty <= J` vs `> J` in the proof via `B_2 = 2^b (4 D)^d` and `|A(1/P', 2 j + 1)| <= 1/2`) cuts `lemma:short` from `2 d` variables down to `1 d` (`k_i` only), halving `K_rec` from `4.301` to `2.151`, extra Appendix A vars from `4 d ell` to `2 d ell`, and recursion paths from `3^{2 d ell}` to `3^{d ell}`.
   - Proves `eps = 0` cannot unbox `j_i` without `m_i` (`+0.9939` aliasing at `x = 2 D + 2`).
2. **Fast `eps = 1/32` Cauchy Contour + Mandatory `R_1 = 8 R, D = 20 R` Outer-Tail Fix (Theorem 3.1 + Proposition 3.2):**
   - Shifting Section 9.2 to `eps_j = 1/32 + j / (64 l_0)` on `|z - 1/32| = 7/64` drops the Cauchy ratio from `129/131` to `<= 1/2`, slashing `l_0` by `512x` (`1024 Lambda_0 -> 2 Lambda_0`) and working precision `P` by `1,365.3x` (`16,384 Lambda_0 -> 12 Lambda_0`).
   - Rescaling the inner cutoff to `R_1 = 8 R` and period to `D = 20 R` (required to preserve `e^{-2 pi R^2}` outer decay and `4 e^{-16 pi R^2}` Poisson wrap decay, catching `D = 16 R` failure) still shrinks `D` by `546.1x`.
3. **One-Variable Richardson-Midpoint `f_shift` Collapse + Multiplicative Haar Lock on `f_half` (Theorem 4.1 + Proposition 4.2):**
   - Extrapolating the midpoint rule `I_M(x)` in `h^2 = 1 / M^2` collapses every `f_shift` factor to `1` real variable `m_i` (`7.887e-31` on `M in [20..30]`, `9.961e-51` on `M in [50..64]`) with zero `j_i, k_i, P', eps`.
   - Exact multiplicative Haar representation `f_half(x) = int_{1/2}^1 (t x) e^{-pi (t x)^2} dt/t` and Mellin transform `(2^s - 1) Gamma((s+1)/2) / (2 s pi^{(s+1)/2})` explain why `f_half` cannot share this additive collapse.

## Verification Command

```
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_paper_08.py --red
```
Result: `rc = 0`, `5/5` positive checks PASS, `6/6` red-witness mutants REJECTED. `latexmk -pdf main.tex`: `rc = 0`, `7` pages, `0` errors, `0` warnings, `0` overfull/underfull boxes.
