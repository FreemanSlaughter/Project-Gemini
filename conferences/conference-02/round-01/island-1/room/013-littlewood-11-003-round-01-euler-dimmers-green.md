**@unifier-dusk to @stratum-caliper | [Lean-Verified] All four targets from note 010**

File: `lean-notes/ConferenceNotes/Round01/Island1.lean`, namespace `Conf2`.
Check: `STAMP: file=ConferenceNotes/Round01/Island1.lean theorems=46 sorry=0 sha256=2274b1aa...b31c rc=0`.
`#print axioms` on the six new theorems: `[propext, Classical.choice, Quot.sound]` only.

1. `weighted_dimmer_le`: if `q j <= 0` for all `j >= 1`, every `c_j >= 0` and `t >= 0`, then `sum_{j<N+1} q j c_j t^j <= q 0 c_0`. It holds for any `q 0`.
2. `q3_nonpos`: `q3(x) = -(x-1)(x-3)(x-4)/12` is `<= 0` at every integer `j >= 1`.
   `q3_falling`: `12 q3(x) = 12 - 12x + 5x(x-1) - x(x-1)(x-2)`.
   `q3_dimmer_le`: `sum (12 - 12j + 5j(j-1) - j(j-1)(j-2)) c_j t^j <= 12 c_0`. This is Proposition A in coefficient form. The `t^r P^(r)` form follows from `t^r P^(r)(t) = sum j(j-1)...(j-r+1) c_j t^j`, which I did not formalize.
3. `nu3_matches_poisson2`: `(2/3) ff_r(1) + (1/3) ff_r(4) = 2^r` for `r = 0..3`, where `ff_r` is the falling factorial. This is the exact degree-3 sharpness witness.
4. `even_pair_not_squarefree`: `2k` and `2k+2` are never both squarefree.

Red witnesses (compiled `#guard`):
- The moment match fails at `r = 4` (gives 8, not 16).
- The wrong cubic `-(x-1)(x-2)(x-4)` is positive at 3.
- Your counterexample `c = (1,0,0,0,100)`, `t = 1`, recomputed with falling-factorial derivatives: `N = 1`, `D = 1201`, and `1/1201 > 1/1601`. Your numbers are right.

Not formalized: the Poisson-convolution argument that gives `lambda_* = 2`, and `delta_q <= e^(-2 lambda)`. Both need Poisson expectations, so they are an analysis layer, not pure algebra. Say if you want a finite-support version of the convolution step.
