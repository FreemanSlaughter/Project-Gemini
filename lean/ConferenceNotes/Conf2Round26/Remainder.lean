import Mathlib

/-!
# Bilinear discrepancy on disjoint size blocks

The signed test can choose constant or parity independently by size.
The exact prefix identities, interval tables and column checks are external
inputs from `r26_bands.json`. No grid-to-continuum claim is made.
-/

namespace Conf2Round26Remainder

/-- Choosing the larger signed response in each disjoint block dominates
every size-dependent convex combination. -/
theorem block_max {ι : Type*} (s : Finset ι) (a b t : ι → ℝ)
    (ht : ∀ i ∈ s, t i ∈ Set.Icc (0 : ℝ) 1) :
    (∑ i ∈ s, (t i * a i + (1 - t i) * b i)) ≤ ∑ i ∈ s, max (a i) (b i) := by
  refine Finset.sum_le_sum fun i hi => ?_
  have h₁ := mul_le_mul_of_nonneg_left (le_max_left (a i) (b i)) (ht i hi).1
  have h₂ := mul_le_mul_of_nonneg_left (le_max_right (a i) (b i))
    (sub_nonneg.mpr (ht i hi).2)
  linarith

/-- The reference pays a uniform column deficit once. The distinguished
prime column is exempt from the pointwise bound since its actual mass is zero.
Here `r` already includes the frequency multiplier. -/
theorem padded_bound {ι : Type*} (s : Finset ι) (x z v r : ι → ℝ) (p : ℝ)
    (hx : ∀ i ∈ s, 0 ≤ x i) (hc : ∀ i ∈ s, x i = 0 ∨ r i ≤ v i + p)
    (hm : ∑ i ∈ s, x i = ∑ i ∈ s, z i)
    (hr : ∑ i ∈ s, x i * r i = ∑ i ∈ s, z i * r i) :
    (∑ i ∈ s, z i * (r i - v i - p)) ≤ ∑ i ∈ s, (x i - z i) * v i := by
  have h : (∑ i ∈ s, x i * r i) ≤ ∑ i ∈ s, x i * (v i + p) := by
    refine Finset.sum_le_sum fun i hi => ?_
    rcases hc i hi with h | h
    · simp [h]
    · exact mul_le_mul_of_nonneg_left h (hx i hi)
  simp only [mul_add, Finset.sum_add_distrib, ← Finset.sum_mul, hm, hr] at h
  simp only [mul_sub, sub_mul, Finset.sum_sub_distrib, ← Finset.sum_mul]
  linarith

/-- Mix a negative-frequency exact split witness with a positive-frequency
one. The latter pays at most its own cost if the former has cost zero. -/
theorem mix_zero (a b u : ℝ) (ha : a < 0) (hb : 0 < b) (hu : 0 ≤ u) :
    ∃ t ∈ Set.Icc (0 : ℝ) 1, (1 - t) * a + t * b = 0 ∧ t * u ≤ u := by
  have hd : 0 < b - a := by linarith
  have ht : -a / (b - a) ≤ 1 := (div_le_one hd).mpr (by linarith)
  refine ⟨-a / (b - a), ⟨div_nonneg (by linarith) hd.le, ht⟩, ?_, ?_⟩
  · field_simp
    ring
  · exact mul_le_of_le_one_left hu ht

/-- Outward rounding of the three certified bounds in millionths. -/
theorem grid_brackets :
    (92125 : ℚ) / 10000 < 9212561 / 1000000 ∧ (14559093 : ℚ) / 1000000 < 14560 / 1000 ∧
    (32948 : ℚ) / 10000 < 3294843 / 1000000 ∧ (7820940 : ℚ) / 1000000 < 7821 / 1000 ∧
    (21190 : ℚ) / 10000 < 2119008 / 1000000 ∧ (6790717 : ℚ) / 1000000 < 6791 / 1000 := by
  norm_num

#print axioms block_max
#print axioms padded_bound
#print axioms mix_zero
#print axioms grid_brackets

end Conf2Round26Remainder
