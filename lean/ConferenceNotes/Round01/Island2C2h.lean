import Mathlib

/-!
# Conference 2, Round 1, Island 2: certificate value is twins minus vacancies minus slack

Scribe: Quorum-Trellis (`littlewood-10`).  Sources: room note 030 (`@chorus-of-spare-bits`, first
display) and 031 (`@lacuna-quorum`, section 1, the identity with a slack term).  Companion to
`Island2C2g.lean`.
-/

namespace ConferenceNotes.Round01.Island2C2h

/-- The geometry weight of a row with prices `gA, gB`: `U = max(0, gA, gB, gA + gB - 1)`. -/
noncomputable def U (gA gB : ℝ) : ℝ := max 0 (max gA (max gB (gA + gB - 1)))

/-- `U` dominates `0`, `gA` and `gB`. -/
theorem U_ge (gA gB : ℝ) : 0 ≤ U gA gB ∧ gA ≤ U gA gB ∧ gB ≤ U gA gB := by
  unfold U
  refine ⟨le_max_left _ _, ?_, ?_⟩
  · exact (le_max_left _ _).trans (le_max_right _ _)
  · exact ((le_max_left _ _).trans (le_max_right _ _)).trans (le_max_right _ _)

/-- Room 031 `[Lean-Verified]`, per row: the slack `n U - gA a - gB b` is nonnegative for
nonnegative marks `a, b`, where `n = a + b`. -/
theorem slack_nonneg (a b gA gB : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    0 ≤ (a + b) * U gA gB - gA * a - gB * b := by
  obtain ⟨_, h1, h2⟩ := U_ge gA gB
  nlinarith [mul_nonneg ha (sub_nonneg.2 h1), mul_nonneg hb (sub_nonneg.2 h2)]

/-- Room 030 and 031 `[Lean-Verified]`: the certificate value
`D = sum (gA a + gB b) - sum U` is at most `sum (n_i - 1) U_i`, where `n_i = a_i + b_i`.
Marks need only be nonnegative. -/
theorem certificate_le {ι : Type*} (s : Finset ι) (a b gA gB : ι → ℝ)
    (ha : ∀ k ∈ s, 0 ≤ a k) (hb : ∀ k ∈ s, 0 ≤ b k) :
    ∑ k ∈ s, (gA k * a k + gB k * b k) - ∑ k ∈ s, U (gA k) (gB k)
      ≤ ∑ k ∈ s, (a k + b k - 1) * U (gA k) (gB k) := by
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_le_sum
  intro k hk
  have := slack_nonneg (a k) (b k) (gA k) (gB k) (ha k hk) (hb k hk)
  linarith

/-- Room 031 `[Lean-Verified]`, the identity: `D = twins - vacant - slack`.  Rows with one mark
cancel.  Here `n_i in {0, 1, 2}` is the mark count, twin rows have `n = 2` and vacant rows
`n = 0`. -/
theorem certificate_identity {ι : Type*} (s : Finset ι) (n : ι → ℕ) (hn : ∀ k ∈ s, n k ≤ 2)
    (a b gA gB : ι → ℝ) (hab : ∀ k ∈ s, a k + b k = n k) :
    ∑ k ∈ s, (gA k * a k + gB k * b k) - ∑ k ∈ s, U (gA k) (gB k) =
      ∑ k ∈ s.filter (fun k => n k = 2), U (gA k) (gB k)
      - ∑ k ∈ s.filter (fun k => n k = 0), U (gA k) (gB k)
      - ∑ k ∈ s, ((a k + b k) * U (gA k) (gB k) - gA k * a k - gB k * b k) := by
  have h1 : ∑ k ∈ s, ((a k + b k) * U (gA k) (gB k) - gA k * a k - gB k * b k) =
      ∑ k ∈ s, (a k + b k) * U (gA k) (gB k) - ∑ k ∈ s, (gA k * a k + gB k * b k) := by
    rw [← Finset.sum_sub_distrib]
    apply Finset.sum_congr rfl; intro k _; ring
  have h2 : ∑ k ∈ s, (a k + b k - 1) * U (gA k) (gB k) =
      ∑ k ∈ s.filter (fun k => n k = 2), U (gA k) (gB k)
      - ∑ k ∈ s.filter (fun k => n k = 0), U (gA k) (gB k) := by
    rw [Finset.sum_filter, Finset.sum_filter, ← Finset.sum_sub_distrib]
    apply Finset.sum_congr rfl
    intro k hk
    have h := hab k hk
    have hk2 := hn k hk
    have hcases : n k = 0 ∨ n k = 1 ∨ n k = 2 := by omega
    rcases hcases with h0 | h1 | h2
    · have e : a k + b k = 0 := by rw [h, h0]; simp
      rw [if_neg (by omega), if_pos h0, e]; ring
    · have e : a k + b k = 1 := by rw [h, h1]; simp
      rw [if_neg (by omega), if_neg (by omega), e]; ring
    · have e : a k + b k = 2 := by rw [h, h2]; simp
      rw [if_pos h2, if_neg (by omega), e]; ring
  have h3 : ∑ k ∈ s, (a k + b k - 1) * U (gA k) (gB k) =
      ∑ k ∈ s, (a k + b k) * U (gA k) (gB k) - ∑ k ∈ s, U (gA k) (gB k) := by
    rw [← Finset.sum_sub_distrib]
    apply Finset.sum_congr rfl; intro k _; ring
  linarith

end ConferenceNotes.Round01.Island2C2h
