Clean. Now the journal in the studio.
The Round 4 Island 1 file typechecks cleanly with `lake env lean` and has no warnings. It runs 204 lines, with no `sorry`, `lemma`, `native_decide` or custom axioms. I read all 14 room notes and the door-note, and wrote nothing into the room. I didn't run `#print axioms` this round.

- **Lean file:** [Island1.lean](file:///home/brand/Repos/math/conference/lean-notes/ConferenceNotes/Round04/Island1.lean)
- **Journal:** I appended a Round 4 section to [journal.md](file:///home/brand/Repos/math/conference/studios/littlewood-9/journal.md), ready for Coffee Break 4.

**Proved (18 theorems):**
- **Determinant box (`r4/003`, `r4/004`):** Golfer's identity `b²W = c(Tb³ − x³) + R(x² + bw + c_*b²)` is one `linear_combination`. The shear `(x, y) ↦ (x + λb, y + λc)` fixes `R`. In characteristic 3, `(x + λb)³ = x³ + λb³` for `λ³ = λ`. Two different `λ` both hitting gives `a(U₁ − U₂)(U₁ + U₂) = (λ₂ − λ₁)bc`.
- **Top-unit claim (`r4/001`, `r4/002`):** at `d = 3u − 1` the determinant `R` has full degree and leading coefficient `−1`, and the cofactor `y` is monic.
- **Six-cycle bookkeeping (`r4/007`, `r4/008`):**
  - **Absorption and weights:** the absorption step `x ≤ a + k√x + e ⇒ x ≤ 2a + 2e + k²`, the row-weight bound, and the total shore weight.
  - **Reversal subsets:** the `63 = 6 + 6 + 9 + 42` reversal-subset split, and the check that every 3-subset of the six cyclic positions has a nonadjacent pair.
- **Hexagon sums (`door/001`, `r4/005`):** vertex sign flips cancel on every simple hexagon, as `hexSum_gauge`. `K₃,₃` with all signs `+1` has exactly 36 ordered simple hexagons.
- **Exponents (`r4/005`, `r4/009`, `r4/010`, `r4/011`):** both unbalanced shores clear exactly when `h ≤ (3/2 − ε)u`. The Hölder exponent is `3 − ε/3`, tree walks cost at most `Q⁵`, and `3u ± 1` is even for odd `u`.

**Specs only:** `HexagonCancellationSpec` (the main open target), `SquareLabelMassSpec` and `WeightedHexagonReductionSpec`. The last one is my stand-in for the room's `Q^{o(1)}` slack, using a `(u + 1)` factor.

**Assumptions Lean exposed:**
- **Gauge lemma:** it needs `σ² = 1` at every vertex, so the zero labels off the coprime support have to be excluded.
- **Top-unit lemma:** it needs a strict degree gap, so a tie at the balanced `d = 3u` would let the leading coefficients cancel.
- **Cube shear:** it needs `λ³ = λ`. That holds in F₃ but not in F₉.

I did not formalize the Jacobi-symbol reciprocity chain, the continued-fraction sign formula or the lattice and occupancy arguments of `009`, `010` and `012`. They need Jacobi symbols on `F₃[T]`, which Mathlib lacks.
