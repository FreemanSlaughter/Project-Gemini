import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-!
# Prices for a symmetric middle interval

Only the finite comparison inequalities are checked here. The distribution
of products of primes and the polytope computations are separate inputs.
-/

namespace Conf2Round24Middle

/-- A subset of sign s replaced by its odd-length complement changes the sum by -2s. -/
theorem complement_step (g s : ℤ) : (g - s) + (-s) = g - 2*s := by ring

/-- The signed cost per cell after subtracting the comparison mass. -/
theorem wheel_credit {actual reference : ℝ} (g : ℝ)
    (hp : 0 ≤ actual) (hu : actual ≤ 4 * reference) :
    g * (actual - reference) ≤ (if g ≥ 0 then 3*g else -g) * reference := by
  split
  · next h =>
      have := mul_le_mul_of_nonneg_left hu h
      linarith
  · next h =>
      have := mul_nonpos_of_nonpos_of_nonneg (le_of_not_ge h) hp
      linarith

/-- The first direct method still pays for the eleventh. -/
theorem direct_eleven :
    (704698 + 219037 + 4 + 1 : ℚ) / 1000000 + 7/100 < 1 := by norm_num

/-- The triple and quintuple alone exceed one under the direct thirteenth price,
even allowing one millionth of outward rounding in each. -/
theorem direct_thirteen_red :
    1 < (781805 + 547256 : ℚ) / 1000000 := by norm_num

/-- Seven edge bisections and the convolution price leave more than a tenth. -/
theorem conv_thirteen :
    (772960 + 117601 + 20 + 1 + 1 : ℚ) / 1000000 + 1/10 < 1 := by norm_num

/-- The fourteenth still leaves nineteen thousandths. -/
theorem conv_fourteen :
    (813562 + 167191 + 50 + 1 + 1 + 1 : ℚ) / 1000000 + 19/1000 < 1 := by norm_num

/-- The first two computed prices in the fifteenth already exceed one. -/
theorem conv_fifteen_red :
    1 < (850221 + 225086 : ℚ) / 1000000 := by norm_num

end Conf2Round24Middle
