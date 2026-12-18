import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp

/-!
# Balanced triples outside a symmetric divisor band

Algebra and rational endpoint checks for r24_triangle_cost.json.
The series enclosures and the reduction to an integral are external.
-/

namespace Conf2Round24.TriangleCost

/-- In units with total 2r+1 all the singles are below the band,
so all pairs are above it. Each part must exceed one. -/
theorem geometry (x y z r : ℚ) (hs : x+y+z = 2*r+1)
    (hx : x < r) (hy : y < r) (hz : z < r) :
    1 < x ∧ 1 < y ∧ 1 < z ∧ r+1 < x+y ∧ r+1 < y+z ∧ r+1 < z+x := by
  constructor
  · linarith
  constructor
  · linarith
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

/-- Symmetrization cancels the total size in the reference density. -/
theorem density (x y z : ℚ) (hx : x ≠ 0) (hy : y ≠ 0) (hz : z ≠ 0) :
    (x+y+z)/(x*y*z) = 1/(x*y) + 1/(y*z) + 1/(z*x) := by
  field_simp
  ring

/-- At a middle thirteenth, a budget of 0.22785 remains before other costs. -/
theorem thirteenth (c : ℚ) (hc : c ≤ 7721461593/10000000000) :
    22785/100000 < 1-c := by linarith

/-- At a middle twenty-first the balanced triple alone exhausts a unit budget. -/
theorem twenty_first (c : ℚ) (hc : 10108039979/10000000000 ≤ c) :
    1 < c := by linarith

/-- The two certified endpoints straddle unit cost. -/
theorem endpoints :
    (9999999965/10000000000 : ℚ) < 1 ∧ (1 : ℚ) < 10000000008/10000000000 := by
  norm_num

end Conf2Round24.TriangleCost

