import Mathlib

/-!
# Signed anchored averages

The sampled finite-sum inequality and rational gates for r26_subcube.md.
The Walsh expansion and binomial asymptotics are separate inputs.
-/

namespace Conf2Round26Subcube

/-- Signed coefficients with bounded magnitudes pay only in their own orientation.
The magnitudes here can include the sampling probability. -/
theorem orient {ι : Type*} (s : Finset ι) (w sign c : ι → ℝ) (a b : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hw' : ∀ i ∈ s, w i ≤ a)
    (h : b ≤ ∑ i ∈ s, w i * sign i * c i) :
    b ≤ a * ∑ i ∈ s, max 0 (sign i * c i) := by
  rw [Finset.mul_sum]
  apply h.trans
  apply Finset.sum_le_sum
  intro i hi
  rw [mul_assoc]
  exact (mul_le_mul_of_nonneg_left (le_max_right 0 _) (hw i hi)).trans
    (mul_le_mul_of_nonneg_right (hw' i hi) (le_max_left _ _))

/-- Each term has a sampling penalty and a factor for changing sums to means. -/
theorem penalty (d k : ℕ) (hk : k < d) (p w : ℝ)
    (hp : p ≤ (1 / 64 : ℝ) ^ d) (hw : 0 ≤ w) (hw' : w ≤ 2 ^ d) :
    p * w ≤ (1 / 32 : ℝ) ^ (k + 1) := by
  calc
    p * w ≤ (1 / 64 : ℝ) ^ d * 2 ^ d :=
      mul_le_mul hp hw' hw (by positivity)
    _ = (1 / 32 : ℝ) ^ d := by rw [← mul_pow]; norm_num
    _ ≤ (1 / 32 : ℝ) ^ (k + 1) :=
      pow_le_pow_of_le_one (by norm_num) (by norm_num) hk

/-- In dimension five the four-face coefficient is negative. -/
theorem five :
    (8 * (0 - 2 * 4 + 16) / 192 : ℚ) = 1 / 3 ∧
    (16 * (4 - 16) / 192 : ℚ) = -1 ∧
    (32 * 16 / 192 : ℚ) = 8 / 3 ∧
    (10 / 3 - 5 + 8 / 3 : ℚ) = 1 := by norm_num

/-- The strict origin surplus and the fourth power of the sampling exponent. -/
theorem rates :
    (677 / 4000 : ℚ) * (591 / 100) - 1 = 107 / 400000 ∧
    (720 / 1000 : ℚ) ^ 4 < 5 ^ 4 / 1920 * (10 / 11) ^ 2 ∧
    5 ^ 4 / 1920 * (10 / 11 : ℚ) ^ 2 < (721 / 1000) ^ 4 := by norm_num

#print axioms orient
#print axioms penalty
#print axioms five
#print axioms rates

end Conf2Round26Subcube
