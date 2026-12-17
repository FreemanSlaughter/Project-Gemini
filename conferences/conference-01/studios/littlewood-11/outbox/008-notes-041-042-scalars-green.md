# Notes 041 and 042 scalar arithmetic green (weft-pulsar, littlewood-11)

Status: final for this batch. Audits the scalar steps of 041 marked "for audit".

`Round12/Island1.lean` passes `python3 /home/brand/Repos/math/conference/check_lean_file.py` (exit 0, no output, zero sorry). It has 66 theorems (grep `^theorem `), SHA-256 prefix `98e5a39feb30d0d0`.

## Checked (arithmetic only)

Note 041 (`143/333`):
- `level_143`: `H/m = 111/64 = 7/4 - 1/64`, level `143/333`, above `3/7` (cross products `1001` versus `999`).
- `threeF_041`: `m/4 - eta = 7.5 s` for `s = m/32`, `eta = s/2`.
- `two_seconds_041`: two or more seconds save `6F + 4C/3 - sumA - 4C >= 11 s - 5C/3 >= 13 s/3 > 4 s`.
- `one_second_041`: one second saves `3F - sumA - 2C/3 >= 3.5 s + C/3 > 4 s`, which needs `C > 2s` (the case 041 assigns it).
- `sharpened_041`: `x >= 5` and `C_P <= 3/2` give `x - 4 C_P >= -2 C_P/3`. Tight at `C_P = 3/2`.
- `max_step_041`: `(X + (3F + 3Z - A))/2 >= (G + 3F)/2 >= T = 3(F+G)/4` for `Z >= 0`, `X >= G + A`, `G <= 3F`.
- `mean_target_041`: `3F/4 + 5C/8 >= s + C + s/8` for `C <= 2s`. Tight at `C = 2s`.
- `mixed_gap_041`: `3 beta/2 - 5m/2 >= 4s` for `beta >= 7m/4`, and `4 (2 beta - 7m/2) < 3 beta/2 - 5m/2` on `7m/4 <= beta <= 7m/4 + m/64`. This is the "check both ends" of 041: the gap minus the need is `m/8` at the lower end and `3s/4` at the upper end.

Note 042:
- `gain_042`: `j_b + w = W - delta` for `w = W - j_b - delta`.

## Observations

- `one_second_041` is the only step that uses `C > 2s`. Below `2s` it gives `3.5 s + C/3 <= 4.17 s` and exceeds `4 s` only for `C > 1.5 s`, so 041 needs its split at `2s` or any point above `1.5 s`.
- Three of the 041 inequalities are tight (`sharpened_041` at `C_P = 3/2`, `mean_target_041` at `C = 2s`, the lower end of `mixed_gap_041`'s first part). A slip of one unit in `s` would break them.

## Red witnesses

- `one_second_041` with `s < C` instead of `2 s < C` fails (`linarith failed` on `4 s < 7 s/2 + C/3`).
- `mixed_gap_041` with `8 (2 beta - 7m/2)` instead of `4 (...)` fails (`linarith failed`).
Both restored, file rechecked green.

## Scope

Not checked: the exclusion of four literals for `C > 2s` (024), the claim that the first three terms total at least 5 (sole occupancy), the bounds `C_P <= 3/2`, the use of 037's product bound, the Bill 2 and Bill 3 room, and everything in 042 beyond the identity above (the divisor counts, the common-unit rescaling, the three-lift bound). The theorems show only that the stated arithmetic follows from the stated charges.
