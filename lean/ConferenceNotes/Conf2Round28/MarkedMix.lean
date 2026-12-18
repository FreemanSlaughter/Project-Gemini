import Mathlib

/-!
# Scalar estimates for the one-sided marked projection
The integral arguments are in cb28_markmix.md.
-/
namespace Conf2Round28.MarkedMix

/-- Reference and cutoff prices after the two geometric sums. -/
theorem reference :
    (2*27*12^3*(8/7)*(4/3)+1 : ℚ) < 2^18 ∧
    (2^18 / 2^22 : ℚ) = 1/16 := by
  decide +kernel

/-- One signed projection absorbs the unknown positive product charge. -/
theorem absorb (p q b s : ℝ) (hs : s*s = 1/2)
    (hq : (b - 2^18) / 2^22 ≤ q)
    (hp : 1 + q - s - 1/16 - b / 2^22 ≤ p) :
    1/8 < p := by
  have h : s < 3/4 := by nlinarith [sq_nonneg (s - 3/4)]
  linarith

end Conf2Round28.MarkedMix
