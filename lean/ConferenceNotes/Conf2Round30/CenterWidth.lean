import Mathlib.Tactic

/-!
# Explicit bandwidth from the two exponential corrections

The analytic inputs are the two square integral bounds, the projected
difference and the endpoint comparison. These theorems give the constants
in the interpolation and the prime weight after charging the errors.
-/

namespace Conf2Round30.CenterWidth

/-- Gaussian moments after evaluation and the resulting sine density budget. -/
theorem sine_budget :
    2 * (8/2 + 4/2 : ℚ) = 12 ∧
    2 * (8/2 + 28/2 + 8 : ℚ) = 52 ∧
    (8 + 3*12 + 52 : ℚ) < 2^7 := by norm_num

/-- Rational comparisons for the kernel and the two squared norms. -/
theorem square_budget :
    (4/3:ℚ)^17 < 2^8 ∧ (7/5:ℚ)^17 < 2^9 ∧ (3/2:ℚ)^17 > 2^9 ∧
    (32+4+2*6:ℚ)/(4/3) = 36 ∧ (11/4:ℚ)^2 < 8 ∧
    1+2/(7/5-1:ℚ) < 8 ∧
    2 * (11/4:ℚ)^3 < 2^6 ∧
    2 * (2^7:ℚ)^2 * 2^54 * 8 = 2^72 ∧
    3 * 3 * (2:ℚ)^3 * 2^36 < 2^43 := by norm_num

/-- The center exponent multiplied by eighteen has the required affine form. -/
theorem center_exponent (r : ℝ) :
    1 + (1 - r)/2 - (8*r+1)/18 = (17/18)*(26/17-r) ∧
    -2 - ((1-r)/2 - (8*r+1)/18) + 1/18 = -1 - (17/18)*(26/17-r) + 1/18 := by
  constructor <;> ring

/-- Clearing the seventeenth root gives a strict saving at 11.6183. -/
theorem exponent_gates :
    (26/17 - 8607118/100000000 : ℚ)^17 > 2^9 ∧
    8607118/100000000 * (1 - 1/(2:ℚ)^21) * (116183/10000) > 1 ∧
    (8607118/100000000:ℚ) * (768*(1 - 1/2^21) - 69) > 60 ∧
    (17/18:ℚ) * (8607118/100000000) > 1/18 := by norm_num

/-- Even without a logarithmic overhead the same interpolation fails at 11.6182. -/
theorem exponent_red :
    (26/17 - 10000/116182 : ℚ)^17 < 2^9 := by norm_num

/-- The loss from the logarithmic width is absorbed by the exponent margin.
Here x is the binary logarithm of the cap and u that of the smoothing width. -/
theorem log_cost (x m u k : ℝ) (hx : 0 ≤ x)
    (hm : 768 + (116183/10000)*x ≤ m) (hu : u ≤ 69 - (1-1/2^21)*m)
    (hk : 8607118/100000000 ≤ k) :
    x + k*u < -60 ∧ x - m ≤ -768 := by
  have hu' : u < 0 := by linarith
  constructor
  · linarith [mul_le_mul_of_nonpos_right hk hu'.le]
  · linarith

/-- The price bound after summing all center bands, including the unweighted tail. -/
theorem center_debit (y z err : ℝ) (hy : 0 ≤ y) (hz : z ≤ 1+y)
    (he : err ≤ 2^43 * ((1/2^56)*z + 1/2^60)) :
    err ≤ (1+y)/4096 := by linarith

/-- The prime floor includes the optional marked correction of size 2 to the minus 22. -/
theorem prime_floor (p t d y err ep marked : ℝ)
    (hp : 1 - d + t - err - ep - 1/1024 ≤ p)
    (ht : (y - 321/80)/4096 - 1/512 + marked ≤ t - ep)
    (hd : d ≤ 17/24) (he : err ≤ (1+y)/4096)
    (hm : -(197/2^22) ≤ marked) : 2/7 < p := by linarith

/-- The dyadic choice uses at most the stated number of odd indices in logarithms. -/
theorem log_modes (x m : ℝ) (hx : 0 ≤ x)
    (hm : m < 769 + (116183/10000)*x) :
    m-1 < 768 + (116183/10000)*x ∧ m-1 < 768 + (233/20)*x ∧
      (17/24:ℝ)^2 > 1/2 ∧ (233/20-6:ℝ)^2 < 32 := by
  refine ⟨by linarith, by linarith, ?_, ?_⟩ <;> norm_num

end Conf2Round30.CenterWidth
