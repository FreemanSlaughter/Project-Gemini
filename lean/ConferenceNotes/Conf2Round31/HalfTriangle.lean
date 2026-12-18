import Mathlib.Tactic

/-!
# The half-level replacement

Finite gates for r31_halftriangle. The reference measure calculations are on paper.
The underlying discrete swap is Conf2Round10.Island1.triangle_swap_census.
-/

namespace Conf2Round31.HalfTriangle

/-- In each original triple every pair is above the marking threshold. -/
theorem pair_hidden (x y z : ℝ) (hs : x+y+z = 1) (hz : z < 1/2) :
    1/2 < x+y ∧ 1/2 < 1-z := by constructor <;> linarith

/-- The ratio controlling the big singleton density rises to the cut from below. -/
theorem left_ratio (u d : ℝ) (hd : 0 < d) (hu : 0 ≤ u) (hud : u ≤ d) :
    3*(1/6+u)*(1/2+u-d)/d ≤ 1/4/d + 3/2 := by
  have h : 3*(1/6+u)*(1/2+u-d) ≤ 1/4+3/2*d := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hud) hu]
  field_simp
  linarith

/-- Beyond the cut the ratio decreases. -/
theorem right_ratio (u d : ℝ) (hd : 0 < d) (hu : d ≤ u) :
    1/4/u + 3/2 ≤ 1/4/d + 3/2 := by
  exact add_le_add_left (div_le_div_of_nonneg_left (by norm_num) hd hu) _

/-- Explicit rational lower approximation of the available deletion mass. -/
def massLo (d : ℚ) : ℚ :=
  let a := d/(1-d)
  let b : ℚ := 1/5
  let c : ℚ := 1/3
  let l : ℚ := 5108/10000
  2*(b-a)+2/9*(b^3-a^3)+2/3*(l-2*(c-b))+
    2/81*(l-6*(c-b)+6*(c^2-b^2)-8/3*(c^3-b^3))

/-- Lower bound on log(5/3), mass inequality and failed larger cut. -/
theorem mass :
    let t : ℚ := 1/4
    2*(t+t^3/3+t^5/5+t^7/7) > 5108/10000 ∧
    massLo (159/5000) > 5003/10000 ∧ massLo (33/1000) < 1/2 := by
  norm_num [massLo]

/-- Seven terms beyond the constant give the exponential comparison. -/
theorem height :
    let x : ℚ := 56/25
    1+x+x^2/2+x^3/6+x^4/24+x^5/120+x^6/720+x^7/5040 >
      1/4/(159/5000)+3/2 ∧ 1+x = 81/25 := by norm_num

/-- Replacing mass one half on triples pays for one missing prime. -/
theorem restore (D : ℝ) (hd : 5003/10000 < D) :
    0 < 1/(2*D) ∧ 1/(2*D) < 1 ∧ (3*D-D)/(2*D) = 1 := by
  have h : 0 < 2*D := by linarith
  exact ⟨by positivity, (div_lt_one h).2 (by linarith), (div_eq_one_iff_eq h.ne').2 (by ring)⟩

end Conf2Round31.HalfTriangle
