import Mathlib

namespace Conf2Round15Island1Ferrite

open Real intervalIntegral

/-- A quadratic polynomial integrates by its explicit antiderivative. -/
theorem integral_quad (a b c0 c1 c2 : ℝ) :
    (∫ x in a..b, (c0 + c1 * x + c2 * x ^ 2))
      = c0 * (b - a) + c1 * (b ^ 2 - a ^ 2) / 2 + c2 * (b ^ 3 - a ^ 3) / 3 := by
  have hd : ∀ x ∈ Set.uIcc a b, HasDerivAt
      (fun x : ℝ => c0 * x + c1 * x ^ 2 / 2 + c2 * x ^ 3 / 3) (c0 + c1 * x + c2 * x ^ 2) x := by
    intro x _
    have h1 : HasDerivAt (fun x : ℝ => c0 * x) c0 x := by
      simpa using (hasDerivAt_id x).const_mul c0
    have h2 : HasDerivAt (fun x : ℝ => c1 * x ^ 2 / 2) (c1 * x) x := by
      convert ((hasDerivAt_pow 2 x).const_mul c1).div_const 2 using 1
      ring
    have h3 : HasDerivAt (fun x : ℝ => c2 * x ^ 3 / 3) (c2 * x ^ 2) x := by
      convert ((hasDerivAt_pow 3 x).const_mul c2).div_const 3 using 1
      ring
    exact (h1.add h2).add h3
  rw [integral_eq_sub_of_hasDerivAt hd (by apply Continuous.intervalIntegrable; fun_prop)]
  ring

/-- Room 006 item 1, slice integrals for `vol(B_3)`, first range `x in [0,1/3]`. -/
theorem b3_slice_low (x : ℝ) :
    (∫ y in x..((1 - x) / 2), y) + (∫ y in ((1 - x) / 2)..(1 - x), (1 - x - y))
      = (1 - 2 * x - x ^ 2) / 4 := by
  have h1 := integral_quad x ((1 - x) / 2) 0 1 0
  have h2 := integral_quad ((1 - x) / 2) (1 - x) (1 - x) (-1) 0
  simp only [zero_add, zero_mul, add_zero, one_mul, neg_mul] at h1 h2
  rw [h1, show (fun y : ℝ => 1 - x - y) = fun y => (1 - x) + -y by funext y; ring, h2]
  ring

/-- Room 006 item 1, slice integral for the second range `x in [1/3,1/2]`. -/
theorem b3_slice_high (x : ℝ) :
    (∫ y in x..(1 - x), (1 - x - y)) = (1 - 2 * x) ^ 2 / 2 := by
  have h := integral_quad x (1 - x) (1 - x) (-1) 0
  rw [show (fun y : ℝ => 1 - x - y) = fun y => (1 - x) + (-1) * y + 0 * y ^ 2 by
    funext y; ring, h]
  ring

/-- Room 006 item 1, outer integrals: `17/324 + 1/324 = 1/18`. -/
theorem b3_volume :
    (∫ x in (0 : ℝ)..(1 / 3), (1 - 2 * x - x ^ 2) / 4) = 17 / 324 ∧
    (∫ x in (1 / 3 : ℝ)..(1 / 2), (1 - 2 * x) ^ 2 / 2) = 1 / 324 ∧
    (17 : ℝ) / 324 + 1 / 324 = 1 / 18 := by
  refine ⟨?_, ?_, by norm_num⟩
  · rw [show (fun x : ℝ => (1 - 2 * x - x ^ 2) / 4)
      = fun x => (1 / 4) + (-1 / 2) * x + (-1 / 4) * x ^ 2 by funext x; ring,
      integral_quad]
    norm_num
  · rw [show (fun x : ℝ => (1 - 2 * x) ^ 2 / 2)
      = fun x => (1 / 2) + (-2) * x + 2 * x ^ 2 by funext x; ring, integral_quad]
    norm_num

/-- Partial sum `S N z = sum_{k <= N} (-z)^k / k!` of `exp(-z)`. -/
noncomputable def S (N : ℕ) (z : ℝ) : ℝ :=
  ∑ k ∈ Finset.range (N + 1), (-z) ^ k / (k.factorial : ℝ)

/-- Derivative of the partial sums: `S (m+1)' = - S m`. -/
theorem S_hasDerivAt (m : ℕ) (z : ℝ) : HasDerivAt (S (m + 1)) (-(S m z)) z := by
  have key : ∀ k : ℕ, HasDerivAt (fun z : ℝ => (-z) ^ (k + 1) / ((k + 1).factorial : ℝ))
      (-((-z) ^ k / (k.factorial : ℝ))) z := by
    intro k
    have h1 : HasDerivAt (fun z : ℝ => (-z) ^ (k + 1))
        (((k + 1 : ℕ) : ℝ) * (-z) ^ k * (-1)) z := by
      have h0 := (hasDerivAt_pow (k + 1) (-z)).comp z (hasDerivAt_neg z)
      rw [Nat.add_sub_cancel] at h0
      exact h0
    have h := h1.div_const ((k + 1).factorial : ℝ)
    convert h using 1
    rw [Nat.factorial_succ]
    push_cast
    field_simp
  have hs : HasDerivAt (fun z : ℝ => ∑ k ∈ Finset.range (m + 1),
      (-z) ^ (k + 1) / ((k + 1).factorial : ℝ))
      (∑ k ∈ Finset.range (m + 1), -((-z) ^ k / (k.factorial : ℝ))) z :=
    HasDerivAt.fun_sum (fun k _ => key k)
  have e : S (m + 1) = fun z : ℝ => (∑ k ∈ Finset.range (m + 1),
      (-z) ^ (k + 1) / ((k + 1).factorial : ℝ)) + 1 := by
    funext z
    simp only [S]
    rw [Finset.sum_range_succ' _ (m + 1)]
    simp
  rw [e]
  have := hs.add_const 1
  convert this using 1
  simp [S, Finset.sum_neg_distrib]

/-- At `z = 0` every partial sum equals 1. -/
theorem S_zero (N : ℕ) : S N 0 = 1 := by
  simp [S, Finset.sum_range_succ' _ N]

/-- The alternating sign pattern of the Taylor remainder of `exp(-z)` for `z >= 0`. -/
theorem exp_neg_remainder_sign (m : ℕ) :
    ∀ z : ℝ, 0 ≤ z → 0 ≤ (-1 : ℝ) ^ (m + 1) * (Real.exp (-z) - S m z) := by
  induction m with
  | zero =>
    intro z hz
    have h : Real.exp (-z) ≤ 1 := Real.exp_le_one_iff.mpr (by linarith)
    simp [S]
    linarith
  | succ m ih =>
    intro z hz
    set g : ℝ → ℝ := fun z => (-1 : ℝ) ^ (m + 1 + 1) * (Real.exp (-z) - S (m + 1) z) with hg
    have hder : ∀ x : ℝ, HasDerivAt g
        ((-1 : ℝ) ^ (m + 1) * (Real.exp (-x) - S m x)) x := by
      intro x
      have h1 : HasDerivAt (fun x : ℝ => Real.exp (-x)) (Real.exp (-x) * (-1)) x :=
        (Real.hasDerivAt_exp (-x)).comp x (hasDerivAt_neg x)
      have h2 := ((h1.sub (S_hasDerivAt m x)).const_mul ((-1 : ℝ) ^ (m + 1 + 1)))
      convert h2 using 1
      rw [pow_succ (-1 : ℝ) (m + 1)]
      ring
    have hmono : MonotoneOn g (Set.Ici 0) := by
      apply monotoneOn_of_deriv_nonneg (convex_Ici 0)
      · exact fun x _ => (hder x).continuousAt.continuousWithinAt
      · exact fun x _ => (hder x).differentiableAt.differentiableWithinAt
      · intro x hx
        rw [interior_Ici] at hx
        rw [(hder x).deriv]
        exact ih x (le_of_lt hx)
    have := hmono (Set.mem_Ici.mpr le_rfl) (Set.mem_Ici.mpr hz) hz
    simp only [hg, S_zero, neg_zero, Real.exp_zero, sub_self, mul_zero] at this
    exact this

/-- Room 006 item 2: the alternating Taylor bracket
`S (2d+1) z <= exp (-z) <= S (2d) z` for `z >= 0` (so also `<= S (2d+2) z`). -/
theorem exp_neg_bracket (d : ℕ) (z : ℝ) (hz : 0 ≤ z) :
    S (2 * d + 1) z ≤ Real.exp (-z) ∧ Real.exp (-z) ≤ S (2 * d) z := by
  have h1 := exp_neg_remainder_sign (2 * d + 1) z hz
  have h2 := exp_neg_remainder_sign (2 * d) z hz
  have e1 : (-1 : ℝ) ^ (2 * d + 1 + 1) = 1 := by
    rw [show 2 * d + 1 + 1 = 2 * (d + 1) by ring, pow_mul]; simp
  have e2 : (-1 : ℝ) ^ (2 * d + 1) = -1 := by
    rw [pow_succ, pow_mul]; simp
  rw [e1] at h1
  rw [e2] at h2
  constructor <;> linarith

/-- The two-sided bracket `S (2d+1) z <= exp(-z) <= S (2d+2) z` for `z >= 0`. -/
theorem exp_neg_bracket' (d : ℕ) (z : ℝ) (hz : 0 ≤ z) :
    S (2 * d + 1) z ≤ Real.exp (-z) ∧ Real.exp (-z) ≤ S (2 * d + 2) z := by
  have h1 := exp_neg_remainder_sign (2 * d + 1) z hz
  have h2 := exp_neg_remainder_sign (2 * d + 2) z hz
  have e1 : (-1 : ℝ) ^ (2 * d + 1 + 1) = 1 := by
    rw [show 2 * d + 1 + 1 = 2 * (d + 1) by ring, pow_mul]; simp
  have e2 : (-1 : ℝ) ^ (2 * d + 2 + 1) = -1 := by
    rw [show 2 * d + 2 + 1 = 2 * (d + 1) + 1 by ring, pow_succ, pow_mul]; simp
  rw [e1] at h1
  rw [e2] at h2
  constructor <;> linarith

/-- Taylor polynomial `F_poly N` of room 006 item 3, at `alpha`. -/
noncomputable def Fpoly (α : ℝ) (N : ℕ) (x : ℝ) : ℝ :=
  ∑ k ∈ Finset.range (N + 1), (α * (-α) ^ k) / (2 * ((k : ℝ) + 1) * (k.factorial : ℝ)) * x ^ k

/-- The smooth exact function `F x = (alpha/2) int_0^1 exp(-(alpha x u)) du`. -/
noncomputable def Fexact (α x : ℝ) : ℝ := (α / 2) * ∫ u in (0 : ℝ)..1, Real.exp (-(α * x * u))

/-- The integral of the partial sum `S N (alpha x u)` over `u in [0,1]`, termwise. -/
theorem integral_S (α x : ℝ) (N : ℕ) :
    (α / 2) * ∫ u in (0 : ℝ)..1, S N (α * x * u) = Fpoly α N x := by
  unfold S Fpoly
  rw [intervalIntegral.integral_finset_sum (fun k _ => by
    apply Continuous.intervalIntegrable; fun_prop)]
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl (fun k _ => ?_)
  have : ∀ u : ℝ, (-(α * x * u)) ^ k / (k.factorial : ℝ) = ((-(α * x)) ^ k / (k.factorial : ℝ)) * u ^ k := by
    intro u; rw [show -(α * x * u) = (-(α * x)) * u by ring, mul_pow]; ring
  simp_rw [this]
  rw [intervalIntegral.integral_const_mul, integral_pow]
  simp
  rw [show -(α * x) = (-α) * x by ring, mul_pow]
  have hk : (k.factorial : ℝ) ≠ 0 := by positivity
  have hk1 : ((k : ℝ) + 1) ≠ 0 := by positivity
  field_simp

/-- Room 006 item 3: `F_poly 7 x <= F x <= F_poly 8 x` for `alpha >= 0` and `x >= 0`
(the alternating Taylor bracket integrated against `u in [0,1]`). -/
theorem F_bracket (α x : ℝ) (hα : 0 ≤ α) (hx : 0 ≤ x) :
    Fpoly α 7 x ≤ Fexact α x ∧ Fexact α x ≤ Fpoly α 8 x := by
  have hc : ∀ N : ℕ, Continuous fun u : ℝ => S N (α * x * u) := by
    intro N; unfold S; fun_prop
  have hexp : Continuous fun u : ℝ => Real.exp (-(α * x * u)) := by fun_prop
  have hb : ∀ u ∈ Set.Icc (0 : ℝ) 1, S 7 (α * x * u) ≤ Real.exp (-(α * x * u)) ∧
      Real.exp (-(α * x * u)) ≤ S 8 (α * x * u) := by
    intro u hu
    have hz : 0 ≤ α * x * u := mul_nonneg (mul_nonneg hα hx) hu.1
    exact exp_neg_bracket' 3 _ hz
  have hlo : (∫ u in (0 : ℝ)..1, S 7 (α * x * u)) ≤ ∫ u in (0 : ℝ)..1, Real.exp (-(α * x * u)) :=
    intervalIntegral.integral_mono_on zero_le_one ((hc 7).intervalIntegrable _ _)
      (hexp.intervalIntegrable _ _) (fun u hu => (hb u hu).1)
  have hhi : (∫ u in (0 : ℝ)..1, Real.exp (-(α * x * u))) ≤ ∫ u in (0 : ℝ)..1, S 8 (α * x * u) :=
    intervalIntegral.integral_mono_on zero_le_one (hexp.intervalIntegrable _ _)
      ((hc 8).intervalIntegrable _ _) (fun u hu => (hb u hu).2)
  have hα2 : 0 ≤ α / 2 := by linarith
  constructor
  · rw [← integral_S]; unfold Fexact; exact mul_le_mul_of_nonneg_left hlo hα2
  · rw [← integral_S]; unfold Fexact; exact mul_le_mul_of_nonneg_left hhi hα2

/-- Wallis moment on the half range: `(2/pi) int_0^{pi/2} (sin t)^(2k) dt = C(2k,k)/4^k`. -/
theorem wallis_half (k : ℕ) :
    (2 / Real.pi) * ∫ t in (0 : ℝ)..(Real.pi / 2), Real.sin t ^ (2 * k)
      = (Nat.centralBinom k : ℝ) / 4 ^ k := by
  induction k with
  | zero =>
    have hpi : Real.pi ≠ 0 := Real.pi_ne_zero
    simp
  | succ k ih =>
    have h := integral_sin_pow (a := (0 : ℝ)) (b := Real.pi / 2) (2 * k)
    rw [show 2 * (k + 1) = 2 * k + 2 by ring, h]
    simp only [Real.sin_zero, Real.cos_pi_div_two, Real.sin_pi_div_two, mul_zero, sub_zero,
      zero_mul, one_pow, zero_div, zero_add]
    have hc := Nat.succ_mul_centralBinom_succ k
    have hpi : Real.pi ≠ 0 := Real.pi_ne_zero
    have hk : ((k : ℝ) + 1) ≠ 0 := by positivity
    have hc' : ((k : ℝ) + 1) * (Nat.centralBinom (k + 1) : ℝ)
        = 2 * (2 * k + 1) * (Nat.centralBinom k : ℝ) := by exact_mod_cast hc
    have ih' : (2 / Real.pi) * ∫ t in (0 : ℝ)..(Real.pi / 2), Real.sin t ^ (2 * k)
        = (Nat.centralBinom k : ℝ) / 4 ^ k := ih
    have hI : ∫ t in (0 : ℝ)..(Real.pi / 2), Real.sin t ^ (2 * k)
        = (Real.pi / 2) * ((Nat.centralBinom k : ℝ) / 4 ^ k) := by
      field_simp at ih' ⊢
      linarith
    push_cast
    rw [hI]
    have : (Nat.centralBinom (k + 1) : ℝ) = 2 * (2 * k + 1) * (Nat.centralBinom k : ℝ) / (k + 1) := by
      field_simp; linarith
    rw [this]
    field_simp
    ring

/-- Taylor polynomial `H_poly N` of room 006 item 3, at `alpha`. -/
noncomputable def Hpoly (α : ℝ) (N : ℕ) (x : ℝ) : ℝ :=
  ∑ k ∈ Finset.range (N + 1),
    ((-α) ^ k * (Nat.centralBinom k : ℝ)) / (4 ^ k * (k.factorial : ℝ)) * x ^ k

/-- The exact function `H x = (2/pi) int_0^{pi/2} exp(-(alpha x sin^2 t)) dt`. -/
noncomputable def Hexact (α x : ℝ) : ℝ :=
  (2 / Real.pi) * ∫ t in (0 : ℝ)..(Real.pi / 2), Real.exp (-(α * x * Real.sin t ^ 2))

/-- The integral of the partial sum against the arcsine law, termwise by Wallis. -/
theorem integral_S_sin (α x : ℝ) (N : ℕ) :
    (2 / Real.pi) * ∫ t in (0 : ℝ)..(Real.pi / 2), S N (α * x * Real.sin t ^ 2)
      = Hpoly α N x := by
  unfold S Hpoly
  rw [intervalIntegral.integral_finset_sum (fun k _ => by
    apply Continuous.intervalIntegrable; fun_prop)]
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl (fun k _ => ?_)
  have e : ∀ t : ℝ, (-(α * x * Real.sin t ^ 2)) ^ k / (k.factorial : ℝ)
      = ((-(α * x)) ^ k / (k.factorial : ℝ)) * Real.sin t ^ (2 * k) := by
    intro t
    rw [show -(α * x * Real.sin t ^ 2) = (-(α * x)) * Real.sin t ^ 2 by ring, mul_pow,
      ← pow_mul]
    ring
  simp_rw [e]
  rw [intervalIntegral.integral_const_mul, ← mul_assoc, mul_comm (2 / Real.pi), mul_assoc,
    wallis_half k]
  rw [show -(α * x) = (-α) * x by ring, mul_pow]
  have hk : (k.factorial : ℝ) ≠ 0 := by positivity
  field_simp

/-- Room 006 item 3: `H_poly 7 x <= H x <= H_poly 8 x` for `alpha >= 0` and `x >= 0`. -/
theorem H_bracket (α x : ℝ) (hα : 0 ≤ α) (hx : 0 ≤ x) :
    Hpoly α 7 x ≤ Hexact α x ∧ Hexact α x ≤ Hpoly α 8 x := by
  have hc : ∀ N : ℕ, Continuous fun t : ℝ => S N (α * x * Real.sin t ^ 2) := by
    intro N; unfold S; fun_prop
  have hexp : Continuous fun t : ℝ => Real.exp (-(α * x * Real.sin t ^ 2)) := by fun_prop
  have hb : ∀ t ∈ Set.Icc (0 : ℝ) (Real.pi / 2), S 7 (α * x * Real.sin t ^ 2)
      ≤ Real.exp (-(α * x * Real.sin t ^ 2)) ∧
      Real.exp (-(α * x * Real.sin t ^ 2)) ≤ S 8 (α * x * Real.sin t ^ 2) := by
    intro t _
    have hz : 0 ≤ α * x * Real.sin t ^ 2 := mul_nonneg (mul_nonneg hα hx) (sq_nonneg _)
    exact exp_neg_bracket' 3 _ hz
  have hpi : 0 ≤ Real.pi / 2 := by positivity
  have hlo : (∫ t in (0 : ℝ)..(Real.pi / 2), S 7 (α * x * Real.sin t ^ 2))
      ≤ ∫ t in (0 : ℝ)..(Real.pi / 2), Real.exp (-(α * x * Real.sin t ^ 2)) :=
    intervalIntegral.integral_mono_on hpi ((hc 7).intervalIntegrable _ _)
      (hexp.intervalIntegrable _ _) (fun t ht => (hb t ht).1)
  have hhi : (∫ t in (0 : ℝ)..(Real.pi / 2), Real.exp (-(α * x * Real.sin t ^ 2)))
      ≤ ∫ t in (0 : ℝ)..(Real.pi / 2), S 8 (α * x * Real.sin t ^ 2) :=
    intervalIntegral.integral_mono_on hpi (hexp.intervalIntegrable _ _)
      ((hc 8).intervalIntegrable _ _) (fun t ht => (hb t ht).2)
  have h2 : 0 ≤ 2 / Real.pi := by positivity
  constructor
  · rw [← integral_S_sin]; unfold Hexact; exact mul_le_mul_of_nonneg_left hlo h2
  · rw [← integral_S_sin]; unfold Hexact; exact mul_le_mul_of_nonneg_left hhi h2

/-- Item 4: `F` is antitone in `x` on `x >= 0` for `alpha >= 0`. -/
theorem F_antitone (α : ℝ) (hα : 0 ≤ α) {x y : ℝ} (hx : 0 ≤ x) (hxy : x ≤ y) :
    Fexact α y ≤ Fexact α x := by
  unfold Fexact
  apply mul_le_mul_of_nonneg_left _ (by linarith)
  apply intervalIntegral.integral_mono_on zero_le_one
    (by apply Continuous.intervalIntegrable; fun_prop)
    (by apply Continuous.intervalIntegrable; fun_prop)
  intro u hu
  apply Real.exp_le_exp.mpr
  have : α * x * u ≤ α * y * u :=
    mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hxy hα) hu.1
  linarith

/-- Item 4: `H` is antitone in `x` on `x >= 0` for `alpha >= 0`. -/
theorem H_antitone (α : ℝ) (hα : 0 ≤ α) {x y : ℝ} (hx : 0 ≤ x) (hxy : x ≤ y) :
    Hexact α y ≤ Hexact α x := by
  unfold Hexact
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  apply intervalIntegral.integral_mono_on (by positivity)
    (by apply Continuous.intervalIntegrable; fun_prop)
    (by apply Continuous.intervalIntegrable; fun_prop)
  intro t _
  apply Real.exp_le_exp.mpr
  have : α * x * Real.sin t ^ 2 ≤ α * y * Real.sin t ^ 2 :=
    mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hxy hα) (sq_nonneg _)
  linarith

/-- The `x^8` gap between `F_poly 8` and `F_poly 7`. -/
theorem Fpoly_gap (α x : ℝ) :
    Fpoly α 8 x - Fpoly α 7 x = (α * (-α) ^ 8) / (2 * ((8 : ℝ) + 1) * ((8 : ℕ).factorial : ℝ)) * x ^ 8 := by
  unfold Fpoly
  rw [Finset.sum_range_succ _ 8]
  ring

/-- The `x^8` gap between `H_poly 8` and `H_poly 7`. -/
theorem Hpoly_gap (α x : ℝ) :
    Hpoly α 8 x - Hpoly α 7 x
      = ((-α) ^ 8 * (Nat.centralBinom 8 : ℝ)) / (4 ^ 8 * ((8 : ℕ).factorial : ℝ)) * x ^ 8 := by
  unfold Hpoly
  rw [Finset.sum_range_succ _ 8]
  ring

/-- Item 4, numerics at `alpha = 9/14`: `2 F_poly 7 (3) - F_poly 8 (3) >= 142/1000`
and `2 H_poly 7 (3) - H_poly 8 (3) >= 473/1000`. -/
theorem endpoint_margins :
    (142 : ℝ) / 1000 ≤ 2 * Fpoly (9 / 14) 7 3 - Fpoly (9 / 14) 8 3 ∧
    (473 : ℝ) / 1000 ≤ 2 * Hpoly (9 / 14) 7 3 - Hpoly (9 / 14) 8 3 := by
  constructor
  · unfold Fpoly
    norm_num [Finset.sum_range_succ, Nat.factorial]
  · unfold Hpoly
    norm_num [Finset.sum_range_succ, Nat.factorial, Nat.centralBinom, Nat.choose]

/-- Item 4: global nonnegativity `F_poly 7 x >= 0` on `[0, 3]` at `alpha = 9/14`. -/
theorem Fpoly7_nonneg (x : ℝ) (hx : 0 ≤ x) (hx3 : x ≤ 3) : 0 ≤ Fpoly (9 / 14) 7 x := by
  have hα : (0 : ℝ) ≤ 9 / 14 := by norm_num
  have hm := endpoint_margins.1
  have b3 := F_bracket (9 / 14) 3 hα (by norm_num)
  have bx := F_bracket (9 / 14) x hα hx
  have anti := F_antitone (9 / 14) hα hx hx3
  have gx := Fpoly_gap (9 / 14) x
  have g3 := Fpoly_gap (9 / 14) 3
  have hpow : x ^ 8 ≤ (3 : ℝ) ^ 8 := pow_le_pow_left₀ hx hx3 8
  have hc : (0 : ℝ) ≤ ((9 / 14 : ℝ) * (-(9 / 14 : ℝ)) ^ 8) / (2 * ((8 : ℝ) + 1) * ((8 : ℕ).factorial : ℝ)) := by
    positivity
  have hgap : Fpoly (9 / 14) 8 x - Fpoly (9 / 14) 7 x ≤ Fpoly (9 / 14) 8 3 - Fpoly (9 / 14) 7 3 := by
    rw [gx, g3]; exact mul_le_mul_of_nonneg_left hpow hc
  linarith [b3.1, bx.2]

/-- Item 4: global nonnegativity `H_poly 7 x >= 0` on `[0, 3]` at `alpha = 9/14`. -/
theorem Hpoly7_nonneg (x : ℝ) (hx : 0 ≤ x) (hx3 : x ≤ 3) : 0 ≤ Hpoly (9 / 14) 7 x := by
  have hα : (0 : ℝ) ≤ 9 / 14 := by norm_num
  have hm := endpoint_margins.2
  have b3 := H_bracket (9 / 14) 3 hα (by norm_num)
  have bx := H_bracket (9 / 14) x hα hx
  have anti := H_antitone (9 / 14) hα hx hx3
  have gx := Hpoly_gap (9 / 14) x
  have g3 := Hpoly_gap (9 / 14) 3
  have hpow : x ^ 8 ≤ (3 : ℝ) ^ 8 := pow_le_pow_left₀ hx hx3 8
  have hc : (0 : ℝ) ≤ (((-(9 / 14 : ℝ)) ^ 8 * (Nat.centralBinom 8 : ℝ)) / (4 ^ 8 * ((8 : ℕ).factorial : ℝ))) := by
    positivity
  have hgap : Hpoly (9 / 14) 8 x - Hpoly (9 / 14) 7 x ≤ Hpoly (9 / 14) 8 3 - Hpoly (9 / 14) 7 3 := by
    rw [gx, g3]; exact mul_le_mul_of_nonneg_left hpow hc
  linarith [b3.1, bx.2]

end Conf2Round15Island1Ferrite
