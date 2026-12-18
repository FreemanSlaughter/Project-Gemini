import Mathlib.Tactic

/-!
# Fixed signs at the limiting power

Numerical bounds for the length sums using the damped kernel. The Poisson
integral and frequency estimates are analytic inputs.
-/

namespace Conf2Round30.DampedLength

/-- Apply the previous log two bracket to the reciprocal and bound its binary logarithm. -/
theorem reciprocal_bracket :
    (14425/10000:ℚ)*(6932/10000) < 1 ∧
    (1443/1000:ℚ)*(6931/10000) > 1 ∧
    (1443/1000:ℚ)^100 < 2^53 ∧
    (14425/10000:ℚ)^2 > 2 ∧
    (1 + 53/100 - 14425/10000:ℚ) = 7/80 := by norm_num

/-- The normalized Poisson majorants pay for the two lengthwise square estimates. -/
theorem poisson_cost :
    (7/5-1:ℚ)*(6931/10000)/2 > 1/8 ∧
    (7/5:ℚ)*(6931/10000)/2 > 1/8 ∧
    (2:ℚ)^2 * (11/4)^3 * 8^3 < 256^2 ∧
    2 * 8 * (256*8+1) * 2 < (2:ℚ)^17 ∧
    2 * 8 * 256 * 8 = (2:ℚ)^15 := by norm_num

/-- Successive odd lengths in the two geometric series have total cost below 32. -/
theorem lengths :
    1/(1-2/(14425/10000:ℚ)^2) + 1/(1-1443/2000) < 32 ∧
    (2:ℚ)^9 * 2^17 * 32^2 = (2^18)^2 ∧
    (2:ℚ)^8 * 2^15 < (2^12)^2 := by norm_num

/-- Exponents after the length sum, where t is the reciprocal of twice the binary logarithm. -/
theorem powers (r t rho : ℝ) (ht : 2*r*t = 1) :
    (1 + (1-rho)/2 - ((2*t-1)*rho + (2-2*t))/2 = t*(1+r-rho)) ∧
    ((1 + (2*t-1))/4 = t/2) ∧
    (1-t*(1+r-rho)+(1-t) = 2-t*(2+r-rho)) := by
  constructor
  · linarith
  · constructor <;> ring

/-- Low and high dyadic prices after converting the logarithmic average to a point value. -/
theorem frequency_totals :
    (1/2:ℚ) + (1+4+16)/2 + 64/4 = 27 ∧
    3*27*(2:ℚ)^18 < 2^25 ∧
    3*4*64*(2:ℚ)^12 < 2^22 ∧
    (1+86/1000:ℚ) > 2*(53/100) := by norm_num

/-- The forty-five bit cap discount suffices. Forty-four fails the same comparison. -/
theorem discount :
    (45 - 47*(7/80):ℚ) > 38*(2*53/100) ∧
    (44 - 47*(7/80):ℚ) < 38*(2*53/100) ∧
    (86/1000:ℚ)*488 + (1/2-7/80)*8 > 45 ∧
    (7/80:ℚ) + 1/4 < 1/2 := by norm_num

/-- The cap holds at the rounded cutoff with binary exponent 488 plus log cap over kappa. -/
theorem log_width (x k m u : ℝ) (hk : 86/1000 ≤ k) (hk' : k ≤ 7/80)
    (hu : 8 ≤ u) (hm : x + 488*k ≤ k*m) :
    x ≤ -45 + k*m + (1/2-k)*u := by
  nlinarith [mul_nonneg (show 0 ≤ 1/2-k by linarith) (sub_nonneg.mpr hu)]

/-- The total debit is below the coefficient of the ordinary subset correction. -/
theorem absorb (z y e : ℝ) (hy : 0 ≤ y) (hz : z ≤ 1+y)
    (he : e ≤ 2^25*(1/2^38)*z + 2^22*(1/2^80)) :
    e ≤ (1+y)/4096 := by linarith

/-- Keeping the logarithm gives a smaller count for large caps. -/
theorem log_gain (x k m u v : ℝ) (hx : 0 ≤ x) (hk : 86/1000 ≤ k) (hk' : k ≤ 7/80)
    (hv : v ≤ x/2 + 2) (hu : 3 + v ≤ u)
    (hm : 512*k + x - (1/2-k)*v ≤ k*m) :
    8*(1+x) ≤ m ∧ x ≤ -45 + k*m + (1/2-k)*u := by
  constructor
  · apply le_of_mul_le_mul_left _ (show 0 < k by linarith)
    nlinarith [mul_nonneg (show 0 ≤ 1/2-k by linarith) (sub_nonneg.mpr hv),
      mul_le_mul_of_nonneg_right hk' hx]
  · nlinarith [mul_nonneg (show 0 ≤ 1/2-k by linarith) (sub_nonneg.mpr hu)]

end Conf2Round30.DampedLength
