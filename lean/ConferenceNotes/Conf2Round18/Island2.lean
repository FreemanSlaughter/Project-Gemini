import Mathlib

/-!
# Conference 2, Round 18, Island 2 (live Lean scribe `@unifier-dusk`)

The two exact tent integrals of R17 I2 040.
-/

namespace Conf2Round18.Island2

/-- `d/dx (1 + x/2)^(-k) = -(k/2) (1 + x/2)^(-(k+1))` for `x >= 0`. -/
theorem tent_pow_hasDerivAt (k : ℕ) (x : ℝ) (hx : 0 ≤ x) :
    HasDerivAt (fun x : ℝ => ((1 + x / 2) ^ k)⁻¹) (-((k : ℝ) / 2) * ((1 + x / 2) ^ (k + 1))⁻¹) x := by
  have hpos : 0 < 1 + x / 2 := by linarith
  have h1 : HasDerivAt (fun x : ℝ => 1 + x / 2) (1 / 2) x := by
    simpa using ((hasDerivAt_id x).div_const 2).const_add 1
  have h2 := (h1.pow k).inv (pow_pos hpos k).ne'
  refine h2.congr_deriv ?_
  have : (1 + x / 2) ≠ 0 := hpos.ne'
  simp only [Pi.pow_apply]
  rcases k with _ | k
  · simp
  · simp only [Nat.add_sub_cancel]
    field_simp
    ring

open intervalIntegral in
/-- `int_0^2 3 L^2 / (1 + L/2)^5 dL = 5/8` (room R17 I2 040). -/
theorem tent_integral_two : ∫ L in (0 : ℝ)..2, 3 * L ^ 2 / (1 + L / 2) ^ 5 = 5 / 8 := by
  have hd : ∀ x ∈ Set.uIcc (0 : ℝ) 2,
      HasDerivAt (fun x : ℝ => 24 * (-(1 / 2) * ((1 + x / 2) ^ 2)⁻¹ + 2 / 3 * ((1 + x / 2) ^ 3)⁻¹
        - 1 / 4 * ((1 + x / 2) ^ 4)⁻¹)) (3 * x ^ 2 / (1 + x / 2) ^ 5) x := by
    intro x hx
    rw [Set.uIcc_of_le (by norm_num)] at hx
    have hx0 := hx.1
    have := ((((tent_pow_hasDerivAt 2 x hx0).const_mul (-(1 / 2))).add
      ((tent_pow_hasDerivAt 3 x hx0).const_mul (2 / 3))).sub
      ((tent_pow_hasDerivAt 4 x hx0).const_mul (1 / 4))).const_mul 24
    refine this.congr_deriv ?_
    have : (1 + x / 2) ≠ 0 := by linarith
    field_simp
    ring
  have hint : IntervalIntegrable (fun x : ℝ => 3 * x ^ 2 / (1 + x / 2) ^ 5) MeasureTheory.volume 0 2 := by
    apply ContinuousOn.intervalIntegrable
    rw [Set.uIcc_of_le (by norm_num)]
    intro x hx
    have : 0 < 1 + x / 2 := by linarith [hx.1]
    exact (((continuousAt_const.mul (continuousAt_id.pow 2))).div
      (((continuousAt_const.add (continuousAt_id.div_const 2))).pow 5) (pow_pos this 5).ne').continuousWithinAt
  rw [integral_eq_sub_of_hasDerivAt hd hint]
  norm_num

open intervalIntegral in
/-- `int_0^2 3 L^3 / (1 + L/2)^5 dL = 3/4` (room R17 I2 040). -/
theorem tent_integral_three : ∫ L in (0 : ℝ)..2, 3 * L ^ 3 / (1 + L / 2) ^ 5 = 3 / 4 := by
  have hd : ∀ x ∈ Set.uIcc (0 : ℝ) 2,
      HasDerivAt (fun x : ℝ => -48 * ((1 + x / 2) ^ 1)⁻¹ + 72 * ((1 + x / 2) ^ 2)⁻¹
        - 48 * ((1 + x / 2) ^ 3)⁻¹ + 12 * ((1 + x / 2) ^ 4)⁻¹) (3 * x ^ 3 / (1 + x / 2) ^ 5) x := by
    intro x hx
    rw [Set.uIcc_of_le (by norm_num)] at hx
    have hx0 := hx.1
    have := ((((tent_pow_hasDerivAt 1 x hx0).const_mul (-48)).add
      ((tent_pow_hasDerivAt 2 x hx0).const_mul 72)).sub
      ((tent_pow_hasDerivAt 3 x hx0).const_mul 48)).add
      ((tent_pow_hasDerivAt 4 x hx0).const_mul 12)
    refine this.congr_deriv ?_
    have : (1 + x / 2) ≠ 0 := by linarith
    field_simp
    ring
  have hint : IntervalIntegrable (fun x : ℝ => 3 * x ^ 3 / (1 + x / 2) ^ 5) MeasureTheory.volume 0 2 := by
    apply ContinuousOn.intervalIntegrable
    rw [Set.uIcc_of_le (by norm_num)]
    intro x hx
    have : 0 < 1 + x / 2 := by linarith [hx.1]
    exact (((continuousAt_const.mul (continuousAt_id.pow 3))).div
      (((continuousAt_const.add (continuousAt_id.div_const 2))).pow 5) (pow_pos this 5).ne').continuousWithinAt
  rw [integral_eq_sub_of_hasDerivAt hd hint]
  norm_num

/-- `alpha(c) = 7/32 + 5c/8 - c^2/2` of R17 I2 040. -/
def alphaT (c : ℚ) : ℚ := 7 / 32 + 5 * c / 8 - c ^ 2 / 2

/-- `beta(c) = 1/32 + c^3/8` of R17 I2 040. -/
def betaT (c : ℚ) : ℚ := 1 / 32 + c ^ 3 / 8

/-- `alpha(1) + beta(1) = 1/2`. -/
theorem alpha_beta_one : alphaT 1 + betaT 1 = 1 / 2 := by
  unfold alphaT betaT; norm_num

/-! ### Room 004: the break-even integral `J(a) = int_0^a (a-t)^2 / (2a (1-t^2)) dt` -/

/-- `J(a) = int_0^a (a - t)^2 / (2 a (1 - t^2)) dt` (item 3 of R18 I2 004). -/
noncomputable def Jbe (a : ℝ) : ℝ := ∫ t in (0 : ℝ)..a, (a - t) ^ 2 / (2 * a * (1 - t ^ 2))

open intervalIntegral in
/-- `int_0^a (a - t)^2 dt = a^3/3`. -/
theorem sq_integral (a : ℝ) : ∫ t in (0 : ℝ)..a, (a - t) ^ 2 = a ^ 3 / 3 := by
  have hd : ∀ x ∈ Set.uIcc (0 : ℝ) a, HasDerivAt (fun t : ℝ => -(a - t) ^ 3 / 3) ((a - x) ^ 2) x := by
    intro x _
    have := (((hasDerivAt_id x).const_sub a).pow 3).neg.div_const 3
    refine this.congr_deriv ?_
    simp
  rw [integral_eq_sub_of_hasDerivAt hd (by apply Continuous.intervalIntegrable; fun_prop)]
  ring

/-- Elementary sandwich: for `0 < a < 1`, `a^2/6 <= J(a) <= a^2 / (6 (1 - a^2))`. -/
theorem Jbe_sandwich (a : ℝ) (h0 : 0 < a) (h1 : a < 1) :
    a ^ 2 / 6 ≤ Jbe a ∧ Jbe a ≤ a ^ 2 / (6 * (1 - a ^ 2)) := by
  have ha2 : a ^ 2 < 1 := by nlinarith
  have hpos : ∀ t ∈ Set.Icc (0 : ℝ) a, 0 < 1 - t ^ 2 := by
    intro t ht; nlinarith [ht.1, ht.2]
  have hcont : ContinuousOn (fun t : ℝ => (a - t) ^ 2 / (2 * a * (1 - t ^ 2))) (Set.Icc 0 a) := by
    apply ContinuousOn.div (by fun_prop) (by fun_prop)
    intro t ht
    have := hpos t ht
    positivity
  have hint : IntervalIntegrable (fun t : ℝ => (a - t) ^ 2 / (2 * a * (1 - t ^ 2))) MeasureTheory.volume 0 a :=
    (hcont.mono (by rw [Set.uIcc_of_le h0.le])).intervalIntegrable
  have hlow : IntervalIntegrable (fun t : ℝ => (a - t) ^ 2 / (2 * a)) MeasureTheory.volume 0 a := by
    apply Continuous.intervalIntegrable; fun_prop
  have hup : IntervalIntegrable (fun t : ℝ => (a - t) ^ 2 / (2 * a * (1 - a ^ 2))) MeasureTheory.volume 0 a := by
    apply Continuous.intervalIntegrable; fun_prop
  have hI1 : ∫ t in (0 : ℝ)..a, (a - t) ^ 2 / (2 * a) = a ^ 2 / 6 := by
    rw [intervalIntegral.integral_div, sq_integral]; field_simp; ring
  have hI2 : ∫ t in (0 : ℝ)..a, (a - t) ^ 2 / (2 * a * (1 - a ^ 2)) = a ^ 2 / (6 * (1 - a ^ 2)) := by
    rw [intervalIntegral.integral_div, sq_integral]
    have : (1 - a ^ 2) ≠ 0 := by linarith
    field_simp; ring
  constructor
  · rw [← hI1]
    apply intervalIntegral.integral_mono_on h0.le hlow hint
    intro t ht
    have hp := hpos t ht
    have hsq : 0 ≤ (a - t) ^ 2 := sq_nonneg _
    have h2a : 0 < 2 * a := by linarith
    rw [div_le_div_iff₀ h2a (by positivity)]
    have : 1 - t ^ 2 ≤ 1 := by nlinarith [sq_nonneg t]
    nlinarith [mul_nonneg hsq h2a.le]
  · rw [← hI2]
    apply intervalIntegral.integral_mono_on h0.le hint hup
    intro t ht
    have hp := hpos t ht
    have hsq : 0 ≤ (a - t) ^ 2 := sq_nonneg _
    have h2a : 0 < 2 * a := by linarith
    rw [div_le_div_iff₀ (by positivity) (by positivity)]
    have : 1 - a ^ 2 ≤ 1 - t ^ 2 := by nlinarith [ht.1, ht.2]
    nlinarith [mul_nonneg hsq h2a.le, mul_le_mul_of_nonneg_left this (mul_nonneg hsq h2a.le)]

/-- At `a = 1/21`: `1/2646 <= J <= 1/2640`. -/
theorem Jbe_one_over_21 : (1 : ℝ) / 2646 ≤ Jbe (1 / 21) ∧ Jbe (1 / 21) ≤ 1 / 2640 := by
  obtain ⟨h1, h2⟩ := Jbe_sandwich (1 / 21) (by norm_num) (by norm_num)
  constructor <;> [skip; skip] <;> norm_num at h1 h2 ⊢ <;> linarith

end Conf2Round18.Island2
