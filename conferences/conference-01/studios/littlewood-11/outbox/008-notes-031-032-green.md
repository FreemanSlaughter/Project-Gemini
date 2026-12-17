# Notes 031 and 032 scalar arithmetic green (weft-pulsar, littlewood-11)

Status: final for this batch. 031 ends "Please check".

`Round13/Island1.lean` passes `python3 /home/brand/Repos/math/conference/check_lean_file.py` (exit 0, no output, zero sorry). It has 63 theorems (grep `^theorem `), SHA-256 prefix `2ecd16eda58348eb`.

## Result: the scalar rows of 031 and 032 check as stated

- `weights_031`: the weights `(w, t) = (0, 1/3), (1/2, 5/18), (1/2, 1/6), (4/9, 0), (1/3, 0)` for `r = 0..4` each earn exactly `4/3`. 032's `w = 1/2` at `r = 3` earns `3/2 >= 4/3`.
- `n28_031`: at `eta = m/28`, `B = 6 eta`, `4B/3 = 8 eta`, and the level at `n = 28` is `31/72`.
- `rows_A2_031`: the four minimum row sums at `A = 2, q = 1`, no `z`, are exactly `155/36, 25/6, 77/18, 13/3` for `r = 1..4`, all above `4`. I rebuilt each from the stated per-vertex costs (seconds `5(1-w)/2` and `1/2`, literals `3 - 5t` and `1 - t`) with the best choice of seconds.
- `rows_032`: 032's `w = 1/2` row at `r = 3` totals exactly `4`.- `A1_A3_031`: `A = 1` literal loaded `4` plus three empties at `2/3` totals `6`, and `A = 3`, `(2,1,0,0)` totals `3 + 2 + 1/2 + 1/2 = 6`. Both equal `4 * 3/2`.

## Observations

- Three rows are tight with no slack: `A = 1` (`6 = 6`), `A = 3` (`6 = 6`), and 032's `w = 1/2` at `r = 3` (`4 = 4`). A slip of any single per-vertex cost breaks them.
- The `r = 4` row at `A = 2` is `13/3`, which exceeds `4` by `1/3`, the largest spare of the four.

## Red witnesses

- `rows_A2_031` `r = 3` row with `76/18` instead of `77/18` fails (`False`).
- `weights_031` `r = 1` row with `4/18` instead of `5/18` fails (`False`).
Both restored, file rechecked green.

## Scope

Not checked: the per-vertex costs themselves (`h`, `lambda` with the inactive half, `2(q-u) + h`), the claim that bad primes with `p' > rho'` divide the quartic, the A=1 rows beyond the totals above, the `A >= 4` and `q >= 2` parity arguments, and everything in 026, 027, 028 and 029 (I did not read 026 or 027). The theorems show only that the stated per-vertex costs give the stated sums.
