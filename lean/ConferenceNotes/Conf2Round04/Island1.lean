import Mathlib

/-!
# Round 4, Island 1 (live scribe, quorum-trellis)

Algebra behind room 001 (echo-modulo-dawn): the constant
`-2 * sum_k C(m,k) M_k M_{m-k} / (k! (m-k)!)`.
Analytic steps (integration by parts, reflection of 028) are not formalized.
-/

namespace Conf2Round04Island1

open Finset

/-- Room 001 density constant for `m` colors, moments `M`. -/
def dens (M : ℕ → ℚ) (m : ℕ) : ℚ :=
  -2 * ∑ k ∈ range (m + 1),
    (m.choose k : ℚ) * M k * M (m - k) / ((k.factorial : ℚ) * ((m - k).factorial : ℚ))

/-- One color: `-4 M_0 M_1` (recovers 031). -/
theorem dens_one (M : ℕ → ℚ) : dens M 1 = -4 * M 0 * M 1 := by
  simp [dens, Finset.sum_range_succ]; ring

/-- Two colors: `-2 M_0 M_2 - 4 M_1^2` (divisor and complement). -/
theorem dens_two (M : ℕ → ℚ) : dens M 2 = -2 * M 0 * M 2 - 4 * M 1 ^ 2 := by
  simp [dens, Finset.sum_range_succ, Nat.choose, Nat.factorial]; ring

/-- Three colors: `-(2/3) M_0 M_3 - 6 M_1 M_2`. -/
theorem dens_three (M : ℕ → ℚ) :
    dens M 3 = -(2 / 3) * M 0 * M 3 - 6 * M 1 * M 2 := by
  simp [dens, Finset.sum_range_succ, Nat.choose, Nat.factorial]; ring

/-- Normalized moments `a_k = M_k / k!` give `dens = -2 sum C(m,k) a_k a_{m-k}`. -/
theorem dens_eq_binomial (M : ℕ → ℚ) (m : ℕ) :
    dens M m = -2 * ∑ k ∈ range (m + 1),
      (m.choose k : ℚ) * (M k / k.factorial) * (M (m - k) / (m - k).factorial) := by
  unfold dens
  congr 1
  refine Finset.sum_congr rfl fun k _ => ?_
  have h1 : ((k.factorial : ℚ)) ≠ 0 := by positivity
  have h2 : (((m - k).factorial : ℚ)) ≠ 0 := by positivity
  field_simp

/-- The operator form: `T = I_1 + I_2` on the tensor square, `I_1, I_2` commute,
so `T^m = sum C(m,k) I_1^k I_2^(m-k)` (iteration step of room 001). -/
theorem operator_binomial {E : Type*} [Ring E] (A B : E) (h : Commute A B) (m : ℕ) :
    (A + B) ^ m = ∑ k ∈ range (m + 1), (m.choose k : E) * (A ^ k * B ^ (m - k)) := by
  rw [h.add_pow]
  refine Finset.sum_congr rfl fun k _ => ?_
  exact ((Nat.cast_commute (m.choose k) (A ^ k * B ^ (m - k))).eq).symm

/-- Sign: with all moments nonnegative the constant is nonpositive. -/
theorem dens_nonpos (M : ℕ → ℚ) (hM : ∀ k, 0 ≤ M k) (m : ℕ) : dens M m ≤ 0 := by
  unfold dens
  have : 0 ≤ ∑ k ∈ range (m + 1),
      (m.choose k : ℚ) * M k * M (m - k) / ((k.factorial : ℚ) * ((m - k).factorial : ℚ)) :=
    Finset.sum_nonneg fun k _ => by
      have := hM k; have := hM (m - k); positivity
  linarith

/-- Strict sign: `M_0 M_m > 0` forces `dens < 0`. -/
theorem dens_neg (M : ℕ → ℚ) (hM : ∀ k, 0 ≤ M k) (m : ℕ) (h : 0 < M 0 * M m) :
    dens M m < 0 := by
  unfold dens
  have hk : 0 < (m.choose 0 : ℚ) * M 0 * M (m - 0) /
      (((0 : ℕ).factorial : ℚ) * ((m - 0).factorial : ℚ)) := by
    simp only [Nat.choose_zero_right, Nat.cast_one, Nat.sub_zero, Nat.factorial_zero]
    have : (0 : ℚ) < (m.factorial : ℚ) := by positivity
    have : 0 < 1 * M 0 * M m := by simpa using h
    positivity
  have hs : (m.choose 0 : ℚ) * M 0 * M (m - 0) /
      (((0 : ℕ).factorial : ℚ) * ((m - 0).factorial : ℚ)) ≤ ∑ k ∈ range (m + 1),
      (m.choose k : ℚ) * M k * M (m - k) / ((k.factorial : ℚ) * ((m - k).factorial : ℚ)) :=
    Finset.single_le_sum (f := fun k => (m.choose k : ℚ) * M k * M (m - k) /
      ((k.factorial : ℚ) * ((m - k).factorial : ℚ)))
      (fun k _ => by have := hM k; have := hM (m - k); positivity)
      (Finset.mem_range.2 (Nat.succ_pos m))
  linarith


/-! ## Room 004: two largest primes and a cofactor (arithmetic only) -/

open Real in
/-- Lower bound `0.9155 < log (5/2)`. -/
theorem log_five_halves_gt : (0.9155 : ℝ) < Real.log (5 / 2) := by
  rw [Real.lt_log_iff_exp_lt (by norm_num)]
  have h1 := Real.exp_one_lt_d9
  have hT : (1 : ℝ) + 0.0845 + 0.0845 ^ 2 / 2 + 0.0845 ^ 3 / 6 ≤ Real.exp 0.0845 := by
    have := Real.sum_le_exp_of_nonneg (x := (0.0845 : ℝ)) (by norm_num) 4
    simpa [Finset.sum_range_succ, Nat.factorial] using this
  have hpos : 0 < Real.exp 0.0845 := Real.exp_pos _
  have hsplit : Real.exp 0.9155 * Real.exp 0.0845 = Real.exp 1 := by
    rw [← Real.exp_add]; norm_num
  have : Real.exp 0.9155 * (1 + 0.0845 + 0.0845 ^ 2 / 2 + 0.0845 ^ 3 / 6) < 5 / 2 *
      (1 + 0.0845 + 0.0845 ^ 2 / 2 + 0.0845 ^ 3 / 6) := by
    have hle : Real.exp 0.9155 * (1 + 0.0845 + 0.0845 ^ 2 / 2 + 0.0845 ^ 3 / 6)
        ≤ Real.exp 1 := by
      rw [← hsplit]
      exact mul_le_mul_of_nonneg_left hT (Real.exp_pos _).le
    nlinarith
  nlinarith

/-- Upper bound `log (5/2) < 0.917`. -/
theorem log_five_halves_lt : Real.log (5 / 2) < (0.917 : ℝ) := by
  rw [Real.log_lt_iff_lt_exp (by norm_num)]
  have := Real.sum_le_exp_of_nonneg (x := (0.917 : ℝ)) (by norm_num) 10
  have h : (5 / 2 : ℝ) < ∑ i ∈ Finset.range 10, (0.917 : ℝ) ^ i / (i.factorial : ℝ) := by
    simp [Finset.sum_range_succ, Nat.factorial]; norm_num
  linarith

/-- Room 004 margin: with `b = log (5/2)`, `4 b - b log (7/2 - 3/(2b)) > 3.09`. -/
theorem twin_margin :
    (3.09 : ℝ) < 4 * Real.log (5 / 2) -
      Real.log (5 / 2) * Real.log (7 / 2 - 3 / (2 * Real.log (5 / 2))) := by
  set b := Real.log (5 / 2) with hb
  have hb1 : (0.9155 : ℝ) < b := log_five_halves_gt
  have hb2 : b < (0.917 : ℝ) := log_five_halves_lt
  have hbpos : 0 < b := by linarith
  have harg_lt : 7 / 2 - 3 / (2 * b) < (1.8643 : ℝ) := by
    have : 3 / (2 * 0.917) < 3 / (2 * b) :=
      div_lt_div_of_pos_left (by norm_num) (by positivity) (by linarith)
    have h2 : (3 : ℝ) / (2 * 0.917) > 1.6357 := by norm_num
    linarith
  have harg_pos : 0 < 7 / 2 - 3 / (2 * b) := by
    have : 3 / (2 * b) < 3 / (2 * 0.9155) :=
      div_lt_div_of_pos_left (by norm_num) (by norm_num) (by linarith)
    have h2 : (3 : ℝ) / (2 * 0.9155) < 1.64 := by norm_num
    linarith
  have hL : Real.log (7 / 2 - 3 / (2 * b)) < 0.6235 := by
    rw [Real.log_lt_iff_lt_exp harg_pos]
    have := Real.sum_le_exp_of_nonneg (x := (0.6235 : ℝ)) (by norm_num) 10
    have h : (1.8643 : ℝ) < ∑ i ∈ Finset.range 10, (0.6235 : ℝ) ^ i / (i.factorial : ℝ) := by
      simp [Finset.sum_range_succ, Nat.factorial]; norm_num
    linarith
  nlinarith

/-- `0.57`-cap of room 004: `(1 + log (u-1))/u <= 0.57` for all `u > 1`
(the note states `[2,3]`; the tangent argument needs only `u > 1`). -/
theorem buchstab_cap (u : ℝ) (hu : 1 < u) : (1 + Real.log (u - 1)) / u ≤ 0.57 := by
  have hw : 0 < u - 1 := by linarith
  have hlog : Real.log (0.57 * (u - 1)) ≤ 0.57 * (u - 1) - 1 :=
    Real.log_le_sub_one_of_pos (by positivity)
  have hmul : Real.log (0.57 * (u - 1)) = Real.log 0.57 + Real.log (u - 1) :=
    Real.log_mul (by norm_num) hw.ne'
  have hc : Real.log (0.57 : ℝ) ≥ -0.57 := by
    have : (1 : ℝ) / 0.57 ≤ Real.exp 0.57 := by
      have := Real.sum_le_exp_of_nonneg (x := (0.57 : ℝ)) (by norm_num) 8
      have h : (1 : ℝ) / 0.57 ≤ ∑ i ∈ Finset.range 8, (0.57 : ℝ) ^ i / (i.factorial : ℝ) := by
        simp [Finset.sum_range_succ, Nat.factorial]; norm_num
      linarith
    have h2 : Real.log (1 / 0.57) ≤ 0.57 := by
      rw [Real.log_le_iff_le_exp (by norm_num)]; exact this
    rw [one_div, Real.log_inv] at h2; linarith
  rw [div_le_iff₀ (by linarith)]
  linarith

/-- Bill floor for `k >= 5` prime factors: `C(k,2) D - (k-1) tau >= 10 D - 4 tau`
whenever `0 <= D` and `tau <= 9D/2` (here `D ~ 1/2`, `tau = log_X n ~ 1`). -/
theorem bill_floor (k : ℕ) (hk : 5 ≤ k) (D τ : ℝ) (hD : 0 ≤ D) (hτ : τ ≤ 9 * D / 2) :
    10 * D - 4 * τ ≤ (k : ℝ) * (k - 1) / 2 * D - (k - 1) * τ := by
  have h5 : (5 : ℝ) ≤ k := by exact_mod_cast hk
  have : (k : ℝ) * (k - 1) / 2 * D - (k - 1) * τ - (10 * D - 4 * τ)
      = (k - 5) * (D * (k + 4) / 2 - τ) := by ring
  have h2 : 0 ≤ D * (k + 4) / 2 - τ := by
    nlinarith
  nlinarith [mul_nonneg (sub_nonneg.2 h5) h2]

/-- Final inequality of room 004: lower sieve minus Jensen bound exceeds `3.08 + 0.01`. -/
theorem twin_density_positive :
    (3.08 : ℝ) + 0.01 <
      4 * Real.log (5 / 2) -
        Real.log (5 / 2) * Real.log (7 / 2 - 3 / (2 * Real.log (5 / 2))) := by
  have := twin_margin
  linarith


/-! ## Room 005: switched tail (arithmetic only) -/

/-- Secant bound on `[0, 3/2]` for the four-factor integrand `1/(3+E)`. -/
theorem secant_bound (E : ℝ) (h0 : 0 ≤ E) (h1 : E ≤ 3 / 2) :
    1 / (3 + E) ≤ 1 / 3 - 2 * E / 27 := by
  rw [div_le_iff₀ (by linarith)]
  nlinarith [mul_nonneg h0 (sub_nonneg.2 h1)]

/-- Four factors on the simplex `sum y = 2`: `E = sum_{i<j} y_i y_j <= 3/2`. -/
theorem four_E_le (a b c d : ℝ) (hs : a + b + c + d = 2) :
    a * b + a * c + a * d + b * c + b * d + c * d ≤ 3 / 2 := by
  nlinarith [sq_nonneg (a - b), sq_nonneg (a - c), sq_nonneg (a - d),
    sq_nonneg (b - c), sq_nonneg (b - d), sq_nonneg (c - d)]

/-- `prod (1 + y_i) >= 3 + E` on the simplex `sum y = 2` (nonnegative `y`). -/
theorem four_prod_ge (a b c d : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d)
    (hs : a + b + c + d = 2) :
    3 + (a * b + a * c + a * d + b * c + b * d + c * d) ≤
      (1 + a) * (1 + b) * (1 + c) * (1 + d) := by
  have h3 : 0 ≤ a * b * c + a * b * d + a * c * d + b * c * d := by positivity
  have h4 : 0 ≤ a * b * c * d := by positivity
  nlinarith

/-- Five factors on `sum y = 1`: `prod (1 + y_i) >= 2`. -/
theorem five_prod_ge (a b c d e : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d)
    (he : 0 ≤ e) (hs : a + b + c + d + e = 1) :
    2 ≤ (1 + a) * (1 + b) * (1 + c) * (1 + d) * (1 + e) := by
  have h1 : 1 + a + b + c + d + e ≤ (1 + a) * (1 + b) * (1 + c) * (1 + d) * (1 + e) := by
    have key : ∀ x y : ℝ, 0 ≤ x → 0 ≤ y → 0 ≤ x → (1 + x) * (1 + y) ≥ 1 + x + y := by
      intro x y hx hy _; nlinarith [mul_nonneg hx hy]
    have s1 : (1 + a) * (1 + b) ≥ 1 + a + b := key a b ha hb ha
    have s2 : (1 + a) * (1 + b) * (1 + c) ≥ 1 + a + b + c := by
      have := key (a + b) c (by linarith) hc (by linarith)
      have h12 : (1 + a) * (1 + b) * (1 + c) ≥ (1 + (a + b)) * (1 + c) := by
        nlinarith [mul_nonneg ha hb, hc]
      linarith
    have s3 : (1 + a) * (1 + b) * (1 + c) * (1 + d) ≥ 1 + a + b + c + d := by
      have h12 : (1 + a) * (1 + b) * (1 + c) * (1 + d) ≥ (1 + (a + b + c)) * (1 + d) := by
        nlinarith [mul_nonneg ha hb, hc, hd, mul_nonneg (mul_nonneg ha hb) hd]
      nlinarith [mul_nonneg (add_nonneg (add_nonneg ha hb) hc) hd]
    have h12 : (1 + a) * (1 + b) * (1 + c) * (1 + d) * (1 + e) ≥ (1 + (a + b + c + d)) * (1 + e) := by
      nlinarith [mul_nonneg (by linarith : (0:ℝ) ≤ (1 + a) * (1 + b) * (1 + c) * (1 + d) - (1 + (a + b + c + d))) he]
    nlinarith [mul_nonneg (add_nonneg (add_nonneg (add_nonneg ha hb) hc) hd) he]
  linarith

/-- Tail constants of room 005: four-factor `11/135`, five-factor `1/960`. -/
theorem tail_constants :
    (6 * 2 ^ 3 / (24 * 6) : ℚ) * (1 / 3 - 2 / 27 * (6 / 5)) = 11 / 135 ∧
    (6 / 120 : ℚ) * (1 / 24) * (1 / 2) = 1 / 960 := by
  constructor <;> norm_num

/-- Mean of `E` on the simplex `sum y = 2` in four variables: `6 * (4/20) = 6/5`. -/
theorem mean_E_four : (6 : ℚ) * (2 ^ 2 * (1 / (4 * 5))) = 6 / 5 := by norm_num

/-- Reduction floor of room 005: `4 log 2 - 4 (11/135 + 1/960) > 2.44`. -/
theorem reduction_floor :
    (2.44 : ℝ) < 4 * Real.log 2 - 4 * (11 / 135 + 1 / 960) := by
  have := Real.log_two_gt_d9
  norm_num at this ⊢
  linarith

/-- Tight upper bound `log (5/2) < 0.9163`. -/
theorem log_five_halves_lt_tight : Real.log (5 / 2) < (0.9163 : ℝ) := by
  rw [Real.log_lt_iff_lt_exp (by norm_num)]
  have := Real.sum_le_exp_of_nonneg (x := (0.9163 : ℝ)) (by norm_num) 16
  have h : (5 / 2 : ℝ) < ∑ i ∈ Finset.range 16, (0.9163 : ℝ) ^ i / (i.factorial : ℝ) := by
    simp [Finset.sum_range_succ, Nat.factorial]; norm_num
  linarith

/-- `log (sqrt 10 - 1) < 0.7713`. -/
theorem log_sqrt_ten_sub_one_lt : Real.log (Real.sqrt 10 - 1) < (0.7713 : ℝ) := by
  have hs : Real.sqrt 10 < 3.1623 := by
    rw [Real.sqrt_lt' (by norm_num)]; norm_num
  have hs1 : (3 : ℝ) < Real.sqrt 10 := by
    rw [Real.lt_sqrt (by norm_num)]; norm_num
  rw [Real.log_lt_iff_lt_exp (by linarith)]
  have := Real.sum_le_exp_of_nonneg (x := (0.7713 : ℝ)) (by norm_num) 14
  have h : (2.1623 : ℝ) < ∑ i ∈ Finset.range 14, (0.7713 : ℝ) ^ i / (i.factorial : ℝ) := by
    simp [Finset.sum_range_succ, Nat.factorial]; norm_num
  linarith

/-- Benchmark of room 005: `log 5 + log(5/2) log(sqrt 10 - 1) < 2.32`. -/
theorem benchmark_lt :
    Real.log 5 + Real.log (5 / 2) * Real.log (Real.sqrt 10 - 1) < (2.32 : ℝ) := by
  have h2 := Real.log_two_lt_d9
  have h52 := log_five_halves_lt_tight
  have h5 : Real.log 5 = Real.log (5 / 2) + Real.log 2 := by
    rw [← Real.log_mul (by norm_num) (by norm_num)]; norm_num
  have hs1 : (3 : ℝ) < Real.sqrt 10 := by
    rw [Real.lt_sqrt (by norm_num)]; norm_num
  have hpos : 0 < Real.log (Real.sqrt 10 - 1) := Real.log_pos (by linarith)
  have hq := log_sqrt_ten_sub_one_lt
  have hb : 0 < Real.log (5 / 2) := Real.log_pos (by norm_num)
  nlinarith [mul_le_mul h52.le hq.le hpos.le (by norm_num)]

/-- Gap to the benchmark: `2.44 - 2.32 = 0.12` twin units. -/
theorem overshoot_gap : (2.44 : ℝ) - 2.32 = 0.12 := by norm_num

/-! ## Room 007: exponent window for the shift fibres -/

/-- `delta = 1/40`, `lambda = beta = 1/10`: window `delta < min`, `lambda + 2 beta < 1/3`;
the pair product `X^(2/3)` clears every `theta < 2/3`; the sieve parameter
`(lambda + 2 beta + xi - lambda)/beta = 2 + xi/beta` exceeds `2`. -/
theorem shift_fibre_window :
    (1 / 40 : ℚ) < min (1 / 10) (1 / 10) ∧ (1 / 10 : ℚ) + 2 * (1 / 10) < 1 / 3 ∧
    (∀ θ : ℚ, θ < 2 / 3 → θ < 1 / 3 + 1 / 3) ∧
    (∀ ξ : ℚ, 0 < ξ → 2 < ((1 / 10 + 2 * (1 / 10) + ξ) - 1 / 10) / (1 / 10)) := by
  refine ⟨by norm_num, by norm_num, fun θ h => by linarith, fun ξ hξ => ?_⟩
  rw [lt_div_iff₀ (by norm_num)]; linarith


/-! ## Room 008: disjoint shells and the exact contrast ratio -/

/-- Shell exponents of room 008 (k = 3): `e1 in I1`, `e2 in I2` and `e1+e2+e3 = 1` force
`e3` into `I3`, and every pair of the three primes has exponent sum `> 2/3 - 2 eps`. -/
theorem shell_triple (ε e1 e2 e3 : ℝ) (hε : 0 < ε)
    (h1 : 1 / 3 - ε < e1) (h1' : e1 < 1 / 3 - 0.6 * ε)
    (h2 : 1 / 3 - 0.4 * ε < e2) (h2' : e2 < 1 / 3 - 0.1 * ε) (hs : e1 + e2 + e3 = 1) :
    1 / 3 + 0.7 * ε < e3 ∧ e3 < 1 / 3 + 1.4 * ε ∧
    2 / 3 - 2 * ε < e1 + e2 ∧ 2 / 3 - 2 * ε < e1 + e3 ∧ 2 / 3 - 2 * ε < e2 + e3 := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> linarith

/-- The three shells are pairwise disjoint and ordered. -/
theorem shells_ordered (ε : ℝ) (hε : 0 < ε) :
    1 / 3 - 0.6 * ε < 1 / 3 - 0.4 * ε ∧ 1 / 3 - 0.1 * ε < 1 / 3 + 0.7 * ε := by
  constructor <;> linarith

/-- Shell primes exceed `X^delta`, `delta = 1/4 - eta`, once `eps < eta`. -/
theorem shell_above_delta (ε η : ℝ) (hε : 0 < ε) (hεη : ε < η) :
    1 / 4 - η < 1 / 3 - ε := by linarith

/-- Linear-sieve parameter `s = (1/2 - eta)/(1/4 - eta) > 2` for `0 < eta < 1/4`. -/
theorem sieve_s_gt_two (η : ℝ) (h0 : 0 < η) (h1 : η < 1 / 4) :
    2 < (1 / 2 - η) / (1 / 4 - η) := by
  rw [lt_div_iff₀ (by linarith)]; linarith

/-- Moments of the tent `v(u) = u(1-u)` on `(0,1)`: `M_k = 1/((k+2)(k+3))`.
Room 001's constant for two colors equals `-2/45` there (room 008, section 2). -/
theorem dens_tent : dens (fun k : ℕ => 1 / (((k : ℚ) + 2) * ((k : ℚ) + 3))) 2 = -(2 / 45) := by
  rw [dens_two]; norm_num

open intervalIntegral in
/-- `int_0^1 W(u) v'(u)^2 du = 9/140` for `v = u(1-u)`, with `W` of room 008. -/
theorem W_integral :
    ∫ u in (0:ℝ)..1, (u^3/12*(2-u)^2 + u^2/6*(2-u)^3 + u/24*(2-u)^4) * (1-2*u)^2 = 9/140 := by
  have h : ∀ u : ℝ, (u^3/12*(2-u)^2 + u^2/6*(2-u)^3 + u/24*(2-u)^4) * (1-2*u)^2
      = -(1/6)*u^7 + (3/2)*u^6 - (97/24)*u^5 + 3*u^4 + 2*u^3 - (8/3)*u^2 + (2/3)*u := by
    intro u; ring
  simp_rw [h]
  rw [intervalIntegral.integral_add, intervalIntegral.integral_sub, intervalIntegral.integral_add,
    intervalIntegral.integral_add, intervalIntegral.integral_sub, intervalIntegral.integral_add]
  all_goals first
    | (apply Continuous.intervalIntegrable; fun_prop)
    | (simp only [intervalIntegral.integral_const_mul, integral_pow]
       rw [intervalIntegral.integral_const_mul, integral_id]; norm_num)

/-- Contrast ratios of room 008: `R = 56/81`, ratio of E minus to E zero is `109/81`, of E minus to E plus is `109/53`. -/
theorem contrast_ratios :
    (2 / 45 : ℚ) / (9 / 140) = 56 / 81 ∧ 1 + (56 / 81 : ℚ) / 2 = 109 / 81 ∧
    (109 / 81 : ℚ) / (1 - (56 / 81) / 2) = 109 / 53 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-! ## Room 009: smooth-shift mass `1 - (3/2) eta^2 + (2/3) eta^3` -/

/-- Mass ratio `(4u^2 - (8/3)u^3)/(4/3) = 3u^2 - 2u^3`. -/
theorem prime_mass_ratio (u : ℝ) : (4 * u ^ 2 - 8 / 3 * u ^ 3) / (4 / 3) = 3 * u ^ 2 - 2 * u ^ 3 := by
  ring

/-- The integral `int_0^{1-u} 4u^2 + int_{1-u}^1 4(1-t)^2` collapses to `4u^2 - (8/3)u^3`. -/
theorem g_energy (u : ℝ) : 4 * u ^ 2 * (1 - u) + 4 * u ^ 3 / 3 = 4 * u ^ 2 - 8 / 3 * u ^ 3 := by
  ring

/-- Rough mass at `eta = 1, 1/2, 1/10` for `alpha = 0.008` (room 009 regime). -/
theorem rough_mass_values :
    (1 : ℚ) - 3 / 2 * 1 ^ 2 + 2 / 3 * 1 ^ 3 = 1 / 6 ∧
    (1 : ℚ) - 3 / 2 * (1 / 2) ^ 2 + 2 / 3 * (1 / 2) ^ 3 = 17 / 24 ∧
    (0.985 : ℚ) ≤ 1 - 3 / 2 * (1 / 10) ^ 2 + 2 / 3 * (1 / 10) ^ 3 ∧
    (0.166 : ℚ) ≤ 1 / 6 ∧ (0.708 : ℚ) ≤ 17 / 24 ∧
    (0.96 : ℚ) + 2 * 0.003 + 4 * 0.008 < 1 ∧
    (0.008 : ℚ) * (1 / 10) = 0.0008 ∧ (0.008 : ℚ) * (1 / 2) = 0.004 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- `theta > 1/3` and `theta + 2a + 4 alpha < 1` give `2 alpha < (1-theta)/2 < theta`. -/
theorem alpha_vs_theta (θ a α : ℝ) (hθ : 1 / 3 < θ) (ha : 0 < a) (hα : 0 < α)
    (h : θ + 2 * a + 4 * α < 1) : 2 * α < (1 - θ) / 2 ∧ (1 - θ) / 2 < θ := by
  constructor <;> linarith

/-! ## Room 011: the mod-5 local factor and the 5.90 threshold -/

/-- `L_5` has mean one over multiples of six; the avoidance probability is `3/5`. -/
theorem L5_facts :
    (1 / 5 : ℚ) * (5 / 3) + (4 / 5) * (5 / 6) = 1 ∧ (1 / 5 : ℚ) * 1 + (4 / 5) * (1 / 2) = 3 / 5 ∧
    (1 : ℚ) / (3 / 5) = 5 / 3 ∧ (1 / 2 : ℚ) / (3 / 5) = 5 / 6 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> norm_num

/-- `2.44 - sqrt 5.90 > 0.01`. -/
theorem threshold_sqrt : (0.01 : ℝ) < 2.44 - Real.sqrt 5.9 := by
  have : Real.sqrt 5.9 < 2.43 := by
    rw [Real.sqrt_lt' (by norm_num)]; norm_num
  linarith

/-- Log of the local product: `4 (5^-3 + 1/(4 * 25)) = 0.072`. -/
theorem local_log_bound : (4 : ℚ) * (1 / 5 ^ 3 + 1 / (4 * 5 ^ 2)) = 0.072 := by norm_num

/-- `exp 0.072 < 1.0756`. -/
theorem exp_072_lt : Real.exp 0.072 < 1.0756 := by
  have hx : |(0.072 : ℝ)| ≤ 1 := by rw [abs_of_pos (by norm_num)]; norm_num
  have h := Real.exp_bound (x := (0.072 : ℝ)) hx (n := 4) (by norm_num)
  have h2 := (abs_le.1 h).2
  simp [Finset.sum_range_succ, Nat.factorial, abs_of_pos] at h2
  norm_num at h2
  linarith

/-- `2.32^2 exp(0.072) < 5.79`, hence `< 5.90`. -/
theorem heuristic_product_lt : (2.32 : ℝ) ^ 2 * Real.exp 0.072 < 5.79 := by
  have := exp_072_lt
  nlinarith

/-! ## Room 012: window `delta + 2 beta < 1/2` -/

/-- `beta = 1/5`, `delta = 1/12`: pick `lambda = 1/11 in (delta, beta)` with
`lambda + 2 beta < 1/2`. The choice `lambda = beta` of room 007 would give `3/5 > 1/2`. -/
theorem window_012 :
    (1 / 12 : ℚ) < 1 / 5 ∧ (1 / 12 : ℚ) + 2 * (1 / 5) < 1 / 2 ∧
    (1 / 12 : ℚ) < 1 / 11 ∧ (1 / 11 : ℚ) + 2 * (1 / 5) < 1 / 2 ∧
    ¬ ((1 / 5 : ℚ) + 2 * (1 / 5) < 1 / 2) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> norm_num


/-! ## Room 013: local weight; room 014 and door 001: quadratic score -/

/-- Euler factor of `w_h` at a prime `p >= 5`: the sum over `p`-parts of `h` is exactly one. -/
theorem local_weight_factor (p : ℚ) (hp : 5 ≤ p) :
    (1 - 1 / p) * (p * (p - 3) / ((p - 1) * (p - 2)) + p / ((p - 1) * (p - 2))) = 1 := by
  have h1 : p ≠ 0 := by linarith
  have h2 : p - 1 ≠ 0 := by linarith
  have h3 : p - 2 ≠ 0 := by linarith
  field_simp
  ring

/-- Factors at `2` and `3`: `(1-1/p) * 1/(p-1) = 1/p`, so the product is `1/6`. -/
theorem local_weight_two_three :
    (1 - 1 / (2 : ℚ)) * (1 / (2 - 1)) * ((1 - 1 / (3 : ℚ)) * (1 / (3 - 1))) = 1 / 6 := by
  norm_num

/-- Door 001: the alternating sum over subsets of three parts kills every quadratic. -/
theorem third_difference_quadratic (c0 c1 c2 a b c : ℝ) :
    let h : ℝ → ℝ := fun x => c0 + c1 * x + c2 * x ^ 2
    h 0 - h a - h b - h c + h (a + b) + h (a + c) + h (b + c) - h (a + b + c) = 0 := by
  intro h; simp only [h]; ring

/-- Door 001: two residual parts, one per color, on `h = h0 - C x^2/2` score `-C s1 s2`. -/
theorem two_part_score (h0 C s1 s2 : ℝ) :
    let h : ℝ → ℝ := fun x => h0 - C * x ^ 2 / 2
    h 0 - h s1 - h s2 + h (s1 + s2) = -C * s1 * s2 := by
  intro h; simp only [h]; ring

open intervalIntegral in
/-- Door 001 reference density: `int_{s1+s2<=1} s1^2 s2^2 = 1/180` (scales as `(ca)^6`). -/
theorem simplex_s2s2 :
    ∫ x in (0:ℝ)..1, x ^ 2 * ∫ y in (0:ℝ)..(1 - x), y ^ 2 = 1 / 180 := by
  have h : ∀ x : ℝ, ∫ y in (0:ℝ)..(1 - x), y ^ 2 = (1 - x) ^ 3 / 3 := by
    intro x; rw [integral_pow]; norm_num
  simp_rw [h]
  have e : ∀ x : ℝ, x ^ 2 * ((1 - x) ^ 3 / 3)
      = (1 / 3) * x ^ 2 - x ^ 3 + x ^ 4 - (1 / 3) * x ^ 5 := by intro x; ring
  simp_rw [e]
  rw [intervalIntegral.integral_sub, intervalIntegral.integral_add, intervalIntegral.integral_sub]
  all_goals first
    | (apply Continuous.intervalIntegrable; fun_prop)
    | (simp only [intervalIntegral.integral_const_mul, integral_pow]; norm_num)

/-- Door 001: the Beta weight `Gamma(3) Gamma(3)/Gamma(7) = 4/720 = 1/180`. -/
theorem beta_weight : (2 * 2 : ℚ) / 720 = 1 / 180 := by norm_num

/-- Room 014: for `1/5 < b < 1/3` and `eps < 1/12` the bump support `s(1/2 +- eps)` sits inside the
convolution plateau `[b s, (1-b) s]`, so the rectangle integral is `b s * s^(-2) = b/s`. -/
theorem plateau_contains_support (b ε : ℝ) (hb : b < 1 / 3) (hε : ε < 1 / 12) :
    b ≤ 1 / 2 - ε ∧ 1 / 2 + ε ≤ 1 - b := by
  constructor <;> linarith

/-- Room 014: the plateau height times the unit-scaled square norm. -/
theorem plateau_value (b s : ℝ) (hs : 0 < s) : (b * s) * (s ^ 2)⁻¹ = b / s := by
  field_simp

/-- Room 014: support below `a` when `s < 2a/(1+2 eps)`. -/
theorem support_below_a (a s ε : ℝ) (hε : 0 ≤ ε) (h : s < 2 * a / (1 + 2 * ε)) :
    s * (1 / 2 + ε) < a := by
  rw [lt_div_iff₀ (by linarith)] at h
  nlinarith

/-- Room 014: `A <= 4 d` since `0 <= |1 - e^{i t}|^2 = 2 - 2 cos t <= 4`. -/
theorem chord_sq_bounds (t : ℝ) : 0 ≤ 2 - 2 * Real.cos t ∧ 2 - 2 * Real.cos t ≤ 4 := by
  constructor <;> linarith [Real.cos_le_one t, Real.neg_one_le_cos t]


/-! ## Room 016: k = 4 parity cube and window arithmetic -/

/-- Exponents `alpha = (1/4 - 3e, 1/4 - e, 1/4 + 0.8e, 1/4 + 3.2e)` sum to one, and the six pair
sums are sorted with consecutive gaps at least `0.4 e`. -/
theorem alpha_sums (ε : ℝ) (hε : 0 < ε) :
    (1 / 4 - 3 * ε) + (1 / 4 - ε) + (1 / 4 + 0.8 * ε) + (1 / 4 + 3.2 * ε) = 1 ∧
    ((1 / 4 - 3 * ε) + (1 / 4 - ε) = 1 / 2 - 4 * ε) ∧
    ((1 / 4 - 3 * ε) + (1 / 4 + 0.8 * ε) = 1 / 2 - 2.2 * ε) ∧
    ((1 / 4 - ε) + (1 / 4 + 0.8 * ε) = 1 / 2 - 0.2 * ε) ∧
    ((1 / 4 - 3 * ε) + (1 / 4 + 3.2 * ε) = 1 / 2 + 0.2 * ε) ∧
    ((1 / 4 - ε) + (1 / 4 + 3.2 * ε) = 1 / 2 + 2.2 * ε) ∧
    ((1 / 4 + 0.8 * ε) + (1 / 4 + 3.2 * ε) = 1 / 2 + 4 * ε) ∧
    (1 / 2 - 2.2 * ε) - (1 / 2 - 4 * ε) ≥ 0.4 * ε ∧
    (1 / 2 - 0.2 * ε) - (1 / 2 - 2.2 * ε) ≥ 0.4 * ε ∧
    (1 / 2 + 0.2 * ε) - (1 / 2 - 0.2 * ε) ≥ 0.4 * ε ∧
    (1 / 2 + 2.2 * ε) - (1 / 2 + 0.2 * ε) ≥ 0.4 * ε ∧
    (1 / 2 + 4 * ε) - (1 / 2 + 2.2 * ε) ≥ 0.4 * ε := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> linarith

/-- Triple exponents `1 - alpha_i` exceed `3/4 - 8 eps`. -/
theorem triple_exponents (ε : ℝ) (hε : 0 < ε) :
    3 / 4 - 8 * ε < 1 - (1 / 4 + 3.2 * ε) := by linarith

/-- Four bins at ratio `(1.001, 1.002)`: the product lies in `(1.004, 1.009)`. -/
theorem bin_product : (1.004 : ℝ) < 1.001 ^ 4 ∧ (1.002 : ℝ) ^ 4 < 1.009 := by
  constructor <;> norm_num

/-- Parity-cube indexing of room 016: all pair sums of the four bin indices are `+-x, +-y, +-z`. -/
theorem parity_cube (x y z : ℤ) (h : (x + y + z) % 2 = 0) :
    let a1 := (x + y + z) / 2
    let a2 := (x - y - z) / 2
    let a3 := (-x + y - z) / 2
    let a4 := (-x - y + z) / 2
    a1 + a2 + a3 + a4 = 0 ∧ a1 + a2 = x ∧ a3 + a4 = -x ∧
    a1 + a3 = y ∧ a2 + a4 = -y ∧ a1 + a4 = z ∧ a2 + a3 = -z := by
  intro a1 a2 a3 a4
  simp only [a1, a2, a3, a4]
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> omega

/-- Completions of a middle pair `(a3, a4)`: the free index `a1` ranges over an interval of
length `2M + 1 - |a3 - a4|`, between `M + 1` and `2M + 1` when `|a3 - a4| <= M`. -/
theorem completions_count (M a3 a4 : ℤ) (hM : 0 ≤ M) (h : |a3 - a4| ≤ M) :
    ((Finset.Icc (max (-M - a3) (-M - a4)) (min (M - a3) (M - a4))).card : ℤ)
      = 2 * M + 1 - |a3 - a4| := by
  rw [Int.card_Icc]
  rw [abs_le] at h
  rcases le_total a4 a3 with h1 | h1
  · rw [abs_of_nonneg (by omega)]; omega
  · rw [abs_of_nonpos (by omega)]; omega

/-- Row tallies of the `k = 4` assembly: `|A_+| = |A_-| = 12 |U_4|` and divisor `p_i` count `3 = 3`. -/
theorem k4_tallies : 6 + 6 = 1 + 8 + 3 ∧ 1 + 2 = 3 ∧ 4 * 2 = 8 ∧ 6 * 1 = 6 := by
  decide

/-- Window upgrade of room 016, section 1. -/
theorem window_016 (ε β : ℝ) :
    (2 * ε + 2 * (1 / 4 - 2 * ε) < 1 / 2 ↔ 0 < ε) ∧
    (β + 2 * β < 1 / 2 ↔ β < 1 / 6) ∧ (β + 2 * β < 1 / 3 ↔ β < 1 / 9) ∧
    (2 * β + 2 * β < 1 / 2 ↔ β < 1 / 8) ∧ (2 * β + 2 * β < 1 / 3 ↔ β < 1 / 12) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> constructor <;> intro h <;> linarith

/-- Room 016 section 3: the sine cutoff constant `pi^2/8 = 1.2337` beats `3/2`. -/
theorem sine_cutoff_constant : (1.23 : ℝ) < Real.pi ^ 2 / 8 ∧ Real.pi ^ 2 / 8 < 1.25 := by
  have h1 := Real.pi_gt_d2
  have h2 := Real.pi_lt_d2
  constructor <;> nlinarith

/-! ## Room 018: one Buchstab interval -/

/-- Saving per unit on `(1/5, 21/100]`: at least `2 rho/(0.21 * 0.30 * 0.31)`. -/
theorem buchstab_saving (t ρ : ℝ) (ht : 1 / 5 < t) (ht' : t ≤ 21 / 100) (hρ : 0 < ρ)
    (hρ' : ρ < 1 / 100) :
    2 * ρ / (0.21 * 0.30 * 0.31) ≤ 2 / (t * (1 / 2 - t)) - 2 / (t * (1 / 2 + ρ - t)) := by
  have h1 : 0 < t := by linarith
  have h2 : 0 < 1 / 2 - t := by linarith
  have h3 : 0 < 1 / 2 + ρ - t := by linarith
  have aux : ∀ u : ℝ, 0 < u → 2 / (t * u) - 2 / (t * (u + ρ)) = 2 * ρ / (t * u * (u + ρ)) := by
    intro u hu
    have : 0 < u + ρ := by linarith
    field_simp; ring
  have hd : 2 / (t * (1 / 2 - t)) - 2 / (t * (1 / 2 + ρ - t))
      = 2 * ρ / (t * (1 / 2 - t) * (1 / 2 + ρ - t)) := by
    have := aux (1 / 2 - t) h2
    have e : 1 / 2 - t + ρ = 1 / 2 + ρ - t := by ring
    rw [e] at this; exact this
  rw [hd]
  apply div_le_div_of_nonneg_left (by positivity) (by positivity)
  have e1 : t ≤ 0.21 := by linarith
  have e2 : 1 / 2 - t ≤ 0.30 := by linarith
  have e3 : 1 / 2 + ρ - t ≤ 0.31 := by linarith
  calc t * (1 / 2 - t) * (1 / 2 + ρ - t) ≤ 0.21 * 0.30 * (1 / 2 + ρ - t) := by
        apply mul_le_mul_of_nonneg_right _ h3.le
        exact mul_le_mul e1 e2 h2.le (by norm_num)
    _ ≤ 0.21 * 0.30 * 0.31 := by
        apply mul_le_mul_of_nonneg_left e3 (by norm_num)

/-- The interval length `1/100` times the saving constant exceeds one. -/
theorem saving_exceeds_one : (1 : ℝ) < 0.02 / (0.21 * 0.30 * 0.31) := by norm_num

/-- Deficit at `tau = 1/4 + rho/64`: `4 log((1/4 + rho/64)/(1/4 - rho/64)) <= 0.51 rho`. -/
theorem deficit_bound (ρ : ℝ) (hρ : 0 < ρ) (hρ' : ρ < 1 / 100) :
    4 * Real.log ((1 / 4 + ρ / 64) / (1 / 4 - ρ / 64)) ≤ 0.51 * ρ := by
  have hd : 0 < 1 / 4 - ρ / 64 := by linarith
  have hn : 0 < 1 / 4 + ρ / 64 := by linarith
  have h1 := Real.log_le_sub_one_of_pos (div_pos hn hd)
  have h2 : (1 / 4 + ρ / 64) / (1 / 4 - ρ / 64) - 1 = (ρ / 32) / (1 / 4 - ρ / 64) := by
    rw [div_sub_one hd.ne']; congr 1; ring
  have h3 : (ρ / 32) / (1 / 4 - ρ / 64) ≤ 0.1275 * ρ := by
    rw [div_le_iff₀ hd]; nlinarith
  linarith


/-! ## Room 019: five units per window; room 020: cycle blocks -/

/-- Room 019: `(K-11)(K-12) >= 0` for every integer `K`. -/
theorem window_product_nonneg (K : ℤ) : 0 ≤ (K - 11) * (K - 12) := by
  rcases le_or_gt K 11 with h | h
  · exact mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  · exact mul_nonneg (by omega) (by omega)

/-- Room 019: hence `K(K-1) >= 22 K - 132`. -/
theorem window_quadratic (K : ℤ) : 22 * K - 132 ≤ K * (K - 1) := by
  nlinarith [window_product_nonneg K]

/-- Room 019: from `(1/25) sum pi K(K-1) <= b` with `sum pi = 1`, `sum pi K = 5 S`:
`S <= (25 b + 132)/110`. -/
theorem window_mean_bound (b S m2 : ℝ) (h : m2 ≤ 25 * b) (hq : 22 * (5 * S) - 132 ≤ m2) :
    S ≤ (25 * b + 132) / 110 := by
  rw [le_div_iff₀ (by norm_num)]; linarith

/-- Room 019: `b = 5.40` gives `267/110 < 2.43`; the largest admissible `b` is above `5.42`. -/
theorem window_threshold :
    (25 * 5.40 + 132) / 110 = (267 : ℝ) / 110 ∧ (267 : ℝ) / 110 < 2.43 ∧
    (2.4425 : ℝ) - 267 / 110 > 0.01 ∧ (25 * 5.42 + 132) / 110 ≤ (2.4325 : ℝ) ∧
    (2.32 : ℝ) ^ 2 < 5.40 := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Exact tail value of room 005 is above `2.4424`, and `2.4424^2 > 5.90` (librarian's floor). -/
theorem floor_squared : (2.4424 : ℝ) < 4 * Real.log 2 - 4 * (11 / 135 + 1 / 960) ∧
    (5.90 : ℝ) < 2.4424 ^ 2 ∧ (2.4424 : ℝ) ^ 2 < 5.97 := by
  have := Real.log_two_gt_d9
  refine ⟨?_, ?_, ?_⟩
  · norm_num at this ⊢; linarith
  · norm_num
  · norm_num

/-- Cycle counts of `S_3`, `S_4`, `S_5` (cycles including fixed points): exactly `(k-1)!`
one-cycle rows and `k!/2` rows of odd cycle count, so a fraction `2/k` of plus rows is prime. -/
def cyc {k : ℕ} (σ : Equiv.Perm (Fin k)) : ℕ :=
  σ.cycleType.card + (Finset.univ.filter (fun i => σ i = i)).card

theorem cycle_counts_three :
    ((Finset.univ : Finset (Equiv.Perm (Fin 3))).filter (fun σ => cyc σ = 1)).card = 2 ∧
    ((Finset.univ : Finset (Equiv.Perm (Fin 3))).filter (fun σ => cyc σ % 2 = 1)).card = 3 := by
  decide +kernel

theorem cycle_counts_four :
    ((Finset.univ : Finset (Equiv.Perm (Fin 4))).filter (fun σ => cyc σ = 1)).card = 6 ∧
    ((Finset.univ : Finset (Equiv.Perm (Fin 4))).filter (fun σ => cyc σ % 2 = 1)).card = 12 ∧
    ((Finset.univ : Finset (Equiv.Perm (Fin 4))).filter (fun σ => cyc σ = 2)).card = 11 ∧
    ((Finset.univ : Finset (Equiv.Perm (Fin 4))).filter (fun σ => cyc σ = 3)).card = 6 ∧
    ((Finset.univ : Finset (Equiv.Perm (Fin 4))).filter (fun σ => cyc σ = 4)).card = 1 := by
  decide +kernel

theorem cycle_counts_five :
    ((Finset.univ : Finset (Equiv.Perm (Fin 5))).filter (fun σ => cyc σ = 1)).card = 24 ∧
    ((Finset.univ : Finset (Equiv.Perm (Fin 5))).filter (fun σ => cyc σ % 2 = 1)).card = 60 := by
  decide +kernel

/-- Fractions `(k-1)!/(k!/2) = 2/k` for `k = 3, 4, 5`, and block sizes `N = sum C(k,j)(j-1)!`. -/
theorem prime_fraction_blocks :
    (2 : ℚ) / 3 = 2 / 3 ∧ (6 : ℚ) / 12 = 2 / 4 ∧ (24 : ℚ) / 60 = 2 / 5 ∧
    (∑ j ∈ Finset.Icc 1 3, Nat.choose 3 j * (j - 1).factorial = 8) ∧
    (∑ j ∈ Finset.Icc 1 4, Nat.choose 4 j * (j - 1).factorial = 24) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> first | decide | norm_num

/-- Room 020 exponents: `E in (X^(2b/3), X^(3b/4))` exceeds `X^(b/2)` and `E^2 > X^b`, `E < X^b`. -/
theorem shift_prime_exponents (β : ℝ) (hβ : 0 < β) :
    β / 2 < 2 * β / 3 ∧ β < 2 * (2 * β / 3) ∧ 3 * β / 4 < β := by
  refine ⟨?_, ?_, ?_⟩ <;> linarith

/-- Room 020: a product covering `k-1` of the `k` labels exceeds `X^theta` when
`eps < ((k-1)/k - theta)/(k-1)`. -/
theorem cover_exponent (k : ℕ) (hk : 2 ≤ k) (θ ε : ℝ) (hθ : θ < 1 - 1 / k) (hε : 0 < ε)
    (hεk : ε * (k - 1) < (1 - 1 / k) - θ) :
    θ < (k - 1) * (1 / k - ε) := by
  have hk' : (2 : ℝ) ≤ k := by exact_mod_cast hk
  have hkpos : (0 : ℝ) < k := by linarith
  have : ((k : ℝ) - 1) * (1 / k) = 1 - 1 / k := by field_simp
  nlinarith


/-! ## Room 023: cycle converse -/

/-- Count of permutations of `Fin j` with `a` fixed points (small) and `b` longer cycles (large). -/
def cnt (j a b : ℕ) : ℕ :=
  ((Finset.univ : Finset (Equiv.Perm (Fin j))).filter
    (fun σ => (Finset.univ.filter (fun i => σ i = i)).card = a ∧ σ.cycleType.card = b)).card

/-- Signed right side of the triangular recurrence of room 023, in permutation counts. -/
def recRhs (j a b : ℕ) : ℤ :=
  ∑ i ∈ Finset.range (j + 1), ∑ l ∈ Finset.range (j + 1),
    if a ≤ i ∧ b ≤ l ∧ a + b + 2 ≤ i + l then
      (-1) ^ (i + l - a - b) * (Nat.choose i a : ℤ) * (Nat.choose l b : ℤ) * (cnt j i l : ℤ)
    else 0

/-- Room 023 recurrence `(b+1) P_{a,b+1} = sum ...` holds exactly for uniform permutations,
`j = 3` (counts, so the common factor `1/j!` cancels). -/
theorem cycle_recurrence_three : ∀ a ∈ Finset.range 4, ∀ b ∈ Finset.range 4,
    ((b + 1 : ℕ) : ℤ) * (cnt 3 a (b + 1) : ℤ) = recRhs 3 a b := by
  decide +kernel

theorem cycle_recurrence_four : ∀ a ∈ Finset.range 5, ∀ b ∈ Finset.range 5,
    ((b + 1 : ℕ) : ℤ) * (cnt 4 a (b + 1) : ℤ) = recRhs 4 a b := by
  decide +kernel

theorem cycle_recurrence_five : ∀ a ∈ Finset.range 6, ∀ b ∈ Finset.range 6,
    ((b + 1 : ℕ) : ℤ) * (cnt 5 a (b + 1) : ℤ) = recRhs 5 a b := by
  decide +kernel

/-- Single-cycle mass `(j-1)!` out of `j!` (probability `1/j`), all-small mass `1` (identity). -/
theorem single_cycle_and_identity :
    cnt 3 0 1 = 2 ∧ cnt 4 0 1 = 6 ∧ cnt 5 0 1 = 24 ∧ cnt 3 3 0 = 1 ∧ cnt 4 4 0 = 1 ∧
    cnt 5 5 0 = 1 := by
  decide +kernel

/-- `k = ceil(1/sigma)`: `1/k <= sigma < 1/(k-1)`, so a `u` with `sigma < u < 1/(k-1)` exists,
and `j u > 1`, `(k-1) u < 1` force `j >= k`. -/
theorem k_window (σ : ℝ) (h0 : 0 < σ) (h1 : σ < 1) :
    let k := ⌈1 / σ⌉₊
    (1 : ℝ) / k ≤ σ ∧ σ * ((k : ℝ) - 1) < 1 := by
  intro k
  have hpos : 0 < 1 / σ := by positivity
  have hk1 : 1 / σ ≤ k := Nat.le_ceil _
  have hk2 : (k : ℝ) < 1 / σ + 1 := Nat.ceil_lt_add_one hpos.le
  have hkpos : (0 : ℝ) < k := by linarith [one_div_pos.2 h0, one_lt_one_div h0 h1]
  constructor
  · rw [div_le_iff₀ hkpos]
    have : 1 ≤ σ * k := by
      have := mul_le_mul_of_nonneg_left hk1 h0.le
      rwa [mul_one_div_cancel h0.ne'] at this
    linarith
  · have := mul_lt_mul_of_pos_left hk2 h0
    rw [mul_add, mul_one_div_cancel h0.ne'] at this
    linarith

/-- With `(k-1) u < 1` and `j u > 1`, `j > k - 1`, hence `j >= k` for naturals. -/
theorem letters_ge_k (k j : ℕ) (u : ℝ) (hu : 0 < u) (hk : ((k : ℝ) - 1) * u < 1)
    (hj : 1 < (j : ℝ) * u) : k ≤ j := by
  by_contra h
  push Not at h
  have h' : (j : ℝ) ≤ (k : ℝ) - 1 := by
    have : j + 1 ≤ k := h
    have : ((j : ℝ) + 1) ≤ k := by exact_mod_cast this
    linarith
  nlinarith

/-- Plus prime fraction `(1/j)/(1/2) = 2/j <= 2/k` for `j >= k`. -/
theorem prime_fraction_le (k j : ℕ) (hk : 0 < k) (h : k ≤ j) :
    (1 : ℚ) / j / (1 / 2) ≤ 2 / k := by
  have hk' : (0 : ℚ) < k := by exact_mod_cast hk
  have hj' : (k : ℚ) ≤ j := by exact_mod_cast h
  have hj0 : (0 : ℚ) < j := by linarith
  have e : (1 : ℚ) / j / (1 / 2) = 2 / j := by field_simp
  rw [e, div_le_div_iff₀ hj0 hk']
  nlinarith

/-- Attainment margin: for `k >= 3`, `sigma < 1/(k-1) < 2/k`; for `k = 2`, `sigma < 1 = 2/k`. -/
theorem attain_margin (k : ℕ) (hk : 3 ≤ k) : (1 : ℚ) / (k - 1) < 2 / k := by
  have hk' : (3 : ℚ) ≤ k := by exact_mod_cast hk
  rw [div_lt_div_iff₀ (by linarith) (by linarith)]
  linarith


/-! ## Room 025 and door 002: coloring polynomial, cycle-index translation -/

/-- Chordal example (triangle `0,1,2` with pendant `3` on `1`), elimination order `3,0,1,2` with
later-neighbor counts `1,2,1,0`: proper colorings with `x` colors number `x (x-1)^2 (x-2)`. -/
theorem chordal_coloring_count : ∀ x ∈ Finset.range 6,
    (Finset.univ.filter (fun c : Fin 4 → Fin x =>
      c 0 ≠ c 1 ∧ c 0 ≠ c 2 ∧ c 1 ≠ c 2 ∧ c 1 ≠ c 3)).card = x * (x - 1) ^ 2 * (x - 2) := by
  decide +kernel

/-- Three factors that fit pairwise but overflow together: one hyperedge `{0,1,2}`, colorings with
not all three equal number `x^3 - x`, which vanishes at `x = 0, 1` and, with the sign
reversal, `z^3 - z` has a negative coefficient (room 025, last paragraph). -/
theorem hyperedge_coloring_count : ∀ x ∈ Finset.range 6,
    (Finset.univ.filter (fun c : Fin 3 → Fin x => ¬ (c 0 = c 1 ∧ c 1 = c 2))).card = x ^ 3 - x := by
  decide +kernel

/-- `z^3 - z = z (z-1)(z+1)`: roots `0, 1, -1`, coefficient of `z` is `-1 < 0`. -/
theorem cubic_roots (z : ℤ) : z ^ 3 - z = z * (z - 1) * (z + 1) := by ring

/-- Rising factorial: `prod_{j<k+1} (z + j) = z * prod_{j<k} (z + (j+1))`, and the cofactor at
`z = 0` is `k!`, so the coefficient of `z` in `prod_{j<k+1}(z+j)/(1+j)` is `k!/(k+1)! = 1/(k+1)`. -/
theorem rising_factorial_linear (k : ℕ) (z : ℝ) :
    ∏ j ∈ Finset.range (k + 1), (z + j) = z * ∏ j ∈ Finset.range k, (z + (j + 1)) ∧
    ∏ j ∈ Finset.range k, ((0 : ℝ) + (j + 1)) = (k.factorial : ℝ) := by
  constructor
  · rw [Finset.prod_range_succ']
    simp [mul_comm]
  · simp only [zero_add]
    exact_mod_cast Finset.prod_range_add_one_eq_factorial k

/-- Mass fraction `1/k`: `k!/ (k+1)! = 1/(k+1)`. -/
theorem factorial_ratio (k : ℕ) : ((k.factorial : ℚ)) / ((k + 1).factorial : ℚ) = 1 / (k + 1) := by
  rw [Nat.factorial_succ]; push_cast
  field_simp

/-- An extra Bernoulli factor `(z + d)/(1 + d)` with `d >= 0` cannot increase the coefficient of `z`
of a polynomial `P` with `P(0) = 0`: new linear coefficient `P_1 d/(1+d) <= P_1`. -/
theorem bernoulli_factor (P1 d : ℝ) (hP : 0 ≤ P1) (hd : 0 ≤ d) : (P1 * d + 0) / (1 + d) ≤ P1 := by
  rw [div_le_iff₀ (by linarith)]; nlinarith

/-- Door 002: translation `p_i -> p_i - 1` sends `h_n` to `h_n - h_{n-1}` (cycle indices, `n <= 4`). -/
theorem cycle_index_translation (p1 p2 p3 p4 : ℚ) :
    let h1 := fun (a : ℚ) => a
    let h2 := fun (a b : ℚ) => (a ^ 2 + b) / 2
    let h3 := fun (a b c : ℚ) => (a ^ 3 + 3 * a * b + 2 * c) / 6
    let h4 := fun (a b c d : ℚ) => (a ^ 4 + 6 * a ^ 2 * b + 3 * b ^ 2 + 8 * a * c + 6 * d) / 24
    h1 (p1 - 1) = h1 p1 - 1 ∧
    h2 (p1 - 1) (p2 - 1) = h2 p1 p2 - h1 p1 ∧
    h3 (p1 - 1) (p2 - 1) (p3 - 1) = h3 p1 p2 p3 - h2 p1 p2 ∧
    h4 (p1 - 1) (p2 - 1) (p3 - 1) (p4 - 1) = h4 p1 p2 p3 p4 - h3 p1 p2 p3 := by
  intro h1 h2 h3 h4
  refine ⟨?_, ?_, ?_, ?_⟩ <;> simp only [h1, h2, h3, h4] <;> ring

/-- Door 002: plus prime fraction `2 c / M <= 2 / ceil(M/s)` when `c <= M / ceil(M/s)`. -/
theorem door002_cap (c M q : ℚ) (hM : 0 < M) (hq : 0 < q) (hc : c ≤ M / q) : 2 * c / M ≤ 2 / q := by
  rw [div_le_div_iff₀ hM hq]
  have := mul_le_mul_of_nonneg_left hc (by positivity : (0 : ℚ) ≤ 2 * q)
  have e : 2 * q * (M / q) = 2 * M := by field_simp
  nlinarith


/-! ## Room 027: at most `k + 2` factors -/

/-- Coefficients of `z (z+1)...(z+k-1) (A + B z + C z^2)` for `k = 3, 4, 5`: the `z`-coefficient is
`(k-1)! A`, the top two are `B + C C(k,2)` and `C`. -/
theorem quad_coeffs (z A B C : ℤ) :
    z * (z + 1) * (z + 2) * (A + B * z + C * z ^ 2)
      = 2 * A * z + (3 * A + 2 * B) * z ^ 2 + (A + 3 * B + 2 * C) * z ^ 3
        + (B + 3 * C) * z ^ 4 + C * z ^ 5 ∧
    z * (z + 1) * (z + 2) * (z + 3) * (A + B * z + C * z ^ 2)
      = 6 * A * z + (11 * A + 6 * B) * z ^ 2 + (6 * A + 11 * B + 6 * C) * z ^ 3
        + (A + 6 * B + 11 * C) * z ^ 4 + (B + 6 * C) * z ^ 5 + C * z ^ 6 ∧
    z * (z + 1) * (z + 2) * (z + 3) * (z + 4) * (A + B * z + C * z ^ 2)
      = 24 * A * z + (50 * A + 24 * B) * z ^ 2 + (35 * A + 50 * B + 24 * C) * z ^ 3
        + (10 * A + 35 * B + 50 * C) * z ^ 4 + (A + 10 * B + 35 * C) * z ^ 5
        + (B + 10 * C) * z ^ 6 + C * z ^ 7 := by
  refine ⟨?_, ?_, ?_⟩ <;> ring

/-- General `k`: with `f = (k-1)!`, `k f (A+B+C) = 1`, `P1 = f A`, `P_{k+1} = B + C(k,2) C`,
`P_{k+2} = C`: the cap `P1 <= 1/k` is equivalent to `P_{k+1} >= (C(k,2) - 1) P_{k+2}`. -/
theorem cap_iff (k f A B C : ℝ) (hk : 0 < k) (hf : 0 < f) (h1 : k * f * (A + B + C) = 1) :
    f * A ≤ 1 / k ↔ (k * (k - 1) / 2 - 1) * C ≤ B + (k * (k - 1) / 2) * C := by
  have hA : f * A = 1 / k - f * (B + C) := by
    have : A = 1 / (k * f) - (B + C) := by
      field_simp; linarith
    rw [this]; field_simp
  rw [hA]
  constructor
  · intro h
    have : 0 ≤ f * (B + C) := by linarith
    have h2 : 0 ≤ B + C := by
      by_contra hneg; push Not at hneg
      nlinarith [mul_pos hf (neg_pos.2 hneg)]
    linarith
  · intro h
    have : 0 ≤ B + C := by linarith
    nlinarith [mul_nonneg hf.le this]

/-- Pigeonhole for the three candidate light-pair complements: nonnegative sum `< 3`. -/
theorem deficit_pigeon (a b c : ℝ) (h : a + b + c < 3) : a < 1 ∨ b < 1 ∨ c < 1 := by
  by_contra hh
  push Not at hh
  linarith [hh.1, hh.2.1, hh.2.2]

/-- Deficits of `k + 2` weights `<= 1` with total weight `> k - 1` sum below `3`. -/
theorem deficit_total (k S : ℝ) (hS : k - 1 < S) : (k + 2) - S < 3 := by linarith

/-- Light-pair bounds `10, (N-1)+3, 2N-3` with `N = k + 2` are at most `2k + 2` for `k >= 4`,
and `C(k+2, 2) - (2k + 2) = C(k, 2) - 1`. -/
theorem light_pair_bounds (k : ℕ) (hk : 4 ≤ k) :
    10 ≤ 2 * k + 2 ∧ (k + 2 - 1) + 3 ≤ 2 * k + 2 ∧ 2 * (k + 2) - 3 ≤ 2 * k + 2 ∧
    (((k : ℚ) + 2) * (k + 1) / 2 - (2 * k + 2) = k * (k - 1) / 2 - 1) := by
  refine ⟨by omega, by omega, by omega, by ring⟩

/-- Room 027, `k = 3`: `10 P5 - V <= 3 P4` and `V <= P4` give `P4 >= (5/2) P5 >= 2 P5`. -/
theorem k3_closing (P4 P5 V : ℝ) (h5 : 0 ≤ P5) (h1 : 10 * P5 - V ≤ 3 * P4) (h2 : V ≤ P4) :
    5 / 2 * P5 ≤ P4 ∧ (3 * (3 - 1) / 2 - 1) * P5 ≤ P4 := by
  constructor <;> linarith

/-- Four factors of total weight above two: complementary pairs cannot both be light. -/
theorem four_factor_light (w1 w2 w3 w4 : ℝ) (h : 2 < w1 + w2 + w3 + w4) :
    ¬ (w1 + w2 ≤ 1 ∧ w3 + w4 ≤ 1) ∧ ¬ (w1 + w3 ≤ 1 ∧ w2 + w4 ≤ 1) ∧
    ¬ (w1 + w4 ≤ 1 ∧ w2 + w3 ≤ 1) := by
  refine ⟨?_, ?_, ?_⟩ <;> intro hh <;> linarith [hh.1, hh.2]


/-! ## Room 029: universal vertices and the root bound -/

/-- Weight example: `0 < a`, `n <= N`, `7 (N - k + 1) <= a N` and `a t < n - k + 1` give
`7 t < n`, hence `s = n - t >= 6 t`. -/
theorem universal_majority (a n N k t : ℝ) (ha : 0 < a) (ha1 : a ≤ 1) (hn : n ≤ N)
    (hN : 7 * (N - k + 1) ≤ a * N) (ht : a * t < n - k + 1) : 6 * t ≤ n - t := by
  have h1 : 7 * (n - k + 1) ≤ a * n := by nlinarith
  have h2 : a * (7 * t) < a * n := by nlinarith
  have h3 : 7 * t < n := lt_of_mul_lt_mul_left h2 ha.le
  linarith

/-- `C(m,j) j! <= m^j`. -/
theorem choose_mul_factorial_le_pow (m j : ℕ) : m.choose j * j.factorial ≤ m ^ j := by
  rw [mul_comm, ← Nat.descFactorial_eq_factorial_mul_choose]
  exact Nat.descFactorial_le_pow m j

/-- Geometric sum `sum_{j=1}^{m} (1/3)^j <= 1/2`. -/
theorem geom_third (m : ℕ) : ∑ j ∈ Finset.Icc 1 m, ((1 : ℝ) / 3) ^ j ≤ 1 / 2 := by
  have key : ∀ m : ℕ, ∑ j ∈ Finset.Icc 1 m, ((1 : ℝ) / 3) ^ j = (1 - (1 / 3) ^ m) / 2 := by
    intro m
    induction m with
    | zero => simp
    | succ n ih =>
      rw [Finset.sum_Icc_succ_top (by omega), ih]
      ring
  rw [key]
  have : (0 : ℝ) ≤ (1 / 3) ^ m := by positivity
  linarith

/-- Root-bound step of room 029: if `m x <= 1/3` then `sum_{j=1}^m C(m,j) j! x^j <= 1/2`
(here `x = 2/|q|` and `|q| > 6 m`). -/
theorem root_sum_bound (m : ℕ) (x : ℝ) (hx : 0 ≤ x) (hmx : (m : ℝ) * x ≤ 1 / 3) :
    ∑ j ∈ Finset.Icc 1 m, (m.choose j : ℝ) * (j.factorial : ℝ) * x ^ j ≤ 1 / 2 := by
  refine le_trans (Finset.sum_le_sum fun j _ => ?_) (geom_third m)
  have h1 : (m.choose j : ℝ) * (j.factorial : ℝ) ≤ (m : ℝ) ^ j := by
    exact_mod_cast choose_mul_factorial_le_pow m j
  calc (m.choose j : ℝ) * (j.factorial : ℝ) * x ^ j ≤ (m : ℝ) ^ j * x ^ j :=
        mul_le_mul_of_nonneg_right h1 (by positivity)
    _ = ((m : ℝ) * x) ^ j := by rw [mul_pow]
    _ ≤ (1 / 3) ^ j := pow_le_pow_left₀ (by positivity) hmx j

/-- `|q| > 6 m` gives `m * (2/|q|) <= 1/3`. -/
theorem root_threshold (m : ℕ) (q : ℝ) (hq : 6 * (m : ℝ) < q) : (m : ℝ) * (2 / q) ≤ 1 / 3 := by
  have hm : (0 : ℝ) ≤ m := by positivity
  have hq0 : 0 < q := by linarith
  rw [← mul_div_assoc, div_le_div_iff₀ hq0 (by norm_num)]
  nlinarith

/-- Linear coefficient of the falling factorial: `prod_{i<j} (0 - (i+1)) = (-1)^j j!`, so a
partition into `j+1` allowed blocks contributes `(-1)^j j!` to `[q] chi`. -/
theorem falling_linear_coeff (j : ℕ) :
    ∏ i ∈ Finset.range j, ((0 : ℝ) - ((i : ℝ) + 1)) = (-1) ^ j * (j.factorial : ℝ) := by
  induction j with
  | zero => simp
  | succ n ih =>
    rw [Finset.prod_range_succ, ih, Nat.factorial_succ]
    push_cast
    ring

/-- Sign reversal: `prod_{i<s} (-z - i) = (-1)^s prod_{i<s} (z + i)` (room 029, shifted summand). -/
theorem falling_to_rising (s : ℕ) (z : ℝ) :
    ∏ i ∈ Finset.range s, (-z - (i : ℝ)) = (-1) ^ s * ∏ i ∈ Finset.range s, (z + (i : ℝ)) := by
  induction s with
  | zero => simp
  | succ n ih =>
    rw [Finset.prod_range_succ, Finset.prod_range_succ, ih]
    ring

/-- Conjugate pair of roots in the open left half-plane: `(z-r)(z-conj r) = z^2 - 2a z + a^2 + b^2`
has positive coefficients when `a < 0`. -/
theorem conjugate_pair_positive (a b z : ℝ) (ha : a < 0) :
    (z - a) ^ 2 + b ^ 2 = z ^ 2 + (-2 * a) * z + (a ^ 2 + b ^ 2) ∧ 0 < -2 * a ∧
    0 < a ^ 2 + b ^ 2 := by
  refine ⟨by ring, by linarith, by nlinarith [sq_pos_of_neg ha, sq_nonneg b]⟩

/-- Shift: roots `r` of `chi_T` with `|r| <= 6(t-1)` give `z = -r - s` with real part `< 0`
once `s >= 6 t`. -/
theorem shift_left_half_plane (re_r t s : ℝ) (hr : |re_r| ≤ 6 * (t - 1)) (hs : 6 * t ≤ s) :
    -re_r - s < 0 := by
  have := neg_abs_le re_r
  have := le_abs_self re_r
  linarith


/-! ## Rooms 031, 032 and door 003: weights and constants -/

/-- Room 031/032 example: with `eps = 1/(10k)`, `k >= 12`, `1 <= h <= k/12`, the total weight
`W = k - (2k + 2 - 4.5 h) eps` lies in `(k - 1, k)`. -/
theorem example_total_weight (k h : ℝ) (hk : 12 ≤ k) (h1 : 1 ≤ h) (h2 : h ≤ k / 12) :
    (k - 1) * (1 - 2 / (10 * k)) + (1 - 5 / (10 * k)) + 1 / (10 * k) + h * (4.5 / (10 * k))
      = k - (2 * k + 2 - 4.5 * h) * (1 / (10 * k)) ∧
    k - 1 < k - (2 * k + 2 - 4.5 * h) * (1 / (10 * k)) ∧
    k - (2 * k + 2 - 4.5 * h) * (1 / (10 * k)) < k := by
  have hk0 : 0 < k := by linarith
  have hpos : 0 < 1 / (10 * k) := by positivity
  refine ⟨by field_simp; ring, ?_, ?_⟩
  · have e : (2 * k + 2 - 4.5 * h) * (1 / (10 * k)) < 1 := by
      rw [mul_one_div, div_lt_one (by positivity)]; nlinarith
    linarith
  · have : 0 < (2 * k + 2 - 4.5 * h) * (1 / (10 * k)) := by
      apply mul_pos _ hpos; nlinarith
    linarith

/-- The pair-fitting pattern of the example, in units of `eps`: buffer `1 - 5 eps` fits with one
tiny vertex but not with two; `1 - 2 eps` is joined to every `4.5 eps` vertex. -/
theorem example_pair_pattern (ε : ℝ) (hε : 0 < ε) :
    (1 - 5 * ε) + 4.5 * ε < 1 ∧ (1 - 5 * ε) + ε + 4.5 * ε > 1 ∧ (1 - 5 * ε) + 4.5 * ε + 4.5 * ε > 1 ∧
    (1 - 2 * ε) + ε < 1 ∧ (1 - 2 * ε) + 4.5 * ε > 1 := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> linarith

/-- No tiny subset sum `(a + 4.5 b) eps` equals the spare capacities `2 eps` or `5 eps`. -/
theorem no_tiny_fill (a b : ℕ) (ha : a ≤ 1) : 2 * a + 9 * b ≠ 4 ∧ 2 * a + 9 * b ≠ 10 := by
  omega

/-- Geometric partial sums `sum_{j=1}^m y^j <= y/(1-y)` for `0 <= y < 1`. -/
theorem geom_partial (y : ℝ) (h0 : 0 ≤ y) (h1 : y < 1) (m : ℕ) :
    ∑ j ∈ Finset.Icc 1 m, y ^ j ≤ y / (1 - y) := by
  have hne : 1 - y ≠ 0 := by linarith
  have key : ∀ m : ℕ, ∑ j ∈ Finset.Icc 1 m, y ^ j = y * (1 - y ^ m) / (1 - y) := by
    intro m
    induction m with
    | zero => simp
    | succ n ih =>
      rw [Finset.sum_Icc_succ_top (by omega), ih]
      field_simp
      ring
  rw [key]
  have hp : 0 ≤ y ^ m := by positivity
  have h1y : 0 < 1 - y := by linarith
  rw [div_le_div_iff_of_pos_right h1y]
  nlinarith

/-- Room 031's bound `13/15`: at `x = h/k = 1/12` the series
`sum_{r>=2} 2^(r+1) (x^(r-1) + x^r) = 4 (1+x) * (2x/(1-2x)) = 13/15` exactly (tight). -/
theorem room031_series : (4 : ℚ) * (1 + 1 / 12) * ((2 * (1 / 12)) / (1 - 2 * (1 / 12))) = 13 / 15 := by
  norm_num

/-- Door 003: `x = 15 (t-1)/(11 |q|) < 2/5` once `|q| > 75 (t-1)/22`; at `x = 2/5`,
`1 - x^2/(1-x) = 11/15`; and `(15/11)(5/3) = 25/11 < 75/22`. -/
theorem door003_constants :
    (15 : ℚ) * 22 / (11 * 75) = 2 / 5 ∧ 1 - (2 / 5 : ℚ) ^ 2 / (1 - 2 / 5) = 11 / 15 ∧
    (15 : ℚ) / 11 * (5 / 3) = 25 / 11 ∧ (25 : ℚ) / 11 < 75 / 22 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Monotone step: for `0 <= x <= 2/5`, `1 - x^2/(1-x) >= 11/15`. -/
theorem door003_monotone (x : ℝ) (h0 : 0 ≤ x) (h1 : x ≤ 2 / 5) : 11 / 15 ≤ 1 - x ^ 2 / (1 - x) := by
  have : 0 < 1 - x := by linarith
  have e : x ^ 2 / (1 - x) ≤ 4 / 15 := by
    rw [div_le_iff₀ this]; nlinarith
  linarith

end Conf2Round04Island1
