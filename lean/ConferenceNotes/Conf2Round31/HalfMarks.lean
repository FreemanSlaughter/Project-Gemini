import Mathlib.Tactic

/-!
# Half-level marks with pinning from one quarter to one third

Scalar checks for r31_halfmarks. The cell enumeration is in the Python replay.
-/

namespace Conf2Round31.HalfMarks

/-- A tiny step cannot cross the whole pinned band. -/
theorem tiny_step (x y : ℝ) (hx : x < 1/4) (hy : y < 1/12)
    (miss : x+y < 1/4 ∨ 1/3 < x+y) : x+y < 1/4 := by
  rcases miss with h | h <;> linarith

/-- Two groups remain visible below the half level. -/
theorem two_groups (x y : ℝ) (hx : x < 1/4) (hy : y < 1/4) :
    x+y < 1/2 := by linarith

/-- The first pair in a cancellable triple lies strictly below the band. -/
theorem triple (x y i j : ℝ) (hx : 360*x < i+1) (hy : 360*y < j+1)
    (h : i+j+2 ≤ 120) (miss : x+y < 1/4 ∨ 1/3 < x+y) : x+y < 1/4 := by
  rcases miss with m | m <;> linarith

/-- Both signs of the weight are covered by the same cell price. -/
theorem envelope (base count j : ℝ) (hj : 0 ≤ j) (hc : j ≤ count) :
    |base-j| ≤ max base (count-base) := by
  rw [abs_le]
  constructor
  · linarith [le_max_right base (count-base)]
  · linarith [le_max_left base (count-base)]

/-- The ten rounded subtotals from the mesh, with the red control. -/
theorem rollup :
    (63171984417163:ℚ) + 0 + 4713155415584 + 9978771817433 + 49316625644 +
        32027512 + 1227160 + 46021 + 111 + 5 = 77913261576633 ∧
    (77913261576633:ℚ)/10^15 < 78/1000 ∧
    (107740468762749:ℚ)/10^15 > 78/1000 := by norm_num

/-- Geometric upper bound for the remainder after four artanh terms. -/
theorem logarithm :
    let t : ℚ := 1/3
    2*(t+t^3/3+t^5/5+t^7/7+t^9/9/(1-t^2)) < 6932/10000 := by norm_num

/-- The resulting prime mass exceeds one two-hundredth. -/
theorem budget (p a b : ℝ) (ha : a < 6932/10000) (hb : b < 78/1000)
    (h : 1-p ≤ 129/100*(a+b)) : (1:ℝ)/200 < 161/31250 ∧ 161/31250 < p := by
  constructor <;> linarith

end Conf2Round31.HalfMarks
