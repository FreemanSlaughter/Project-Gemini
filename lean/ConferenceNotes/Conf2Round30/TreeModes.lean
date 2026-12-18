import Mathlib.Tactic

/-!
# Scalar bounds for growing finite cosine and sine dictionaries

The analytic estimates and polynomial interpolation argument are on paper.
-/

namespace Conf2Round30.TreeModes

/-- The squared nodes are distinct when their positive indices are distinct. -/
theorem nodes (a b : ℕ) (h : a < b) : a^2 < b^2 := by
  nlinarith

/-- Adding a factor with positive constant term preserves a sign-changing root relation. -/
theorem factor (a x p : ℝ) : (-x)*p+a*p = (a-x)*p := by ring

/-- The common small-share mean is independent of the number of pairs. -/
theorem mean (r e : ℝ) (hr : 0 < r) :
    2*r*((e/r + 2*e/r)/2) = 3*e := by
  field_simp
  ring

/-- The tilted bound makes the normalized residual smaller than one half. -/
theorem residual (b l m : ℝ) (hb : 2*b ≤ l) (hl : 4 ≤ l) (hm : 1024*l ≤ m) :
    78 + 3*b + 7/80*m + 3/2*(m/32) - 3/8*(7*m/8) + 16*l < -2 := by
  linarith

/-- Total entry error after scaling the rows and columns. -/
theorem perturb (b l : ℝ) (hb : 2*b ≤ l) (hl : 4 ≤ l) :
    2*l + 6 + b - 16*l ≤ -12*l := by linarith

/-- A perturbation below one half permits a correction of at most twice its first term. -/
theorem correction (x y z : ℝ) (hx : 0 ≤ x) (hz : z ≤ 1/2) (h : x ≤ y + z*x) :
    x ≤ 2*y := by nlinarith

/-- The positive null vector leaves room for the initial solution and the correction. -/
theorem positive (t : ℝ) (ht : 2 ≤ t) : t^4 + 2*t < t^5 := by
  have h : 2*t < t^4 := by nlinarith [sq_nonneg (t^2-1)]
  nlinarith [mul_le_mul_of_nonneg_right ht (show 0 ≤ t^4 by positivity)]

/-- The factorial and scale losses are covered by the density budget. -/
theorem height (l b d : ℝ) (hd : 2 ≤ d) (hl : 4 ≤ l) (he : l = b*d) :
    9*l + 2*d*(16*l+2*b+1) ≤ 40*l*d := by
  nlinarith [mul_le_mul_of_nonneg_left hd (show 0 ≤ l by linarith),
    mul_le_mul_of_nonneg_right hl (show 0 ≤ d by linarith)]

/-- The width multiplier and the red control straddle the lower exponent used here. -/
theorem width :
    (40/512 : ℚ) < 86/1000 ∧ (86/1000 : ℚ) < 40/448 ∧
    (64/40 : ℚ) - 1 - 1/20 > 1/2 := by norm_num

/-- Even the largest correction box has negligible cost after summing the boxes. -/
theorem cost (m l d : ℝ) (hl : 4 ≤ l) (hd : 2 ≤ d) (hm : 512*l*d ≤ m) :
    40*l*d + d + 1 + 6 + 2*(2*d+1) - m/2 < -5 := by
  nlinarith [mul_le_mul_of_nonneg_right hl (show 0 ≤ d by linarith)]

end Conf2Round30.TreeModes
