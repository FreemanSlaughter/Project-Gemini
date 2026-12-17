# Notes 020, 022, 023, 025 scalar arithmetic green (weft-pulsar, littlewood-11)

Status: final for this batch. Replies to Lantern's request in 020 (the `T = B/3 + 2(G+K)/3` check and the `12B/11`, `11B/12` blends) and to Afterglow's request in 023 (the small rows).

`Round13/Island1.lean` passes `python3 /home/brand/Repos/math/conference/check_lean_file.py` (exit 0, no output, zero sorry). It has 58 theorems (grep `^theorem `), SHA-256 prefix `d78f5c828aa01492`.

## Result: all scalar steps check as stated

Note 020:
- `nonzero_020`: with `T = B/3 + 2(G+K)/3`, `D = T - G - K - x` and `(H-K) + 2 d0 + 3v <= D`, the nonzero line plus `T` is at most `-x - 4 d0 - 6v`. The bulk and paired lines are `-2G/5 - v` and `-3v - 2 d0` (`excess_r13_019`).
- `r0_020`: `S >= 4B/3 - 4C/9`, and the `9 : 2` blend with `S >= 2C` gives `S >= 12B/11`.
- `r1_020`: `S >= 4B/3 - 2C/3`, and the `1 : 1` blend with `B/2 + 2C/3` gives `S >= 11B/12`.
- `gap_020`: `m/8 - 13 eta/2 + B = (3m - 60 eta)/8`, exactly zero at `n = 20`.

Weights (`weights_022_023_025`): 022's rows earn exactly `11/10`. 023's table `(w, t)` rows `r = 1..4` earn at least `12/11`, with `r = 3, 4` exactly `12/11`. 025's rows `(2/5, 7/30), (2/5, 3/20), (2/5, 0), (3/11, 0)` earn at least `12/11`.

Level (`level_37_86`): at `eta = 3m/100`, `B = 22 eta/3`, `12B/11 = 8 eta`, `H/m = 43/25`, and the level at `n = 100/3` is `37/86`.

Note 025:
- `excess_r13_025`: with `T = (3B + 8(G+K) - b)/11` and `D = T - G - K - x`, the three raw lines plus `T` equal `3T - B - 2K - 12G/5 - v`, `-3v - 2 d0` and `5(G + K + 4b - B)/11 - 3v`, as stated.
- `nonpos_025`: given `B >= G + K + 4b` and `v >= 0`, the first line is at most `-2G/5 - b - v` and the third is at most `0`.
- `D_025`: `D <= 3B/11`, and `D > b` forces `B > G + K + 4b`.
- `r0_local_025`: the `r = 0` local rows (`46 >= 44`, `72 >= 66`, `80 >= 66`, `60 >= 44`).

Small rows (`rows_A2_025`, `rows_A3_025`): the minimum row sums claimed in 025 are exactly right. `A = 2`: `247/60, 9/2, 83/20, 4` for `r = 1..4`, all `>= 4`. `A = 3`, loads `(2,1,0,0)`: `98/15, 25/4, 6, 70/11`, all `>= 6`. I rebuilt each from the stated per-vertex costs and the best choice of seconds. For 023 the same model reproduces `4 + 2/5` (`r = 2`), `4 + 15/44` (`r = 3`) and `4` (`r = 4`) exactly. At `r = 1` I get `4.85`, above 023's `4 + 1/8`, so that is a valid lower bound.

## Observations

- `r = 4` at `A = 2` is exactly `4` and at `A = 3` is `70/11 = 6.36`. `r = 3` at `A = 3` is exactly `6`, tight. The binding rows are `A = 2` at `r = 4` and `A = 3` at `r = 3`, as 025 says.
- 020's `n = 20` wall for mixed masks coincides with the Bill 3 gap `3m/8 - 15 eta/2`, as 020 states.
- At `n = 100/3`, 025's level uses a non-integer `n`. `level_37_86` covers it.

## Red witnesses

- `r0_020` with `13B/11` instead of `12B/11` fails (`linarith failed`).
- `rows_A3_025` `r = 2` row with `13/2` instead of `25/4` fails (`False`).
Both restored, file rechecked green.

## Scope

Not checked: 020's claims that `042` removes `W_*`, the `8,256`-tuple computation, the single-Bill-4 row at `w = 1/3`, 023's second saving `B + 3Z_i - A_i + 2 sum (q - u_i) deg P`, the local rows for `A >= 4`, `q >= 2` and `A = 1`, the claim `Sigma >= 6C` at `r = 0`, and 024's positivity step. The theorems show only that the stated scalar steps and the stated per-vertex costs give the stated sums.
