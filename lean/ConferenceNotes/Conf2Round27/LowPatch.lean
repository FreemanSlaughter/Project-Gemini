import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Cubic padding with low companion lists

The eight observed values and empty normalization imply a sharp local bound.
The two integer witnesses are functions of the number of marked macros and
the number of tiny positions. The model and limiting argument are separate.
-/

namespace Conf2Round27.LowPatch

/-- Cubic in the number of tiny positions. -/
def eval (a b c d t : ℝ) : ℝ := a + b*t + c*t^2 + d*t^3

/-- Convert a polynomial into coefficients on individual tiny subsets. -/
theorem occurrence_expansion (a b c d t : ℝ) :
    eval a b c d t = a + (b+c+d)*t + (2*c+6*d)*t*(t-1)/2 +
      6*d*t*(t-1)*(t-2)/6 := by
  unfold eval
  ring

/-- Bound using the full list, three disjoint pairs in aggregate and empty data. -/
theorem companion_bound (a b c d f g u v e : ℝ)
    (hp : eval a b c d 1 ≤ 1 + e) (hq : -eval a b c d 6 ≤ 1 + e)
    (hr : eval a b c d 17 ≤ 1 + e) (hs : u ≤ 3)
    (ht : -eval u v (c+2*g) (3*d) 5 ≤ 3) (hw : eval u v (c+2*g) (3*d) 16 ≤ 3)
    (hx : eval 1 f g d 16 ≤ 1) (hy : -eval 1 f g d 21 ≤ 1) :
    1 + a ≤ 39632/13475 + 2911/1925*e := by
  unfold eval at *
  linarith

/-- All four giant signs and the full sign after collecting equal macro subsets. -/
def signs (m a b c d : ℤ) (k : ℕ) : Bool :=
  let s := (-1 : ℤ)^k
  decide (s*a ≤ m ∧ -(s*(a+b)) ≤ m ∧ s*(a+2*b+c) ≤ m ∧
    -(s*(a+3*b+3*c+d)) ≤ m ∧ -(s*(a+6*b+15*c+10*d)) ≤ m)

/-- Pure cubic local construction, in units of 1/279917550. -/
def twenty (k : ℕ) : Bool :=
  let t : ℤ := k
  signs 279917550 (279917550 - 217508396*t + 30223434*t^2 - 1049080*t^3)
    (-12139200 - 11824099*t + 855551*t^2) (24278400 - 1726718*t) (-1129470) k

/-- A linear term on three marked macros attains the general bound at 21. -/
def twentyOne (k : ℕ) : Bool :=
  let t : ℤ := k
  signs 40425 (40425 - 30688*t + 3966*t^2 - 128*t^3)
    (-10914 - 732*t + 96*t^2) (21828 - 1608*t) (-22389 + 1674*t) k

/-- Every row through twenty holds at a density strictly above three. -/
theorem twenty_feasible :
    (∀ k : Fin 21, twenty k = true) ∧
    ((2*279917550 + 6*(-12139200) + 15*24278400 + 10*(-1129470) : ℤ) * 1866117 =
      279917550 * 5599208) ∧ 3 * 1866117 < (5599208 : ℕ) := by
  decide

/-- All rows through twenty-one hold with equality in the sharp upper bound. -/
theorem twenty_one_feasible :
    (∀ k : Fin 22, twentyOne k = true) ∧
    ((2*40425 + 6*(-10914) + 15*21828 + 10*(-22389) : ℤ) * 13475 = 40425 * 39632) ∧
    39632 < (3 : ℕ) * 13475 := by
  decide

end Conf2Round27.LowPatch
