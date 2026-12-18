import Mathlib.Tactic

/-!
# Adding grid constraints to smooth moments

Scalar estimates for r31_gridbody. The simplex integral and the geometric
separation argument are on paper.
-/

namespace Conf2Round31.GridBody

/-- Marking both sides of a nonempty crossing costs at most twelve over the knot. -/
theorem crossing (s y z : ℝ) (hs : s ≤ z) (hy : y ≤ s) (hpos : 0 ≤ y)
    (hcross : z ≤ s + y) (hmin : y ≤ 1/3) (hknot : z ≤ 1/2) :
    z ≤ 12 * (s * (1 - s - y)) := by
  have h : 0 ≤ s := by linarith
  nlinarith [mul_nonneg h (show 0 ≤ 1/2 - s by linarith),
    mul_nonneg h (show 0 ≤ 1/3 - y by linarith)]

/-- The free subset coordinates recover the factor lost at the knot. -/
theorem eliminate_knot (z y : ℝ) (hz : 0 < z) (hy : 0 < y) :
    12 / z * y * (z / y * (1 / y)) / y = 12 / y ^ 2 := by
  field_simp

/-- A cell of sufficient mass keeps the correction inside the density cap. -/
theorem repair (M u B b : ℝ) (hB : 0 < B)
    (hlim : 13 * M * u ≤ (M - 1) * B) (hb : |b| ≤ 13 * M * u) :
    1 + |b| / B ≤ M := by
  have h := (div_le_iff₀ hB).2 (hb.trans hlim)
  linarith

/-- The two concavity endpoints for square-root grids have common slope 0.45. -/
theorem endpoints (T d : ℝ) (hd : T / 2 - 26 < d) :
    9/20 * T - 78 < 9/10 * d ∧ 9/20 * T - 78 < -T + 29/10 * d := by
  constructor <;> linarith

/-- Check the log comparison, the tail exponents and the ninth-degree signed mass. -/
theorem constants :
    (4 * (271828 : ℚ) / 10^5 * (693147 / 10^6)) ^ 10 > 2 ^ 29 ∧
    (1 : ℚ) / 312500 - 1 / 400000 = 7 / 10^7 ∧
    (11 : ℚ) / 25 / 12 = 11 / 300 ∧
    (1 : ℚ) - 23 / 25 = 2 / 25 ∧
    1 + (104 : ℚ) / 103 > 2 := by norm_num

/-- The two extreme moments straddle the target after a small error. -/
theorem straddle (a b M C E : ℝ) (ha : a ≤ E) (hb : M * C - E ≤ b)
    (hl : E < 1) (hu : 1 + E < M * C) : a < 1 ∧ 1 < b := by
  constructor <;> linarith

/-- Rates for preserving an initial interval of lengths on both grids. -/
theorem lengths :
    (4 : ℚ) * 16 < 2 ^ 7 ∧ (4 : ℚ) * 10^7 < 2 ^ 26 ∧
    (7 : ℚ) / 16 < 9 / 20 ∧ (26 : ℚ) / 10^7 < 1 / 312500 ∧
    2 * (11 : ℚ) / 4 * (7 / 10) < 4 := by norm_num

end Conf2Round31.GridBody
