import Mathlib.Tactic

/-!
# Width-sensitive prices for seven-part mergers

The polynomial bound is global on the positive domain. The five lowest
coefficients control any weighted mean when no single mass exceeds a fifth
of the total. Coefficient generation and sorting are outside the module.
-/

namespace Conf2Round30.FiberPrice

/-- Order-five lower polynomial for $(1-x)^{-7}$. -/
def lower (x : ℝ) : ℝ :=
  1 + 7*x + 28*x^2 + 84*x^3 + 210*x^4 + 462*x^5

/-- Positive remainder for the reciprocal power expanded at one. -/
theorem lower_bound (x : ℝ) (hx : x < 1) : lower x ≤ 1 / (1-x)^7 := by
  have hy : 0 < 1-x := by linarith
  apply (le_div_iff₀ (by positivity : 0 < (1-x)^7)).2
  have h : 1 - lower x * (1-x)^7 =
      x^6 * (1 + 6*(1-x) + 21*(1-x)^2 + 56*(1-x)^3 + 126*(1-x)^4 +
        252*(1-x)^5 + 462*(1-x)^6) := by
    unfold lower
    ring
  have hp : 0 ≤ 1 - lower x * (1-x)^7 := by
    rw [h]
    positivity
  linarith

/-- The scaled sum of the five other shares, merged share and split width. -/
theorem scaling (f H : ℝ) :
    (7*(1-f) + 7*f/2 + 21*H)/7 = 1 - (f/2 - 3*H) := by ring

/-- Transfer the scaled product bound to the price. Here P is the product of
the six shares times the width, and k is the nonnegative negative-kernel weight. -/
theorem transfer (P k x : ℝ) (hp : 0 < P) (hk : 0 ≤ k) (hx : x < 1)
    (ham : 21*7^6/2 * P ≤ (1-x)^7) :
    k * (21*7^6/2) * lower x ≤ k/P := by
  have hy : 0 < 1-x := by linarith
  calc
    _ ≤ k * (21*7^6/2) * (1 / (1-x)^7) :=
      mul_le_mul_of_nonneg_left (lower_bound x hx) (by positivity)
    _ ≤ k/P := by
      rw [← mul_div_assoc, mul_one]
      apply (div_le_div_iff₀ (by positivity) hp).2
      simpa only [mul_assoc] using mul_le_mul_of_nonneg_left ham hk

/-- A fifth-order statistic gives a lower bound for the weighted average.
The number t separates the five selected entries from all others. -/
theorem five_lowest {ι : Type*} [Fintype ι] (S : Finset ι) (w d : ι → ℝ)
    (t : ℝ) (hs : S.card = 5)
    (hl : ∀ i ∈ S, w i ≤ t) (hu : ∀ i ∉ S, t ≤ w i)
    (hd : ∀ i, 0 ≤ d i) (hcap : ∀ i, 5*d i ≤ ∑ j, d j) :
    (∑ i ∈ S, w i) * (∑ j, d j) ≤ 5 * ∑ i, w i * d i := by
  classical
  have h : ∀ i, 5*((t-w i)*d i) ≤
      if i ∈ S then (t-w i)*(∑ j, d j) else 0 := by
    intro i
    split
    · rename_i hi
      rw [mul_left_comm]
      exact mul_le_mul_of_nonneg_left (hcap i) (sub_nonneg.mpr (hl i hi))
    · rename_i hi
      exact mul_nonpos_of_nonneg_of_nonpos (by norm_num)
        (mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr (hu i hi)) (hd i))
  have ht := Finset.sum_le_sum (s := Finset.univ) (fun i _ => h i)
  rw [← Finset.sum_filter] at ht
  simp only [Finset.filter_mem_eq_inter, Finset.univ_inter, ← Finset.mul_sum,
    ← Finset.sum_mul, sub_mul, Finset.sum_sub_distrib, Finset.sum_const, hs,
    nsmul_eq_mul, Nat.cast_ofNat] at ht
  linarith

/-- The supplied total of the five cheapest homogeneous weights, divided by
five and by the number of degree-six coefficients, suffices for both caps. -/
theorem mean_floor :
    (5*2*6*10*3780^6 : ℕ) = 1750257911437862400000000 ∧
    (915868722353969509657614805564800 : ℚ) / (924*1750257911437862400000000) =
      476726661494453656237 / 841802544000000 ∧
    (566000 : ℚ) < 476726661494453656237 / 841802544000000 := by norm_num

/-- Prices in trillionths at the signed and clipped padding thresholds. -/
theorem prices :
    let R : ℚ := 42 * 566000 * 10^12 / 871895390625
    let C : ℚ := 1 + 500/97
    let B : ℚ := 1 + 500/99
    (C-2)*188103549 + 811778 - R*(C-9/2) < 737200847 ∧
    (B-2)*188103549 + 811778 - R*(B-9/2)*(B-2)/B < 734425786 ∧
    (737200847 : ℚ) < 737206463 := by norm_num

end Conf2Round30.FiberPrice
