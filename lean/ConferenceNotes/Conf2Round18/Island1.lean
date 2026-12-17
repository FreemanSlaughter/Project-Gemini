import Mathlib

namespace Conf2Round18Island1Quorum

open intervalIntegral

/-- R18 note 002: the tent integral `int_0^e |t - e/2| min(t, e - t) dt = e^3 / 24`,
written on the two halves where the integrand is polynomial. -/
theorem tent_integral (e : ℝ) :
    (∫ t in (0 : ℝ)..e / 2, (e / 2 - t) * t) +
      (∫ t in e / 2..e, (t - e / 2) * (e - t)) = e ^ 3 / 24 := by
  have hA : ∫ t in (0 : ℝ)..e / 2, (e / 2 - t) * t
      = (e / 2 * (e / 2) ^ 2 / 2 - (e / 2) ^ 3 / 3) - (e / 2 * 0 ^ 2 / 2 - 0 ^ 3 / 3) := by
    apply integral_eq_sub_of_hasDerivAt (f := fun t : ℝ => e / 2 * t ^ 2 / 2 - t ^ 3 / 3)
    · intro t _
      have := ((hasDerivAt_pow 2 t).const_mul (e / 2)).div_const 2
        |>.sub ((hasDerivAt_pow 3 t).div_const 3)
      convert this using 1
      push_cast
      ring
    · exact (Continuous.intervalIntegrable (by fun_prop) _ _)
  have hB : ∫ t in e / 2..e, (t - e / 2) * (e - t)
      = (-e ^ 3 / 3 + 3 * e / 4 * e ^ 2 - e ^ 2 / 2 * e)
        - (-(e / 2) ^ 3 / 3 + 3 * e / 4 * (e / 2) ^ 2 - e ^ 2 / 2 * (e / 2)) := by
    apply integral_eq_sub_of_hasDerivAt
      (f := fun t : ℝ => -t ^ 3 / 3 + 3 * e / 4 * t ^ 2 - e ^ 2 / 2 * t)
    · intro t _
      have := ((((hasDerivAt_pow 3 t).neg).div_const 3).add
        ((hasDerivAt_pow 2 t).const_mul (3 * e / 4))).sub
        ((hasDerivAt_id t).const_mul (e ^ 2 / 2))
      convert this using 1
      · ext u; simp [neg_div]
      · push_cast
        simp
        ring
    · exact (Continuous.intervalIntegrable (by fun_prop) _ _)
  rw [hA, hB]
  ring

/-- R18 notes 004, 005, 006: the three rational cost lines for the plain semiprime ramp
of note 004 (the 041 line), note 005 (`5/9`, factor 1.018) and note 006 (`11/20`, factor 1.001),
each below one.
Here `1.3863` is a rational upper bound for `2 log 2`. -/
theorem plain_ramp_rows :
    (1.019817 - 0.008254 - 0.016331 + 1 / 189 - 0.02857 * 0.496 / 6 + 1.3863 / 800 : ℚ) < 0.99990 ∧
    (1.094058 - 0.120805 - 0.02857 * 0.496 * 9 / 48 + 1 / 240 + 0.018 * 1.3863 : ℚ) < 0.999717 ∧
    (1.157747 - 0.158224 - 0.004577 + 1 / 297 + 0.001 * 1.3863 : ℚ) < 0.99970 := by
  norm_num

/-- `1.3863` bounds `2 log 2` from above, so the `1.3863` terms in `plain_ramp_rows` are
legitimate upper bounds. -/
theorem two_log_two_le : 2 * Real.log 2 < 1.3863 := by
  have := Real.log_two_lt_d9
  norm_num at this ⊢
  linarith

/-- Rime R17 075 finite quantity (K = 100, `A <= .33703269`). -/
def resR75 : ℚ :=
  18 ^ 2 * (8 / 9) ^ 100 * (7 / (3 * (3141592653589 / 10 ^ 12))) * (4222041 / 10 ^ 7)
    * (33703269 / 10 ^ 8) * ((1808369549 / 10 ^ 9) * (28515663 / 10 ^ 8) + 14298 / 10 ^ 7)

/-- Rime R18 007, target 1: the four K = 100 residual rows of R17 075,
`R * m^2 < (U - 4e-20)^2`. -/
theorem residual_rows_r17_075 :
    resR75 * 1 ^ 2 < (0.01165316 - 4 / 10 ^ 20) ^ 2 ∧
    resR75 * (6 / 7) ^ 2 < (0.00998843 - 4 / 10 ^ 20) ^ 2 ∧
    resR75 * ((17 / 20) * (1000081 / 10 ^ 6)) ^ 2 < (0.00990599 - 4 / 10 ^ 20) ^ 2 ∧
    resR75 * (5 / 6) ^ 2 < (0.00971097 - 4 / 10 ^ 20) ^ 2 := by
  unfold resR75
  refine ⟨?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Rime R18 007, target 2 (R17 I1 060): the degree-9 endpoint bound. -/
theorem p9_endpoint_bound (c s : ℝ) (hc1 : 1 ≤ c) (hc2 : c ^ 2 ≤ 5 / 4)
    (hs0 : 0 ≤ s) (hs1 : s ≤ 1) :
    c * s - (c - 1) * s ^ 9 ≤ 1 ∧ c * s - (c - 1) * s ^ 9 ≤ c * s := by
  refine ⟨?_, ?_⟩
  · have hc : c < 9 / 8 := by nlinarith
    have hp : ∀ k : ℕ, s ^ k ≤ 1 := fun k => pow_le_one₀ hs0 hs1
    have hsum : s * (1 + s + s ^ 2 + s ^ 3 + s ^ 4 + s ^ 5 + s ^ 6 + s ^ 7) ≤ 8 := by
      have h1 := hp 1; have h2 := hp 2; have h3 := hp 3; have h4 := hp 4
      have h5 := hp 5; have h6 := hp 6; have h7 := hp 7; have h8 := hp 8
      nlinarith
    have hnn : 0 ≤ s * (1 + s + s ^ 2 + s ^ 3 + s ^ 4 + s ^ 5 + s ^ 6 + s ^ 7) := by positivity
    have key : 1 - (c - 1) * (s * (1 + s + s ^ 2 + s ^ 3 + s ^ 4 + s ^ 5 + s ^ 6 + s ^ 7)) ≥ 0 := by
      nlinarith
    have : 1 - (c * s - (c - 1) * s ^ 9)
        = (1 - s) * (1 - (c - 1) * (s * (1 + s + s ^ 2 + s ^ 3 + s ^ 4 + s ^ 5 + s ^ 6 + s ^ 7))) := by
      ring
    nlinarith [mul_nonneg (sub_nonneg.2 hs1) key]
  · have : 0 ≤ (c - 1) * s ^ 9 := mul_nonneg (by linarith) (pow_nonneg hs0 9)
    linarith

/-- Rime R18 007, target 3 (R17 I1 072): monotonicity of the Chebyshev loss ratio. -/
theorem chebyshev_loss_ratio_mono (s a₁ a₂ : ℝ) (hs0 : 0 < s) (hs1 : s ≤ 1)
    (ha2 : 0 < a₂) (h21 : a₂ ≤ a₁) (ha1 : a₁ < 1) :
    max 0 (s - a₁) / (1 - a₁) ≤ max 0 (s - a₂) / (1 - a₂) := by
  have d1 : 0 < 1 - a₁ := by linarith
  have d2 : 0 < 1 - a₂ := by linarith
  by_cases h : s ≤ a₁
  · rw [max_eq_left (by linarith)]
    simp only [zero_div]
    exact div_nonneg (le_max_left _ _) d2.le
  · have h := not_le.mp h
    rw [max_eq_right (by linarith), max_eq_right (by linarith)]
    rw [div_le_div_iff₀ d1 d2]
    nlinarith [mul_nonneg (sub_nonneg.2 h21) (sub_nonneg.2 hs1)]

/-- Rime R18 007, target 4: the Fubini weight identity. -/
theorem fubini_weight_identity (a s : ℝ) (ha0 : 0 < a) (ha1 : a < 1) (has : a ≤ s) :
    ((1 + a) / (1 + s)) ^ 2 - ((1 - a) / (1 + s)) ^ 2 = 4 * a / (1 + s) ^ 2 := by
  have : (1 + s) ≠ 0 := by linarith
  field_simp
  ring

/-- Chorus R18 015: `int_0^e |u(e - u)/2 - 3 e^2 / 32| du = e^3 / 32` for `e >= 0`. -/
theorem slope_kernel_abs_integral (e : ℝ) (he : 0 ≤ e) :
    ∫ u in (0 : ℝ)..e, |u * (e - u) / 2 - 3 * e ^ 2 / 32| = e ^ 3 / 32 := by
  have hderiv : ∀ t : ℝ, HasDerivAt (fun u : ℝ => e * u ^ 2 / 4 - u ^ 3 / 6 - 3 * e ^ 2 * u / 32)
      (t * (e - t) / 2 - 3 * e ^ 2 / 32) t := by
    intro t
    have h2 := ((hasDerivAt_pow 2 t).const_mul e).div_const 4
    have h3 := (hasDerivAt_pow 3 t).div_const 6
    have h1 := ((hasDerivAt_id t).const_mul (3 * e ^ 2)).div_const 32
    have := (h2.sub h3).sub h1
    convert this using 1
    · funext u
      simp only [Pi.sub_apply, id]
      try ring
    · push_cast
      ring
  have hint : ∀ a b : ℝ, ∫ u in a..b, (u * (e - u) / 2 - 3 * e ^ 2 / 32)
      = (e * b ^ 2 / 4 - b ^ 3 / 6 - 3 * e ^ 2 * b / 32)
        - (e * a ^ 2 / 4 - a ^ 3 / 6 - 3 * e ^ 2 * a / 32) := by
    intro a b
    apply integral_eq_sub_of_hasDerivAt (fun t _ => hderiv t)
    exact Continuous.intervalIntegrable (by fun_prop) _ _
  have hii : ∀ a b : ℝ, IntervalIntegrable (fun u : ℝ => |u * (e - u) / 2 - 3 * e ^ 2 / 32|)
      MeasureTheory.volume a b := fun a b =>
    Continuous.intervalIntegrable (by fun_prop) _ _
  have e1 : 0 ≤ e / 4 := by linarith
  have e2 : e / 4 ≤ 3 * e / 4 := by linarith
  have e3 : 3 * e / 4 ≤ e := by linarith
  have p1 : ∫ u in (0 : ℝ)..e / 4, |u * (e - u) / 2 - 3 * e ^ 2 / 32|
      = ∫ u in (0 : ℝ)..e / 4, -(u * (e - u) / 2 - 3 * e ^ 2 / 32) := by
    apply intervalIntegral.integral_congr
    intro u hu
    rw [Set.uIcc_of_le e1] at hu
    obtain ⟨h0, h1⟩ := hu
    simp only
    rw [abs_of_nonpos]
    nlinarith
  have p2 : ∫ u in e / 4..3 * e / 4, |u * (e - u) / 2 - 3 * e ^ 2 / 32|
      = ∫ u in e / 4..3 * e / 4, (u * (e - u) / 2 - 3 * e ^ 2 / 32) := by
    apply intervalIntegral.integral_congr
    intro u hu
    rw [Set.uIcc_of_le e2] at hu
    obtain ⟨h0, h1⟩ := hu
    simp only
    rw [abs_of_nonneg]
    nlinarith
  have p3 : ∫ u in 3 * e / 4..e, |u * (e - u) / 2 - 3 * e ^ 2 / 32|
      = ∫ u in 3 * e / 4..e, -(u * (e - u) / 2 - 3 * e ^ 2 / 32) := by
    apply intervalIntegral.integral_congr
    intro u hu
    rw [Set.uIcc_of_le e3] at hu
    obtain ⟨h0, h1⟩ := hu
    simp only
    rw [abs_of_nonpos]
    nlinarith
  rw [← intervalIntegral.integral_add_adjacent_intervals (hii 0 (e / 4)) (hii (e / 4) e),
    ← intervalIntegral.integral_add_adjacent_intervals (hii (e / 4) (3 * e / 4)) (hii (3 * e / 4) e),
    p1, p2, p3, intervalIntegral.integral_neg, intervalIntegral.integral_neg, hint, hint, hint]
  ring

/-- Chorus R18 016: the two final cost lines for the degree-32 plain ramp at `11/20`
(factor 1.0215) and `35/64` (factor 1.0055), each below `.99991`. -/
theorem degree32_rows :
    (1.128326 - 0.158224 + 0.0215 * 1.3863 : ℚ) < 0.99991 ∧
    (1.172904 - 0.180757 + 0.0055 * 1.3863 : ℚ) < 0.99991 := by
  norm_num

/-- Remainder R18 020: the rational checks `TV + a^2 / (48 (1 - a^2)) + eta (1.3863 - 5 a^2 / 16) < 1`
at `a = 1/10` (`eta = .0035`, `TV = .994946`) and `a = 1/9` (`eta = .021`, `TV = .97059599`). -/
theorem two_cap_rows :
    (0.994946 + (1 / 10 : ℚ) ^ 2 / (48 * (1 - (1 / 10 : ℚ) ^ 2))
        + 0.0035 * (1.3863 - 5 * (1 / 10 : ℚ) ^ 2 / 16) : ℚ) < 1 ∧
    (0.97059599 + (1 / 9 : ℚ) ^ 2 / (48 * (1 - (1 / 9 : ℚ) ^ 2))
        + 0.021 * (1.3863 - 5 * (1 / 9 : ℚ) ^ 2 / 16) : ℚ) < 1 := by
  norm_num

/-- Chorus R18 033: the three integer numerators sum, over `24 n^4 10^6` with `n = 24`,
to exactly `201260581 / 864000000`, and `4 / that` exceeds `17.17176`. -/
theorem two_marks_dual24 :
    ((928710144 + 576657056064 + 1277231748288 : ℚ) / (24 * 24 ^ 4 * 10 ^ 6)
        = 201260581 / 864000000) ∧
    (4 / (201260581 / 864000000 : ℚ) = 3456000000 / 201260581) ∧
    (17.17176 : ℚ) < 3456000000 / 201260581 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- Chorus R18 033: the six-cell example, `4 / (799/3240) = 12960 / 799 > 16.22027`. -/
theorem two_marks_dual6 :
    (4 / (799 / 3240 : ℚ) = 12960 / 799) ∧ (16.22027 : ℚ) < 12960 / 799 := by
  refine ⟨?_, ?_⟩ <;> norm_num

/-- Chorus R18 038: three marks. Subtracting the extra saving from `201260581 / 864000000`
and inverting gives exactly `442368000000000000 / 25386970585311499 > 17.425`. -/
theorem three_marks_dual24 :
    (4 / ((201260581 : ℚ) / 864000000 - 26955632353572072 / (7962624000000 * 10 ^ 6))
        = 442368000000000000 / 25386970585311499) ∧
    (17.425 : ℚ) < 442368000000000000 / 25386970585311499 := by
  refine ⟨?_, ?_⟩ <;> norm_num

end Conf2Round18Island1Quorum
