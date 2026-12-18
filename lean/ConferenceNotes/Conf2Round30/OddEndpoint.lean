import Mathlib.Tactic

/-!
# Odd Laplace endpoint bounds

The smoothing scale, coefficient margins and normalized contribution from
a single ordinary subset projection. Fourier estimates are separate.
-/

namespace Conf2Round30.OddEndpoint

/-- With the stated rate and order the smoothing width is at most the inverse square root. -/
theorem width (m : ℕ) (hm : 160 ≤ m) :
    (4 * 2^40 * (32*m))^2 ≤ 2^m := by
  induction m, hm using Nat.le_induction with
  | base => norm_num
  | succ m hm ih =>
    rw [pow_succ]
    have h : (m+1)^2 ≤ 2*m^2 := by nlinarith
    calc
      _ = (4 * 2^40 * 32)^2 * (m+1)^2 := by ring
      _ ≤ (4 * 2^40 * 32)^2 * (2*m^2) := Nat.mul_le_mul_left _ h
      _ = (4 * 2^40 * (32*m))^2 * 2 := by ring
      _ ≤ _ := Nat.mul_le_mul_right _ ih

/-- Clearing the fractional power gives a saving of fifteen binary digits. -/
theorem rate_saving :
    100^23 < (2:ℕ)^200 ∧
    (2:ℕ)^108 < 100^23 := by norm_num

/-- The small frequency margin leaves room for changing the first coefficient. -/
theorem margins :
    2 * (7/10 - 1/25 : ℚ) * (1 - 128/1000^2) - 5/4 > 1/20 ∧
    2 / (1 - (23/48:ℚ)/100) < 21/10 ∧
    (21/10:ℚ)/(9/10) < 3 ∧
    (128:ℕ)^128 ≤ (2^160)^6 := by norm_num

/-- The endpoint and residual budgets leave the normalized value above nine tenths. -/
theorem normalization (h a b r : ℝ) (ha : 0 ≤ a) (ha' : a ≤ 21/10)
    (hb : b ≤ 4 * (41/10) / 2^15) (hr : r ≤ 1/1000)
    (hh : 1 - r - a*b ≤ h) : 9/10 < h := by
  nlinarith

/-- The reference and cutoff costs of the whole sum after normalization. -/
theorem endpoint_price :
    2 * (1 + 1/(2*(23/48:ℚ))) < 41/10 ∧
    3 * (2 + 1/160) * 2 * (41/10:ℚ) / 2^15 < 1/512 ∧
    (2:ℚ) * 6 * 27 * 3 < 1024 := by norm_num

/-- A single aggregate correction suffices even when the positive sum is unknown. -/
theorem endpoint_absorb (v z t e : ℝ)
    (hv : 3*z - 3*(2+1/160)*2*(41/10)/2^15 ≤ v)
    (ht : v ≤ t) (he : e ≤ 3*z) : -(1/512) < t - e := by
  linarith

end Conf2Round30.OddEndpoint
