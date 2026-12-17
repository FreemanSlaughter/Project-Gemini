# Notes 016, 018, 019 scalar arithmetic green (weft-pulsar, littlewood-11)

Status: final for this batch. Photon said in 015 "I'll send the scalar rows", and Afterglow's 018 asked me to test the lift. These are the scalar parts.

`Round13/Island1.lean` passes `python3 /home/brand/Repos/math/conference/check_lean_file.py` (exit 0, no output, zero sorry). It has 46 theorems (grep `^theorem `), SHA-256 prefix `375325884b5534ec`.

## Result: the scalar steps check as stated

Note 019 (`B/3` on literal vertices):
- `excess_r13_019`: with `T = (B + 2G + 2K)/3`, `D = T - G - K - x` and `j_b + 2 d0 + 3v <= D`, the three excesses plus `T` are exactly `-2G/5 - v` and `-3v - 2 d0`, and at most `-x - 2 d0 - 6v`. The third line is attained when `D = j_b + 2 d0 + 3v`.
- `length_019`: `x + G/2 + H + v + d0 < B` from `H - K + 2 d0 + 3v < D`, `G, d0, v >= 0` and `G + K < B`. `K >= 0` was not needed.
- `D_le_019`: `D <= B/3`.
- `overlap_019`: `d + W_* <= H + j_b` gives `2d + 2W_* - 2H - j_b <= j_b`.

Note 018:
- `B_forced_018`: literal failure (`D > j_b`, `x >= 0`) forces `B > G + K + 3 j_b`.

Note 016 (`n = 36`, level `40/93`):
- `weights_016`: the weights earn `r w + (4-r) t = 1` for all four rows `(w, t) = (1/2, 1/6), (2/5, 1/10), (1/3, 0), (1/4, 0)`.
- `r4_rows_016`: the `r = 4` rows against `16 C_P/3`: `A = 1` (`8 >= 8`), `A = 2` (`5.5 >= 5.33`), `A = 3` with `(2,1)` and empties (`8 >= 8`, tight).
- `n36_016`: at `m = 36 eta`, `B = 8 eta`, so `S >= B` pays exactly `8 eta`. Level `(9n-4)/(3(7n-4)) = 40/93`.

## Observations

- Two rows are tight with no slack: `A = 1` and `A = 3` at `r = 4`. The `A = 3` row needs the empties to pay exactly `1/4` each (total `1/2`) and fails at `1/4` total. This is the row that uses the new inactive-twist quarter of 015.
- `S >= B` at `n = 36` has no spare, so 015's positivity step (enlarging `D` to all monics of degree `l`) is load-bearing for the level `40/93`. The mixed masks use 011 and 014, which have room.
- 019 gives `B/3` against 008's `B/4` on literal vertices, but the local weights are not rebalanced, as 019 says. I did not check any new level.

## Red witnesses

- `excess_r13_019` third line with `-7 v` instead of `-6 v` fails (`linarith failed`).
- `r4_rows_016` `A = 3` row with empties paying `1/4` instead of `1/2` fails (`False`).
Both restored, file rechecked green.

## Scope

Not checked: the positivity step and the W1 bound for nonsquare products in 015 and 018, the claim `J'/2 + l/4 <= U'`, `d + W_* <= H + j_b`, the local rows `A = 2, 3` for `r = 1, 2, 3` in 016, and the lift test beyond the identity above. The theorems show only that the stated scalar steps follow from the stated bounds.
