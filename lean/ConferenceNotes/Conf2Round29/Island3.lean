import Mathlib

/-!
# Round 29, Island 3: the continuous four-mode ratio at cutoff `u = 2000`

Finite rational arithmetic for `shared/tables/r28_pouly4_b7plus_zero_float_cert.json`. The
absolute-charge rows, the Laplace tail and the low-length charges are inputs from the replay
scripts. Nothing here formalizes the integrals behind them.
-/

namespace Conf2Round29Island3

/-- The six absolute-charge rows (lengths 7, 9, 11, 13, 15 to 49, and 51 up) sum to `8.512049`,
the JSON's `B_lo2000_ub`. -/
theorem b7plus_rows :
    (281391 : ℚ) / 62500 + 70323 / 31250 + 494587 / 500000 + 486141 / 1000000 + 11317 / 40000
        + 1217 / 1000000 = 8512049 / 1000000 := by
  norm_num

/-- The cutoff `u = 2000` charge plus the Laplace tail above it is `8.939672 = 1117459/125000`. -/
theorem b7plus_total :
    (8512049 : ℚ) / 1000000 + 427623 / 1000000 = 1117459 / 125000 := by
  norm_num

/-- The cutoff charge lies below the threshold `8.695621` of the Laplace tail at `u = 2000`. -/
theorem b7plus_below_threshold : (8512049 : ℚ) / 1000000 < 8695621 / 1000000 := by
  norm_num

/-- Assembly: `C = C3+ + C5+ + (B7+ + S7)/2 = 13792223/10^6`, and
`27.768018 / C = 27768018/13792223 > 2.013309`. -/
theorem continuous_assembly :
    (6906942 : ℚ) / 1000000 + 2078156 / 1000000 + (1 / 2) * (1117459 / 125000 + 674578 / 1000000)
        = 13792223 / 1000000 ∧
      ((27768018 : ℚ) / 1000000) / (13792223 / 1000000) = 27768018 / 13792223 ∧
      (2013309 : ℚ) / 1000000 < 27768018 / 13792223 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- Monotone form: any absolute tail `B <= 1117459/125000` keeps the ratio above `2.013309`. -/
theorem continuous_gate (C3 C5 S7 B : ℚ) (h3 : C3 ≤ 6906942 / 1000000) (h5 : C5 ≤ 2078156 / 1000000)
    (hS : S7 ≤ 674578 / 1000000) (hB : B ≤ 1117459 / 125000)
    (hC : 0 < C3 + C5 + (B + S7) / 2) :
    (2013309 : ℚ) / 1000000 < ((27768018 : ℚ) / 1000000) / (C3 + C5 + (B + S7) / 2) := by
  rw [lt_div_iff₀ hC]
  norm_num
  linarith

/-- Prime floor at `M = 2`: if `g(0) p + 2 C >= E` with `g(0) <= 17 * 1.414213562374` and
`C = 13792223/10^6`, `E = 27768018/10^6`, then `p > 0.007635`. -/
theorem continuous_at_two (p q : ℝ) (hp : 0 ≤ p) (hq : q ≤ 17 * (1414213562374 / 1000000000000))
    (h : 27768018 / 1000000 ≤ q * p + 2 * (13792223 / 1000000)) :
    (7635 : ℝ) / 1000000 < p := by
  by_contra hcon
  replace hcon := not_lt.mp hcon
  nlinarith [mul_le_mul_of_nonneg_right hq hp]

/-- The surplus of the harmonic-244 route at `M = 2`: `E - 2 C = 1.68670751`, with
`E = 27.768018` and `C = 2608131049/200000000 = 13.040655245`. -/
theorem surplus_244 :
    (27768018 : ℚ) / 1000000 - 2 * (2608131049 / 200000000) = 168670751 / 100000000 := by
  norm_num

end Conf2Round29Island3
