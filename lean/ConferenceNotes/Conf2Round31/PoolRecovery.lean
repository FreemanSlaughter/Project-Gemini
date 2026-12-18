import Mathlib

/-!
# Pooling labels to recover the minimum sum of peaks

Local affine inequalities come from the rational interval certificate.
This file derives the global count, including the two errors from pooling
and the variation of the running maximum of the unused capacity.
-/

namespace Conf2Round31.PoolRecovery
open Finset

/-- A row with k entries pays for its peak up to the drop to the next peak.
For the final partial row take the next peak to be zero. -/
theorem row_drop {k p q s : ℝ} (hk : 0 < k) (h : p + (k - 1) * q ≤ s) :
    p ≤ s / k + (1 - 1 / k) * (p - q) := by
  field_simp
  linarith

/-- Sum the row drops in one class. The terminal value of p is zero. -/
theorem class_loss (n : ℕ) (p h : ℕ → ℝ) (k : ℝ) (hk : 1 ≤ k)
    (hp : p 0 ≤ 1 / k) (hn : p n = 0)
    (hr : ∀ i < n, p i ≤ h i + (1 - 1 / k) * (p i - p (i + 1))) :
    ∑ i ∈ range n, p i ≤ (∑ i ∈ range n, h i) + (1 - 1 / k) * (1 / k) := by
  have hsum := sum_le_sum (s := range n) fun i hi => hr i (mem_range.mp hi)
  rw [sum_add_distrib, ← mul_sum, sum_range_sub', hn, sub_zero] at hsum
  exact hsum.trans (by gcongr; exact sub_nonneg.mpr (one_div_le_one_div_of_le
    zero_lt_one hk |>.trans (by norm_num)))

/-- The five errors for classes two through six sum to less than one. -/
theorem five_errors :
    (∑ k ∈ Icc (2 : ℕ) 6, (1 - 1 / (k : ℝ)) * (1 / k)) = 3451 / 3600 := by
  have hi : Icc 2 6 = ({2, 3, 4, 5, 6} : Finset ℕ) := by decide
  rw [hi]
  norm_num

/-- The running maximum of the gaps pays every excess over a slot minimum. -/
theorem gaps (n : ℕ) (r gap m : ℕ → ℝ) (h0 : r 0 = 0) (hn : r n ≤ 1)
    (hm : ∀ i < n, r i ≤ m i)
    (hr : ∀ i < n, r (i + 1) = max (r i) (gap i)) :
    ∑ i ∈ range n, max 0 (gap i - m i) ≤ 1 := by
  calc
    _ ≤ ∑ i ∈ range n, (r (i + 1) - r i) := by
      refine sum_le_sum fun i hi => ?_
      have h := mem_range.mp hi
      rw [hr i h]
      exact max_le (sub_nonneg.mpr (le_max_left _ _))
        (sub_le_sub (le_max_right _ _) (hm i h))
    _ ≤ 1 := by rw [sum_range_sub, h0, sub_zero]; exact hn

/-- Total fees cancel between the two packings. One terminal slot is omitted. -/
theorem count (g n : ℕ) (f z : Fin g → ℝ) (u p d v : Fin n → ℝ)
    (a b c : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (hfee : ∑ i, u i = ∑ j, f j)
    (hp : ∑ i, p i ≤ (∑ j, z j) + 3451 / 3600)
    (hd : ∑ i, d i ≤ 3451 / 3600) (hv : ∑ i, v i ≤ 1)
    (hcost : (a + b) * (3451 / 3600) + c < 4)
    (hupper : ∀ j, f j + a * z j ≤ 5 / 4)
    (hlower : ∀ i, 1 ≤ u i + a * p i + b * d i + c * v i) :
    (n : ℝ) + 1 < 5 / 4 * g + 5 := by
  have h₁ := sum_le_sum (s := univ) fun j _ => hupper j
  have h₂ := sum_le_sum (s := univ) fun i _ => hlower i
  simp only [sum_add_distrib, ← mul_sum, sum_const, card_univ, Fintype.card_fin,
    nsmul_eq_mul, mul_one, hfee] at h₁ h₂
  linarith [mul_le_mul_of_nonneg_left hp ha, mul_le_mul_of_nonneg_left hd hb,
    mul_le_mul_of_nonneg_left hv hc]

end Conf2Round31.PoolRecovery
