import Mathlib

/-!
# Two-color endpoint product
Arithmetic steps for cb28_twocolor.md, with the transform and cutoff estimates external.
-/
namespace Conf2Round28.TwoColorEdge

/-- On the short interval use a chord twice. -/
theorem short (v a b : ℝ) (hv : 0 ≤ v) (ha : 1/3 ≤ a)
    (h : v/2 ≤ 1-a) (hb : a ≤ b) : v ≤ 1+2*b-3*a^3 := by
  have hu : a ≤ 1 := by linarith
  have ht : v/2 ≤ 1-a^2 := by nlinarith
  nlinarith [mul_nonneg (sub_nonneg.mpr ha) (show 0 ≤ 1-a^2 by linarith)]

/-- On the long interval the exponential deficit is covered by the surplus. -/
theorem long (a b : ℝ) (ha : 0 ≤ a) (hu : a ≤ 1/2) (hb : a ≤ b) :
    1+b ≤ 1+2*b-3*a^3 := by
  nlinarith [mul_nonneg ha (show 0 ≤ 1-3*a^2 by nlinarith)]

/-- Cleared rational Laplace identity including the empty atom. -/
theorem partial_fraction (p q : ℝ) :
    (p+q)^3 = p*(p+1)^2 + q^3*(p+1)^2 -
      (q-1)^2*(q+2)*p*(p+1) - (q-1)^3*p := by ring

/-- At positive total the two correction terms are nonpositive. -/
theorem price (q L u : ℝ) (hq : 1 ≤ q) (hL : 0 ≤ L) (hu : 0 ≤ u) :
    L*(q^3-(q-1)^2*(q+2)*u-(q-1)^3*L*u) ≤ L*q^3 := by
  have h : 0 ≤ q-1 := by linarith
  apply mul_le_mul_of_nonneg_left _ hL
  exact (sub_le_self _ (by positivity)).trans (sub_le_self _ (by positivity))

#print axioms short
#print axioms long
#print axioms partial_fraction
#print axioms price
end Conf2Round28.TwoColorEdge
