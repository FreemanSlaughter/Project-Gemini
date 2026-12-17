import Mathlib

/-!
# Conference 2, Round 12, Island 1 (scribe: quorum-trellis)

Exact arithmetic behind room note 001 (the profitable cone edit at depth `7.4`).
-/

namespace Conf2Round12Island1Quorum

/-- Signed area of the triangle with vertices `p q r` (shoelace). -/
def area (p q r : ℚ × ℚ) : ℚ :=
  |(q.1 - p.1) * (r.2 - p.2) - (r.1 - p.1) * (q.2 - p.2)| / 2

/-- Centroid coordinates of a triangle. -/
def centroid (p q r : ℚ × ℚ) : ℚ × ℚ :=
  ((p.1 + q.1 + r.1) / 3, (p.2 + q.2 + r.2) / 3)

/-- The vertices of the region `4a + 3b > 2`, `3a + 4b > 2`, `a + b < 3/5`. -/
theorem vertices_on_lines :
    4 * (2 / 7 : ℚ) + 3 * (2 / 7) = 2 ∧ 3 * (2 / 7 : ℚ) + 4 * (2 / 7) = 2 ∧
    4 * (1 / 5 : ℚ) + 3 * (2 / 5) = 2 ∧ (1 / 5 : ℚ) + 2 / 5 = 3 / 5 ∧
    3 * (2 / 5 : ℚ) + 4 * (1 / 5) = 2 ∧ (2 / 5 : ℚ) + 1 / 5 = 3 / 5 := by
  norm_num

/-- Note 001: the two-large triangle has labeled area `1/350`. -/
theorem triangle_area : area (2 / 7, 2 / 7) (1 / 5, 2 / 5) (2 / 5, 1 / 5) = 1 / 350 := by
  unfold area
  norm_num [abs_of_neg]

/-- Note 001: its centroid is `(31/105, 31/105)`. -/
theorem triangle_centroid :
    centroid (2 / 7, 2 / 7) (1 / 5, 2 / 5) (2 / 5, 1 / 5) = (31 / 105, 31 / 105) := by
  unfold centroid
  norm_num

/-- Note 001: the three-small regions have volumes `v^3/4` and `v^3/12` and centroid
coordinates `17 v / 24` and `3 v / 8`, from mean sums `17/8` and `9/8`. -/
theorem three_small_centroids :
    (17 / 8 : ℚ) / 3 = 17 / 24 ∧ (9 / 8 : ℚ) / 3 = 3 / 8 ∧
    (1 / 4 : ℚ) = 1 / 6 + 1 / 12 := by
  norm_num

/-- Note 001: the six refunds minus the square debit bound leave a gain above `.0005`. -/
theorem net_gain :
    (0.0005 : ℚ) <
      (0.548416 + 0.046458 + 0.019415 + 0.006232 + 0.013963 + 0.001959) - 0.635934 := by
  norm_num

/-- Note 005: depth `c = 351/50 = 7.02`, and the three contributions leave a gain above `.00001`. -/
theorem depth_702 : (351 : ℚ) / 50 = 7.02 ∧
    (0.00001 : ℚ) < -0.00635014 + 0.00580526 + 0.00055496 := by
  constructor <;> norm_num

/-! ## Door note 001: the `66/107` cone at depth `7.2` -/

/-- With `U(s) = (32 - 39 s)/34`: `U(4/7) = 2/7`, and the slice width `s - 2 U(s)` equals
`(8/17)(7 s - 4)`. -/
theorem cone_slice (s : ℚ) :
    (32 - 39 * (4 / 7 : ℚ)) / 34 = 2 / 7 ∧
    s - 2 * ((32 - 39 * s) / 34) = (8 / 17) * (7 * s - 4) := by
  constructor
  · norm_num
  · ring

/-- Frozen mark `x = 2/5`: the extra mass satisfies `2(x + y) - 1 ≤ y` iff `y ≤ 1/5`. -/
theorem extra_mass (y : ℚ) : 2 * (2 / 5 + y) - 1 ≤ y ↔ y ≤ 1 / 5 := by
  constructor <;> intro h <;> linarith

/-- Door note 001: the four and five mark credits less the rescaled debit leave `.00014522`. -/
theorem net_gain_72 :
    (0.00005 : ℚ) < 0.00580526 + 0.00055496 - 0.006215 ∧
    (0.00580526 + 0.00055496 - 0.006215 : ℚ) = 0.00014522 := by
  constructor <;> norm_num

/-- Room note 010: `.14391 * 2.316 + .000005 < 1/3`. -/
theorem budget_2316 : (0.14391 : ℚ) * 2.316 + 0.000005 < 1 / 3 := by norm_num

end Conf2Round12Island1Quorum
