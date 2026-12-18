import Mathlib

/-!
# Two offsets for pairing peaks with attached labels

The two sets of leading indices partition the sorted list.
The second packing pays once more for a solitary first peak.
-/

namespace Conf2Round31.CarryRecovery
open Finset

/-- A leading peak can carry its chosen bundle and a smaller partner
when the discarded part of its original slot dominates the peak. -/
theorem first_carries {p q bundle rest : ℝ} (hq : q ≤ p) (hr : p ≤ rest)
    (h : p + bundle + rest < 1) : p + q + bundle < 1 := by
  linarith

/-- When each discarded part weighs at least half, both bundles fit. -/
theorem both_carry {p q y z a b : ℝ} (ha : 1 / 2 ≤ a) (hb : 1 / 2 ≤ b)
    (hp : p + y + a < 1) (hq : q + z + b < 1) : p + q + y + z < 1 := by
  linarith

/-- Charge a leading index its peak less the price of its bundle.
One choice of offset costs at most half the total charge plus a quarter. -/
theorem offsets (n : ℕ) (p h : ℕ → ℝ) (hp : p 0 < 1 / 2) :
    min (∑ i ∈ (range n).filter Even, (p i - h i))
      (p 0 + ∑ i ∈ (range n).filter (fun j => ¬ Even j), (p i - h i)) ≤
    (∑ i ∈ range n, (p i - h i)) / 2 + 1 / 4 := by
  have hs := sum_filter_add_sum_filter_not (range n) Even (fun i => p i - h i)
  apply min_le_iff.mpr
  by_cases he : (∑ i ∈ (range n).filter Even, (p i - h i)) ≤
      (∑ i ∈ range n, (p i - h i)) / 2 + 1 / 4
  · exact Or.inl he
  · right
    linarith

/-- The load bound handles a last peak at most nine fiftieths. -/
theorem small_peak (g n : ℕ) (h : (n : ℝ) * (1 - 9 / 50) ≤ g) :
    (n : ℝ) + 1 < 49 / 40 * g + 11 / 2 := by
  linarith [Nat.cast_nonneg (α := ℝ) g]

/-- Total fees cancel between the two packings. One terminal slot is omitted. -/
theorem count (g n : ℕ) (f z : Fin g → ℝ) (u p d v : Fin n → ℝ)
    (a b c : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (hfee : ∑ i, u i = ∑ j, f j)
    (hp : ∑ i, p i ≤ (∑ j, z j) + 3451 / 3600 + 1 / 4)
    (hd : ∑ i, d i ≤ 3451 / 3600) (hv : ∑ i, v i ≤ 1)
    (hcost : (a + b) * (3451 / 3600) + c + a / 4 < 9 / 2)
    (hupper : ∀ j, f j + a * z j ≤ 49 / 40)
    (hlower : ∀ i, 1 ≤ u i + a * p i + b * d i + c * v i) :
    (n : ℝ) + 1 < 49 / 40 * g + 11 / 2 := by
  have h₁ := sum_le_sum (s := univ) fun j _ => hupper j
  have h₂ := sum_le_sum (s := univ) fun i _ => hlower i
  simp only [sum_add_distrib, ← mul_sum, sum_const, card_univ, Fintype.card_fin,
    nsmul_eq_mul, mul_one, hfee] at h₁ h₂
  linarith [mul_le_mul_of_nonneg_left hp ha, mul_le_mul_of_nonneg_left hd hb,
    mul_le_mul_of_nonneg_left hv hc]

end Conf2Round31.CarryRecovery
