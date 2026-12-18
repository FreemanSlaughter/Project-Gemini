import Mathlib

/-!
# Scalar bounds for the twelve-times-cutoff tent
The analytic arguments are in r28_halfband.md.
-/
namespace Conf2Round28.HalfBandwidth

/-- The larger group size satisfies this bound on the base interval. -/
theorem base_mass (u : ℝ) (h : 5/3 ≤ u) (k : u ≤ 2) :
    1 ≤ 3*u/5 ∧ u ≤ 2 := by constructor <;> linarith

/-- Combine a tangent line with the rational logarithm estimate at 5/3. -/
theorem tangent (u : ℝ) :
    1 + 8/15 + (3/5)*(u-1-5/3) ≤ 3*u/5 := by linarith

/-- When neither group reaches 5/3 both exceed 4/3. -/
theorem both_small (u v : ℝ) (h : 3 ≤ u+v) (a : u < 5/3) (b : v < 5/3) :
    5 ≤ 3*u*v := by
  have hu : 4/3 ≤ u := by linarith
  have hv : 4/3 ≤ v := by linarith
  nlinarith [mul_nonneg (sub_nonneg.mpr hu) (sub_nonneg.mpr hv)]

/-- The exact fourth moment price holds from the smallest kernel n=18. -/
theorem moment (n : ℝ) (h : 18 ≤ n) :
    (2*n+3) / ((2*n^3+n)/3) ≤ (13/4)/n^2 := by
  have hn : 0 < n := by linarith
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  nlinarith [mul_nonneg (sub_nonneg.mpr h) (sq_nonneg n)]

/-- A ceiling in the endpoint correction still fits strictly inside the window. -/
theorem ceiling (t : ℕ) (h : 3 ≤ t) :
    8*((6*t+3)/4-1)+3 < 12*t ∧ 6*t ≤ 4*((6*t+3)/4) := by omega

/-- The two signed corrections combine into one envelope. -/
theorem envelope (p q a d : ℝ) (hp : 0 ≤ p) (hp' : p ≤ 1)
    (hq : 0 ≤ q) (hq' : q ≤ 1) (ha : 0 ≤ a) (hd : a ≤ d) :
    |d*p-a*q| ≤ d := by
  rw [abs_le]
  constructor <;> nlinarith

/-- Positive margin and failed smaller multiplier for this estimate. -/
theorem price :
    (4^2*(13/4) / (31/10)^2 : ℚ) < (7/3)^2 ∧
    (12*(13/4)/(31/10)^2 + 2*(7/3) : ℚ) < 35/4 ∧
    (2 * (3/5) * (35/4) / 6^2 : ℚ) = 7/24 ∧
    (1 - 7/24 : ℚ)^2 - 1/2 = 1/576 ∧
    ((1 - 2*(3/5)*(35/4)/5^2)^2 - 1/2 : ℚ) < 0 := by
  decide +kernel

end Conf2Round28.HalfBandwidth
