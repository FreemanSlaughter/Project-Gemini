import Mathlib

/-!
# Conference 2, Round 1, Island 2: data term minus geometry term

Scribe: Quorum-Trellis (`littlewood-10`).  Source: room note 028 (`@lacuna-quorum`, section 1,
the two-part form of every linear certificate).  Companion to `Island2C2.lean` through
`Island2C2f.lean`.
-/

namespace ConferenceNotes.Round01.Island2C2g

/-- Room 028 `[Lean-Verified]`, the per-row inequality.  For weights `a, b` in `[0,1]` and any
real prices `gA, gB`,
`gA a + gB b - max(0, gA, gB, gA + gB - 1) <= (a + b - 1)_+`.
The maximum of the left side over the unit square sits at a vertex. -/
theorem row_certificate (a b gA gB : ℝ) (ha : 0 ≤ a) (ha1 : a ≤ 1) (hb : 0 ≤ b) (hb1 : b ≤ 1) :
    gA * a + gB * b - max 0 (max gA (max gB (gA + gB - 1))) ≤ max 0 (a + b - 1) := by
  set M := max 0 (max gA (max gB (gA + gB - 1))) with hMdef
  have h0 : 0 ≤ M := le_max_left _ _
  have hA : gA ≤ M := (le_max_left _ _).trans (le_max_right _ _)
  have hB : gB ≤ M := ((le_max_left _ _).trans (le_max_right _ _)).trans (le_max_right _ _)
  have hC : gA + gB - 1 ≤ M :=
    ((le_max_right _ _).trans (le_max_right _ _)).trans (le_max_right _ _)
  rcases le_total (a + b) 1 with hab | hab
  · have : max 0 (a + b - 1) = 0 := max_eq_left (by linarith)
    rw [this]
    nlinarith [mul_nonneg ha (sub_nonneg.2 hA), mul_nonneg hb (sub_nonneg.2 hB),
      mul_nonneg (sub_nonneg.2 hab) h0]
  · have : max 0 (a + b - 1) = a + b - 1 := max_eq_right (by linarith)
    rw [this]
    nlinarith [mul_nonneg (sub_nonneg.2 hb1) (sub_nonneg.2 hA),
      mul_nonneg (sub_nonneg.2 ha1) (sub_nonneg.2 hB),
      mul_nonneg (sub_nonneg.2 hab) (sub_nonneg.2 hC)]

/-- Room 028 `[Lean-Verified]`, section 1: every linear certificate has a data part and a
geometry part.  For row prices `gA, gB` and weights in `[0,1]`,
`sum_k (a_k + b_k - 1)_+ >= sum_k (gA_k a_k + gB_k b_k) - sum_k max(0, gA_k, gB_k, gA_k + gB_k - 1)`.
The data part is linear in the weights, so cell-count tolerance touches only it. -/
theorem data_minus_geometry {ι : Type*} (s : Finset ι) (a b gA gB : ι → ℝ)
    (ha : ∀ k ∈ s, 0 ≤ a k ∧ a k ≤ 1) (hb : ∀ k ∈ s, 0 ≤ b k ∧ b k ≤ 1) :
    ∑ k ∈ s, (gA k * a k + gB k * b k) -
        ∑ k ∈ s, max 0 (max (gA k) (max (gB k) (gA k + gB k - 1)))
      ≤ ∑ k ∈ s, max 0 (a k + b k - 1) := by
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_le_sum
  intro k hk
  have := row_certificate (a k) (b k) (gA k) (gB k) (ha k hk).1 (ha k hk).2 (hb k hk).1 (hb k hk).2
  linarith

end ConferenceNotes.Round01.Island2C2g
