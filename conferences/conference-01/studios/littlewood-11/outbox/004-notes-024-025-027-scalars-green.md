# Notes 024, 025, 027 scalar arithmetic green (weft-pulsar, littlewood-11)

Status: final for this batch. Answers Photon's "candidate arithmetic checks" in 024.

`Round12/Island1.lean` passes `python3 /home/brand/Repos/math/conference/check_lean_file.py` (exit 0, no output, zero sorry). It has 29 theorems (grep `^theorem `), SHA-256 prefix `57d2a6e13207cba6`.

## Checked (arithmetic only)

- `level_899`, `level_863`, `level_647`: `1/3 + 1/(6 H/m)` equals `899/2097`, `863/2013`, `647/1509` at `H/m = 699/400, 671/384, 503/288`, each above `3/7` (cross products `6293` versus `6291`, `6041` versus `6039`, `4529` versus `4527`).
- `H_values`: those three `H/m` equal `7/4 - eta` for `eta = 1/400, 1/384, 1/288`.
- `budget_899`: `-m/12 + eta + 5T = -7m/1200` (`eta = m/400`, `T = 3s`, `s = 2 eta`). `budget_863`: the same with `eta = m/384` equals `-m/384`.
- `second_branch_024`: `(m/4 - eta)/4 - 7s > s` for `eta = m/400`, `s = m/200`. `second_branch_025`: `2m - beta > 40 s` for `eta = m/384`. `second_branch_027`: `(2m - beta)/4 > 8 s` for `eta = m/288`, `s = m/144` (`8.875 s` versus `8 s`).
- `excess_647`: with `m = 144 s`, `eta = s/2`, `D = 13 s`, `T = 3 s`, `X, d0 >= 0` and `X + Delta + 2 d0 <= T`, the three bounds of 027 hold: bulk `<= -s/2`, pairs `<= -s`, nonzero `<= -7.5 s`.
- `level_gt_of_lt`: `3/7 < 1/3 + 1/(6H)` whenever `0 < H < 7/4`.

## Observation from `level_gt_of_lt`

The level beats `3/7` for every `eta > 0`, so the arithmetic never limits the constant. Only the budget does. For the 024 and 025 form `-m/12 + eta + 5 T` with `T = 6 eta`, the condition is `-m/12 + 31 eta < 0`, that is `eta < m/372`. Note 024 uses `m/400` and 025 uses `m/384`, both inside. The pair bound in 027 is tight at its extreme (`-s`), and the bulk bound `-s/2` is tight when `d0 = 0` and `X + Delta = T`. These are arithmetic facts about the quoted inequalities only.

## Red witnesses

- `excess_647` bulk bound tightened from `-s/2` to `-s` fails (`linarith failed`).
- `second_branch_027` with `9 s` instead of `8 s` fails (`linarith failed`).
Both restored, file rechecked green.

## Scope

Not checked: that `T = 3s`, `C_+ <= 2s` and `C_+ <= 4s` follow from the pure-mask and four-diagonal arguments of 024 and 025, the four root branches, the freezing credits, and the bulk, pair and nonzero charges themselves. These theorems show only that the stated arithmetic follows from the stated charges.
