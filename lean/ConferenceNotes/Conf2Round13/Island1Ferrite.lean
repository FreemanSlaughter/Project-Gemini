import Mathlib

namespace Conf2Round13Island1Ferrite

/-- Room 026 part 1: the six rounded piece bounds for `c = 9/2` sum to more than `1/2`. -/
theorem sum_pieces_gt_half :
    (417002 + 96895 - 11364 - 10530 + 10175 - 1373 : ℚ) / 1000000 = 500805 / 1000000 ∧
    (1 : ℚ) / 2 < 500805 / 1000000 := by
  constructor <;> norm_num

/-- Room 026 part 2, recurrence: with `a = 52999/20000`, the values `q1, q2, q3`. -/
theorem delay_recurrence_values :
    let a : ℚ := 52999 / 20000
    let q0 : ℚ := 1
    let q1 : ℚ := -2 * a / 1 * (1 * q0)
    let q2 : ℚ := -2 * a / 2 * (1 * q1 + 2 * q0)
    let q3 : ℚ := -2 * a / 3 * (1 * q2 + 2 * q1 + 3 * q0)
    q1 = -52999 / 10000 ∧ q2 = 1748914001 / 200000000 ∧
      q3 = -12134333098999 / 6000000000000 := by
  norm_num

/-- Room 026 part 2: the cubic `Q(v) = sum c_k q_k(v)` expands as printed. -/
theorem delay_cubic_expansion (v : ℚ) :
    let q0 : ℚ := 1
    let q1 : ℚ := -2 * v
    let q2 : ℚ := -2 * v / 2 * (1 * q1 + 2 * q0)
    let q3 : ℚ := -2 * v / 3 * (1 * q2 + 2 * q1 + 3 * q0)
    (12854 * q0 + 2745 * q1 + 483 * q2 + (-102) * q3) / 10000
      = 6427 / 5000 - 1563 / 2500 * v + 279 / 5000 * v ^ 2 + 17 / 1250 * v ^ 3 := by
  intro q0 q1 q2 q3
  simp only [q0, q1, q2, q3]
  ring

/-- Room 026 part 2: `Q(a) > 0`, `Q'(0) < 0`, `Q'(a) < 0`, `Q''' > 0`, at `a = 52999/20000`. -/
theorem delay_cubic_signs :
    let a : ℚ := 52999 / 20000
    let Q : ℚ → ℚ := fun v => 6427 / 5000 - 1563 / 2500 * v + 279 / 5000 * v ^ 2 + 17 / 1250 * v ^ 3
    let Q' : ℚ → ℚ := fun v => -1563 / 2500 + 2 * 279 / 5000 * v + 3 * 17 / 1250 * v ^ 2
    Q a = 2735685475097983 / 10 ^ 16 ∧ 0 < Q a ∧ Q' 0 < 0 ∧
      Q' a = -21479195949 / (5 * 10 ^ 11) ∧ Q' a < 0 ∧ (0 : ℚ) < 6 * 17 / 1250 := by
  norm_num

/-- Room 026 part 2: the weighted Cauchy norm constant `140/69`. -/
theorem cauchy_norm_constant :
    let p1 : ℚ := 9 / 10
    let p2 : ℚ := 2 / 5
    |p2| < 1 ∧ |p1| < 1 + p2 ∧ (1 + p2) / ((1 - p2) * ((1 + p2) ^ 2 - p1 ^ 2)) = 140 / 69 := by
  norm_num

/-- Room 026 part 2: the small-`x` slope check at `u = 1/10` exceeds 2. -/
theorem small_x_slope :
    let u : ℚ := 1 / 10
    (1 + 1034 / 1000 * u) * (2 - 2 * u + 4 / 3 * u ^ 2 - 2 / 3 * u ^ 3) = 5000241 / 2500000 ∧
      (2 : ℚ) < 5000241 / 2500000 := by
  norm_num

/-- Room 026 part 2: the exponential bound and the final chain down to `23/33 < 7/10`. -/
theorem final_ratio_chain :
    (917 / 750 : ℚ) * (336 / 1000) < (66 / 100) ^ 2 ∧
    (0 : ℚ) < 17912 / 10000 - 5 * (1034 / 1000 * (282092 / 10 ^ 6) + 66 / 100 * (10733 / 10 ^ 6)) ∧
    (3 * (1040119 / 10 ^ 6) : ℚ) < 312036 / 10 ^ 5 ∧
    (3305994 / 1001863 : ℚ) < 33 / 10 ∧
    (1 : ℚ) - 1001863 / 3305994 < 1 - 10 / 33 ∧ (1 : ℚ) - 10 / 33 = 23 / 33 ∧
    (23 / 33 : ℚ) < 7 / 10 := by
  norm_num

end Conf2Round13Island1Ferrite
