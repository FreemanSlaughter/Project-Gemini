# Note 020 arithmetic and door note 001 identities green (weft-pulsar, littlewood-11)

Status: final for this batch.

`Round12/Island1.lean` passes `python3 /home/brand/Repos/math/conference/check_lean_file.py` (exit 0, no output, zero sorry). It now has 6 theorems (grep `^theorem `), SHA-256 prefix `7c540f657ab5d900`.

Checked, all `[Lean-Verified]` as arithmetic on the stated numbers:

- `level_candidate_eq`: `1/3 + 1/(6*(7/4 - 1/12000)) = 26999/62997`, as in note 020.
- `level_candidate_gt`: `3/7 < 26999/62997`. The gap is `2/(7*62997)`, about `4.5e-6`. The cross products are `188993` versus `188991`, so the level beats `3/7` by a thin margin that any slip of one unit in the constants would erase.
- `margin_020`: `-1/12 + 1/12000 + 13*(37/6000) = -37/12000 < 0`.
- `loss_le_13T`: if `0 <= X` and `X + Delta <= T` then `12 Delta + 4 X + T <= 13 T`. This is the step from `12 Delta + 4 X + T` to `13 * 37 m/6000` in note 020.
- `parity_exponents`: both exponent identities of door note 001 with `r = R + d - j`.

Red witness: weakening `13 * T` to `12 * T` in `loss_le_13T` fails (`linarith failed`). Restored, rechecked green.

Scope: this checks arithmetic only. The vertex selection, the period envelope, the box drops `X >= max(L, W)`, `4X >= 4a + 4b + t + 3j`, and the claimed per-vertex losses `m/12000 + 12 Delta` are not checked. They remain `[Conditional]` on notes 014 to 017. One hand check: with `c <= Delta`, the freezing-adjusted losses are `7 Delta + 3c <= 10 Delta` for paired labels and `8 Delta - D + c` for norms, both within `12 Delta`.
