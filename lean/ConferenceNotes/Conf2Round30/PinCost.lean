import Mathlib.Tactic

/-!
# Pointwise pinning in the common half projection

The essential-supremum bounds come from positive-length sections of a
triangle. Here we prove the projection identity, the algebra after taking
those bounds, and attainment at the pair and balanced-triple level.
-/

namespace Conf2Round30.PinCost

/-- With empty coefficient c, a singleton has density 1-c.
For a balanced triple only singleton marks and the empty mark are low. -/
theorem conservation (c u v w : ℝ) :
    ((1-(c+u+v+w))-1) + ((1+(c+u))-1) + ((1+(c+v))-1)
      + ((1+(c+w))-1) = 2*c := by ring

/-- Use the upper bound P for each of the two left shares. -/
theorem right_lower (u v q t P c r : ℝ) (hu : u ≤ P) (hv : v ≤ P)
    (ht : t ≤ r) (he : t+u+v+q = 2*c) : 2*c-r-2*P ≤ q := by linarith

/-- Transfer the lower bound on two right shares back to the left. -/
theorem left_upper (u v p t P c r : ℝ) (hu : 2*c-r-2*P ≤ u)
    (hv : 2*c-r-2*P ≤ v) (ht : -r ≤ t) (he : t+p+u+v = 2*c) :
    p ≤ 4*P-2*c+3*r := by linarith

/-- Take the essential supremum over the same interval. -/
theorem narrow (P e r c : ℝ) (hp : P ≤ e) (hs : P ≤ 4*P-2*c+3*r) :
    2*c ≤ 3*(e+r) := by linarith

/-- With all three shares inside the band we have a stronger inequality. -/
theorem wide (u v w t e r c : ℝ) (hu : u ≤ e) (hv : v ≤ e)
    (hw : w ≤ e) (ht : t ≤ r) (he : t+u+v+w = 2*c) :
    2*c ≤ 3*e+r := by linarith

/-- Two left and one right share, or one left and two right shares. -/
theorem narrow_extremum (e : ℝ) :
    2-2*e-(4/3-e) = 2/3-e ∧ 2-e-2*(4/3-e) = -(2/3-e) := by
  constructor <;> ring

/-- Uniform pair deviation on the wide band. -/
theorem wide_extremum (e : ℝ) : 2-e-e-e = 2-3*e := by ring

/-- The local uniform errors cannot be smaller than one third and one half. -/
theorem uniform (e : ℝ) : (2 ≤ 3*(e+e) → 1/3 ≤ e) ∧
    (2 ≤ 3*e+e → 1/2 ≤ e) := by constructor <;> intro h <;> linarith

end Conf2Round30.PinCost
