import Mathlib

namespace Conf2Round18Island1Ferrite

/-- Room 007, `residual_rows_r17_075`: the constant `R` of the `K = 100` residual. -/
def resR : ℚ :=
  18 ^ 2 * (8 / 9 : ℚ) ^ 100 * (7 / (3 * (3141592653589 / 10 ^ 12 : ℚ)))
    * (4222041 / 10 ^ 7 : ℚ) * (33703269 / 10 ^ 8 : ℚ)
    * ((1808369549 / 10 ^ 9 : ℚ) * (28515663 / 10 ^ 8 : ℚ) + 14298 / 10 ^ 7)

/-- Room 007: the four residual rows `R m^2 < (U - 4 * 10^-20)^2` with
`(m, U) = (1, 0.01165316)`, `(6/7, 0.00998843)`, `((17/20)(1000081/10^6), 0.00990599)` and
`(5/6, 0.00971097)`. -/
theorem residual_rows_r17_075 :
    resR * 1 ^ 2 < (1165316 / 10 ^ 8 - 4 / 10 ^ 20 : ℚ) ^ 2 ∧
    resR * (6 / 7 : ℚ) ^ 2 < (998843 / 10 ^ 8 - 4 / 10 ^ 20 : ℚ) ^ 2 ∧
    resR * ((17 / 20 : ℚ) * (1000081 / 10 ^ 6)) ^ 2 < (990599 / 10 ^ 8 - 4 / 10 ^ 20 : ℚ) ^ 2 ∧
    resR * (5 / 6 : ℚ) ^ 2 < (971097 / 10 ^ 8 - 4 / 10 ^ 20 : ℚ) ^ 2 := by
  unfold resR
  decide +kernel

/-- Room 007, `R17 I1 060`: `c s - (c - 1) s^9 <= 1` and `<= c s` for `1 <= c`, `c^2 <= 5/4`,
`0 <= s <= 1`. -/
theorem p9_endpoint_bound (c s : ℝ) (hc : 1 ≤ c) (hc2 : c ^ 2 ≤ 5 / 4) (hs0 : 0 ≤ s)
    (hs1 : s ≤ 1) :
    c * s - (c - 1) * s ^ 9 ≤ 1 ∧ c * s - (c - 1) * s ^ 9 ≤ c * s := by
  have hc' : c ≤ 9 / 8 := by nlinarith
  have h9 : 0 ≤ s ^ 9 := pow_nonneg hs0 9
  refine ⟨?_, ?_⟩
  · have hp : ∀ k : ℕ, s ^ k ≤ 1 := fun k => pow_le_one₀ hs0 hs1
    have hsum : s + s ^ 2 + s ^ 3 + s ^ 4 + s ^ 5 + s ^ 6 + s ^ 7 + s ^ 8 ≤ 8 := by
      linarith [hp 1, hp 2, hp 3, hp 4, hp 5, hp 6, hp 7, hp 8]
    have hsum0 : 0 ≤ s + s ^ 2 + s ^ 3 + s ^ 4 + s ^ 5 + s ^ 6 + s ^ 7 + s ^ 8 := by positivity
    have hb : 0 ≤ 1 - (c - 1) * (s + s ^ 2 + s ^ 3 + s ^ 4 + s ^ 5 + s ^ 6 + s ^ 7 + s ^ 8) := by
      nlinarith [mul_nonneg (sub_nonneg.mpr hc) (sub_nonneg.mpr hsum)]
    have key : 1 - (c * s - (c - 1) * s ^ 9)
        = (1 - s) * (1 - (c - 1) * (s + s ^ 2 + s ^ 3 + s ^ 4 + s ^ 5 + s ^ 6 + s ^ 7 + s ^ 8)) := by
      ring
    have := mul_nonneg (sub_nonneg.mpr hs1) hb
    linarith
  · nlinarith [mul_nonneg (sub_nonneg.mpr hc) h9]

/-- Room 007, `R17 I1 072`: the Chebyshev loss ratio is monotone in the threshold. -/
theorem chebyshev_loss_ratio_mono (s a1 a2 : ℝ) (hs1 : s ≤ 1) (ha2 : 0 < a2) (h12 : a2 ≤ a1)
    (ha1 : a1 < 1) :
    max 0 (s - a1) / (1 - a1) ≤ max 0 (s - a2) / (1 - a2) := by
  have h1 : 0 < 1 - a1 := by linarith
  have h2 : 0 < 1 - a2 := by linarith
  rcases le_total s a1 with h | h
  · rw [max_eq_left (by linarith : s - a1 ≤ 0)]
    simp only [zero_div]
    exact div_nonneg (le_max_left _ _) h2.le
  · rw [max_eq_right (by linarith : 0 ≤ s - a1)]
    rcases le_total s a2 with h' | h'
    · have hz : s - a1 = 0 := by linarith
      rw [hz, zero_div]
      exact div_nonneg (le_max_left _ _) h2.le
    · rw [max_eq_right (by linarith : 0 ≤ s - a2), div_le_div_iff₀ h1 h2]
      nlinarith [mul_nonneg (sub_nonneg.mpr h12) (sub_nonneg.mpr hs1)]

/-- Room 007, the Fubini weight identity. -/
theorem fubini_weight_identity (a s : ℝ) (hs : 0 < 1 + s) :
    ((1 + a) / (1 + s)) ^ 2 - ((1 - a) / (1 + s)) ^ 2 = 4 * a / (1 + s) ^ 2 := by
  field_simp
  ring

/-- Room 006 volume-8 seams: the five printed pieces sum to less than `0.00259588`,
and the two derived thresholds `0.00840412` and `0.01359588` are exact. -/
theorem vol8_seam_sum :
    (584547 / 10^9 + 952325 / 10^9 + 1001364 / 10^9 + 57640 / 10^9 + 1 / 10^14 : ℚ)
      < 259588 / 10^8 ∧
    (2 - 199740412 / 10^8 : ℚ) = 259588 / 10^8 ∧
    (11 / 1000 - 259588 / 10^8 : ℚ) = 840412 / 10^8 ∧
    (11 / 1000 + 259588 / 10^8 : ℚ) = 1359588 / 10^8 := by
  norm_num

end Conf2Round18Island1Ferrite
