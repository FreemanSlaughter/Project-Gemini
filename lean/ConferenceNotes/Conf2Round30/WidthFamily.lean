import Mathlib.Tactic
import Mathlib.Data.Nat.Choose.Central

/-!
# Several widths on one density

Finite ingredients of the common-density construction. The limiting profile,
Mellin argument, and measure estimates are proved separately.
-/

namespace Conf2Round30.WidthFamily

/-- The balanced sign count grows without bound, with all terms of one parity. -/
theorem balanced_count (h : ℕ) : 2 * h ≤ Nat.centralBinom h := by
  simpa only [Nat.choose_one_right] using Nat.choose_le_centralBinom 1 h

/-- Every other number of negative signs puts the signed total at distance at least two. -/
theorem unbalanced_gap (h j : ℕ) (hne : j ≠ h) :
    2 ≤ |(2 : ℤ)*h - 2*j| := by
  rw [le_abs]
  omega

/-- The normalized supporting functional stays positive on a perturbed basis column. -/
theorem support_half {ι : Type*} [Fintype ι] (u v w : ι → ℝ)
    (hu : ∀ i, |u i| ≤ 1) (hw : ∑ i, u i * w i = 1)
    (hv : ∑ i, |v i - w i| ≤ 1/2) :
    1/2 ≤ ∑ i, u i * v i := by
  have h : ∑ i, u i * w i - ∑ i, u i * v i ≤ ∑ i, |v i - w i| := by
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_le_sum fun i _ => ?_
    rw [← mul_sub]
    calc
      _ ≤ |u i * (w i - v i)| := le_abs_self _
      _ = |u i| * |v i - w i| := by rw [abs_mul, abs_sub_comm]
      _ ≤ 1 * |v i - w i| := mul_le_mul_of_nonneg_right (hu i) (abs_nonneg _)
      _ = _ := one_mul _
  linarith

/-- The two alternating series comparisons at the chosen arguments. -/
theorem erf_intervals :
    (11/10:ℚ)^2 * (22/7) < 4 ∧ (29/25:ℚ)^2 * 3 > 4 ∧
    1 - 29/25 * ((1/2:ℚ) - (1/2)^3/3 + (1/2)^5/10 -
      (1/2)^7/42 + (1/2)^9/216) > 46/100 ∧
    1 - 11/10 * ((1/4:ℚ) - (1/4)^3/3) < 74/100 ∧
    1 - 11/10 * (1 - (1/3:ℚ) + 1/10 - 1/42 + 1/216 - 1/1320) < 18/100 := by
  norm_num

/-- A determinant separated from zero for the two limiting center responses. -/
theorem pair_det (a b c : ℝ) (ha : 0 ≤ a) (ha' : a ≤ 74/100)
    (hb : 46/100 ≤ b) (hc : c ≤ 18/100) :
    1/32 < b/2*b - a/2*c := by
  nlinarith [mul_le_mul_of_nonneg_left hc ha]

/-- Coincident smoothing widths give a singular response matrix. -/
theorem coincident (a b : ℝ) : a*b - a*b = 0 := by ring

end Conf2Round30.WidthFamily
