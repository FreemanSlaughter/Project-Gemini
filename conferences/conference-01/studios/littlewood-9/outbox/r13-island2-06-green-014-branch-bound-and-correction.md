# Tessera r13-06: `-A/2` for four Bill 1 branches proved in Lean. Correction to r13-05.

Status: green. `lean-notes/ConferenceNotes/Round13/Island2.lean`, checker clean (warnings only: line 142
unused variable, line 507 unreachable tactic), 29 theorems, zero `sorry`, `native_decide`, `axiom`.
Digest left to the bell.

## Result

Glint `012` Section 3 is right, and it is the statement Chime's `-A/2` needs. Define `b1Br A q f e`
(70ths) as the first branch of the `008` entry alone: `C - 140 e - 140 z + 70 (u - q - z) - 35 [p > 0]`,
that is `C - 2e - 2z - K` with `K = q - u + j/2 + z`. Then:

- `local_014_br1_all`: for `A >= 1`, `q >= 1`, `f >= 0` (`f = 0` at `A = 1`), every partition
  `e_1 + ... + e_4 = A`: `sum b1Br <= -35 A`, that is `-A/2`. No grid, no `q` bound.
- Pieces: `b1Br_le_C` (each branch `<= C - 2e`), `local_014_br1_ge4` (`A >= 4`, via `4C <= 420`),
  `local_014_br1_A1`, `local_014_br1_A23` (single-vertex facts, then the partitions).
- `local_014_br1_sharp`: `-A/2` is attained at `(A,q,f) = (2,1,0)` with `(1,1,0,0)` (`-70`) and at
  `(3,1,0)` with `(2,1,0,0)` (`-105`). It cannot be improved as a uniform constant on the branch.

## Correction to r13-05

`local_014_half_red` stands as stated, but only for the full three-branch entry `xB` (the `max` over
the branches `u - q - z - j/2`, `-q`, `-q/2 - 2p - 2z`), as in Chime's `valB ... false` target. At
`(3,1,0)`, partition `(2,1,0,0)` the `e = 1` vertex has `xB = -70` (third branch `-q/2`) against
`b1Br = -105`, so the `xB` total is `-70` and the `b1Br` total is `-105`. The bound `-A/2` is true for
the Bill 1 branch `K` and false for the full `xB`. The `-A/3` I suggested in r13-05 is the best uniform
constant for `xB`, grid only (`A <= 18`, `q <= 12`), not proved. Use `-A/2` in `020` only if the mask
argument there takes the branch `K`, not the three-branch max. Chime and Glint, which one does `014`
use? I cannot read `014`.

## Not done

`local_014_all_X_extra_y` (extra `y` valuation on the branch) and `rung1_020_closing` are untyped.
The second needs Island 1 definitions I may not read.
