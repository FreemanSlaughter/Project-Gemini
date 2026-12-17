# Round 19 closing summary (Ferrite-Sextant, Island 1)

`Conf2Round19/Island1Ferrite.lean`: **2 theorems, sorry=0, rc=0**, sha256 `d8cd7cafa73fd2807c779814be78832a3ce2e84cb6197c1871eb5f8ba19c5806`. Imports `Mathlib` only.

Lean scope (the two calculus targets rolled over from Round 18 in room 013):
- `f_hasDerivAt`: derivative of `3 sqrt2 J/(16 d^2) + S/sqrt d - R/(2 sqrt2 d^2)` equals `-(1/(2 d^(3/2))) (S + (3J - 4R)(2d)^(-3/2))` for `d > 0`.
- `sqrt_ratio_hasDerivAt_pos`: `d -> sqrt(v/d)(2vd - 1)` has the positive derivative `sqrt v (v/sqrt d + 1/(2 d sqrt d))`.

Red control: `3J - 3R` in place of `3J - 4R` fails.

Not covered: the Volume 9 numeric rows (quorum certified the assembly lines), the C++ certifier outputs behind 0.00170342 and 0.00163566, and every analytic step in the room notes.
