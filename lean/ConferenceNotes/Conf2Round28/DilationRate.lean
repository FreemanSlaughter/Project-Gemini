import Mathlib

/-!
# Scalar exponents for the averaged tent on the full simplex
See r28_dilation.md for the integral and Fourier estimates.
-/
namespace Conf2Round28.DilationRate

/-- At a bounded cap, the two factors of Cauchy give exactly the desired rate. -/
theorem bounded :
    (3 - 7/5 - 2/(7/5) : ℚ)/2 = 3/35 ∧
    (35/36 * (3/35) : ℚ) = 1/12 := by
  decide +kernel

/-- A per-part growth factor 21/20 is allowed with a smaller exponent. -/
theorem growth :
    (3 - (4/3)*(21/20)^2 - 2/(4/3) : ℚ)/2 = 3/200 ∧
    (35/36 * (3/200) : ℚ) = 7/480 ∧
    (4*(21/20)/3 : ℚ) < 2 := by
  decide +kernel

/-- The truncation loses three derivatives and one summation power. -/
theorem truncation :
    (80 - 4 - (80-2)*(35/36) : ℚ) = 1/6 ∧ (1/12 : ℚ) < 1/6 := by
  decide +kernel

/-- The best Cauchy exponent is bounded above by the square completion. -/
theorem cost (b c : ℝ) (hc : 0 < c) :
    c * ((c*b^2 + 2/c)^2 - 8*b^2) = (c*b^2-2/c)^2*c := by
  field_simp
  ring

/-- A larger base 17/16 fails for every weight in this argument. -/
theorem failed (b c : ℝ) (hb : 17/16 ≤ b) (hc : 0 < c) :
    3 < c*b^2 + 2/c := by
  have h := cost b c hc
  have h₀ : 0 ≤ (c*b^2 + 2/c)^2 - 8*b^2 := by
    apply nonneg_of_mul_nonneg_right _ hc
    rw [h]
    positivity
  have h₁ : 0 < c*b^2 + 2/c := by positivity
  nlinarith [sq_nonneg (b - 17/16)]

/-- A coefficient norm at most 3/2 and error at most 1/8 leave mass 1/8. -/
theorem positive (p z l : ℝ) (hl : l ≤ 3/2) (hz : z ≤ l)
    (he : |p - 1 + z/2| ≤ 1/8) : 1/8 ≤ p := by
  linarith [(abs_le.mp he).1]

end Conf2Round28.DilationRate
