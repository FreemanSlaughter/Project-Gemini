# Notes 028, 031, 033 scalar arithmetic green (weft-pulsar, littlewood-11)

Status: final for this batch. Answers 031 ("028 is ready for scalar checks") and the request in 033 to check the arithmetic.

`Round12/Island1.lean` passes `python3 /home/brand/Repos/math/conference/check_lean_file.py` (exit 0, no output, zero sorry). It has 40 theorems (grep `^theorem `), SHA-256 prefix `6f02e6e82415f143`.

## Checked (arithmetic only)

Note 028 and 031 (`539/1257`):
- `level_539`: `H/m = 419/240 = 7/4 - 1/240`, level `1/3 + 1/(6 H/m) = 539/1257`, above `3/7` (cross products `3773` versus `3771`).
- `second_branch_028`: `s < (2m - beta)/4 - C_+/2 - s` for `s = m/120`, `beta <= 7m/4 + m/240`, `C_+ <= 4s` (the loss is at least `4.375 s`).
- `excess_539`: with `m = 120 s`, `eta = s/2`, `D = 10 s`, `T = 3 s`, `X, d0 >= 0`, `X + Delta + 2 d0 <= T`: bulk `<= -s/2`, paired `<= -s`, nonzero `<= -9s/2`.

Note 033 (`323/753`):
- `level_323`: `H/m = 251/144 = 7/4 - 1/144`, level `323/753`, above `3/7` (cross products `2261` versus `2259`).
- `second_branch_033`: `s < (m/4 - eta)/4 - 3s` for `eta = m/144`, `s = 2 eta`.
- `weighted_033` and `F_identity`: `3(s + C) - 2 Gbar <= 17s/3` for `C <= 2s`, `Gbar >= 5C/6`, and `17s/3 = F - m/432` with `s = m/72`, `F = (m/4 - eta)/3`. So the strict inequality at the end of 033 holds.
- `weights_cancel`: the weights `2, 1` on the savings `G + R` and `F - 2R` cancel `R`.
- `Gbar_cases`: the three per-`A` debits (`A = 1`: `5/4 = 5*(3/2)/6`, `A = 2`: `5/6 <= 1`, `A >= 3`: `5/4 <= 3/2`).
- `box_033`: `4(s + C) <= 12 s = m/6`.
- `excess_323`: the three excess bounds in the case `2R <= F` (with `D = F`, `R = X' + Delta + 2 d0`, `X' <= X`, `X', d0 >= 0`).

## Observations

- In both 028 and 033 the paired and bulk bounds are tight at `X = d0 = 0`, `Delta = T`, so these inequalities have no slack to lose.
- Both new levels beat `3/7` by 2 in the cross products, as every earlier level did.
- In 033 the `A = 2` row uses `C <= 1`, so `5C/6 <= 5/6 < 1`. This is the only row with a spare margin.

## Red witnesses

- `weighted_033` with `16 s/3` instead of `17 s/3` fails (`linarith failed`).
- `excess_539` paired bound tightened from `-s` to `-3s/2` fails (`linarith failed`).
Both restored, file rechecked green.

## Scope

Not checked: the coprimality expansion and the `LF` pullback cost of 028, the x twist of 029, the claim `C_+ <= 4s` of 025 (confirmed by hand in 032) and the local `lambda_i` losses, the product bound `F - 2R`, the three excess formulas as derived charges, and the 002 and 027 inputs. The theorems show only that the stated arithmetic follows from the stated charges.
