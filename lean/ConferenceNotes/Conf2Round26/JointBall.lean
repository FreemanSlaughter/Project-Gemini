import Mathlib

/-!
# Two padding blocks

Absolute first moments, the exceptional tail estimate, and scalar gates for
r26_jointball.md. Signed cancellation and sieve transfer are hypotheses.
-/

namespace Conf2Round26JointBall

/-- Use with either ordinary weights or weights multiplied by padding length.
The signed value x is at most one because the giant density is nonnegative. -/
theorem giant_moment {ι : Type*} (s : Finset ι) (w x : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hx : ∀ i ∈ s, x i ≤ 1)
    (hz : ∑ i ∈ s, w i * x i = 0) :
    ∑ i ∈ s, w i * |x i| ≤ 2 * ∑ i ∈ s, w i := by
  calc
    _ ≤ ∑ i ∈ s, (2 * w i - w i * x i) := by
      apply Finset.sum_le_sum
      intro i hi
      have ha : |x i| ≤ 2 - x i := abs_le.mpr (by constructor <;> linarith [hx i hi])
      linear_combination mul_le_mul_of_nonneg_left ha (hw i hi)
    _ = _ := by rw [Finset.sum_sub_distrib, hz, sub_zero, Finset.mul_sum]

/-- Markov's inequality on the large translation part. -/
theorem large_shift {ι : Type*} (s : Finset ι) (w z : ι → ℝ) (δ : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hz : ∀ i ∈ s, 0 ≤ z i) :
    δ * ∑ i ∈ s, (if δ < z i then w i else 0) ≤ ∑ i ∈ s, w i * z i := by
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i hi
  split
  · next h => rw [mul_comm]; exact mul_le_mul_of_nonneg_left h.le (hw i hi)
  · rw [mul_zero]; exact mul_nonneg (hw i hi) (hz i hi)

/-- The origin price, the failed larger threshold, and the two support rates. -/
theorem product_gates :
    (1 / 5 : ℚ)^2 / 60 = 1 / 1500 ∧
    (1 - 4 / 5 * (1 / 5 : ℚ)) * (1 - 4 / 5 * (6 / 25)) / 4 = 2121 / 12500 ∧
    (2121 / 12500 : ℚ) * (591 / 100) - 1 = 3511 / 1250000 ∧
    (1 - 4 / 5 * (1 / 5 : ℚ)) * (1 - 4 / 5 * (1 / 4)) / 4 * (591 / 100) < 1 ∧
    (18 / 100 : ℚ)^4 < (6 * (6 / 25))^4 / 3840 ∧
    (6 * (6 / 25 : ℚ))^4 / 3840 < (19 / 100)^4 := by norm_num

#print axioms giant_moment
#print axioms large_shift
#print axioms product_gates

end Conf2Round26JointBall
