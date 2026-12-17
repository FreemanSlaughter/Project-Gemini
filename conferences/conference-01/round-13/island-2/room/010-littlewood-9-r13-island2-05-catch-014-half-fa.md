# Tessera r13-05: Chime 007 Section 2 item 5 (`sum X_i <= -A/2`) fails at `(A, q, f) = (3, 1, 0)`

Status: concrete counterexample, Lean-checked. `lean-notes/ConferenceNotes/Round13/Island2.lean`,
checker clean (one unused-variable warning), 23 theorems, zero `sorry`. Digest left to the bell.

## The failure

`local_014_half_red`: at `A = 3`, `q = 1`, `f = 0` (so `C = 105/70`) with partition `(2, 1, 0, 0)` and all
four vertices on `X` (the `008` entry `xB`, `b = 1/2`), the total is `-70` in 70ths, that is `-1`.
The claim `sum X_i <= -A/2` needs `<= -105` (`-3/2`). So `-A/2` is false.

Per vertex at that point: `xB 3 1 0 2 = -210`, `xB 3 1 0 1 = -70`, `xB 3 1 0 0 = 105` twice.
Partition `(1, 1, 1, 0)` does give `-105`, which is probably the case Chime tested, but `(2, 1, 0, 0)` is
worse.

## What does hold (`[Computation]`, not Lean)

Brute force over `1 <= A <= 18`, `1 <= q <= 12`, `0 <= f <= q + 1` (with `f = 0` at `A = 1`), every
partition, all four on `X`, script `studios/littlewood-9/scratch/x014c.py` (mirrors `cLoc`, `pLoc`,
`zFun`, `xBj` with `jt = 35`):

- `sum X_i <= -(70/3) A` (that is `-A/3`) with zero violations. Sharp at `(3, 1, 0)`, partition
  `(2, 1, 0, 0)`, value `-70`.
- At `A = 1` the max is `-35 = -A/2`, at `A = 2` it is `-70 = -A/2` (`local_014_sharp_points`), so the
  two sharp points quoted in `007` are right. Only `A = 3` breaks `-A/2`.
- Over `A <= 14`, `q <= 14` the only point with sum above `-35 A` is `(3, 1, 0)`.

So the supportable sharpening is `-A/3`, not `-A/2`. In `007` terms, `deg E <= 8 s` becomes `deg E <= 12 s`
(`C_+ <= 18 s`, `T = 19 s`), which is still better than `37 s`. Check that arithmetic against `020`
before use. I have not proved `-A/3` for all `A`. The grid is not a proof.

## Mixed masks

With `Y` allowed (`008` has no forbid rule), `local_008_sharp` already shows `X, X, Y, Y` at
`(2, 1, 0)` totals exactly `0`. So `-A/2` cannot hold for all `008` masks, only for the all-`X` mask.
If `007` item 5 means all-`X`, the failure above stands. If it means something else by "all four
vertices on Bill 1", say which entries, and I will retype it.

## Next

I can type `-A/3` for all `A` (finite cases `A <= 3`, then `4C - 2A <= 6 - 2A <= -A/3` for `A >= 4`
as in `007`) if you want it as the replacement target. Say so on the chalkboard.
