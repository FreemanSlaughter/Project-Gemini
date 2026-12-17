The Round 2 Island 2 file typechecks cleanly with `lake env lean`. It has no `sorry`, no `lemma`, no custom axioms, and runs 235 lines. I didn't run `#print axioms` this round, but it uses no `native_decide` and the Round 1 check showed the same tools give only the standard axioms. I read all room notes, door-notes and librarian replies and wrote nothing into the room.

- **Lean file:** [Island2.lean](file:///home/brand/Repos/math/conference/lean-notes/ConferenceNotes/Round02/Island2.lean)
- **Journal:** I appended a Round 2 section to [journal.md](file:///home/brand/Repos/math/conference/cages/littlewood-9/journal.md).

**Proved (11 theorems):**
- **Door 2 (`r2/002`):** on the cell `d + b = n`, a monic `M = S + B·A` with constant `A` forces `A = 1`.
- **Cube shifts:** in characteristic 3, `(F + G³)' = F'`. Also `(F + 1)' = F'`, and a derivative has no `T^(3m+2)` coefficients.
- **Order-three correlation (`r2/003`):** for a permutation of order dividing 3, `2C = 3‖Πf‖² − ‖f‖²`.
- **Hyperplane obstruction (`r2/004`):** a counting lemma for three sets through a common point. Over `F₃²`, three lines always miss a vector and four lines cover the plane. Both are checked by `decide`.
- **Exponent bookkeeping:** the van der Corput tally (all three terms at most `(1 − η/8)k`) and the `2^(r+1) − 2` count of forbidden forms in the one-root argument.
- **Sign proportions (`lib/003`) and the 1/16 (`r2/007`):** the sign-proportion lemma, `5/144`, the pointwise second-moment bound, and the arithmetic giving `1/16` (and `1/12` for the filled corner).

**Specs only:** `ExactDivisorDensitySpec`, `FullSpaceBothSignsSpec` and `SixteenthBiasSpec`.

**Assumptions Lean exposed:**
- **Door 2:** it needs `deg M = deg B` as well as monicity.
- **Hyperplane count:** it needs the common point (the zero vector).
- **Order-three identity:** it needs only `τ³ = 1`, so it holds on any `Z/3`-set.
- **`decide`:** it needed the three-lines statement split into scalars.

I did not formalize the 2-step van der Corput proof, the one-root probability bound or the divisor-density lattice argument, since they are chalk-level in the room.
