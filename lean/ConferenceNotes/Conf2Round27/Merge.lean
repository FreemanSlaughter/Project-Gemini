import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

/-!
# Merging matched macro pairs

Two estimates on averaged cubic polynomials and two integer constructions.
The incidence classification and translation of the tests are in r27_merge.md.
-/

namespace Conf2Round27.Merge

/-- Cubic evaluation in increasing order of degree. -/
def eval (a b c d t : ℝ) : ℝ := a + b*t + c*t^2 + d*t^3

/-- Count the contributions of each matched pair to the quadratic coefficients. -/
theorem matching (g x y z u v w : ℝ) :
    let r := (g+u+y+z) + (g+x+v+z) + (g+x+y+w)
    let p := g+x+y+z
    r = 2*p + (g+u+v+w) ∧
    r + ((g+x)+(g+y)+(g+z)) = 3*p + ((g+u)+(g+v)+(g+w)) := by
  dsimp
  constructor <;> linarith

/-- Full tests, three single mergers and the triple merger have a common error. -/
theorem nineteen_bound (a b c d f g w u v e : ℝ)
    (h₁ : eval a b c d 1 ≤ 1+e) (h₂ : -eval a b c d 6 ≤ 1+e)
    (h₃ : -eval a b c d 18 ≤ 1+e) (h₄ : f ≤ 3*(1+e))
    (h₅ : -eval f g (2*c+w) (3*d) 5 ≤ 3*(1+e))
    (h₆ : eval f g (2*c+w) (3*d) 14 ≤ 3*(1+e))
    (h₇ : -eval u v w d 5 ≤ 1+e) (h₈ : eval u v w d 14 ≤ 1+e)
    (h₉ : -eval u v w d 19 ≤ 1+e) :
    1+a ≤ 7896/2635 + 5261/2635*e := by
  unfold eval at *
  linarith

/-- Single mergers suffice with the two sets of giant tests. -/
theorem twenty_bound (a b c d f g w u v e : ℝ)
    (h₁ : eval a b c d 1 ≤ 1+e) (h₂ : -eval a b c d 6 ≤ 1+e)
    (h₃ : eval a b c d 17 ≤ 1+e) (h₄ : f ≤ 6*(1+e))
    (h₅ : -eval f g (3*c+w) (6*d) 5 ≤ 6*(1+e))
    (h₆ : eval f g (3*c+w) (6*d) 16 ≤ 6*(1+e))
    (h₇ : -eval u v w (3*d) 4 ≤ 3*(1+e)) (h₈ : eval u v w (3*d) 15 ≤ 3*(1+e))
    (h₉ : -eval u v w (3*d) 20 ≤ 3*(1+e)) :
    1+a ≤ 104/35 + 69/35*e := by
  unfold eval at *
  linarith

/-- Check all giant, original, single and double merger rows at one padding count. -/
def partialRows (m a b c d e g s : ℤ) : Bool :=
  decide (s*a ≤ m ∧ -(s*(a+b)) ≤ m ∧ s*(a+2*b+c) ≤ m ∧
    -(s*(a+3*b+3*c+d)) ≤ m ∧ -(s*(a+e)) ≤ m ∧ s*(a+b+e+g) ≤ m ∧
    -(s*(a+6*b+15*c+10*d)) ≤ m ∧ -(s*(a+2*b+c+2*e+2*g)) ≤ m ∧
    (∀ j : Fin 5, s*(a+4*b+6*c+(4-(j.val : ℤ))*d+e+j.val*g) ≤ m))

/-- Include the triple merger and the rows involving a three-element block. -/
def allRows (m a b c d e g z s : ℤ) : Bool :=
  partialRows m a b c d e g s &&
    decide (-(s*(a+z)) ≤ m ∧ s*(a+3*e) ≤ m ∧
      -(s*(a+3*b+3*c+z)) ≤ m ∧ s*(a+b+e+z) ≤ m)

/-- Evaluate the unrestricted construction at one padding count. -/
def eighteen (k : ℕ) : Bool :=
  let t : ℤ := k
  allRows 5000 (5000-4135*t+602*t^2-22*t^3) (-178-204*t+16*t^2) (305-38*t)
    174 (-1902+592*t-34*t^2) (168+4*t) (290+18*t-2*t^2) ((-1)^k)

/-- Evaluate the construction for up to two pair mergers at one padding count. -/
def nineteen (k : ℕ) : Bool :=
  let t : ℤ := k
  partialRows 10000 (10000-7979*t+1128*t^2-40*t^3) (-342-390*t+30*t^2)
    (554-71*t) 385 (-3818+1106*t-59*t^2) (448-18*t) ((-1)^k)

/-- Both upper bounds are strict and both constructions start above three. -/
theorem crossings :
    7896 < 3*2635 ∧ 104 < 3*35 ∧
    (2*5000 + 6*(-178) + 15*305 + 10*174 : ℤ) = 15247 ∧ 3*5000 < 15247 ∧
    (2*10000 + 6*(-342) + 15*554 + 10*385 : ℤ) = 30108 ∧ 3*10000 < 30108 := by
  decide

/-- The third pair violates the signs at nineteen in the second construction. -/
theorem third_pair :
    let t : ℤ := 19
    10000 + (10000-7979*t+1128*t^2-40*t^3) + 3*(-3818+1106*t-59*t^2) = -11062 := by
  decide

set_option maxRecDepth 4096 in
/-- All seventeen row types pass through eighteen. -/
theorem eighteen_feasible : ∀ k : Fin 19, eighteen k = true := by
  decide

set_option maxRecDepth 4096 in
/-- The thirteen retained row types pass through nineteen. -/
theorem nineteen_feasible : ∀ k : Fin 20, nineteen k = true := by
  decide

end Conf2Round27.Merge
