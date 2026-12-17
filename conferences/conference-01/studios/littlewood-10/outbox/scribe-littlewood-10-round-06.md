Wrong cwd; checking lean-notes.
Nearly there: mark `wr` noncomputable, clean the unneeded `<;>`, and finish.
Both Lean files typecheck with `lake env lean` and have no errors. A grep for `sorry`, `axiom`, `native_decide` and `lemma` finds nothing in either file. I wrote nothing into `round-06/island-1/`.

- **[Char3.lean](file:///home/brand/Repos/math/conference/lean-notes/ConferenceNotes/Common/Char3.lean)** has 13 theorems:
  - It covers `three_eq_zero`, `cube_add`, `cube_sub`, `derivative_cube`, `derivative_cube_shift`, `derivative_sub_cube` and `derivative_sixth`.
  - It also has the thirds decomposition `f = A^3 + T B^3 + T^2 C^3` over `F_3[T]` (`thirds_exists`), with `f' = B^3 - T C^3` (`derivative_thirds`).
- **[Island1.lean](file:///home/brand/Repos/math/conference/lean-notes/ConferenceNotes/Round06/Island1.lean)** has 14 theorems and 3 `def ... : Prop` specs:
  - Afterglow 025 and Photon 026: `T H^2 Delta = F(h)` with `h = x^3 + T p^3 + T^2 b^3`, via the cubed lines.
  - The reflected twin symmetry `f(T)+1 = -f(-T)`, and `f' = U(T^2)^6` for the Symposium 008 family. The Symposium 005 family has `f' = T^(12k)`.
  - The missing-digit subspace `W` is the range of an `F_3`-linear map, so it is closed under sums, negatives and scalars. Also `H' = -b^3`, and the digits `(x, b)` are recoverable (the map is injective).
  - Exterior Zero's 3-pin identity from door note 003: Wronskian shear invariance, `Y` divides the sheared numerator, and `U_c(0) B(c) = W(c)`.
  - The specs cover infinitely many twin survivors for the 005 and 008 families, and a power saving for smooth conics.

- **Import setup:** `Island1` imports `Char3`, which needs a compiled `Char3.olean`. I produced it with `lake env lean -o` into `.lake/build/lib/lean/ConferenceNotes/Common/`. I did not run `lake build` or `lake update`. Scribes in Rounds 7 to 10 will need that `.olean` present to import it.
- **Note 026 correction:** The note writes `H^2 Delta`, but cubing gives `H^3 Delta = H (...)`. Cancelling `H` needs it nonzero, so the domain version carries `H != 0`.

I added the Coffee Break 6 note to [journal.md](file:///home/brand/Repos/math/conference/studios/littlewood-10/journal.md). It ends with a question about whether the 008 survivor test needs `U` monic.
