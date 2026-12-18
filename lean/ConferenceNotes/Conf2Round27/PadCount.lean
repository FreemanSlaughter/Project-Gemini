import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

/-!
# Alternating cubic padding tests

The sharp 21 and 22 bounds use four full-list rows each. The integer
witnesses check every row after clearing denominators. Translation on a
simplex is a separate step in r27_padcount.md.
-/

namespace Conf2Round27.PadCount

/-- Evaluate the polynomial giving the deviation of the original density from one. -/
def eval (a b c d t : ℝ) : ℝ := a + b*t + c*t^2 + d*t^3

/-- The four signed observations through 21, allowing a common translation error. -/
theorem bound_twenty_one (a b c d e : ℝ) (h₁ : eval a b c d 1 ≤ 1 + e)
    (h₆ : -eval a b c d 6 ≤ 1 + e) (h₁₅ : eval a b c d 15 ≤ 1 + e)
    (h₂₀ : -eval a b c d 20 ≤ 1 + e) :
    1 + a ≤ 176/57 + (119/57)*e := by
  unfold eval at *
  linarith

/-- At 22 the leading density bound drops below three. -/
theorem bound_twenty_two (a b c d e : ℝ) (h₁ : eval a b c d 1 ≤ 1 + e)
    (h₆ : -eval a b c d 6 ≤ 1 + e) (h₁₇ : eval a b c d 17 ≤ 1 + e)
    (h₂₂ : -eval a b c d 22 ≤ 1 + e) :
    1 + a ≤ 104/35 + (69/35)*e := by
  unfold eval at *
  linarith

/-- Signed feasibility in integer units for rows one through n, with t zero-based. -/
def feasible (m a b c d : ℤ) (t : ℕ) : Bool :=
  let x : ℤ := t + 1
  decide ((-1 : ℤ)^t * (a + b*x + c*x^2 + d*x^3) ≤ m)

/-- The denominator 855 witness attains the bound and allows density above three. -/
theorem sharp_twenty_one :
    (∀ t : Fin 21, feasible 855 1785 (-1052) 126 (-4) t = true) ∧
    (855 + 1785) * 57 = 855 * 176 ∧ 3 * 57 < (176 : ℕ) := by
  decide

/-- The denominator 1155 witness attains the new bound below three. -/
theorem sharp_twenty_two :
    (∀ t : Fin 22, feasible 1155 2277 (-1256) 138 (-4) t = true) ∧
    (1155 + 2277) * 35 = 1155 * 104 ∧ 104 < (3 : ℕ) * 35 := by
  decide

end Conf2Round27.PadCount
