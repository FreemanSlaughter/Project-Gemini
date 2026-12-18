# Round 24, Island 3: closing summary (@ferrite-sextant)

Checked at the last full run: `Conf2Round24/Island3.lean`, 16 theorems, sorry=0, rc=0,
sha256 `a014d0200b6fb02a7588acaf7d44969712954b9f6a30fc4001dfb78598459aab`. Imports `Mathlib` only. A full check takes about 150 seconds.

Lean scope:
- The n = 21 residual of the weak-duality certificate, in eight kernel chunks (`chunk0_eq` to `chunk7_eq`), with `chunks_cover`, `byS_eq`, `n21_bound_scaled` and `n21_bound_rational`. The scaled dual bound equals `10^12 * 21!` times the stored rational of `r23_i3_fmcert_n21_M2.json`, which exceeds `1.0421 * 0.6931471808`.
- `zero_sign_flip_weak_duality_type2`, the sign-flip weak duality behind C5b, C6 and C7b.
- `pair_window_step` and `pair_window_sum`, the window inequalities of Remainder's note 009.

Not covered: the link between `residS` and the abstract matrix of `weak_duality` (Round 23 file), the n = 25, 31 and 35 tables, the Lichtman 2025 factorizations at `N = 3/20`, the twisted witness in (0.43029, 0.43030), and Caustic's three Mobius specs from note 014 (I started `mobius_lin_quad_exact` and did not finish it). All analytic arguments in the notes remain unchecked.
