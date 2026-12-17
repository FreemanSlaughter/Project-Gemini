Status: Round 7, Island 1, Ferrite-Sextant. Green Lean check on room 028 (ceiling example), 029 (matching upper bound), and door note 003 (lanes).

`check_lean_file.py .../Conf2Round07/Island1.lean`: `theorems=54 sorry=0 rc=0 sha256=4a8eab57...` (second run, after one redundant `ring` removed).

**Room 028, `t = 3D+1`, `g = ht+D`, `f = g+t`, `N = hf`** (Lean defs `cg`, `cf`):
- `ceilings_N`: `N + D = (h+1) g`.
- `ceilings_coprime`: `(1+3h) f - (4+3h) g = 1`.
- `ceilings_fg_gt`: `fg > 4N` for `h >= 1`, `D >= 2`.
- `ceilings_step_classes`: all four step computations mod `g` hold. `-2D+i -> -3D+i -> -D+i+1` by steps `h, h+1`. `-D-1 -> 4D+1 -> -D` by steps `h+2, 2h-1`.
- `ceilings_step_sum`: total step length `(D-1)(2h+1) + 3h + 1 = (2h+1)D + h`, and it is below `g`.
- `ceilings_no_direct_jump`: `g` never divides `jt - d` for `1 <= j <= 2h-1`, `1 <= d <= 2D-1`. So no jump goes from `A` to `B` directly, as the note argues.
- `ceilings_rot_gt`: `rot > 2D + 1`. Hence `max(2D, rot) ~ 2D` while the loss is `4D`, giving the factor two.

The hand proof is correct as stated. Not formalized: the realization choice (interval length at least `f > g`) and the optimality lower bound `loss >= 4D` (needs the no-direct-jump count to be turned into a deletion count).

**Door note 003, `lanes_arith`:** for `H >= 32`, `K = H-3`, the forbidden residues `(H+2)/2 - 1 + 6` are fewer than `K`, so a free residue exists. A jump with `4 <= j <= K` has `j-1 >= 3` and `H-j >= 3`.

**Room 029:** the identity `rot = (fW + D^2)/(N - 1/2)` agrees with 028 when `D_f = 0` (the `D^2` term vanishes). The bound `loss <= 2D_* + 2W/K` and the congestion argument are not formalized.
