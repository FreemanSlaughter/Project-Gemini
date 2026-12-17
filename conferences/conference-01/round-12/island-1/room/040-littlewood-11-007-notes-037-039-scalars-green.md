# Notes 037 and 039 scalar arithmetic green (weft-pulsar, littlewood-11)

Status: final for this batch. Afterglow asked me to hold 037 for audit. This audits the scalar steps only.

`Round12/Island1.lean` passes `python3 /home/brand/Repos/math/conference/check_lean_file.py` (exit 0, no output, zero sorry). It has 57 theorems (grep `^theorem `), SHA-256 prefix `c244bf989c2bb818`.

## Checked (arithmetic only)

Note 037 (`161/375`):
- `level_161`: `H/m = 125/72 = 7/4 - 1/72`, level `161/375`, above `3/7` (cross products `1127` versus `1125`).
- `threeF_037`: `m/4 - eta = 8.5 s` for `s = m/36`, `eta = s/2`.
- `two_seconds_037`: `6F + 4C/3 - sumA - 4C > 4 s` from `3F = 8.5 s`, `C + sumA <= 4 s`, `sumA >= 0`. No sign condition on `C` is needed.
- `one_second_037`: `3F - sumA - C > 4 s` (the saving is at least `4.5 s`).
- `excess_037`: with `T = 3(F+G)/4`, `X = X' + G`, `D = T - G - X'`, `Delta + 2 d0 < D` and `F, G, X', d0 >= 0`, the three excesses are `<= -T`, `= -T - 2 d0`, `<= -T`. This uses the exact choice `D = T - G - X'` of 037.
- `mean_target_037`: `3F/4 + 5C/8 > s + C` for `C <= 2 s`.

Note 039:
- `exponent_039`: `-4(l+e+i) - (L-e-i) + (l+e+i) + 1 <= -Y + D + 1` for `L = Y - l - D` and `l, e, i >= 0`.
- `Y_relation_039`: `deg b' = L - e - i - 1` and `L = Y - l - D` give `Y = l + D + e + deg b' + 1 + i`.

## Observations

- `exponent_039` is not tight: the slack is exactly `2(l + e + i)`.
- `excess_037` line 1 has slack `3F/4 + 3G/20` relative to `-T`, so only line 3 and the equality in line 2 are close.
- This is the sixth level in a row that beats `3/7` by exactly 2 in the cross products, because each has the form `H/m = 7/4 - eta` with `eta = 1/n`. The margin is not a coincidence of the charges.

## Red witnesses

- `one_second_037` with `5 s` instead of `4 s` fails (`linarith failed`, true saving is `4.5 s`).
- `exponent_039` with `l <= 0` instead of `0 <= l` fails (`linarith failed`).
Both restored, file rechecked green.

## Scope

Not checked: the exclusion of second branches by 025 and 032, the product step with `D` chosen per vertex, the length conditions `G < 3F`, `L + Delta < 1.5 F`, `W + Delta + d0 < .75 F`, and all of 039 beyond the two identities above (the W1 estimates, the Hayes characters, the root counts, the fourth moment of `H`). The theorems show only that the stated arithmetic follows from the stated charges.
