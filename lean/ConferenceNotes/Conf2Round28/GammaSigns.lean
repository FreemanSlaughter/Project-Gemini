import Mathlib

/-!
# One-sided gamma continuation for fixed residue signs

Scalar margins in cb28_gamma.md. Analytic control of the transform, the
simplex integrals and the Type I assumption are outside this module.
-/
namespace Conf2Round28.GammaSigns

/-- Signed low-band margin before the vanishing cutoff error. -/
theorem low (A u v : ℝ) (ha : 19/10 ≤ A) (hu : 7/10-1/25 ≤ u)
    (hv : v ≤ 5/4) : 1/250 ≤ A*u-v := by
  nlinarith [mul_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr hu)]

/-- Lower bound on exp(1) required by the peak of the center multiplier. -/
theorem peak : (4 : ℚ) < (5/4)^2 * (1 + 1 + 1/2 + 1/6) := by norm_num

/-- Gap to a right angle, and an exponential lower sum at the split. -/
theorem phase :
    (1/4 - (23/48)/2 : ℚ) = 1/96 ∧
    (297*100 : ℚ) < 1 + 16 + 16^2/2 + 16^3/6 + 16^4/24 +
      16^5/120 + 16^6/720 + 16^7/5040 + 16^8/40320 + 16^9/362880 := by
  norm_num

/-- High-band margin after removing the common positive weight. -/
theorem high (A u v : ℝ) (ha : 19/10 ≤ A) (hu : 1/48 ≤ u)
    (hv : v ≤ 1/100) : 71/2400 ≤ A*u-v := by
  nlinarith [mul_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr hu)]

/-- Propagate a tail advantage at one to every larger length base. -/
theorem propagate (b p d s : ℝ) (hb : 1 ≤ b) (hp : p ≤ s)
    (h : 3/2 - s < d*(p-1)) : 3/2 - s*b < p*(1+d-b)-d := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hb) (sub_nonneg.mpr hp)]

/-- Two sufficient bandwidths, with a failed exponent 13 for the sharper rate. -/
theorem rates (s : ℝ) (hs : 0 ≤ s) (he : s^2 = 2) :
    3/2-s < 1/3*(9/7-1) ∧ 3/2-s < 23/48*(6/5-1) ∧
    9/7 < 15*(3/2-s) ∧ 6/5 < 14*(3/2-s) ∧ 13*(3/2-s) < 6/5 := by
  have hl : (141421 : ℝ)/100000 < s := by
    by_contra! h
    nlinarith
  have hu : s < (99 : ℝ)/70 := by
    by_contra! h
    nlinarith
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> linarith

/-- The group masses follow from centering and normalization. -/
theorem groups (s p m : ℝ) (hs : s^2 = 2) (hz : p-m = 0)
    (hn : s/2*(p+m) = 1) : p = s/2 ∧ m = s/2 := by
  have h : s*p = 1 := by rw [sub_eq_zero.mp hz] at *; linarith
  have h1 : s * (s*p) = s * 1 := congrArg (fun x : ℝ => s*x) h
  have h2 : s^2 * p = 2*p := congrArg (fun x : ℝ => x*p) hs
  have hp : p = s/2 := by linarith
  exact ⟨hp, (sub_eq_zero.mp hz).symm.trans hp⟩

/-- With probability weights in each group a gap of two leaves a positive atom. -/
theorem atom (s p gap : ℝ) (hs : 0 < s) (he : s ≤ 3/2)
    (hg : gap ≤ 2) (herr : |p-1 + s*gap/4| ≤ 1/8) : 1/8 ≤ p := by
  nlinarith [(abs_le.mp herr).1, mul_le_mul_of_nonneg_left hg hs.le]

#print axioms low
#print axioms peak
#print axioms phase
#print axioms high
#print axioms propagate
#print axioms rates
#print axioms groups
#print axioms atom
end Conf2Round28.GammaSigns
