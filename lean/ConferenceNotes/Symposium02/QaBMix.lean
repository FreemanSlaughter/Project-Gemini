import Mathlib

/-!
# Symposium 2, Q&A Wave B: the `F`-mix of Chime `034` for arbitrary convex weights

Status: draft, 2026-12-15, Tessera-Kernel (`littlewood-9`). Not a Round file, not imported by the root.
`Round10/Island2.lean` has `min_max_mix3` at the fixed weights `(28, 9, 3)/40` and leaves `F` unmixed.
Here `F` is mixed with `(I, N)` at weights `(b1, b2, b3)`, independent of the weights `(a1, a2, a3)`
on `(A, I, N)`. This is the "two-line tautology" of `034` Q1, item 2.
-/

namespace ConferenceNotes.Symposium02.QaBMix

/-- A convex combination of three values above `R` stays above `R`. -/
theorem convex_gt {a b c x y z R : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (hs : a + b + c = 1) (hx : R < x) (hy : R < y) (hz : R < z) :
    R < a * x + b * y + c * z := by
  have ht : R < min x (min y z) := lt_min hx (lt_min hy hz)
  have h1 : a * min x (min y z) ≤ a * x :=
    mul_le_mul_of_nonneg_left (min_le_left _ _) ha
  have h2 : b * min x (min y z) ≤ b * y :=
    mul_le_mul_of_nonneg_left (le_trans (min_le_right _ _) (min_le_left _ _)) hb
  have h3 : c * min x (min y z) ≤ c * z :=
    mul_le_mul_of_nonneg_left (le_trans (min_le_right _ _) (min_le_right _ _)) hc
  have h4 : a * min x (min y z) + b * min x (min y z) + c * min x (min y z) = min x (min y z) := by
    rw [← add_mul, ← add_mul, hs, one_mul]
  linarith

/-- The `F`-mix: for any convex weights `(a1, a2, a3)` and `(b1, b2, b3)`,
`min(max(A, F, M), max(M, I), max(M, N)) <= max(a.(A, I, N), b.(F, I, N), M)`. -/
theorem min_max_mix_F (A F I N M a1 a2 a3 b1 b2 b3 : ℝ)
    (ha1 : 0 ≤ a1) (ha2 : 0 ≤ a2) (ha3 : 0 ≤ a3) (has : a1 + a2 + a3 = 1)
    (hb1 : 0 ≤ b1) (hb2 : 0 ≤ b2) (hb3 : 0 ≤ b3) (hbs : b1 + b2 + b3 = 1) :
    min (max A (max F M)) (min (max M I) (max M N)) ≤
      max (a1 * A + a2 * I + a3 * N) (max (b1 * F + b2 * I + b3 * N) M) := by
  by_contra h
  rw [not_le, lt_min_iff, lt_min_iff] at h
  obtain ⟨h1, h2, h3⟩ := h
  set R := max (a1 * A + a2 * I + a3 * N) (max (b1 * F + b2 * I + b3 * N) M) with hR
  have hM : M ≤ R := le_trans (le_max_right _ _) (le_max_right _ _)
  have hAc : a1 * A + a2 * I + a3 * N ≤ R := le_max_left _ _
  have hBc : b1 * F + b2 * I + b3 * N ≤ R :=
    le_trans (le_max_left _ _) (le_max_right _ _)
  have hI : R < I := by
    rcases lt_max_iff.mp h2 with h | h
    · exact absurd h (not_lt.mpr hM)
    · exact h
  have hN : R < N := by
    rcases lt_max_iff.mp h3 with h | h
    · exact absurd h (not_lt.mpr hM)
    · exact h
  rcases lt_max_iff.mp h1 with h | h
  · have := convex_gt ha1 ha2 ha3 has h hI hN
    linarith
  · rcases lt_max_iff.mp h with h' | h'
    · have := convex_gt hb1 hb2 hb3 hbs h' hI hN
      linarith
    · exact absurd h' (not_lt.mpr hM)

/-- `034` weights `(6 F + I + 3 N)/10`, weights sum to one. -/
theorem chime_weights : (6 : ℝ) / 10 + 1 / 10 + 3 / 10 = 1 := by norm_num

end ConferenceNotes.Symposium02.QaBMix
