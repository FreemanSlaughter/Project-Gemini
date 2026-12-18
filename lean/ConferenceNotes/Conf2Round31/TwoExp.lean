import Mathlib.Tactic

/-!
# Two real exponents for the simplex filter

Algebraic cancellation and scalar bounds. Analytic estimates are in r31_twoexp.md.
-/

namespace Conf2Round31.TwoExp

/-- Factoring the normalized cosh minus the normalized sinh on the lower half. -/
theorem residual (p u : ℝ) (hp : 0 < p) (hl : p < 1) (hu : 0 < u) :
    (u + p^2/u - 2*p)/(1-p)^2 - (u - p^2/u)/(1-p^2) =
    -(2*p/((1-p)^2*(1+p))) * (1-u) * (1-p/u) := by
  have hn : 1 - p ^ 2 ≠ 0 := by nlinarith
  have hm : 1 - p ≠ 0 := by linarith
  field_simp
  ring

/-- The coefficient of the residual decays at least as fast as eight times p. -/
theorem factor_le (p : ℝ) (hp : 0 < p) (hl : p ≤ 1/2) :
    2*p/((1-p)^2*(1+p)) ≤ 8*p := by
  have h : 1/4 ≤ (1-p)^2 := by nlinarith
  have hw : 1/4 ≤ (1-p)^2*(1+p) := by nlinarith
  apply (div_le_iff₀ (by linarith : 0 < (1-p)^2*(1+p))).2
  nlinarith

/-- After clearing factorials in the small parameter estimate the excess is nonnegative. -/
theorem small_coeff (j : ℝ) (hj : 1 ≤ j) :
    3*(2*j+1) ≤ 3+(2*j)*(2*j+1) := by nlinarith

/-- Variation constants for the even periodic reflection and the integral bound. -/
theorem variation :
    (3:ℚ)*2+2*2*8+2*40 = 118 ∧ (2:ℚ)*2+2*8 = 20 ∧
    (118:ℚ)+4*20 ≤ 200 ∧ (8:ℚ)*(2^13*200+8) < 2^24 := by norm_num

/-- The scalar deviation bound with a combined one-sided error allowance. -/
theorem guarantee (P X Y Z M S R e : ℝ) (h : 0 ≤ P - 1 + X + Y + Z)
    (hx : X ≤ M * S) (hy : Y ≤ M * R) (hz : Z ≤ e) :
    1 - M * (S + R) - e ≤ P := by linarith

/-- Conversely a missing prime forces a large deviation of the same composite test. -/
theorem converse (P X Y Z M S R : ℝ) (h : 0 = P - 1 + X + Y + Z)
    (hx : |X| ≤ M * S) (hy : |Y| ≤ M * R) :
    |Z - (1 - P)| ≤ M * (S + R) := by
  rw [abs_le] at *
  constructor <;> linarith

/-- The residual to target ratio contracts from one integer scale to the next. -/
theorem ratio (n : ℝ) (hn : 1 ≤ n) : (n+1)^3 ≤ 8*n^3 := by
  have h : (n+1)^3 ≤ (2*n)^3 := by gcongr; linarith
  linarith

/-- The initial exponents suffice, while a shorter exponent misses this bound. -/
theorem start :
    (1:ℚ)/(3*2^32)+2^24*128^3/2^128 < 1/2^33 ∧
    (1:ℚ)/(3*2^32)+2^24*48^3/2^48 > 1/2^33 ∧
    (8:ℚ)/2^6 = 1/8 := by norm_num

end Conf2Round31.TwoExp
