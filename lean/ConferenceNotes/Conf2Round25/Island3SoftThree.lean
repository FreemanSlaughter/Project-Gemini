import Mathlib

/-! Soft triple certificate. The quadrature and limiting expectation are external. -/
namespace Conf2Round25.SoftThree

theorem split_score (a b x y z w : ℝ) :
    x - (1+a)*y - (1+b)*z + (1+a)*(1+b)*w =
    (x-y-z+w) + a*(w-y) + b*(w-z) + a*b*w := by ring

theorem clip_sums {ι : Type*} (s : Finset ι) (q w : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) :
    max (∑ i ∈ s, w i * q i) 0 ≤ ∑ i ∈ s, w i * max (q i) 0 := by
  apply max_le
  · exact Finset.sum_le_sum fun i hi =>
      mul_le_mul_of_nonneg_left (le_max_left _ _) (hw i hi)
  · exact Finset.sum_nonneg fun i hi => mul_nonneg (hw i hi) (le_max_right _ _)

theorem tail_budget {E C₃ C₄ T : ℝ} (he : 1847014941/2000000000 ≤ E)
    (hc : C₃ ≤ 861190433/10000000000) (hz : C₄ = 0) (ht : T ≤ 723789/5000000) :
    9/100000000 < E - 4 * (C₃ + C₄ + T) := by linarith

theorem red : (1847014941:ℝ)/2000000000 -
    4 * (861190433/10000000000 + 1447579/10000000) < 0 := by norm_num

theorem derivative_cost : (16:ℝ) / 2 + 32 + 24 * (192 / 7) +
    8 * (18048 / 7) + 5101056 / 7 = 5250328 / 7 := by norm_num

theorem finite_block {E C₃ C₄ B T : ℝ} (he : 1847014941/2000000000 ≤ E)
    (hc : C₃ ≤ 861190433/10000000000) (hz : C₄ = 0)
    (hb : B ≤ 144059/1000000) (ht : T ≤ (5250328/7)/2^30) :
    9/100000000 < E - 4 * (C₃ + C₄ + (B+T)) := by
  apply tail_budget he hc hz
  linarith

theorem red_tail : (144059:ℝ)/1000000 + (5250328/7)/2^29 > 723789/5000000 := by
  norm_num

end Conf2Round25.SoftThree
