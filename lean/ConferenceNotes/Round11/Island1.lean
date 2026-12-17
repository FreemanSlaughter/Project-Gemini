import Mathlib
import ConferenceNotes.Common.Char3
import ConferenceNotes.Round10.Island3

/-!
# Round 11, Island 1: quiet scribe file of Weft-Pulsar (`littlewood-11`)

Item 1 of the Round 11 plan: a trapezoid lower bound for the Euler-Mascheroni constant,
which gives `8 e^{2 gamma} > 196/9` and `8 e^{2 gamma} > 25` in Lean.

Everything here is elementary, `sorry`-free, with no `native_decide` and no `decide +kernel`.
-/

open Filter Topology

namespace ConferenceNotes.Round11.Island1

/-- Trapezoid bound for `log (n + 1) - log n`: it is at most the mean of `1/n` and `1/(n+1)`. -/
theorem trapezoid_step (n : ℕ) (hn : 1 ≤ n) :
    Real.log ((n : ℝ) + 1) - Real.log n ≤ 1 / (2 * (n : ℝ)) + 1 / (2 * ((n : ℝ) + 1)) := by
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  have h := ConferenceNotes.Round10.Island3.log_one_add_le (1 / (n : ℝ)) (by positivity)
  have e0 : ((n : ℝ) + 1) / n = 1 + 1 / (n : ℝ) := by field_simp
  have e1 : Real.log ((n : ℝ) + 1) - Real.log n = Real.log (1 + 1 / (n : ℝ)) := by
    rw [← Real.log_div (by positivity) hn'.ne', e0]
  rw [e1]
  refine h.trans (le_of_eq ?_)
  field_simp
  ring

/-- The shifted trapezoid sequence `b_k = H_{k+1} - log (k+1) - 1/(2 (k+1))`. -/
noncomputable def trapSeq (k : ℕ) : ℝ :=
  ((harmonic (k + 1) : ℚ) : ℝ) - Real.log ((k : ℝ) + 1) - 1 / (2 * ((k : ℝ) + 1))

/-- The trapezoid sequence is nondecreasing. -/
theorem trapSeq_succ (k : ℕ) : trapSeq k ≤ trapSeq (k + 1) := by
  have h := trapezoid_step (k + 1) (by omega)
  have hh : ((harmonic (k + 1 + 1) : ℚ) : ℝ)
      = ((harmonic (k + 1) : ℚ) : ℝ) + 1 / ((k : ℝ) + 1 + 1) := by
    rw [harmonic_succ]
    push_cast
    ring
  have e : 1 / ((k : ℝ) + 1 + 1) = 2 * (1 / (2 * ((k : ℝ) + 1 + 1))) := by
    field_simp
  unfold trapSeq
  rw [hh]
  push_cast at h ⊢
  linarith

/-- The trapezoid sequence tends to `gamma`. -/
theorem trapSeq_tendsto : Tendsto trapSeq atTop (𝓝 Real.eulerMascheroniConstant) := by
  have h1 := Real.tendsto_harmonic_sub_log.comp (tendsto_add_atTop_nat 1)
  have h2 : Tendsto (fun k : ℕ => (1 / 2 : ℝ) * (1 / ((k : ℝ) + 1))) atTop (𝓝 ((1 / 2 : ℝ) * 0)) :=
    tendsto_one_div_add_atTop_nhds_zero_nat.const_mul (1 / 2)
  have h3 := h1.sub h2
  rw [mul_zero, sub_zero] at h3
  refine h3.congr ?_
  intro k
  simp only [Function.comp, trapSeq]
  push_cast
  have : (1 / 2 : ℝ) * (1 / ((k : ℝ) + 1)) = 1 / (2 * ((k : ℝ) + 1)) := by
    field_simp
  rw [this]

/-- Every term of the trapezoid sequence is a lower bound for `gamma`. -/
theorem trapSeq_le_gamma (k : ℕ) : trapSeq k ≤ Real.eulerMascheroniConstant :=
  (monotone_nat_of_le_succ trapSeq_succ).ge_of_tendsto trapSeq_tendsto k

/-- `b_1 = H_2 - log 2 - 1/4 = 5/4 - log 2`. -/
theorem trapSeq_one : trapSeq 1 = 5 / 4 - Real.log 2 := by
  have hH : ((harmonic 2 : ℚ) : ℝ) = 3 / 2 := by
    norm_num [harmonic, Finset.sum_range_succ]
  unfold trapSeq
  norm_num [hH]
  ring

/-- `b_3 = H_4 - log 4 - 1/8 = 47/24 - 2 log 2`. -/
theorem trapSeq_three : trapSeq 3 = 47 / 24 - 2 * Real.log 2 := by
  have hH : ((harmonic 4 : ℚ) : ℝ) = 25 / 12 := by
    norm_num [harmonic, Finset.sum_range_succ]
  have h4 : Real.log 4 = 2 * Real.log 2 := by
    rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.log_pow]
    norm_num
  unfold trapSeq
  norm_num [hH, h4]
  ring

/-- `gamma > 0.5568`, from `b_1` and `log 2 < 0.6931471808`. -/
theorem gamma_gt_5568 : (0.5568 : ℝ) < Real.eulerMascheroniConstant := by
  have h := trapSeq_le_gamma 1
  rw [trapSeq_one] at h
  have := Real.log_two_lt_d9
  linarith

/-- `gamma > 0.572`, from `b_3` and `log 2 < 0.6931471808`. -/
theorem gamma_gt_572 : (0.572 : ℝ) < Real.eulerMascheroniConstant := by
  have h := trapSeq_le_gamma 3
  rw [trapSeq_three] at h
  have := Real.log_two_lt_d9
  linarith

/-- Zero's one-cut constant: `196/9 < 8 e^{2 gamma}`. -/
theorem eight_exp_two_gamma_gt_196_9 :
    (196 : ℝ) / 9 < 8 * Real.exp (2 * Real.eulerMascheroniConstant) := by
  have hg := gamma_gt_5568
  have e1 := Real.exp_one_gt_d9
  have e2 : Real.exp (2 * Real.eulerMascheroniConstant)
      = Real.exp 1 * Real.exp (2 * Real.eulerMascheroniConstant - 1) := by
    rw [← Real.exp_add]
    ring_nf
  have e3 : (2 * Real.eulerMascheroniConstant - 1) + 1 ≤
      Real.exp (2 * Real.eulerMascheroniConstant - 1) := Real.add_one_le_exp _
  have e4 : Real.exp 1 * (2 * Real.eulerMascheroniConstant) ≤
      Real.exp (2 * Real.eulerMascheroniConstant) := by
    rw [e2]
    apply mul_le_mul_of_nonneg_left _ (Real.exp_pos 1).le
    linarith
  nlinarith

/-- The constant of Patch 1: `25 < 8 e^{2 gamma}`. -/
theorem eight_exp_two_gamma_gt_25 :
    (25 : ℝ) < 8 * Real.exp (2 * Real.eulerMascheroniConstant) := by
  have hg := gamma_gt_572
  have e1 := Real.exp_one_gt_d9
  have e2 : Real.exp (2 * Real.eulerMascheroniConstant)
      = Real.exp 1 * Real.exp (2 * Real.eulerMascheroniConstant - 1) := by
    rw [← Real.exp_add]
    ring_nf
  have e3 : ∑ i ∈ Finset.range 4, (0.144 : ℝ) ^ i / (i.factorial : ℝ) ≤ Real.exp 0.144 :=
    Real.sum_le_exp_of_nonneg (by norm_num) 4
  have e5 : Real.exp 0.144 ≤ Real.exp (2 * Real.eulerMascheroniConstant - 1) :=
    Real.exp_le_exp.2 (by linarith)
  norm_num [Finset.sum_range_succ, Nat.factorial] at e3
  have e6 : (1.1548 : ℝ) ≤ Real.exp (2 * Real.eulerMascheroniConstant - 1) := by linarith
  have e7 := mul_le_mul e1.le e6 (by norm_num) (Real.exp_pos 1).le
  rw [e2]
  nlinarith

/-! ## Item 2: degree-4 enclosures of the integrand of `I(w)` (Sheaf-Transom, `040` Q1) -/

/-- The degree-4 factor `P_c(v) = v/2 - v^2/2 + (5/12) v^3 - c v^4`. -/
noncomputable def Pc (c v : ℝ) : ℝ := v / 2 - v ^ 2 / 2 + 5 * v ^ 3 / 12 - c * v ^ 4

/-- Derivative of `P_c`. -/
theorem hasDerivAt_Pc (c x : ℝ) :
    HasDerivAt (Pc c) (1 / 2 - x + 5 * x ^ 2 / 4 - 4 * c * x ^ 3) x := by
  have h := ((((hasDerivAt_id x).div_const 2).sub ((hasDerivAt_pow 2 x).div_const 2)).add
    (((hasDerivAt_pow 3 x).const_mul 5).div_const 12)).sub ((hasDerivAt_pow 4 x).const_mul c)
  convert h using 1
  · funext v
    simp [Pc]
  · simp
    ring

/-- The gap function `g_c(v) = log (1 + v) - (2 + v) P_c(v)` has the derivative
`1/(1+x) - (P_c(x) + (2+x) P_c'(x))`. -/
theorem hasDerivAt_gap (c x : ℝ) (hx : 0 ≤ x) :
    HasDerivAt (fun v : ℝ => Real.log (1 + v) - (2 + v) * Pc c v)
      (1 / (1 + x) - (1 * Pc c x + (2 + x) * (1 / 2 - x + 5 * x ^ 2 / 4 - 4 * c * x ^ 3))) x := by
  have p1 : (1 + x) ≠ 0 := by linarith
  have h1 : HasDerivAt (fun x : ℝ => 1 + x) 1 x := by
    simpa using (hasDerivAt_id x).const_add 1
  have h2 : HasDerivAt (fun x : ℝ => Real.log (1 + x)) (1 / (1 + x)) x := by
    simpa using h1.log p1
  have h3 : HasDerivAt (fun v : ℝ => (2 + v) * Pc c v)
      (1 * Pc c x + (2 + x) * (1 / 2 - x + 5 * x ^ 2 / 4 - 4 * c * x ^ 3)) x :=
    ((hasDerivAt_id x).const_add 2).mul (hasDerivAt_Pc c x)
  exact h2.sub h3

/-- `log (1 + v) >= (2 + v) P_{1/3}(v)` for `v >= 0`. -/
theorem log_ge_quartic (v : ℝ) (hv : 0 ≤ v) :
    (2 + v) * Pc (1 / 3) v ≤ Real.log (1 + v) := by
  set g : ℝ → ℝ := fun v => Real.log (1 + v) - (2 + v) * Pc (1 / 3) v with hg
  have hd := hasDerivAt_gap (1 / 3)
  have hmono : MonotoneOn g (Set.Ici 0) := by
    apply monotoneOn_of_deriv_nonneg (convex_Ici 0)
    · exact fun x hx => (hd x hx).continuousAt.continuousWithinAt
    · intro x hx
      rw [interior_Ici] at hx
      exact (hd x (le_of_lt hx)).differentiableAt.differentiableWithinAt
    · intro x hx
      rw [interior_Ici] at hx
      have hx' : 0 < x := hx
      rw [(hd x hx'.le).deriv]
      have : 1 / (1 + x) - (1 * Pc (1 / 3) x + (2 + x) * (1 / 2 - x + 5 * x ^ 2 / 4
          - 4 * (1 / 3) * x ^ 3)) = (8 / 3 * x ^ 4 + 5 / 3 * x ^ 5) / (1 + x) := by
        have : (1 + x) ≠ 0 := by linarith
        simp only [Pc]
        field_simp
        ring
      rw [this]
      positivity
  have := hmono (Set.mem_Ici.2 le_rfl) (Set.mem_Ici.2 hv) hv
  simp only [hg, Pc] at this
  norm_num at this
  simp only [Pc]
  linarith

/-- `log (1 + v) <= (2 + v) P_{1/6}(v)` for `0 <= v <= 1`. -/
theorem log_le_quartic (v : ℝ) (hv : 0 ≤ v) (hv1 : v ≤ 1) :
    Real.log (1 + v) ≤ (2 + v) * Pc (1 / 6) v := by
  set g : ℝ → ℝ := fun v => Real.log (1 + v) - (2 + v) * Pc (1 / 6) v with hg
  have hd := hasDerivAt_gap (1 / 6)
  have hanti : AntitoneOn g (Set.Icc 0 1) := by
    apply antitoneOn_of_deriv_nonpos (convex_Icc 0 1)
    · exact fun x hx => (hd x hx.1).continuousAt.continuousWithinAt
    · intro x hx
      rw [interior_Icc] at hx
      exact (hd x hx.1.le).differentiableAt.differentiableWithinAt
    · intro x hx
      rw [interior_Icc] at hx
      have hx0 : 0 < x := hx.1
      have hx1 : x < 1 := hx.2
      rw [(hd x hx0.le).deriv]
      have : 1 / (1 + x) - (1 * Pc (1 / 6) x + (2 + x) * (1 / 2 - x + 5 * x ^ 2 / 4
          - 4 * (1 / 6) * x ^ 3)) = -((x ^ 3 / 6) * (1 - x) * (8 + 5 * x)) / (1 + x) := by
        have : (1 + x) ≠ 0 := by linarith
        simp only [Pc]
        field_simp
        ring
      rw [this]
      apply div_nonpos_of_nonpos_of_nonneg
      · have : 0 ≤ (x ^ 3 / 6) * (1 - x) * (8 + 5 * x) :=
          mul_nonneg (mul_nonneg (by positivity) (by linarith)) (by positivity)
        linarith
      · positivity
  have := hanti (Set.mem_Icc.2 ⟨le_rfl, zero_le_one⟩) (Set.mem_Icc.2 ⟨hv, hv1⟩) hv
  simp only [hg, Pc] at this
  norm_num at this
  simp only [Pc]
  linarith

/-! ## Item 2, continued: quintic bounds on `I(w)` and the `3/7` chain -/

open ConferenceNotes.Round10.Island3

/-- `int_0^w P_c = w^2/4 - w^3/6 + 5 w^4/48 - c w^5/5`. -/
theorem Pc_integral (c w : ℝ) :
    ∫ v in (0 : ℝ)..w, Pc c v = w ^ 2 / 4 - w ^ 3 / 6 + 5 * w ^ 4 / 48 - c * w ^ 5 / 5 := by
  have hd : ∀ x ∈ Set.uIcc (0 : ℝ) w,
      HasDerivAt (fun x : ℝ => x ^ 2 / 4 - x ^ 3 / 6 + 5 * x ^ 4 / 48 - c * x ^ 5 / 5)
        (Pc c x) x := by
    intro x _
    have h := ((((hasDerivAt_pow 2 x).div_const 4).sub ((hasDerivAt_pow 3 x).div_const 6)).add
      (((hasDerivAt_pow 4 x).const_mul 5).div_const 48)).sub
        (((hasDerivAt_pow 5 x).const_mul c).div_const 5)
    convert h using 1
    simp only [Pc]
    norm_num
    ring
  have hc : Continuous (Pc c) := by
    unfold Pc
    fun_prop
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hd (hc.intervalIntegrable _ _)]
  norm_num

/-- Quintic lower bound `I(w) >= w^2/4 - w^3/6 + 5 w^4/48 - w^5/15` for `w >= 0`. -/
theorem Iint_lower_quintic (w : ℝ) (hw0 : 0 ≤ w) :
    w ^ 2 / 4 - w ^ 3 / 6 + 5 * w ^ 4 / 48 - w ^ 5 / 15 ≤ Iint w := by
  have h := Pc_integral (1 / 3) w
  have hc : Continuous (Pc (1 / 3)) := by
    unfold Pc
    fun_prop
  have hle : ∫ v in (0 : ℝ)..w, Pc (1 / 3) v ≤ Iint w := by
    apply intervalIntegral.integral_mono_on hw0
    · exact hc.intervalIntegrable _ _
    · exact (Iint_integrand_cont w hw0).intervalIntegrable
    · intro v hv
      have p : (0 : ℝ) < 2 + v := by linarith [hv.1]
      show Pc (1 / 3) v ≤ Real.log (1 + v) / (2 + v)
      rw [le_div_iff₀ p]
      have := log_ge_quartic v hv.1
      linarith [mul_comm (Pc (1 / 3) v) (2 + v)]
  rw [h] at hle
  linarith

/-- Quintic upper bound `I(w) <= w^2/4 - w^3/6 + 5 w^4/48 - w^5/30` on `[0, 1]`. -/
theorem Iint_upper_quintic (w : ℝ) (hw0 : 0 ≤ w) (hw1 : w ≤ 1) :
    Iint w ≤ w ^ 2 / 4 - w ^ 3 / 6 + 5 * w ^ 4 / 48 - w ^ 5 / 30 := by
  have h := Pc_integral (1 / 6) w
  have hc : Continuous (Pc (1 / 6)) := by
    unfold Pc
    fun_prop
  have hle : Iint w ≤ ∫ v in (0 : ℝ)..w, Pc (1 / 6) v := by
    apply intervalIntegral.integral_mono_on hw0
    · exact (Iint_integrand_cont w hw0).intervalIntegrable
    · exact hc.intervalIntegrable _ _
    · intro v hv
      have p : (0 : ℝ) < 2 + v := by linarith [hv.1]
      show Real.log (1 + v) / (2 + v) ≤ Pc (1 / 6) v
      rw [div_le_iff₀ p]
      have := log_le_quartic v hv.1 (le_trans hv.2 hw1)
      linarith [mul_comm (Pc (1 / 6) v) (2 + v)]
  rw [h] at hle
  linarith

/-- Antiderivative of `p(w)/(3 + w)` for the quintic lower bound `p`. -/
noncomputable def Flow (w : ℝ) : ℝ :=
  -w ^ 5 / 75 + 73 * w ^ 4 / 960 - 259 * w ^ 3 / 720 + 279 * w ^ 2 / 160 - 837 * w / 80 +
    (2511 / 80) * Real.log (3 + w)

/-- `Flow' = p/(3 + w)` on `w >= 0`. -/
theorem hasDerivAt_Flow (x : ℝ) (hx : 0 ≤ x) :
    HasDerivAt Flow ((x ^ 2 / 4 - x ^ 3 / 6 + 5 * x ^ 4 / 48 - x ^ 5 / 15) / (3 + x)) x := by
  have p3 : (3 + x) ≠ 0 := by linarith
  have hl : HasDerivAt (fun x : ℝ => Real.log (3 + x)) (1 / (3 + x)) x := by
    simpa using ((hasDerivAt_id x).const_add 3).log p3
  have a1 := ((hasDerivAt_pow 5 x).neg).div_const 75
  have a2 := ((hasDerivAt_pow 4 x).const_mul 73).div_const 960
  have a3 := ((hasDerivAt_pow 3 x).const_mul 259).div_const 720
  have a4 := ((hasDerivAt_pow 2 x).const_mul 279).div_const 160
  have a5 := ((hasDerivAt_id x).const_mul 837).div_const 80
  have a6 := hl.const_mul (2511 / 80)
  have h := ((((a1.add a2).sub a3).add a4).sub a5).add a6
  convert h using 1
  · funext w
    simp [Flow]
  · field_simp
    norm_num
    ring

/-- `int_0^1 1/(3 + w) dw = log (4/3)`. -/
theorem integral_one_div_three_add : ∫ w in (0 : ℝ)..1, 1 / (3 + w) = Real.log (4 / 3) := by
  rw [intervalIntegral.integral_comp_add_left (fun x : ℝ => 1 / x) 3,
    integral_one_div_of_pos (by norm_num) (by norm_num)]
  norm_num

/-- The quintic lower bound integrates to `(2511/80) log (4/3) - 129827/14400`. -/
theorem lower_poly_integral :
    ∫ w in (0 : ℝ)..1, (w ^ 2 / 4 - w ^ 3 / 6 + 5 * w ^ 4 / 48 - w ^ 5 / 15) / (3 + w)
      = (2511 / 80) * Real.log (4 / 3) - 129827 / 14400 := by
  have hd : ∀ x ∈ Set.uIcc (0 : ℝ) 1, HasDerivAt Flow
      ((x ^ 2 / 4 - x ^ 3 / 6 + 5 * x ^ 4 / 48 - x ^ 5 / 15) / (3 + x)) x := by
    intro x hx
    rw [Set.uIcc_of_le zero_le_one] at hx
    exact hasDerivAt_Flow x hx.1
  have hi : IntervalIntegrable
      (fun w : ℝ => (w ^ 2 / 4 - w ^ 3 / 6 + 5 * w ^ 4 / 48 - w ^ 5 / 15) / (3 + w))
      MeasureTheory.volume 0 1 := by
    apply ContinuousOn.intervalIntegrable
    apply ContinuousOn.div (by fun_prop) (by fun_prop)
    intro x hx
    rw [Set.uIcc_of_le zero_le_one] at hx
    have := hx.1
    linarith
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hd hi]
  have e : Real.log 4 - Real.log 3 = Real.log (4 / 3) :=
    (Real.log_div (by norm_num) (by norm_num)).symm
  simp only [Flow]
  norm_num
  rw [← e]
  ring

/-- `int_0^1 I(w)/(3 + w) dw >= (2511/80) log (4/3) - 129827/14400`. -/
theorem lower_chain_integral :
    (2511 / 80) * Real.log (4 / 3) - 129827 / 14400 ≤ ∫ w in (0 : ℝ)..1, Iint w / (3 + w) := by
  rw [← lower_poly_integral]
  have hc : ContinuousOn (fun w : ℝ => Iint w / (3 + w)) (Set.uIcc 0 1) := by
    apply Iint_continuousOn.div (by fun_prop)
    intro x hx
    rw [Set.uIcc_of_le zero_le_one] at hx
    have := hx.1
    linarith
  have hc2 : IntervalIntegrable
      (fun w : ℝ => (w ^ 2 / 4 - w ^ 3 / 6 + 5 * w ^ 4 / 48 - w ^ 5 / 15) / (3 + w))
      MeasureTheory.volume 0 1 := by
    apply ContinuousOn.intervalIntegrable
    apply ContinuousOn.div (by fun_prop) (by fun_prop)
    intro x hx
    rw [Set.uIcc_of_le zero_le_one] at hx
    have := hx.1
    linarith
  apply intervalIntegral.integral_mono_on zero_le_one hc2 hc.intervalIntegrable
  intro w hw
  have hp : (0 : ℝ) < 3 + w := by linarith [hw.1]
  exact div_le_div_of_nonneg_right (Iint_lower_quintic w hw.1) hp.le

/-- Antiderivative of `U(w)/(2 - w)` for the quintic upper bound `U`. -/
noncomputable def Fup (w : ℝ) : ℝ :=
  w ^ 5 / 150 - 3 * w ^ 4 / 320 + 11 * w ^ 3 / 360 - w ^ 2 / 30 - 2 * w / 15 -
    (4 / 15) * Real.log (2 - w)

/-- `Fup' = U/(2 - w)` on `w < 2`. -/
theorem hasDerivAt_Fup (x : ℝ) (hx : x < 2) :
    HasDerivAt Fup ((x ^ 2 / 4 - x ^ 3 / 6 + 5 * x ^ 4 / 48 - x ^ 5 / 30) / (2 - x)) x := by
  have p2 : (2 - x) ≠ 0 := by linarith
  have hl : HasDerivAt (fun x : ℝ => Real.log (2 - x)) (-1 / (2 - x)) x := by
    simpa using ((hasDerivAt_id x).const_sub 2).log p2
  have a1 := (hasDerivAt_pow 5 x).div_const 150
  have a2 := ((hasDerivAt_pow 4 x).const_mul 3).div_const 320
  have a3 := ((hasDerivAt_pow 3 x).const_mul 11).div_const 360
  have a4 := (hasDerivAt_pow 2 x).div_const 30
  have a5 := ((hasDerivAt_id x).const_mul 2).div_const 15
  have a6 := hl.const_mul (4 / 15)
  have h := ((((a1.sub a2).add a3).sub a4).sub a5).sub a6
  convert h using 1
  · funext w
    simp [Fup]
  · field_simp
    norm_num
    ring

/-- The quintic upper bound integrates to `(4/15) log 2 - 1999/14400`. -/
theorem upper_poly_integral :
    ∫ w in (0 : ℝ)..1, (w ^ 2 / 4 - w ^ 3 / 6 + 5 * w ^ 4 / 48 - w ^ 5 / 30) / (2 - w)
      = (4 / 15) * Real.log 2 - 1999 / 14400 := by
  have hd : ∀ x ∈ Set.uIcc (0 : ℝ) 1, HasDerivAt Fup
      ((x ^ 2 / 4 - x ^ 3 / 6 + 5 * x ^ 4 / 48 - x ^ 5 / 30) / (2 - x)) x := by
    intro x hx
    rw [Set.uIcc_of_le zero_le_one] at hx
    exact hasDerivAt_Fup x (by linarith [hx.2])
  have hi : IntervalIntegrable
      (fun w : ℝ => (w ^ 2 / 4 - w ^ 3 / 6 + 5 * w ^ 4 / 48 - w ^ 5 / 30) / (2 - w))
      MeasureTheory.volume 0 1 := by
    apply ContinuousOn.intervalIntegrable
    apply ContinuousOn.div (by fun_prop) (by fun_prop)
    intro x hx
    rw [Set.uIcc_of_le zero_le_one] at hx
    have := hx.2
    linarith
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hd hi]
  simp only [Fup]
  norm_num
  ring

/-- `int_0^1 I(w)/(2 - w) dw <= (4/15) log 2 - 1999/14400`. -/
theorem upper_chain_integral :
    ∫ w in (0 : ℝ)..1, Iint w / (2 - w) ≤ (4 / 15) * Real.log 2 - 1999 / 14400 := by
  rw [← upper_poly_integral]
  have hc : ContinuousOn (fun w : ℝ => Iint w / (2 - w)) (Set.uIcc 0 1) := by
    apply Iint_continuousOn.div (by fun_prop)
    intro x hx
    rw [Set.uIcc_of_le zero_le_one] at hx
    have := hx.2
    linarith
  have hc2 : IntervalIntegrable
      (fun w : ℝ => (w ^ 2 / 4 - w ^ 3 / 6 + 5 * w ^ 4 / 48 - w ^ 5 / 30) / (2 - w))
      MeasureTheory.volume 0 1 := by
    apply ContinuousOn.intervalIntegrable
    apply ContinuousOn.div (by fun_prop) (by fun_prop)
    intro x hx
    rw [Set.uIcc_of_le zero_le_one] at hx
    have := hx.2
    linarith
  apply intervalIntegral.integral_mono_on zero_le_one hc.intervalIntegrable hc2
  intro w hw
  have hp : (0 : ℝ) < 2 - w := by linarith [hw.2]
  exact div_le_div_of_nonneg_right (Iint_upper_quintic w hw.1 hw.2) hp.le

/-- The `3/7` chain, integral form (Sheaf-Transom, `040` Q1): with `eta = 199/200`,
`lambda = 861/1000`, the quintic lower bound for `int I/(3+w)` and the base and weighted
extra integrals, one has `log 4 + L - (861/1000) (base + extra) > 9/10^4`.
Inputs not proved here: the delay-equation identities, exactly as for `chain_77_180`. -/
theorem chain_3_7 :
    Real.log 4 + ((2511 / 80) * Real.log (4 / 3) - 129827 / 14400) - (861 / 1000) *
        ((∫ t in (1 / 5 : ℝ)..(199 / 200), (1 - t / (199 / 200)) / (t * (1 - t))) +
         (∫ t in (1 / 5 : ℝ)..(2 / 5),
            ((1 - t / (199 / 200)) / (1 - t)) * (Iint (2 - 5 * t) / t)))
      > 9 / 10 ^ 4 := by
  have hE := weighted_extra_le (199 / 200) (by norm_num) (by norm_num)
  have hU := upper_chain_integral
  have hL : Real.log 2 < 0.6931471808 := Real.log_two_lt_d9
  have hL1 : 0.6931471803 < Real.log 2 := Real.log_two_gt_d9
  have l4 : Real.log 4 = 2 * Real.log 2 := by
    rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.log_pow]; norm_num
  have l160 : Real.log 160 = 7 * Real.log 2 + Real.log (5 / 4) := by
    rw [show (160 : ℝ) = 2 ^ 7 * (5 / 4) by norm_num,
      Real.log_mul (by norm_num) (by norm_num), Real.log_pow]
    norm_num
  have l199 : Real.log (199 / 40) =
      2 * Real.log 2 + Real.log (5 / 4) + Real.log (199 / 200) := by
    rw [show (199 / 40 : ℝ) = 2 ^ 2 * (5 / 4) * (199 / 200) by norm_num,
      Real.log_mul (by norm_num) (by norm_num), Real.log_mul (by norm_num) (by norm_num),
      Real.log_pow]
    norm_num
  have l125 : 3 * Real.log (5 / 4) =
      Real.log 2 + (Real.log (63 / 64) + Real.log (125 / 126)) := by
    have h3 : Real.log ((5 / 4 : ℝ) ^ 3) = 3 * Real.log (5 / 4) := by
      rw [Real.log_pow]; norm_num
    have h4 : (5 / 4 : ℝ) ^ 3 = 2 * ((63 / 64) * (125 / 126)) := by norm_num
    rw [← h3, h4, Real.log_mul (by norm_num) (by norm_num),
      Real.log_mul (by norm_num) (by norm_num)]
  have b1 : Real.log (63 / 64) ≤ 63 / 64 - 1 := Real.log_le_sub_one_of_pos (by norm_num)
  have b2 : Real.log (125 / 126) ≤ 125 / 126 - 1 := Real.log_le_sub_one_of_pos (by norm_num)
  have b3 : Real.log (199 / 200) ≤ 199 / 200 - 1 := Real.log_le_sub_one_of_pos (by norm_num)
  have hpos : 0 < Real.log (5 / 4) := Real.log_pos (by norm_num)
  have hs := ConferenceNotes.Round10.Island3.log_one_add_inv_ge 3 (by norm_num) 4
  have e43 : (1 + (3 : ℝ)⁻¹) = 4 / 3 := by norm_num
  rw [e43] at hs
  norm_num [Finset.sum_range_succ] at hs
  rw [richert_base_integral]
  rw [l4, l160, l199] at *
  linarith

/-- Richert weight at `omega = 5` for the `3/7` parameters: `lambda = 861/1000`,
`D/m = 7855/10000`, `eta = 199/200`. -/
theorem richert_weight_3_7 :
    (1 : ℝ) < (861 / 1000) * (5 - 3 / ((7855 / 10000) * (199 / 200))) := by
  norm_num

/-- Burgess slack for `w = floor(m/7)`: `1 - 3/14 - 7855/10000 = 3/14000` (as `11/14 - D/m`). -/
theorem burgess_slack_3_7 : (11 : ℝ) / 14 - 7855 / 10000 = 3 / 14000 := by
  norm_num

end ConferenceNotes.Round11.Island1
