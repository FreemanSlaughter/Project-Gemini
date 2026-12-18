import Mathlib

/-!
# Arithmetic of homogeneous optimal slots

For a comparison slot count its labels according to the sizes of their
source blocks. The only charge above seven sixths requires one label from
a three-block, one from a four-block and three from five-blocks.
-/

namespace Conf2Round31.PureRecovery

/-- The two integer budgets isolate the exceptional pattern. The first
is in units of 1/420 and the second in units of 1/60. -/
theorem exception (a b c d e f : ℕ)
    (h : 210*a + 140*b + 105*c + 84*d + 70*e + 60*f < 420)
    (h2 : 0 < b → 60*a + 30*b + 20*c + 15*d + 12*e + 10*f < 90)
    (h3 : 0 < c → 60*a + 30*b + 20*c + 15*d + 12*e + 10*f < 80)
    (h4 : 0 < d → 60*a + 30*b + 20*c + 15*d + 12*e + 10*f < 75)
    (h5 : 0 < e → 60*a + 30*b + 20*c + 15*d + 12*e + 10*f < 72)
    (h6 : 0 < f → 60*a + 30*b + 20*c + 15*d + 12*e + 10*f < 70) :
    60*a + 30*b + 20*c + 15*d + 12*e + 10*f ≤ 70 ∨
      (a = 0 ∧ b = 0 ∧ c = 1 ∧ d = 1 ∧ e = 3 ∧ f = 0) := by
  by_cases hf : 0 < f
  · exact Or.inl (h6 hf).le
  have he : e = 0 ∨ e = 1 ∨ e = 2 ∨ e = 3 ∨ e = 4 ∨ e = 5 := by omega
  rcases he with rfl|rfl|rfl|rfl|rfl|rfl <;> omega

/-- Every five-block mass in the exceptional pattern fits twice beside
three copies of its four-block mass. -/
theorem space (x y z u v t : ℝ)
    (hy : 1 ≤ 3*y + t) (hu : 1 ≤ 6*u) (hv : 1 ≤ 6*v)
    (htz : t ≤ z) (h : x+y+z+u+v < 1) :
    3*x + 2*z < 1 := by
  linarith

/-- Twenty-four exceptional slots supply six distinct four-blocks at
the low end and three distinct five-blocks at the high end. -/
theorem counts : 5*4 < 21 ∧ 2*5 < 3*4 ∧ 21+4-1 = 24 ∧
    6*4 = 8*3 ∧ 3*5 < 8*2 := by decide

/-- Three five-blocks eliminated pay for both new four-block peaks. -/
theorem saving (x y a b c : ℝ) (hx : 4*x < 1) (hy : 4*y < 1)
    (ha : 1 ≤ 6*a) (hb : 1 ≤ 6*b) (hc : 1 ≤ 6*c) :
    x+y < a+b+c := by linarith

/-- Sum the retained charges, allowing six excluded source slots. -/
theorem aggregate (d g e : ℕ) (he : e ≤ 23)
    (h : 60*d ≤ 70*g + e + 60*6) : 6*d ≤ 7*g + 38 := by omega

end Conf2Round31.PureRecovery
