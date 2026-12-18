import Mathlib.Tactic

/-!
# Hinges in the split correction
On any single rank interval the positive part has a fixed active set.
The correction then uses the affine piece identity in SplitFlux.
-/

namespace Conf2Round30.SplitCross

/-- On a rank interval the contribution of a crossing above r uses
slope sign/2 exactly when this hinge is active. -/
theorem hinge (f r sign l u : ℝ) (active : Prop) [Decidable active]
    (hl : if active then r ≤ (f + sign*l)/2 else (f + sign*l)/2 ≤ r)
    (hu : if active then r ≤ (f + sign*u)/2 else (f + sign*u)/2 ≤ r) :
    max 0 ((f + sign*u)/2 - r) - max 0 ((f + sign*l)/2 - r) =
      (if active then sign else 0)*(u-l)/2 := by
  by_cases h : active
  · simp only [ite_eq_left h] at hl hu ⊢
    rw [max_eq_right (sub_nonneg.mpr hu), max_eq_right (sub_nonneg.mpr hl)]
    ring
  · simp only [ite_eq_right h] at hl hu ⊢
    rw [max_eq_left (sub_nonpos.mpr hu), max_eq_left (sub_nonpos.mpr hl)]
    ring

/-- The two affine branches agree at the crossing. -/
theorem hinge_tie (f r sign d : ℝ) (h : f + sign*d = 2*r) :
    max 0 ((f + sign*d)/2 - r) = 0 := by
  rw [show (f + sign*d)/2 - r = 0 by linarith]
  simp

/-- Number of coefficients, degree-six subsets, and ordered pairs. -/
theorem counts :
    Nat.choose 14 8 = 3003 ∧ Nat.choose 8 6 = 28 ∧
      (8*7 : ℕ) = 56 := by decide

/-- Comparison in trillionths from the integer replay totals. -/
theorem prices :
    let S := fun c : ℚ =>
      42 * 10^12 * ((762885382797672-16454383180782)*c-3645864937472496-5040*3003)
        / (871895390625 * 10000 * 3003 * 21)
    let C : ℚ := 1 + 10000/1863
    let B : ℚ := 1 + 10000/1929
    (C-2)*188093497 + 65186 - S C < 737026730 ∧
    (B-2)*188093497 + 65186 - S B*(B-2)/B < 736919133 ∧
    (737026730 : ℚ) < 737206463 ∧ (736919133 : ℚ) < 737206463 := by norm_num

end Conf2Round30.SplitCross
