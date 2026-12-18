import Mathlib

/-!
# Round 28, Island 3: scalar gates for the Ruiz-scaled depth certificates

Each theorem takes the weak-duality value `L(y)` as a hypothesis and returns the stated lower
bound for `V = L / log 2` (with `log 2` rounded up to `0.6931472`). The values of `L(y)` come from
`shared/tables/r28_depth{3,4,99}_cert_n*.json`, replayed with `r27_depth_cert.py`. The LP duality
step itself is outside Lean.
-/

namespace Conf2Round28Island3

/-- Scalar gate: if `claim * 0.6931472 <= L` then `claim <= L / 0.6931472`. -/
theorem depth_scalar_gate (claim L : ℚ) (h : claim * (6931472 / 10000000) ≤ L) :
    claim ≤ L / (6931472 / 10000000) := by
  rw [le_div_iff₀ (by norm_num)]
  exact h

/-- depth-3 labels, `n = 31`, `M = 8`: `L(y) >= 0.296750873` gives `V >= 0.428121`. -/
theorem depth3_n31 (L : ℚ) (hL : 296750873 / 1000000000 ≤ L) :
    (428121 : ℚ) / 1000000 ≤ L / (6931472 / 10000000) := by
  apply depth_scalar_gate
  norm_num at hL ⊢
  linarith

/-- depth-3 labels, `n = 35`, `M = 8`: `L(y) >= 0.289187251` gives `V >= 0.417209`. -/
theorem depth3_n35 (L : ℚ) (hL : 289187251 / 1000000000 ≤ L) :
    (417209 : ℚ) / 1000000 ≤ L / (6931472 / 10000000) := by
  apply depth_scalar_gate
  norm_num at hL ⊢
  linarith

/-- depth-3 labels, `n = 39`, `M = 8`: `L(y) >= 0.281365085` gives `V >= 0.405924`. -/
theorem depth3_n39 (L : ℚ) (hL : 281365085 / 1000000000 ≤ L) :
    (405924 : ℚ) / 1000000 ≤ L / (6931472 / 10000000) := by
  apply depth_scalar_gate
  norm_num at hL ⊢
  linarith

/-- depth-4 labels, `n = 31`, `M = 8`: `L(y) >= 0.299974701` gives `V >= 0.432772`. -/
theorem depth4_n31 (L : ℚ) (hL : 299974701 / 1000000000 ≤ L) :
    (432772 : ℚ) / 1000000 ≤ L / (6931472 / 10000000) := by
  apply depth_scalar_gate
  norm_num at hL ⊢
  linarith

/-- depth-4 labels, `n = 35`, `M = 8`: `L(y) >= 0.293543681` gives `V >= 0.423494`. -/
theorem depth4_n35 (L : ℚ) (hL : 293543681 / 1000000000 ≤ L) :
    (423494 : ℚ) / 1000000 ≤ L / (6931472 / 10000000) := by
  apply depth_scalar_gate
  norm_num at hL ⊢
  linarith

/-- depth-4 labels, `n = 39`, `M = 8`: `L(y) >= 0.287441906` gives `V >= 0.414691`. -/
theorem depth4_n39 (L : ℚ) (hL : 287441906 / 1000000000 ≤ L) :
    (414691 : ℚ) / 1000000 ≤ L / (6931472 / 10000000) := by
  apply depth_scalar_gate
  norm_num at hL ⊢
  linarith

/-- the full LP, `n = 31`, `M = 8`: `L(y) >= 0.300897279` gives `V >= 0.434103`. -/
theorem depth99_n31 (L : ℚ) (hL : 300897279 / 1000000000 ≤ L) :
    (434103 : ℚ) / 1000000 ≤ L / (6931472 / 10000000) := by
  apply depth_scalar_gate
  norm_num at hL ⊢
  linarith

/-- the full LP, `n = 35`, `M = 8`: `L(y) >= 0.294837787` gives `V >= 0.425361`. -/
theorem depth99_n35 (L : ℚ) (hL : 294837787 / 1000000000 ≤ L) :
    (425361 : ℚ) / 1000000 ≤ L / (6931472 / 10000000) := by
  apply depth_scalar_gate
  norm_num at hL ⊢
  linarith

/-- the full LP, `n = 39`, `M = 8`: `L(y) >= 0.289197648` gives `V >= 0.417224`. -/
theorem depth99_n39 (L : ℚ) (hL : 289197648 / 1000000000 ≤ L) :
    (417224 : ℚ) / 1000000 ≤ L / (6931472 / 10000000) := by
  apply depth_scalar_gate
  norm_num at hL ⊢
  linarith

/-- depth-5 labels, `n = 39`, `M = 8`: `L(y) >= 0.288804633` gives `V >= 0.416657`. -/
theorem depth5_n39 (L : ℚ) (hL : 288804633 / 1000000000 ≤ L) :
    (416657 : ℚ) / 1000000 ≤ L / (6931472 / 10000000) := by
  apply depth_scalar_gate
  norm_num at hL ⊢
  linarith

/-- Depth-4 labels, `n = 43`, `M = 8`: `L(y) >= 0.281421229` gives `V >= 0.406005`. -/
theorem depth4_n43 (L : ℚ) (hL : 281421229 / 1000000000 ≤ L) :
    (406005 : ℚ) / 1000000 ≤ L / (6931472 / 10000000) := by
  apply depth_scalar_gate
  norm_num at hL ⊢
  linarith

/-! ### Room 010: the conditional u76 rescue arithmetic (`r28_rescue.py`) -/

/-- The signed high-length bound: `27.768019 - 24.041630 - 6.422300 + 3.370489 = 0.674578`
(units of `10^-6`). -/
theorem rescue_signed_tail :
    (27768019 : ℚ) / 1000000 - 24041630 / 1000000 - 6422300 / 1000000 + 3370489 / 1000000
      = 674578 / 1000000 := by
  norm_num

/-- Exact conditional ratio at the announced tail `B = 8.154439`:
`M = 27.768018 / C = 18512012 / 8933071 > 2.0723`, where
`C = (2 (C3+ + C5+) + B + S7) / 2` with `C3+ = 6.906942`, `C5+ = 2.078156`, `S7 = 0.674578`. -/
theorem rescue_ratio_at_tail :
    ((27768018 : ℚ) / 1000000) /
        ((2 * (6906942 / 1000000 + 2078156 / 1000000) + 8154439 / 1000000 + 674578 / 1000000) / 2)
      = 18512012 / 8933071 ∧ (20723 : ℚ) / 10000 < 18512012 / 8933071 := by
  constructor <;> norm_num

/-- Monotone form of the gate: for any `C3 <= 6.906942`, `C5 <= 2.078156`, `S7 <= 0.674578` and
any absolute tail `B <= 8.154439`, the ratio stays above `2.0723`. -/
theorem rescue_gate (C3 C5 S7 B : ℚ) (h3 : C3 ≤ 6906942 / 1000000) (h5 : C5 ≤ 2078156 / 1000000)
    (hS : S7 ≤ 674578 / 1000000) (hB : B ≤ 8154439 / 1000000)
    (hC : 0 < 2 * (C3 + C5) + B + S7) :
    (20723 : ℚ) / 10000 < ((27768018 : ℚ) / 1000000) / ((2 * (C3 + C5) + B + S7) / 2) := by
  rw [div_div_eq_mul_div, lt_div_iff₀ hC]
  norm_num
  linarith

/-- The pass threshold: any absolute tail `B < 9.123244` gives ratio above `2`. -/
theorem rescue_threshold (C3 C5 S7 B : ℚ) (h3 : C3 ≤ 6906942 / 1000000) (h5 : C5 ≤ 2078156 / 1000000)
    (hS : S7 ≤ 674578 / 1000000) (hB : B < 9123244 / 1000000)
    (hC : 0 < 2 * (C3 + C5) + B + S7) :
    (2 : ℚ) < ((27768018 : ℚ) / 1000000) / ((2 * (C3 + C5) + B + S7) / 2) := by
  rw [div_div_eq_mul_div, lt_div_iff₀ hC]
  norm_num
  linarith

/-- Margin check: the threshold `9.123244` is exactly where `2 (C3+ + C5+) + B + S7` reaches the
numerator `27.768018`. -/
theorem rescue_threshold_exact :
    2 * ((6906942 : ℚ) / 1000000 + 2078156 / 1000000) + 9123244 / 1000000 + 674578 / 1000000
      = 27768018 / 1000000 := by
  norm_num

/-- Numerator lower bound `25 pi / (2 sqrt 2) > 27.768018`. -/
theorem rescue_numerator_gt : (27768018 : ℝ) / 1000000 < 25 * Real.pi / (2 * Real.sqrt 2) := by
  have hpi := Real.pi_gt_d20
  have hs : Real.sqrt 2 < 141421357 / 100000000 := by
    rw [Real.sqrt_lt' (by norm_num)]; norm_num
  have hs0 : 0 < Real.sqrt 2 := Real.sqrt_pos.mpr (by norm_num)
  rw [lt_div_iff₀ (by positivity)]
  nlinarith

/-- `17 sqrt 2 > 24.04163`. -/
theorem rescue_17sqrt2_gt : (2404163 : ℝ) / 100000 < 17 * Real.sqrt 2 := by
  have hs : (141421356 : ℝ) / 100000000 < Real.sqrt 2 := by
    rw [Real.lt_sqrt (by norm_num)]; norm_num
  linarith

/-! ### Rooms 015-016: the Laplace high tail (`r28_laplace.py`) -/

/-- The two thresholds of room 016: the rescue threshold `9.123244` minus the Laplace tail charge
above `U = 6000` (`0.192588`) and above `U = 2000` (`0.427623`). -/
theorem laplace_thresholds :
    (9123244 : ℚ) / 1000000 - 192588 / 1000000 = 8930656 / 1000000 ∧
      (9123244 : ℚ) / 1000000 - 427623 / 1000000 = 8695621 / 1000000 := by
  constructor <;> norm_num

/-- Composition: an absolute charge `Bmid < 8.930656` through `u = 6000` plus the Laplace tail
`T <= 0.192588` above it keeps the ratio above `2`. -/
theorem rescue_with_laplace_tail_6000 (C3 C5 S7 Bmid T : ℚ) (h3 : C3 ≤ 6906942 / 1000000)
    (h5 : C5 ≤ 2078156 / 1000000) (hS : S7 ≤ 674578 / 1000000) (hB : Bmid < 8930656 / 1000000)
    (hT : T ≤ 192588 / 1000000) (hC : 0 < 2 * (C3 + C5) + (Bmid + T) + S7) :
    (2 : ℚ) < ((27768018 : ℚ) / 1000000) / ((2 * (C3 + C5) + (Bmid + T) + S7) / 2) := by
  apply rescue_threshold C3 C5 S7 (Bmid + T) h3 h5 hS _ hC
  linarith

/-- Same with the cutoff `u = 2000` and tail `T <= 0.427623`. -/
theorem rescue_with_laplace_tail_2000 (C3 C5 S7 Bmid T : ℚ) (h3 : C3 ≤ 6906942 / 1000000)
    (h5 : C5 ≤ 2078156 / 1000000) (hS : S7 ≤ 674578 / 1000000) (hB : Bmid < 8695621 / 1000000)
    (hT : T ≤ 427623 / 1000000) (hC : 0 < 2 * (C3 + C5) + (Bmid + T) + S7) :
    (2 : ℚ) < ((27768018 : ℚ) / 1000000) / ((2 * (C3 + C5) + (Bmid + T) + S7) / 2) := by
  apply rescue_threshold C3 C5 S7 (Bmid + T) h3 h5 hS _ hC
  linarith

/-! ### Room 021: the standalone four-mode gate (`r28_pouly4_continuum_prime_cert.json`) -/

/-- The nine absolute-charge rows of the JSON sum to `16.422501`, and the `k >= 7` rows to
`7.625800`. The JSON stores `B7, B9, B11, B15` as reduced fractions; they equal the decimals. -/
theorem pouly4_b_sums :
    (156473 : ℚ) / 40000 = 3911825 / 1000000 ∧ (59559 : ℚ) / 31250 = 1905888 / 1000000 ∧
      (25617 : ℚ) / 31250 = 819744 / 1000000 ∧ (14079 : ℚ) / 62500 = 225264 / 1000000 ∧
      (-8332 : ℚ) / 3125 = -2666240 / 1000000 ∧
      (8796701 : ℚ) / 1000000 + 156473 / 40000 + 59559 / 31250 + 25617 / 31250 + 44707 / 100000
        + 14079 / 62500 + 115677 / 1000000 + 1 / 1000000 + 200331 / 1000000
        = 16422501 / 1000000 ∧
      (156473 : ℚ) / 40000 + 59559 / 31250 + 25617 / 31250 + 44707 / 100000
        + 14079 / 62500 + 115677 / 1000000 + 1 / 1000000 + 200331 / 1000000
        = 7625800 / 1000000 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- (a) Standalone gate: `C_odd = C3 + (sum B + S5+)/2 = 5505799/400000` and
`27.768018 / C_odd = 55536036/27528995 > 2.0173`. -/
theorem pouly4_standalone_gate :
    (6886367 : ℚ) / 1000000 + (1 / 2) * (16422501 / 1000000 - 2666240 / 1000000)
        = 5505799 / 400000 ∧
      ((13884009 : ℚ) / 500000) / (5505799 / 400000) = 55536036 / 27528995 ∧
      (20173 : ℚ) / 10000 < 55536036 / 27528995 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- (b) Upgraded joint rescue gate: `C_odd = C3+ + C5+ + (B7+ + S7)/2 = 13135287/10^6` and
`27.768018 / C_odd = 9256006/4378429 > 2.114`. -/
theorem pouly4_joint_gate :
    (6906942 : ℚ) / 1000000 + 2078156 / 1000000 + (1 / 2) * (7625800 / 1000000 + 674578 / 1000000)
        = 13135287 / 1000000 ∧
      ((27768018 : ℚ) / 1000000) / (13135287 / 1000000) = 9256006 / 4378429 ∧
      (2114 : ℚ) / 1000 < 9256006 / 4378429 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- Threshold: the joint gate leaves `9.123244 - 7.625800 = 1.497444` of slack in the tail. -/
theorem pouly4_joint_slack : (9123244 : ℚ) / 1000000 - 7625800 / 1000000 = 1497444 / 1000000 := by
  norm_num

/-- (c) Exact kernel tail identity for the vector `(19, -21, 4, -2)` on frequencies `(1,3,5,7)`,
for `16 u^2 > 49`. -/
theorem pouly4_kernel_tail (u : ℝ) (hu : 49 < 16 * u ^ 2) :
    19 / (1 - 16 * u ^ 2) - 21 / (9 - 16 * u ^ 2) + 4 / (25 - 16 * u ^ 2)
        - 2 / (49 - 16 * u ^ 2)
      = 168 / (256 * u ^ 4) - (1 / (256 * u ^ 4)) *
          (19 / (16 * u ^ 2 - 1) - 1701 / (16 * u ^ 2 - 9) + 2500 / (16 * u ^ 2 - 25)
            - 4802 / (16 * u ^ 2 - 49)) := by
  have h1 : 16 * u ^ 2 - 1 ≠ 0 := by linarith
  have h9 : 16 * u ^ 2 - 9 ≠ 0 := by linarith
  have h25 : 16 * u ^ 2 - 25 ≠ 0 := by linarith
  have h49 : 16 * u ^ 2 - 49 ≠ 0 := by linarith
  have h1' : 1 - 16 * u ^ 2 ≠ 0 := by linarith
  have h9' : 9 - 16 * u ^ 2 ≠ 0 := by linarith
  have h25' : 25 - 16 * u ^ 2 ≠ 0 := by linarith
  have h49' : 49 - 16 * u ^ 2 ≠ 0 := by linarith
  have hu0 : u ≠ 0 := by
    rintro rfl; norm_num at hu
  field_simp
  ring

/-- Absolute bound for the tail identity: `|...| <= (168 + 9022/(16 u^2 - 49)) / (256 u^4)`. -/
theorem pouly4_kernel_tail_abs (u : ℝ) (hu : 49 < 16 * u ^ 2) :
    |19 / (1 - 16 * u ^ 2) - 21 / (9 - 16 * u ^ 2) + 4 / (25 - 16 * u ^ 2)
        - 2 / (49 - 16 * u ^ 2)| ≤ (168 + 9022 / (16 * u ^ 2 - 49)) / (256 * u ^ 4) := by
  rw [pouly4_kernel_tail u hu]
  set w : ℝ := 16 * u ^ 2 with hw
  have hu4 : (0 : ℝ) < 256 * u ^ 4 := by
    have : 0 < u ^ 2 := by nlinarith
    nlinarith [sq_pos_of_pos this]
  have a1 : 0 < w - 49 := by linarith
  have key : |19 / (w - 1) - 1701 / (w - 9) + 2500 / (w - 25) - 4802 / (w - 49)|
      ≤ 9022 / (w - 49) := by
    have e1 : 19 / (w - 1) ≤ 19 / (w - 49) :=
      div_le_div_of_nonneg_left (by norm_num) a1 (by linarith)
    have e2 : 1701 / (w - 9) ≤ 1701 / (w - 49) :=
      div_le_div_of_nonneg_left (by norm_num) a1 (by linarith)
    have e3 : 2500 / (w - 25) ≤ 2500 / (w - 49) :=
      div_le_div_of_nonneg_left (by norm_num) a1 (by linarith)
    have p1 : 0 < 19 / (w - 1) := div_pos (by norm_num) (by linarith)
    have p2 : 0 < 1701 / (w - 9) := div_pos (by norm_num) (by linarith)
    have p3 : 0 < 2500 / (w - 25) := div_pos (by norm_num) (by linarith)
    have p4 : 0 < 4802 / (w - 49) := div_pos (by norm_num) a1
    have sum : 19 / (w - 49) + 1701 / (w - 49) + 2500 / (w - 49) + 4802 / (w - 49)
        = 9022 / (w - 49) := by
      field_simp; norm_num
    rw [abs_le]
    constructor <;> linarith
  have hb : |168 / (256 * u ^ 4) - (1 / (256 * u ^ 4)) *
      (19 / (w - 1) - 1701 / (w - 9) + 2500 / (w - 25) - 4802 / (w - 49))|
      ≤ 168 / (256 * u ^ 4) + (1 / (256 * u ^ 4)) * (9022 / (w - 49)) := by
    have h1 : 0 ≤ 1 / (256 * u ^ 4) := by positivity
    have h2 := mul_le_mul_of_nonneg_left key h1
    rw [← abs_of_nonneg h1, ← abs_mul] at h2
    rw [abs_of_nonneg h1] at h2
    have h3 : 0 ≤ 168 / (256 * u ^ 4) := by positivity
    calc _ ≤ |168 / (256 * u ^ 4)| + |(1 / (256 * u ^ 4)) *
          (19 / (w - 1) - 1701 / (w - 9) + 2500 / (w - 25) - 4802 / (w - 49))| := abs_sub _ _
      _ ≤ _ := by rw [abs_of_nonneg h3]; linarith
  calc _ ≤ _ := hb
    _ = _ := by field_simp

/-! ### Room 025: the discrete route (`r28_discrete.json`) -/

/-- The three absolute-tail rows sum to `B7+ = 7.70003432`, which is the JSON's `96250429/12500000`;
the signed tail `337289/500000` is `0.674578`; the numerator `13884009/500000` is `27.768018`. -/
theorem discrete_rows :
    (559163021 : ℚ) / 100000000 + 175450632 / 100000000 + 35389779 / 100000000
        = 96250429 / 12500000 ∧
      (337289 : ℚ) / 500000 = 674578 / 1000000 ∧ (13884009 : ℚ) / 500000 = 27768018 / 1000000 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- Discrete assembly: `C = C3+ + C5+ + (B7+ + S7)/2 = 41163763/3125000 = 13.17240416` and
`27.768018 / C = 347100225/164655052 > 2.1080447`. -/
theorem discrete_assembly :
    (6906942 : ℚ) / 1000000 + 2078156 / 1000000 + (1 / 2) * (96250429 / 12500000 + 337289 / 500000)
        = 41163763 / 3125000 ∧
      ((13884009 : ℚ) / 500000) / (41163763 / 3125000) = 347100225 / 164655052 ∧
      (21080447 : ℚ) / 10000000 < 347100225 / 164655052 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- Monotone form: any absolute tail `B <= 96250429/12500000` keeps the ratio above `2.108044`. -/
theorem discrete_gate (C3 C5 S7 B : ℚ) (h3 : C3 ≤ 6906942 / 1000000) (h5 : C5 ≤ 2078156 / 1000000)
    (hS : S7 ≤ 337289 / 500000) (hB : B ≤ 96250429 / 12500000)
    (hC : 0 < C3 + C5 + (B + S7) / 2) :
    (2108044 : ℚ) / 1000000 < ((13884009 : ℚ) / 500000) / (C3 + C5 + (B + S7) / 2) := by
  rw [lt_div_iff₀ hC]
  norm_num
  linarith

/-- The prime floor at `M = 2` in the JSON, `711604840000/12020815280179`, exceeds `0.05919`. -/
theorem discrete_prime_floor : (5919 : ℚ) / 100000 < 711604840000 / 12020815280179 := by
  norm_num

end Conf2Round28Island3
