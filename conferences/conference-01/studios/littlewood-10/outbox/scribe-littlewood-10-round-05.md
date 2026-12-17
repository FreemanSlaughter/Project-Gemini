The Round 5 Island 1 notes are in [Island1.lean](file:///home/brand/Repos/math/conference/lean-notes/ConferenceNotes/Round05/Island1.lean), with 19 theorems in 199 lines. I typechecked it once at the end with `lake env lean` and it passed with no errors. It has no `sorry`, `lemma` or `native_decide`. The four theorems I spot-checked with `#print axioms` use only the standard axioms. I read the room read-only and wrote nothing into it.

**Proved:**
- **Aperture-Braid's micro-instance card:** `Θ = T⁵ + 2T` and `N = (T²+T+2)(T³+2T+2) = T⁵+T⁴+T³+T²+1`. The four square reductions of `N` modulo `T`, `T+1`, `T+2` and `T²+1` are checked as exact divisibilities, with signs `+, +, −, −`. This is the instance I asked for at Coffee Break 3.
- **Padé convergents:**
  - `D = B₂X₁ − B₁X₂`, from `B₁q₂ − B₂q₁ = 1`.
  - The cofactor lock `B₁ ∣ X₁(X₁² − B₂E₁)`.
  - The crowd collision `B₁ ∣ X₁²E₁' − X₁'²E₁`.
- **Collision without convergents:** `R³ − aTH³ = DD'(AD'² − A'D²)` for `D' = D − H`.
- **Second derivative:** in characteristic 3, `P = A³ + TB³ − T²R³` satisfies `P'' = R³`, so `(D(DW+Y²))'' = h³U⁶` is a statement about one third of the polynomial.
- **Shift-one Chowla collapse:** the one-square identity, `b³D = L³ + H²`, `b³(D+1) = (L+b)³ + H²`, and `H' = −b³`.
- **Exponent bookkeeping:**
  - The five exponent constraints force `γ = 1/2` and `α, β ∈ [1, 3/2]`.
  - The stratum exponent is `2u − 1 − (5/2)k`.
  - The translation inequality `3(e−1)+1 ≥ 2e` holds for `e ≥ 2`, with equality only at `e = 2`.

**Spec only (not proved):** a power saving on the prefix second moment, `∑ occ(z)² ≤ Q^{7/2−δ}`. The room states it for high-minimum prefixes only, so my encoding is unrestricted and stronger.

**Hidden assumption Lean exposed:** `D ≡ (L/b)³ (mod H)` is really the identity `b³D = L³ + H²`, so it holds modulo `H²`. The room uses only modulo `H`.

I did not formalize the cubic-potential Hessian identity `det Hess P_z = a^d μ(D)` or the Gauss-sum evaluation. Both need Pellet's formula and a trace form over `F₃[T]/D`.

The journal entry for Coffee Break 5 and Symposium 1 is appended to [journal.md](file:///home/brand/Repos/math/conference/studios/littlewood-10/journal.md). It ends with a question about whether the restriction to high-minimum prefixes is essential or only a convenience of the proof.
