import Mathlib.Tactic

/-! The cubic bounded test and branch exponents. Laplace inversion,
the jump asymptotic and the correction argument are paper proofs. -/
namespace Conf2Round31.HaarJump

theorem harmonic (s : ℝ) :
    (3*s-s^3)/2 = (9*s+(3*s-4*s^3))/8 := by ring

theorem cubic_bound (s : ℝ) (l : -1 ≤ s) (u : s ≤ 1) :
    -1 ≤ (3*s-s^3)/2 ∧ (3*s-s^3)/2 ≤ 1 := by
  constructor
  · nlinarith [mul_nonneg (sq_nonneg (1+s)) (show 0 ≤ 2-s by linarith)]
  · nlinarith [mul_nonneg (sq_nonneg (1-s)) (show 0 ≤ 2+s by linarith)]

theorem peak (a b : ℚ)
    (ha : a = 9/16 ∨ a = 1/16 ∨ a = -1/16 ∨ a = -9/16)
    (hb : b = 9/16 ∨ b = 1/16 ∨ b = -1/16 ∨ b = -9/16) :
    (a = 9/16 ∧ b = 9/16) ∨ a+b-1 ≤ -3/8 := by
  rcases ha with rfl|rfl|rfl|rfl <;> rcases hb with rfl|rfl|rfl|rfl <;> norm_num

theorem rates :
    2*(9/16:ℚ)-1 = 1/8 ∧ 2*(1/2:ℚ)-1 = 0 ∧
    9/16 + (-9/16:ℚ) = 0 ∧ 1/16 + (-1/16:ℚ) = 0 ∧
    (9/16:ℚ) - 1 < 0 ∧ (1:ℚ) - 9/16 > 0 := by norm_num

theorem reflect (v w : ℝ) :
    (v-w)/2 + (v+w)/2 = v ∧ (v+w)/2 - (v-w)/2 = w := by
  constructor <;> ring

theorem rough_rates :
    (4:ℚ)*(1/2 - 1/24 + 1/3 - 1/81) > 28/9 ∧
    (14:ℚ)/(3*(28/9)) = 3/2 ∧
    (8/19:ℚ)*(5/2) - 1 = 1/19 ∧ (8/19:ℚ)*(1/8) = 1/19 := by norm_num

end Conf2Round31.HaarJump
