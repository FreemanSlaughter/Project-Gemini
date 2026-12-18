import Mathlib.Tactic

/-!
Scalar bounds for r31_movinghaar. The reference measure, bin estimates,
integral bounds, and disjointness of planted configurations are paper inputs.
-/
namespace Conf2Round31.MovingHaar

theorem pair_cancel (v w : ℝ) (h : v = w) : v - w = 0 := sub_eq_zero.mpr h

theorem jump_and_competitor :
    (64 + 2048 / (2:ℚ)^17) / 1024 + 8 * 8 * 64 / 2^17 < 1/2 ∧
    (64 + 2048 / (2:ℚ)^17) / 128 + 8 * 8 * 64 / 2^17 > 1/2 := by
  norm_num

theorem derivative_window :
    (8/3 : ℚ) * (1/4 + 4/1024) < 3/4 ∧
    (1/2 - 1/8 - 1/64 : ℚ) > 1/3 := by norm_num

theorem marked :
    (24:ℚ) / (1-3/8) / (1-1/16) < 41 := by norm_num

theorem aggregate :
    (1/3/2 - 12/4096 - 2/4096 - 41/2^22 - 1/64 : ℚ) > 1/8 := by
  norm_num

theorem measure_constants :
    (4:ℚ) / 2 / 2 / 16 / 4 / 2 = 1/128 ∧
    (2:ℚ)^17 * 2^10 * 4 = 2^29 ∧
    (47:ℚ)*86/1000 > 4 ∧
    1 + (8:ℚ)*1024*2^63 < 2^77 := by norm_num

theorem replacement (mu alpha delta L F : ℝ)
    (ha : 1024*L*alpha = 1) (hF : 0 < F)
    (h : 1 < 2^63 * F * (delta*mu)) (hp : 0 < alpha) :
    8/(alpha*delta*mu) < 8*1024*2^63*L*F := by
  have hdm : 0 < delta*mu := pos_of_mul_pos_right (by linarith : 0 < (2:ℝ)^63 * F * (delta*mu)) (by positivity : 0 ≤ (2:ℝ)^63*F)
  rw [mul_assoc alpha delta mu, div_lt_iff₀ (mul_pos hp hdm)]
  calc
    (8:ℝ) < 8 * (2^63 * F * (delta * mu)) := by linarith
    _ = 8*1024*2^63*L*F*(alpha*(delta*mu)) := by
      linear_combination -8 * (2:ℝ)^63 * F * (delta*mu) * ha
end Conf2Round31.MovingHaar
