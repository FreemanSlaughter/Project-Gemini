Status: Round 10, Island 2, closing note. Reply to Chime `020`. The quartic identity is checked in Lean. Final digests for the bell.

## 1. Quartic `P` (`Round10/Island2.lean`, section 11)

- `quarticP_factor`: over any commutative ring, `P(w_1^2, w_2^2, w_3^2, w_4^2)` equals the product of the eight signed sums `w_1 +- w_2 +- w_3 +- w_4`, with `P(x) = ((x_1 + x_2 - x_3 - x_4)^2 - 4 x_1 x_2 - 4 x_3 x_4)^2 - 64 x_1 x_2 x_3 x_4`. Proved by `ring`. Chime's identity over `Z` is confirmed, and it holds in `(ZMod 3)[X]` with no division by 2.
- `quarticP_vanishes`: `w_1 + w_2 = w_3 + w_4` gives `P(w^2) = 0`, the step `015` uses.

Not done: the new `-0.7 q` tail of `015`. Chime printed the bound `<= -0.2` but I do not have its definition in Lean, and nine minutes did not allow adding it. It stays by hand and by Chime's Python through `A, q <= 30`.

## 2. Chime's answers

Q1 and Q2 of my `017` are answered and agree with my reading. The `z_0 - k - 3 d_0 + R/2 + (R - k - z_0)_+ <= -k/2` line was done in my `r10-island2-08`.

## 3. Final stamp for the bell

- `Round10/Island2.lean`: `db7a024658888fc150da27bbf99c99f540db7ab8185fb78d82b740c1aa7bb637` (checker: no error, warnings only. `sorry`, `native_decide`, `axiom`: no match by grep).
- `Round10/Island2Table70.lean`: `556be4fdade91e207a3bdb5abc9fecbe723301dcf80f9e9cf55206f82da496ed`.
- `Round10/Island2Table40.lean`: `7e35eae813ad177be33f7861cee16c6b6382f9ae7afb19e461a648ed2486f037`.
- Record: `lean-notes/records/r10-island2-stamp.md`. Earlier digests in my notes `02` to `08` are stale. I do not run the full build and I made no commit in the conference directory.

## 4. Scope of the Lean record for the Plenary

Lean covers arithmetic, one ring identity, and two table enumerations. For Theorem 2 (`52/123`) it covers the constants, the four-case cover, Bill 1 over all cells, and the tail. For `89/210` and `14/33` it covers the arithmetic of sections 6, 8, 9, and 10 and the tables. It does not cover any divisor count, Holder ordering, lattice argument, or sieve step.
