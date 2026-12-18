import Mathlib

/-!
# Scalar estimates for the coefficient signs in cb28_signbands.md
-/
namespace Conf2Round28.SignBands

/-- Basic estimates for the centering correction. -/
theorem centerCost :
    (14 * (16+2) * 32 : ℚ) = 8064 ∧
    (8064/128^2 : ℚ) < 1/2 ∧ (8064/(16*128)^2 : ℚ) < 1/500 ∧
    (1 - 16/128^2 : ℚ) > 99/100 ∧ (3/4 / 24 : ℚ) = 1/32 := by
  decide +kernel

/-- At odd multiples of pi, even the smaller magnitude exceeds two after centering. -/
theorem reversedMargin (r : ℝ) (hr : 7/5 ≤ r) :
    2 < (99/100)*(3*r-1-8/16-1/2) := by linarith

/-- Both signs revert at the second bandwidth for residues one and three. -/
theorem restoredMargin (r : ℝ) (hr : 7/5 ≤ r) (hu : r ≤ 3/2) :
    1/4 < (99/100)*(r-1-8/64-1/500) ∧
    1/4 < (99/100)*(5-r-8/64-1/500) := by
  constructor <;> linarith

/-- Sufficient spectral growth to retain the original rate at a bounded cap. -/
theorem rate (r : ℝ) :
    (1-(2*r-2))/2 = 3/2-r := by ring

end Conf2Round28.SignBands
