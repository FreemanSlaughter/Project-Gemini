import Mathlib.Tactic

/-!
# Scalar estimates for an explicit prime-free density

The tree enumeration, integral over the simplex, and Fourier approximation
are paper inputs to these finite calculations.
-/

namespace Conf2Round30.TreeCap

/-- Solving the marked tree equation gives the geometric factor. -/
theorem tree_equation (u v y : ℝ) (hv : 2 - v ≠ 0)
    (hy : y * v = u * v + 2 * (v - 1) * y) : y = u * v / (2 - v) := by
  apply (eq_div_iff hv).2
  linarith

/-- The geometric series and its first moment bound the conditional cost. -/
theorem tree_cost :
    (11 / 4 : ℚ) < (5 / 3 : ℚ)^2 ∧
    (5/6 : ℚ) / (1-5/6) + (5/6) / (2 * (1-5/6)^2) = 20 ∧
    ((20 - 1 + 2 * 2) / 64 : ℚ) < 1/2 := by norm_num

/-- The coefficient ratio for the ordered forest is less than two. -/
theorem forest (n : ℝ) (hn : 0 < n) : 2 * (n - 1) / n < 2 := by
  apply (div_lt_iff₀ hn).2
  linarith

/-- Planted and competing signs leave a positive contribution. -/
theorem plant :
    (64 / 2^14 : ℚ) < (1/64) / 2 ∧
    (64 / 2^12 : ℚ) > (1/64) / 2 ∧
    (1/4 : ℚ) * (1 - 4/3 * (1/2)) - 1/64 - 1/1024 > 1/16 ∧
    (16/9 : ℚ) < 2 ∧ (3/4 : ℚ) - 2⁻¹ * (1/1024) > 2/3 := by norm_num

/-- The marked terms on sorted lists have a summable geometric cost. -/
theorem marked :
    (9 : ℚ) * 720 * 4^6 < 2^160 ∧
    (3 : ℚ) / (1 - 3/4) / (1 - 1/32) < 24 ∧
    (32 : ℚ) < 2^80 ∧ (2 : ℚ) / 2^80 < 1/1024 := by norm_num

/-- The same lower bound covers both ordinary tests and the marked test. -/
theorem response :
    (41 / 10 : ℚ) / 2^15 < 1/4096 ∧
    (1/16 - 3/4096 - 1/1024 : ℚ) / 2 -
      3 * 2/4096 - (4/3)/4096 - 24/2^22 > 1/64 ∧
    (1 : ℚ) - 3/4096 - (2/3)/4096 - 24/2^22 > 0 := by norm_num

/-- The two large shares and placements give the measure prefactor. -/
theorem volume :
    (4 : ℚ) / 2 / 2 / 8 / 4 = 1/32 ∧
    (1 : ℚ) / 32 / 4 = 1 / 2^7 ∧
    (2 : ℚ)^14 * 2^9 * 4 = 2^25 := by norm_num

/-- The exponent of the volume and its conversion to a density cap. -/
theorem cap (k : ℝ) (hk : 86/1000 < k) :
    7 + 25 * (2 - k) < 55 ∧ 4 < 47*k ∧
    (64 : ℚ) * 2^55 / 2^4 + 1 < 2^58 := by
  refine ⟨?_, ?_, ?_⟩
  · linarith
  · linarith
  · norm_num

/-- Any projection with the indicated positive response repays the prime debit. -/
theorem replace_atom (b v p : ℝ) (hb : 0 < b) (hv : b/64 ≤ v) (hp : p ≤ 1) :
    0 ≤ 64/b * v - p := by
  rw [sub_nonneg, div_mul_eq_mul_div, le_div_iff₀ hb]
  nlinarith [mul_le_mul_of_nonneg_right hp hb.le]

end Conf2Round30.TreeCap
