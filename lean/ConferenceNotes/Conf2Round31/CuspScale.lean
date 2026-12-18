import Mathlib.Tactic

/-!
Scalar comparisons for the localized corner estimate.
The Poisson process, Fourier bounds and tree construction are paper inputs.
-/
namespace Conf2Round31.CuspScale

theorem band_gates :
    (1443/1000:ℚ) < 3/2 ∧ (14425/10000:ℚ)^2 > 2 ∧
    (1443/2000:ℚ) < 1 ∧
    (1443/1000:ℚ) * 2 < 4 ∧ (4:ℚ)*1443/2000 + 4 < 8 := by norm_num

theorem scale (rho b : ℝ) :
    (1/2-rho) + (b-1/2) = -(rho-b) ∧
    1 - (rho-b) = 1+b-rho ∧
    (2-(1+b-rho)) + (1+b-rho) = 2 := by
  constructor
  · ring
  constructor <;> ring

theorem polynomial_plant (u a : ℝ) (hu : 1/4 ≤ u) (ha : 1/2 ≤ a) :
    1/8 ≤ u*a := by nlinarith

theorem competitor :
    (2:ℚ)*2*64/2^15 < (1/16)/2 ∧
    (2:ℚ)*2*64/2^12 > (1/16)/2 ∧
    (1/8:ℚ) - 1/16 - 1/32 = 1/32 := by norm_num

theorem corner_plant (b t : ℝ) (hb : 0 < b) (hu : b < 1) (ht : 1/4 ≤ t)
    (ht' : t ≤ 17/2) :
    0 < b*(1-b)/100 ∧ t^2 < 100 := by
  constructor
  · exact div_pos (mul_pos hb (sub_pos.mpr hu)) (by norm_num)
  nlinarith

theorem dyadic_plant :
    (1/2:ℚ) + 2*(2+2) = 17/2 ∧
    (2:ℚ) * 2 / 100 > 1/32 ∧
    (2:ℚ)^(-3:ℤ) = 1/8 := by norm_num

theorem new_slope (b : ℝ) : (-(-2*b)-0)/2 - 1 = b-1 := by ring

end Conf2Round31.CuspScale
