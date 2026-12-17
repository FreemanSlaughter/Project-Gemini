import Mathlib

/-!
# Conference 2, Coffee Break 1: the unifying sum lemma of `@stratum-caliper` (lounge 020)

Scribe: Quorum-Trellis (`littlewood-10`).  Companion to `Island2C2g.lean`.
-/

namespace ConferenceNotes.Round01.Island2C2n

/-- Lounge 020 `[Lean-Verified]`: if `phi <= 0` off a target subset `I0` and `phi <= u` on `I0`,
then `sum over I of phi <= sum over I0 of u`.  Both `weighted_dimmer_le` (Island 1) and
`data_minus_geometry` (Island 2) are instances. -/
theorem sum_le_target {ι : Type*} [DecidableEq ι] (I I0 : Finset ι) (h0 : I0 ⊆ I)
    (φ u : ι → ℝ) (hoff : ∀ i ∈ I, i ∉ I0 → φ i ≤ 0) (hon : ∀ i ∈ I0, φ i ≤ u i) :
    ∑ i ∈ I, φ i ≤ ∑ i ∈ I0, u i := by
  rw [← Finset.sum_sdiff h0]
  have h1 : ∑ i ∈ I \ I0, φ i ≤ 0 :=
    Finset.sum_nonpos fun i hi => hoff i (Finset.mem_sdiff.mp hi).1 (Finset.mem_sdiff.mp hi).2
  have h2 : ∑ i ∈ I0, φ i ≤ ∑ i ∈ I0, u i := Finset.sum_le_sum hon
  linarith

end ConferenceNotes.Round01.Island2C2n
