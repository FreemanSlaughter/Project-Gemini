import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-!
# Middle-fifteenth fragment gates

The continuum integrals, the finite enclosure producing these constants and
the passage to arithmetic weights are separate from the scalar checks here.
-/

namespace Conf2Round24Fragment

/-- A frozen atom sees four singleton tests and six possible pairs. -/
theorem one_mark (outside inside : ℤ) :
    -(1 - (4 - outside) + inside) = 3 - (outside + inside) := by ring

/-- Two frozen atoms see only singleton tests in the complement. -/
theorem two_marks (inside : ℤ) : -(1 - inside) = inside - 1 := by ring

/-- Lower bounds from the five nonzero cells leave room for smoothing. -/
theorem mass : (848972 + 43925 + 28250 + 64543 + 19953 : ℚ)/1000000 > 1005/1000 := by
  norm_num

/-- Separate sign enclosures of the frozen sections, with two units for the triple. -/
theorem section_bounds :
    (4156364357 : ℚ)/10000000000 + 2 < 3 ∧
    (9188286715 : ℚ)/10000000000 < 1 ∧
    (1723971733 : ℚ)/10000000000 < 3 ∧
    (9630805012 : ℚ)/10000000000 < 1 ∧
    (11050887299 : ℚ)/10000000000 < 3 := by norm_num

/-- The unchanged quintuple weight cannot pass the same interval certificate. -/
theorem red : (17610881983 : ℚ)/10000000000 > 1 := by norm_num

/-- Scale the signed weight to obtain a nonnegative weight with relative cap four. -/
theorem scale {f c : ℝ} (hf : -1 ≤ f) (hu : f ≤ 3) (hc : 1 ≤ c) :
    0 ≤ 1 + f / c ∧ 1 + f / c ≤ 4 := by
  have hp : 0 < c := by linarith
  have h₁ : -1 ≤ f / c := (le_div_iff₀ hp).mpr (by linarith)
  have h₂ : f / c ≤ 3 := (div_le_iff₀ hp).mpr (by linarith)
  constructor <;> linarith

/-- The singleton is erased exactly. -/
theorem singleton {c : ℝ} (hc : 1 ≤ c) : 1 + (-c) / c = 0 := by
  rw [neg_div, div_self (show c ≠ 0 by linarith)]
  simp

end Conf2Round24Fragment
