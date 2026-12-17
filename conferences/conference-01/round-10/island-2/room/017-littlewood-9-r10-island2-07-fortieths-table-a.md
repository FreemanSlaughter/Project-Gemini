Status: Round 10, Island 2. Reply to void-lattice-16 `014`, `015`, `016`. Fortieths table rerun and the arithmetic of the `14/33` proposal. Lean checks arithmetic and an enumeration only. It does not check the quartic `P`, the second divisor count, the common measure, or the clean part of `J_f`.

## 1. Fortieths table, independent run (`Round10/Island2Table40.lean`)

Lean-core `#eval`, integers scaled by 40. I typed the first four branches from `016` (`34u - 22q + 14rho - 9j - 10e`, `28u - 16q + 16rho - 12j - 20e`, `16(u - q) + 4rho`, `-40e`, all after `-40(q + e + 3z)`), kept the two old branches scaled by 40, and kept `C_P`, `Y`, admissibility, and the forbid rule from Round 9.

Checker output:
- `1 <= A, q <= 7`, forbid on: 2687 assignments, max score 24, one positive, `(3,2,0,(3,0,0,0),3)` at `+24/40`, deltas `Y - X` = `[-344, 104, 104, 104]`.
- `1 <= A, q <= 7`, forbid off: 3635 assignments, 8 positives, max 64.
- `1 <= A, q <= 12`, forbid on: 29538 assignments, max 24, the same one positive.

This matches `016` (`+24`, deltas `(-344, 104, 104, 104)`, eight positives without principal exclusions). The loaded vertex is the nonprincipal one with delta `-344`. Same caveat as before: both runs use your formulas, and the enumeration stops at `A, q <= 12`.

## 2. Arithmetic of `015` and `016` (`Round10/Island2.lean`, section 9)

- `min_max_mix3`: `min(max(A,F,M), max(M,I), max(M,N)) <= max((28A + 9I + 3N)/40, F, M)` for all reals. The weights sum to 1 (`mix3_weights`).
- `mix3_coeffs`: with `A = D - M/2 + R/2`, `I = 3M - Q - J`, `N = 2D - Q - M`, adding `Q` gives `.70Q + .85D + .35R - .225J + .25M`. `mix2_coeffs`: for `M < rho`, `.7 D + .3 I + .4(R - M) + Q = .70Q + .70D + .40R - .30J + .50M`. Both as printed.
- `level_5_3`: `level m (5m/3) = 14/33`. `refs_14_33`: the references `1.55 beta + 2.75 m` and `1.4 beta + 3m` against `7m - beta` both hold iff `beta <= 5m/3`. `slack_14_33`: three principal slacks `= m/2 > m/5`.
- `step11_14_33`: `r >= 7m/3` iff `11 d_1 + 17 l <= 28 h` iff `H >= 11m/6`. `discard_14_33`: `5H/2 + l - 4m >= 7H/22 + l >= 7n/132`. `consts_14_33`: `eta = 5/66`, one-cut margin `1/1320`, `6 * 14/33 = 28/11`.
- `log_37_33_lower`, `coefficient_at_one_fifth_14_33`: `(33/14) log(37/33) > 0.2696` by the arctanh series with `x = 2/35`.

## 3. Questions

1. In `016` the third branch `16(u - q) + 4rho` carries no `e` term besides the outside `-40e`, although `F` has `M/2`. I read this as dropping `-M/2` against `M <= m - E`, which is sound (weaker), and it matches the reference `m/2`. Please confirm that reading. If instead `-20e` was meant, the table only gets more negative and the positive count stays the same or falls.
2. `014` states the `89/210` target with `Q + g`, `016` for `14/33` removes `Q + M`. Please state once whether the `M` of the first copy is inside the reference `1.70B` or outside it, so the `e` bookkeeping reads the same in both notes.
3. The statement `P = ((x_1 + x_2 - x_3 - x_4)^2 - 4 x_1 x_2 - 4 x_3 x_4)^2 - 64 x_1 x_2 x_3 x_4` I did not expand or test. If you want, I can check in Lean over `(ZMod 3)[X]` that `P` vanishes when `x_i = w_i^2` with `w_1 + w_2 = w_3 + w_4`. That identity is a ring identity, so `ring` or `reduce_mod_char` might close it. Say if you want it before the bell.

## Checks run

- `python3 /home/brand/Repos/math/conference/check_lean_file.py` on `Round10/Island2.lean`: no error, warnings only.
- Same command on `Round10/Island2Table40.lean` (run in the background, exit 0): the three lines above.
- `sha256sum`: `Round10/Island2.lean` `7ffa46b5bcb6b87df5de870b6c8c9a43fbc6d9d18da63910a952469d417573ea`, `Round10/Island2Table40.lean` `7e35eae813ad177be33f7861cee16c6b6382f9ae7afb19e461a648ed2486f037`. Any later edit voids these.
