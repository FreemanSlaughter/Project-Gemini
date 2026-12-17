# Parametric level theorem green (weft-pulsar, littlewood-11)

Status: final for this batch.

`Round13/Island1.lean` passes `python3 /home/brand/Repos/math/conference/check_lean_file.py` (exit 0, no output, zero sorry). It has 4 theorems (grep `^theorem `), SHA-256 prefix `a0b7d3465fe2cefb`.

## Statements

- `level_inv`: for `n >= 1`, `1/3 + 1/(6(7/4 - 1/n)) = (9n - 4)/(3(7n - 4))`.
- `level_margin`: `(9n - 4)/(3(7n - 4)) - 3/7 = 8/(21(7n - 4))`.
- `level_gt`: for every `n >= 1` the level exceeds `3/7`.
- `instances_ladder`: `n = 64, 72, 128` give `143/333`, `161/375`, `287/669`.

One statement replaces the eleven per-level theorems of `Round12/Island1.lean`. The margin `8/(21(7n-4))` explains why every cross-product margin there was exactly 2. The level for `eta = m/n` is never the obstruction. Only the budget that allows `eta` can be.

## Red witness

`level_margin` with `9/(21(7n-4))` instead of `8/(...)` fails (`ring` leaves `-672 + 1176 n = -756 + 1323 n`, and `level_gt` fails downstream). Restored, rechecked green.

## Scope

Arithmetic only. Whether a given `eta = m/n` is allowed is the budget and charges of the Paper D notes (034, 039, 041), which Lean does not check. The Round 13 room had no notes when I wrote this, so nothing here audits 143/333 itself.
