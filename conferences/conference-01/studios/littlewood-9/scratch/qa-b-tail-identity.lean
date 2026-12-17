import Mathlib

/-!
# Q&A Wave B scratch: the `14/33` tail for all `q`, and the `N = 0` ring identity

Status: scratch, 2026-12-15, Tessera-Kernel (`littlewood-9`). Not a Round file.
-/

namespace Scratch.QaBTail

/-- The `-0.7 q` tail of `round-10/island-2/room/015`:
`8 + (1.2 i - 2.8) q - A - 3w - 2Z - min(2i, 4)(q - A)_+`. -/
noncomputable def tail07 (i q A w Z : ℝ) : ℝ :=
  8 + (6 / 5 * i - 14 / 5) * q - A - 3 * w - 2 * Z - min (2 * i) 4 * max (q - A) 0

/-- The `alpha = 1/2` tail of `034`: `8 + (i - 2) q - A - 3w - 2Z - min(2i, 4)(q - A)_+`. -/
noncomputable def tailHalf (i q A w Z : ℝ) : ℝ :=
  8 + (i - 2) * q - A - 3 * w - 2 * Z - min (2 * i) 4 * max (q - A) 0

/-- The `-0.7 q` tail is at most `-1/5` for every real `q >= 1`, `A >= 0`, with no finite range.
The proof is a split on `i`, on the sign of `q - A`, and on `A >= 8` or `q >= 8`. -/
theorem tail07_le {i q A w Z : ℝ} (hi : i = 0 ∨ i = 1 ∨ i = 2 ∨ i = 3 ∨ i = 4)
    (hq : 1 ≤ q) (hA : 1 ≤ A) (hw : 0 ≤ w) (hZ : 0 ≤ Z) (h8 : 8 ≤ max A q)
    (h3 : i = 3 → min A q ≤ 3 * w + 2 * Z) (h4 : i = 4 → w = A) :
    tail07 i q A w Z ≤ -1 / 5 := by
  unfold tail07
  have h8' : 8 ≤ A ∨ 8 ≤ q := by
    rcases le_max_iff.mp h8 with h | h
    · exact Or.inl h
    · exact Or.inr h
  rcases hi with rfl | rfl | rfl | rfl | rfl
  · norm_num; rcases h8' with h | h <;> linarith
  · norm_num
    rcases le_total (q - A) 0 with hc | hc
    · rw [max_eq_right hc]; rcases h8' with h | h <;> linarith
    · rw [max_eq_left hc]; rcases h8' with h | h <;> linarith
  · norm_num
    rcases le_total (q - A) 0 with hc | hc
    · rw [max_eq_right hc]; rcases h8' with h | h <;> linarith
    · rw [max_eq_left hc]; rcases h8' with h | h <;> linarith
  · have hm := h3 rfl
    norm_num
    rcases le_total (q - A) 0 with hc | hc
    · rw [max_eq_right hc]
      rw [min_eq_right (by linarith)] at hm
      rcases h8' with h | h <;> linarith
    · rw [max_eq_left hc]
      rw [min_eq_left (by linarith)] at hm
      rcases h8' with h | h <;> linarith
  · have hm := h4 rfl
    subst hm
    norm_num
    rcases le_total (q - w) 0 with hc | hc
    · rw [max_eq_right hc]; rcases h8' with h | h <;> linarith
    · rw [max_eq_left hc]; rcases h8' with h | h <;> linarith

/-- The `alpha = 1/2` tail of `034` is at most `0` for every real `q >= 0`, `A >= 0`. -/
theorem tailHalf_le {i q A w Z : ℝ} (hi : i = 0 ∨ i = 1 ∨ i = 2 ∨ i = 3 ∨ i = 4)
    (hq : 0 ≤ q) (hA : 0 ≤ A) (hw : 0 ≤ w) (hZ : 0 ≤ Z) (h8 : 8 ≤ max A q)
    (h3 : i = 3 → min A q ≤ 3 * w + 2 * Z) (h4 : i = 4 → w = A) :
    tailHalf i q A w Z ≤ 0 := by
  unfold tailHalf
  have h8' : 8 ≤ A ∨ 8 ≤ q := by
    rcases le_max_iff.mp h8 with h | h
    · exact Or.inl h
    · exact Or.inr h
  rcases hi with rfl | rfl | rfl | rfl | rfl
  · norm_num; rcases h8' with h | h <;> linarith
  · norm_num
    rcases le_total (q - A) 0 with hc | hc
    · rw [max_eq_right hc]; rcases h8' with h | h <;> linarith
    · rw [max_eq_left hc]; rcases h8' with h | h <;> linarith
  · norm_num
    rcases le_total (q - A) 0 with hc | hc
    · rw [max_eq_right hc]; rcases h8' with h | h <;> linarith
    · rw [max_eq_left hc]; rcases h8' with h | h <;> linarith
  · have hm := h3 rfl
    norm_num
    rcases le_total (q - A) 0 with hc | hc
    · rw [max_eq_right hc]
      rw [min_eq_right (by linarith)] at hm
      rcases h8' with h | h <;> linarith
    · rw [max_eq_left hc]
      rw [min_eq_left (by linarith)] at hm
      rcases h8' with h | h <;> linarith
  · have hm := h4 rfl
    subst hm
    norm_num
    rcases le_total (q - w) 0 with hc | hc
    · rw [max_eq_right hc]; rcases h8' with h | h <;> linarith
    · rw [max_eq_left hc]; rcases h8' with h | h <;> linarith

/-- The `N = 0` step as a ring fact, over any commutative ring (Glint `038`, Q1(c)). -/
theorem n_zero_square {R : Type*} [CommRing R] {A B x3 x4 : R}
    (h : A * x3 * x4 = B * (x3 + x4)) :
    (A * x3 - B) * (A * x4 - B) = B ^ 2 := by
  linear_combination A * h

/-- The converse direction, so the identity is an equivalence when `A` is a non-zero-divisor. -/
theorem n_zero_square_iff {R : Type*} [CommRing R] [IsDomain R] {A B x3 x4 : R} (hA : A ≠ 0) :
    A * x3 * x4 = B * (x3 + x4) ↔ (A * x3 - B) * (A * x4 - B) = B ^ 2 := by
  constructor
  · intro h; linear_combination A * h
  · intro h
    have : A * (A * x3 * x4 - B * (x3 + x4)) = 0 := by linear_combination h
    rcases mul_eq_zero.mp this with h0 | h0
    · exact absurd h0 hA
    · linear_combination h0

end Scratch.QaBTail
