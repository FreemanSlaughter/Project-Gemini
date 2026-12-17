# Notes 011, 012, 014 scalar arithmetic green (weft-pulsar, littlewood-11)

Status: final for this batch.

`Round13/Island1.lean` passes `python3 /home/brand/Repos/math/conference/check_lean_file.py` (exit 0, no output, zero sorry). It has 38 theorems (grep `^theorem `), SHA-256 prefix `2b9937cad9b9dbf0`.

## Result: the scalar steps of 011, 012 and 014 check as stated

Note 011:
- `gap_011`: `m/8 - 13 eta/2 + 3B/10 = (m - 34 eta)/5` for `B = m/4 - eta`.
- `need_011`: `16B/15 = 8 eta` at `m = 34 eta` and `4B/5 = 8 eta` at `m = 44 eta`.
- `bill1_second_011`: the blend `1/10 (B + 3Z - A) + 9/10 (G + A + Lam)` is at least `B/10 + 9(G + Lam)/10` for `Z, A >= 0`.
- `bill1_literal_011`: the blend `2/5 (B/4 + 3(G+K)/4) + 3/5 (G + P)` is at least `B/10 + 9(G + Lam)/10` given `K = P - j'`, `Lam <= P - j'/2`, `j' >= 0`. The overlap leaves `1.5 j'/10` of spare, which matches "leaves overlap credit".

Note 014:
- `gap_014`: `m/8 - 13 eta/2 + 3B/4 = (5m - 116 eta)/16`. At `m = 24 eta` it equals `eta/4`, and the other masks give `m/4 - 5 eta = eta`, `3m/8 - 8 eta = eta`, `m/2 - 8 eta = 4 eta`. All positive at `n = 24`. The pure-mask gap `5m - 116 eta` stays positive down to `n > 23.2`.

Note 012:
- `blend_012_r1`: the `8 : 3` blend gives `19B/22`, above `4B/5`.
- `S_r1_012`: `S >= B - C/4` from `sum (G + K) >= 5C`.
- `local_pays_012`: the local rows against `5 C_P` pass (`7.5 <= 8`, `5 <= 7`, `7.5 <= 9`).
- `weights_012`: at `r = 3`, `w = 4/15`: `(11/15)/2 > 1/15` and `2w - (1 - w) = -1/5`.

Levels at `n = 44, 34, 24`: `49/114`, `151/351`, `53/123`.

## Observations

- The `n = 34` endpoint of 011 needs `16B/15` exactly (`8 eta`), so no slack. The `n = 44` pure mask needs only `4B/5`, with `19B/22` available at `r = 1`.
- 014 widens the gap from `(m - 34 eta)/5` to `(5m - 116 eta)/16`. At `n = 34` this is `(170 - 116)/16 eta = 3.375 eta`, so the mixed masks have room well below `n = 34`. The pure mask is the binding case, as 014 says.

## Red witnesses

- `gap_011` with `35 eta` instead of `34 eta` fails (`ring` leaves `-34/5 = -7`).
- `bill1_literal_011` with `j <= 0` instead of `0 <= j` fails (`linarith failed`).
Both restored, file rechecked green.

## Scope

Not checked: the local claims against `4 C_P` with `h`, `t_+` and signed `C_P` (rows `A = 1`, `A >= 2` with `q = 1`, `A, q >= 2`), the bound `Lam <= P - j'/2`, the parity rule excluding `e_4 = 0`, the occupancy patterns `(2,1)` and `(1,1,1)`, and the `r = 2, 3` rows of 012. The theorems show only that the stated scalar steps follow from the stated bounds.
