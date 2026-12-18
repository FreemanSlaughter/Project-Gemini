import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Scalar steps for the alternating edge limit

The signed multiplier, scaling, strict crossing and exchange arguments
in r27_edge.md. The complex estimates and numerical node replay are separate.
-/

namespace Conf2Round27.Edge

/-- Multiplying a signed sample by a real number between zero and one preserves its bound. -/
theorem preserve_sign (s a : ℝ) (hs : s ≤ 1) (ha : 0 ≤ a) (hb : a ≤ 1) :
    a*s ≤ 1 := by
  exact (mul_le_mul_of_nonneg_left hs ha).trans (by simpa using hb)

/-- If the squared multiplier at the imaginary point exceeds one, the optimum rises. -/
theorem strict_lift (h k a : ℝ) (hh : 1 ≤ h) (ha : 1 < a) (hk : a*h ≤ k) :
    h < k := by
  nlinarith

/-- The elementary spacing estimate after taking square roots at a same-parity sample. -/
theorem spacing (x y r : ℝ) (hr : 0 ≤ r) (hx : r/2 ≤ x) (hy : 0 ≤ y)
    (h₁ : x^2-y^2 ≤ 1) (h₂ : y^2-x^2 ≤ 1) :
    (x-y)*r ≤ 2 ∧ (y-x)*r ≤ 2 := by
  constructor
  · by_cases h : x ≤ y
    · nlinarith
    · nlinarith [mul_nonneg (sub_nonneg.mpr (le_of_not_ge h)) (show 0 ≤ 2*(x+y)-r by linarith)]
  · by_cases h : y ≤ x
    · nlinarith
    · nlinarith [mul_nonneg (sub_nonneg.mpr (le_of_not_ge h)) (show 0 ≤ 2*(x+y)-r by linarith)]

/-- A violated row strictly improves the bound when all other new nodes are retained. -/
theorem exchange (v w rest old new : ℝ) (hv : 1 < v) (hw : 0 < w)
    (ho : old = rest + w*v) (hn : new = rest + w) : new < old := by
  nlinarith

/-- A strict signed cost below two suffices for a density below three. -/
theorem crossing (q upper : ℝ) (hq : q ≤ upper) (h : upper < 2) : 1+q < 3 := by
  linarith

end Conf2Round27.Edge
