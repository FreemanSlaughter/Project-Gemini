import Mathlib

/-! Scalar bounds for erasing order statistics in the signed prefix dual. -/
namespace Conf2Round25.Overwrite

theorem count {n : ℝ} (hn : 215 ≤ n) :
    17 / 32 ≤ 9 * (n-5) * (n-7) / (16*n^2) := by
  have h : 0 < n := by linarith
  rw [le_div_iff₀ (by positivity : 0 < (16:ℝ) * n^2)]
  nlinarith [mul_nonneg (show 0 ≤ n - 215 by linarith) (show 0 ≤ n - 1 by linarith)]

theorem count_red :
    (9:ℝ) * (213-5) * (213-7) / (16*213^2) < 17/32 := by norm_num

theorem absolute_cost {A M P N U V : ℝ} (hm : 2 ≤ M) (hp : P ≤ 1)
    (hu : 0 ≤ U) (hgain : 0 ≤ A + P - N + U - V - M * U)
    (ht : 17/32 * (2*A-1) ≤ N + U + V) :
    A ≤ 49/2 ∧ |A| + P + N + U + V ≤ 51 := by
  have h : N + U + V ≤ A + P := by nlinarith
  constructor
  · linarith
  · cases le_total 0 A with
    | inl ha => rw [abs_of_nonneg ha]; linarith
    | inr ha => rw [abs_of_nonpos ha]; linarith

end Conf2Round25.Overwrite
