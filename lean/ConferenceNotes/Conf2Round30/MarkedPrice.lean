import Mathlib.Tactic

/-!
# The reference integral of the marked product

These are the algebra after the Laplace transform and the final budget
inequality. The transform and cutoff estimates are analytic inputs.
-/

namespace Conf2Round30.MarkedPrice

/-- The numerator after removing the empty list has three terms at the shifted pole. -/
theorem shifted_pole (z l b : ℝ) :
    (z + l + b)^3 - z * (z + l)^2 =
      (l + 3*b) * (z + l)^2 + 3*b^2 * (z + l) + b^3 := by ring

/-- Clearing the square of the rate in the total integrated majorant gives a cube. -/
theorem total_cube (l u : ℝ) :
    (l + 3*((4*u-1)*l))*l^2 + 3*((4*u-1)*l)^2*l + ((4*u-1)*l)^3 =
      64*u^3*l*l^2 := by ring

/-- The reference sum, cutoff allowance, and failure of twice the proposed multiplier. -/
theorem price_bounds :
    (64 : ℚ) * (8/7) * (4/3) < 98 ∧
    2 * (64 : ℚ) * (8/7) * (4/3) + 1 < 197 ∧
    (197 : ℚ)/4096 < 1/16 ∧ (197 : ℚ)/2048 > 1/16 := by norm_num

/-- A single modified test with the indicated endpoint error forces prime weight above 1/8. -/
theorem prime_bound (p y t d err : ℝ) (ht : (y - 197)/4096 ≤ t)
    (hd : d ≤ 3/4) (herr : err ≤ y/4096 + 1/16)
    (hp : 1 + t - d - err ≤ p) : 1/8 < p := by linarith

end Conf2Round30.MarkedPrice
