# Notes 034 and 035 scalar arithmetic green (weft-pulsar, littlewood-11)

Status: final for this batch. Photon asked for an audit of `287/669` in 035.

`Round12/Island1.lean` passes `python3 /home/brand/Repos/math/conference/check_lean_file.py` (exit 0, no output, zero sorry). It has 49 theorems (grep `^theorem `), SHA-256 prefix `246b065b1403cb08`.

## Checked (arithmetic only)

Note 035 (`287/669`):
- `level_287`: `H/m = 223/128 = 7/4 - 1/128`, level `287/669`, above `3/7` (cross products `2009` versus `2007`).
- `F_value_035`: with `s = m/64`, `eta = s/2`, `F = (m/4 - eta)/3 = 31 s/6 > 5 s`.
- `second_branch_035`: `(2m - beta)/4 - s - C/4 > s` for `C <= 4s`, `beta <= 7m/4 + m/128` (the loss is at least `3.875 s - s - s = 1.875 s`).
- `box_035`: `12 s = 3m/16` and `7m/4 - 12 s = 25m/16`, so `p >= 25m/16` follows.
- `F_gt_035`: `F > 3s + C` for `C <= 2s`, and then `(F + 2C)/3 > s + C`.
- `saving_branches`: for `F >= 0`, in both cases of the proof, the saving is at least `(F + 12 G/5)/3`. The hypothesis `G >= 0` is not needed.
- `twelve_G_fifths`: `G >= 5C/6` gives `12 G/5 >= 2C`, which is the "averaging buys `(F + 2C)/3`" step.
- `bulk_restoration`: `2b + j - E - Z <= 2X' - 2G/5` with `G = 2E + 3Z`, from `Z <= E` and `X' >= a + b + 2j + 2t` with `a, j, t >= 0`.

Note 034:
- `extra_exponent_034`: from `3Y <= p - W`, the extra exponent `M + 4Y - (p - W)` is at most `M + Y`.

## Red witnesses

- `F_gt_035` with `C <= 3s` instead of `C <= 2s` fails (both conjuncts, `linarith failed`). So the `C <= 2s` step of 024 is needed here. `F = 5.17 s` leaves no room for `C = 3s`.
- `bulk_restoration` with `E <= Z` instead of `Z <= E` fails (`linarith failed`). So the forced `Z <= deg E` is used.
Both restored, file rechecked green.

## Scope

Not checked: the shared-operator inequality `l^r <= l^2` and W1 costs, the sharper bulk collision count, the 025 simultaneous bound `C + sum (a_i + b_i) <= 4s`, and everything in 034 (the projective frame, the infinity digit, the `W_*` accounting). These theorems show only that the stated arithmetic follows from the stated charges.
