import Mathlib.Tactic
import Mathlib.Analysis.Complex.ExponentialBounds
import Mathlib.Analysis.SpecialFunctions.Exp

/-!
# Cutoff constants for marked and ordinary exponential products

The Fourier inversion and the simplex product integral are analytic inputs.
These bounds control the two pointwise regimes and the integrated costs.
-/

namespace Conf2Round30.MarkedCut

/-- The transition lies beyond the point where the exponential exceeds three. -/
theorem transition : 3 < Real.exp (9/8) := by
  rw [show (9/8 : ℝ) = 1 + 1/8 by norm_num, Real.exp_add]
  have h₁ : (27:ℝ)/10 < Real.exp 1 := by linarith [Real.exp_one_gt_d9]
  have h₂ := Real.add_one_le_exp ((1:ℝ)/8)
  nlinarith

/-- The concavity estimate for the marked majorant absorbs a slope of twelve. -/
theorem near_zero (y r p q : ℝ) (hy : 0 ≤ y) (hr : y ≤ r)
    (hp : 1 - y / 2 ≤ p) (hq : 40*r/9 ≤ 1 - q) :
    12*r ≤ 1 + 2*p - 3*q := by linarith

/-- Away from zero the positive branch of the shifted factor fits the majorant. -/
theorem away (y r : ℝ) (hr : y ≤ r) (h : 3/20 ≤ r) :
    1 + Real.exp (-y/2) ≤ 1 + 2 * Real.exp (-y/2) - 3 * Real.exp (-8*r) := by
  have h₁ : 3 < Real.exp (8*r - y/2) :=
    transition.trans_le (Real.exp_le_exp.mpr (by linarith))
  have h₂ := mul_lt_mul_of_pos_right h₁ (Real.exp_pos (-8*r))
  rw [← Real.exp_add, show 8*r - y/2 + -8*r = -y/2 by ring] at h₂
  linarith

/-- Spline length, high-frequency suppression, two frequency integrals and dyadic prices. -/
theorem spline_cost :
    (5:ℚ)/41 + 1/328 = 1/8 ∧
    (82/160:ℚ)^5 < 1/24 ∧
    2*((2:ℚ)^4 - 1)/4 + 8/24/2 = 23/3 ∧
    (8:ℚ)^3 * 4 * (23/3) / 3 < 5400 ∧
    (8:ℚ)^3 * 4 * (23/3) / 3 * (8/7) * (4/3) < 8192 ∧
    (2 + 1/160:ℚ) * 2 * 2 = 321/40 ∧ (321:ℚ)/40 < 9 := by norm_num

/-- The threshold of 160 pays for the marked cutoff under a quadratic cap. -/
theorem cutoff_exp (x : ℝ) (hx : 160 ≤ x) : 8192*x^2 < Real.exp (x/8) := by
  have he : (8:ℝ)/3 < Real.exp 1 := by linarith [Real.exp_one_gt_d9]
  have hbase : 8192*(160:ℝ)^2 < Real.exp 20 := by
    have hpow : ((8:ℝ)/3)^20 ≤ Real.exp 1 ^ 20 := by gcongr
    rw [← Real.exp_nat_mul] at hpow
    norm_num at hpow
    linarith
  have hs : x / 160 ≤ Real.exp ((x-160)/16) := by
    linarith [Real.add_one_le_exp ((x-160)/16)]
  have hsq : (x / 160)^2 ≤ Real.exp ((x-160)/16) ^ 2 := by gcongr
  calc
    8192*x^2 = 8192*160^2*(x/160)^2 := by ring
    _ ≤ 8192*160^2*Real.exp ((x-160)/16)^2 := by gcongr
    _ < Real.exp 20*Real.exp ((x-160)/16)^2 :=
      mul_lt_mul_of_pos_right hbase (by positivity)
    _ = Real.exp (x/8) := by
      rw [pow_two, ← Real.exp_add, ← Real.exp_add]
      congr 1
      ring

/-- Replacing twenty by nineteen fails even the rounded exponential comparison. -/
theorem threshold_red : ((8:ℚ)/3)^19 < 8192*152^2 := by norm_num

end Conf2Round30.MarkedCut
