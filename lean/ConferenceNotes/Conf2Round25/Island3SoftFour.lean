import Mathlib

/-!
# Four factors with small multiplicative marks

The signed expansion, final comparison and scalar inequalities of r25_soft_four.json.
The integral estimates, unimodality and reduction to these bounds are external.
-/

namespace Conf2Round25.SoftFour

/-- A two-factor difference, with t fixed. The entries are g at
t, t+a, t+b and t+a+b, respectively. -/
def pair (x y z w A B : ℝ) : ℝ :=
  x - (1 + A) * y - (1 + B) * z + (1 + A) * (1 + B) * w

/-- Expand in the two smallest marks. -/
theorem pair_expand (x y z w A B : ℝ) :
    pair x y z w A B = pair x y z w 0 0 - A * (y-w) - B * (z-w) + A * B * w := by
  unfold pair
  ring

/-- The marked second difference costs at most the two derivative bounds.
The variables A and B are the marks divided by a and b. -/
theorem error_bound {A B C D x y z u v w : ℝ}
    (hA : 0 ≤ A) (hB : 0 ≤ B) (hC : 0 ≤ C) (hD : 0 ≤ D)
    (hx : x ≤ 1) (hy : y ≤ 1) (hz : z ≤ 1) (hw : w ≤ 1/2)
    (hxu : x ≤ u) (hyv : y ≤ v) :
    A * ((1+C)*x + D*z - u) + B * ((1+C)*y - v) + A*B*w ≤
      (A+B)*C + A*D + A*B/2 := by
  have h₁ : (1+C)*x + D*z - u ≤ C+D := by
    nlinarith only [hxu, mul_le_mul_of_nonneg_left hx hC, mul_le_mul_of_nonneg_left hz hD]
  have h₂ : (1+C)*y - v ≤ C := by
    nlinarith only [hyv, mul_le_mul_of_nonneg_left hy hC]
  linarith only [mul_le_mul_of_nonneg_left h₁ hA, mul_le_mul_of_nonneg_left h₂ hB,
    mul_le_mul_of_nonneg_left hw (mul_nonneg hA hB)]

/-- Both endpoints of a unimodal lower bound cover the error. -/
theorem finish {Q s u v f e : ℝ} (hp : Q ≤ s-f+e)
    (hf : min u v ≤ f) (hu : s+e ≤ u) (hv : s+e ≤ v) : Q ≤ 0 := by
  linarith only [hp, le_trans (le_min hu hv) hf]

/-- Curvature bounds and the ratio used on the small square. -/
theorem curvature :
    (2500 : ℚ) < 384*128/19-192*128/7*(3/4)^40 ∧
    (384*128:ℚ)/19 < 2600 ∧ (2600:ℚ)/2500*(2/3)^7 < 1/10 := by
  norm_num

/-- Small c and the bound for b up to one quarter. -/
theorem tiny :
    (2*64^2:ℚ)/8^4 + 64^2/(2*8^3) < 2250 ∧
    (64:ℚ)*(4+32*(1/4)^5) < 260 ∧
    (260:ℚ)*(1/8)^5 < 2250*(3/16)^7 := by
  norm_num

/-- Intermediate b and the endpoint at half the remaining length. -/
theorem middle :
    (2:ℚ)*(16/57)+260*64/4^8 < 1 ∧
    (16:ℚ)/57+260/4^6 < (1-(3/4)^8)^3/2 := by
  norm_num

/-- Large b and the upper bound on the perturbation divided by a. -/
theorem large :
    let e : ℚ := 64/729+(3+32/243)*64/4096
    2*(16/57)+e < 1 ∧ 16/57+e < (1-24/19*(3/4)^8)/2 := by
  norm_num

/-- Raising the parameter to eighty would lose the specified error budget. -/
theorem red : (260:ℚ) < 80*(1+3*(80/64)+40*(1/4)^5) := by norm_num

end Conf2Round25.SoftFour
