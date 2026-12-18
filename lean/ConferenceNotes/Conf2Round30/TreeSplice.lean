import Mathlib.Tactic

/-!
# Four additional low-frequency equalities at an explicit bandwidth

The sine-series argument supplies a small perturbation to the three-cell system.
These statements bound its cost and the remaining test deficits.
-/

namespace Conf2Round30.TreeSplice

/-- Three integrations by parts and the length tilt give a summable series. -/
theorem tilt :
    (13 / 10 : ℚ)^8 > 2^3 ∧
    2 * (2 * 72 + 432 : ℚ) / 3^3 < 64 ∧
    (13 / 10 : ℚ)^2 * (11 / 4)^7 < 64^2 ∧
    (13 / 10 : ℚ) * (3/2) = 2 - 1/20 ∧
    (64 : ℚ)^2 * 16 * 21 < 2^21 := by norm_num

/-- A tangent-line majorant for the binary logarithm suffices from 512 onwards. -/
theorem tail (m l k : ℝ) (hm : 512 ≤ m) (hl : l ≤ 9 + (m - 512) / 256)
    (hk : m - 70 - l < k) :
    57 + 21 + 7 / 80 * m + 3 / 2 * l - 3 / 8 * k < -26 := by
  linarith

/-- At 511 the same affine estimate with log bounded by nine misses this gate. -/
theorem red : (-26 : ℚ) < 57 + 21 + 7 / 80 * 511 + 3 / 2 * 9 - 3 / 8 * (511-70-9) := by
  norm_num

/-- A minor of order two with entries bounded by four has modulus at most 32. -/
theorem minor (a b c d : ℝ) (ha : |a| ≤ 4) (hb : |b| ≤ 4)
    (hc : |c| ≤ 4) (hd : |d| ≤ 4) : |a*b-c*d| ≤ 32 := by
  refine (abs_sub _ _).trans ?_
  rw [abs_mul, abs_mul]
  have h := mul_le_mul ha hb (abs_nonneg _) (by norm_num)
  have j := mul_le_mul hc hd (abs_nonneg _) (by norm_num)
  linarith

/-- The adjugate correction to each cell height is below four millionths. -/
theorem drift (a b c u v w d : ℝ) (ha : |a| ≤ 32) (hb : |b| ≤ 32) (hc : |c| ≤ 32)
    (hu : |u| ≤ 1/2^26) (hv : |v| ≤ 1/2^26) (hw : |w| ≤ 1/2^26)
    (hd : 1/2 < d) : |(a*u+b*v+c*w)/d| < 1/2^18 := by
  rw [abs_div, abs_of_pos (by linarith : 0 < d)]
  apply (div_lt_iff₀ (by linarith : 0 < d)).2
  refine lt_of_le_of_lt (abs_add_le _ _) ?_
  refine lt_of_le_of_lt (add_le_add_left (abs_add_le _ _) _) ?_
  rw [abs_mul, abs_mul, abs_mul]
  have h := mul_le_mul ha hu (abs_nonneg _) (by norm_num)
  have j := mul_le_mul hb hv (abs_nonneg _) (by norm_num)
  have k := mul_le_mul hc hw (abs_nonneg _) (by norm_num)
  linarith

/-- The three updated heights remain strictly inside the original cap. -/
theorem heights (x v : ℝ) (hl : 2 < x) (hh : x < 326155/100000)
    (hv : |v| < 1/2^18) : 0 < x-v ∧ x-v < 3262/1000 := by
  rw [abs_lt] at hv
  constructor <;> linarith

/-- A bounded background of height four qualifies for the damped center estimate. -/
theorem background :
    (86/1000 : ℚ) * 512 + (1/2 - 7/80) * 9 > 47 ∧
    3 * (2 + 1/160 : ℚ) * 2 < 13 ∧
    3 * (2048/21 : ℚ) + 1 < 300 ∧
    1 + (11+30+27+13 : ℚ) / 4096 + 1/1024 + 300/2^22 < 21/20 := by norm_num

/-- The response on the planted set pays for all three one-sided tests. -/
theorem gain :
    (1/16 - 3/4096 - 1/1024 : ℚ) / 2 -
      3 * 2/4096 - (4/3)/4096 - 24/2^22 > 1/40 ∧
    (2 : ℚ)^57 / 2^51 / 40 - 21/20 > 1/2 ∧
    (2 : ℚ)^57 + 4 < 2^58 := by norm_num

end Conf2Round30.TreeSplice
