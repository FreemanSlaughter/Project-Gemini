import Mathlib.Tactic

/-!
# The third real rate at fixed base

Finite gates for r31_thirdrate. The limiting argument uses integration on paper.
-/

namespace Conf2Round31.ThirdRate

/-- Minimum coefficient for doubling the smaller index at the balanced triple. -/
def need (z : ℚ) : ℚ := (1-z+z^2)/(3*z)

/-- Two adjacent trial coefficients straddle the threshold. -/
theorem balanced :
    let l : ℚ := 7631428 / 10^7
    let u : ℚ := 7631429 / 10^7
    l^3 < 4/9 ∧ 4/9 < u^3 ∧ 35783/10^5 < need u ∧ need l < 35784/10^5 := by
  norm_num [need]

/-- Algebra behind the doubled-index threshold. -/
theorem twice (z : ℝ) :
    1+z^2+z^4 = (1+z+z^2)*(1-z+z^2) ∧
    (1+z)^2 - (1-z+z^2) = 3*z := by
  constructor <;> ring

/-- Lower bracket for the natural logarithm of three halves. -/
def lower : ℚ :=
  2*(1/5 + 1/(3*5^3) + 1/(5*5^5) + 1/(7*5^7) + 1/(9*5^9) + 1/(11*5^11))

/-- The cap-independent main term and initial error. -/
theorem start :
    lower * (13/5 - 35784/10^5 * (5/13)) > 9984/10000 ∧
    1170 * (2/3 : ℚ)^106 * 10^12 < 26/100000 ∧
    (9984/10000 : ℚ) - 26/100000 = 99814/100000 := by norm_num [lower]

/-- The harmonic loss grows by at most the square of the rate ratio. -/
theorem rescale (h x : ℝ) (hh : 1 ≤ h) :
    1/(1+(x/h)^2) ≤ h^2/(1+x^2) := by
  have hp : 0 < h := by linarith
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  field_simp
  nlinarith

/-- Two steps of the index absorb doubling the permitted cap. -/
theorem step (n : ℝ) (hn : 106 ≤ n) :
    2*(2/3)^2*((n+2)/n)^2 < 1 := by
  have hp : 0 < n := by linarith
  field_simp
  nlinarith

/-- The two-index obstruction lies strictly between the indicated decimals. -/
theorem limit_gate :
    let l := lower * (13/5)
    let u := (lower + 2/(13*5^13)*(25/24)) * (13/5)
    1 < l ∧ 1944702/10^5 < u/(u-1) ∧ l/(l-1) < 1944703/10^5 := by
  norm_num [lower]

/-- The two large shares in the seven-share corner give a positive quadratic term. -/
theorem corner : -2*((5:ℚ)^2 - 5*3^2 + 10) = 20 := by norm_num

/-- Interpolating a baseline deficit and a positive surplus matches the target. -/
theorem interpolation (x y z : ℝ) (hx : x < z) (hy : z < y) :
    let t := (z-x)/(y-x)
    0 < t ∧ t < 1 ∧ (1-t)*x + t*y = z := by
  have h : 0 < y-x := by linarith
  dsimp
  refine ⟨div_pos (by linarith) h, (div_lt_one h).2 (by linarith), ?_⟩
  field_simp
  ring

end Conf2Round31.ThirdRate
