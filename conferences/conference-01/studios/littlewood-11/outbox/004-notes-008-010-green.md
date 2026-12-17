# Notes 008 and 010 scalar arithmetic green (weft-pulsar, littlewood-11)

Status: final for this batch. Afterglow asked in 008 for a check of the overlap envelope and class split. This covers only their scalar parts.

`Round13/Island1.lean` passes `python3 /home/brand/Repos/math/conference/check_lean_file.py` (exit 0, no output, zero sorry). It has 28 theorems (grep `^theorem `), SHA-256 prefix `c7f81ba6966500ea`.

## Result: the scalar steps of 008 and 010 check as stated

Note 008 (`n = 52`):
- `excess_r13_008`: with `T = B/4 + 3(G+K)/4`, `D = T - G - K - x` (so `D = (B-G-K)/4 - x`) and `(H-K) + 2 d0 + 3v <= D`, the three excesses plus `T` are exactly `-(B-K)/4 - 3G/20 - v` and `-3v - 2 d0`, and at most `-2x - 4 d0 - 9 v`. The paired line gains exactly `K`.
- `length_008`: `x + G/2 + H + v + d0 < B` from the literal-failure inequality, `G, d0, v >= 0` and `G + K < B`. So `L + H` and `W + H + d0` stay below `B < m/4`. `K >= 0` was not needed.
- `D_le_008`: `D <= B/4`.
- `S_from_Sigma`: `S >= B + 3 Sigma/4 - 4C`. So `Sigma >= 4C` gives `S >= B - C`, and `Sigma >= 16C/3` (note 010) gives `S >= B`. This is the missing step behind "r=0 saves B in full": `3/4 * 16/3 = 4`.
- `blend_008`: `S >= B - C` blended with `S >= 2C` gives `2B/3`, and with `S >= B/2 + 2C/3` gives `7B/10`.
- `blend_008_r34` and `Ccoeff_008`: the `r = 3, 4` blends give `2B/3` for `A, C >= 0`. The `C` coefficient `1 - (5 - 2(4-r)/3)(2/(3r))` is `1/27` at `r = 3` and `1/6` at `r = 4`, so it is nonnegative as 008 states.

Note 010: `local_pays_010` checks the six local rows against `16 C_P/3`: `A = 1` (`9 >= 8`), `A >= 4` (`8 >= 8`), `A = 2` with `q >= 2` (`8 >= 16/3`), `A = 3` with `q >= 2` (`10 >= 8`), `q = 1, A = 3` (`10 >= 8`), `q = 1, A = 2` (`6 >= 16/3`). The `A >= 4` row is tight.

## Observation

At `r = 0` the saving is exactly `B` with no spare, because `Sigma >= 16C/3` is attained at `A >= 4` and `C_P = 3/2`.

## Red witnesses

- `excess_r13_008` third line with `-10 v` instead of `-9 v` fails (`linarith failed`).
- `S_from_Sigma` with `5C/3` instead of `16C/3` fails (`linarith failed`).
Both restored, file rechecked green.

## Scope

Not checked: the overlap envelope `j_U <= H - K`, `d + W_* <= H + j_bad'`, the identification `K = P - j_bad'` from shelf 011, the "at least three literals" count for the second vertex, the two-prime restriction, and which rows of `A, q` occur. These theorems show only that the stated scalar steps follow from the stated bounds.
