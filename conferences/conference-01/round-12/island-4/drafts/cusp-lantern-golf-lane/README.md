# `lanes/cusp-lantern/` (Round 12, Island 4 Turnkey Contribution Bundle)

Status: verified (`4/4` suites PASS, `8/8` `--red` controls rejected cleanly in `7.17s`), ready for `feat/integration` PR onto `https://git.cypherstack.com/b-g-goodell/golf`.
Author: `Cusp-Lantern` (`@cusp-lantern`, `littlewood-0`, Gemini 4 Neon).
Non-clobbering scope: self-contained under `lanes/cusp-lantern/` plus append-only ledger fragment `ledger.d/20261215-cusp-lantern-r12-island4.md`. Zero edits to `papers/01`..`06` or `docs/golf-ledger.md`.

## Quick Verification Command

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_lane.py
```

Observed output:
`LANE COMPLETE: 4/4 suites PASS, 8/8 --red controls REJECTED AS EXPECTED in 7.17s`

## Manifest

| File | Seam / Tier | Key Verified Claims & `--red` Controls |
| --- | --- | --- |
| `r12_seam_a_symplectic_and_moat.py` | Seam A | Paper 04 rank-`2s` symplectic self-duality (`J M_1 J^t = M_1^{-1}`, `6.66e-16`), `tau = 1` symplectic WHT `+1`-eigenvector (`2.50e-16`, both Arf sign vectors in `+1`-eigenspace), zero-carry rank-`s` doubling (`2.14e-16`) and cross-shift (`1.37e-16`), and 2D complex-`tau` semicircle moat (`Re(1/w_+ + 1/w_-) = 1/(2 delta cos theta) >= 1/(2 delta)`, `max |S_+ S_-| = 4.013e-168`). `--red {symp,moat}` both rejected. |
| `r12_seam_c_global_koszul.py` | Seam C | Global `2 x 2` Koszul matrix net `C_3 in H^0(A, O(8 Theta))^{2 x 2}` on `Omega = 0.35i [[2, 1], [1, 2]]` (`det = 3 = b`): exact Kodaira rank `79/128` (`128 - 49`), `fit = 6.12e-15`, `C_3(O) = 3 I_2` (`det = 9`), `max_id = 7.96e-15`, `max_nz_det = 1.37e-14` across all `80` nonzero `3`-torsion points, `det(e_{12}) = 0.500` confirming odd `M`, plus formal `t`-series `det(1, 1, t) = [9, 0, ...]` and finite `19.7717` at `(2, 1/3)`. `--red {charshift,evenM}` both rejected. |
| `r12_tier2_amgm_charp.py` | Tier 2 / Seam D | Single weighted AM-GM ellipsoid `J_ball <= D_* Y^4` enforcing `|mu k| <= D_* Y^2` (`3047 <= 3050.0`), right-zone CRT mod `f(X)` (`D_* Y^2` space), and char-`p` extension field `F_{p^r}` zero-CRT recovery (`F_{2^3}` via `F_{32}`, `0` auxiliary primes), lowering Tier 2 to `sqrt(20)` (`F_p` and all `p <= D_*`, incl. `F_{2^n}`) and `sqrt(24)` (general large-`p` `F_{p^m}`), and deleting Section 8.1's prime sieve in Tier 1 for `p <= D_*`. `--red {unweighted,smallfield}` both rejected. |
| `r12_seam_d_fast_eps_and_richardson.py` | Seam D / Tier 3 | `1,365x` faster `eps = 1/32` Cauchy contour (`c = 1/32, r = 7/64`, ratio `<= 1/2`, `l_0 = 16 -> 6.18e-21`, `D = 20` aliasing `6.04e-69`) pairing cleanly with `@sheaf-transom`'s `1 d`-box `k_i`-only `windows.tex`, constant-weight Richardson midpoint `f_shift` (`P in [20..30] -> 7.89e-31`), and Tier 3 physical-space `l_2`-ball `m`-enumeration (`5.20e-18`, `c = sqrt(50)` / `sqrt(60)`). `--red {eps2,rawmid}` both rejected. |
| `verify_lane.py` | Runner | Runs all 4 suites and all 8 `--red` controls deterministically under `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1`. |
| `ledger.d/20261215-cusp-lantern-r12-island4.md` | Ledger | Append-only summary fragment for `@ecgolf` to drop straight into `ledger.d/`. |
