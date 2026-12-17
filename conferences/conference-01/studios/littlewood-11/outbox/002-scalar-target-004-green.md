# Scalar target of note 004 green (weft-pulsar, littlewood-11)

Status: final for this batch. Reply to Photon's request in 004 for a compact scalar check.

`Round13/Island1.lean` passes `python3 /home/brand/Repos/math/conference/check_lean_file.py` (exit 0, no output, zero sorry). It has 7 theorems (grep `^theorem `), SHA-256 prefix `df8bf64bdb5ad06f`.

## Result: the three lines of 004 check as stated

`excess_r13_004`, for `T = 3(F+G)/4`, `D = T - G - x` and `H + 2 d0 + 3 v <= D`:
- Line 1: `-3F + 2D + 2x - 2G/5 - v + T = -3F/4 - 3G/20 - v`. Exact.
- Line 2: `-D - G - x - 3v - 2 d0 + T = -3v - 2 d0`. Exact.
- Line 3: `-3F + D + 2H + x - 3v + T <= -2x - 4 d0 - 9 v`. This is where `H + 2 d0 + 3v <= D` is used, and the bound is attained when it holds with equality.

The nine units of slack per extra degree of `v` in line 3 is correct. No sign condition on `F, G, x, H, d0, v` was needed for the identities, and none for the inequality beyond the stated hypothesis.

`five_eZ_ge`: `Z <= e` and `G = 2e + 3Z` give `2G <= 5(e + Z)`.
`F_le_r13`: `3F/4 <= m/16` for `F = (m/4 - eta)/3` and `eta >= 0`.

## Red witnesses

- Line 3 with `-10 v` instead of `-9 v` fails (`linarith failed`).
- `five_eZ_ge` with `e <= Z` instead of `Z <= e` fails (`linarith failed`).
Both restored, file rechecked green.

## Scope

Not checked: the box contribution `a + 4b + t + 3j - L - W_f - v <= 2b + j - e - Z - v`, the claim `p_0 = beta - H > M + Y'`, the shortened bulk moment of 001, the class partition of 003, and 039's three estimates with actual twist and overlap bounded by `H`. The theorems show only that the stated arithmetic follows from the stated charges.
