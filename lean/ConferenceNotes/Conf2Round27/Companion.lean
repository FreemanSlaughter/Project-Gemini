import Mathlib

/-!
# Cubic tests for a persistent six-part density

These interpolation identities and one-sided bounds use the coefficient
relations in r27_companion.md. Translation of the tests on a simplex is external.
-/

namespace Conf2Round27Companion

/-- Evaluation in increasing order of degree. -/
def eval (a b c d t : ℝ) : ℝ := a + b*t + c*t^2 + d*t^3

/-- Interpolate from the three full rows and the leading term of the empty completion. -/
theorem twelve_identity (a b c d e f g : ℝ) :
    a = 22/15 * eval a b c d 1 - 11/21 * eval a b c d 4 + 2/35 * eval a b c d 11
      - 44/324 * (-eval e f g d 0 + 2 * eval e f g d 3 -
        2 * eval e f g d 9 + eval e f g d 12) := by
  unfold eval
  ring

/-- Twelve-copy bound with translation tolerance on the three full rows. -/
theorem twelve_bound (a p q r s u v w δ : ℝ)
    (ha : a = 22/15*p - 11/21*q + 2/35*r - 44/324*(-s+2*u-2*v+w))
    (hp : p ≤ 1 + δ) (hq : -q ≤ 1 + δ) (hr : r ≤ 1 + δ)
    (hs : s ≤ 1) (hu : -u ≤ 1) (hv : v ≤ 1) (hw : -w ≤ 1) :
    1 + a ≤ 730/189 + 43/21*δ := by
  linarith

/-- Each of the six macro marks occurs exactly once among the three pairs.
The second difference therefore retains two extra empty contributions. -/
theorem pair_quadratic (b x y z : ℝ) :
    (b + x) + (b + y) + (b + z) = (b + x + y + z) + 2*b := by
  ring

/-- Couple the full polynomial, the sum over three pairs and the empty polynomial. -/
theorem eleven_identity (a b c d e f g u v : ℝ) :
    a = 88/63 * eval a b c d 1 - 187/441 * eval a b c d 4 + 4/147 * eval a b c d 11
      + 11/210 * (5/3 * eval u v (c+2*g) (3*d) 0 -
        8/3 * eval u v (c+2*g) (3*d) 3 + eval u v (c+2*g) (3*d) 8)
      + (11 * eval e f g d 8 - 8 * eval e f g d 11 - 3 * eval e f g d 0)/63 := by
  unfold eval
  ring

/-- A positive residual is charged directly. This also permits a test of
failure of the polynomial representation through its measured residual. -/
theorem eleven_bound (a p q r s t u v w δ err : ℝ)
    (ha : a = 88/63*p - 187/441*q + 4/147*r + 11/210*(5/3*s-8/3*t+u)
      + (11*v-8*w-3)/63 + err)
    (hp : p ≤ 1 + δ) (hq : -q ≤ 1 + δ) (hr : r ≤ 1 + δ)
    (hs : s ≤ 3) (ht : -t ≤ 3) (hu : u ≤ 3) (hv : v ≤ 1) (hw : -w ≤ 1) :
    1 + a ≤ 2896/735 + 815/441*δ + err := by
  linarith

/-- Strict gaps for both tests and the exact mass needed to reach four. -/
theorem strict_gaps :
    (730/189 : ℚ) < 4 ∧ (2896/735 : ℚ) < 4 ∧
    (4 - 2896/735 : ℚ) = 44/735 ∧ (1 + 169/55 : ℚ) > 4 := by
  norm_num

#print axioms twelve_identity
#print axioms twelve_bound
#print axioms pair_quadratic
#print axioms eleven_identity
#print axioms eleven_bound
#print axioms strict_gaps

end Conf2Round27Companion
