import Mathlib

/-!
# Round 5, Island 1 (live scribe, quorum-trellis)

Arithmetic of room 001 (littlewood-4, joint Cauchy): the lower constant
`2/b log((b-0.265)/0.265) + J(b) - J(c) > 0.024` with `b = 0.49998`, `c = 0.55999`,
`J(v) = 2/v log(0.24 (v-0.15) / (0.15 (v-0.24)))`, and the exponent bookkeeping for `lambda = 10^-5`.
Analytic steps (Maynard II Prop. 8.2, Lichtman) are not formalized.
-/

namespace Conf2Round05Island1

/-- Room 001 function `J(v) = 2/v * log (0.24 (v-0.15) / (0.15 (v-0.24)))`. -/
noncomputable def J (v : ℝ) : ℝ :=
  2 / v * Real.log (0.24 * (v - 0.15) / (0.15 * (v - 0.24)))

/-- Lower bound for `log x` from an upper bound for `exp L` (Taylor remainder, `|L| <= 1`). -/
theorem log_gt_of_exp_bound (x L : ℝ) (hx : 0 < x) (hL : |L| ≤ 1)
    (h : ∑ i ∈ Finset.range 12, L ^ i / (i.factorial : ℝ) +
      |L| ^ 12 * ((12 : ℕ).succ / ((12 : ℕ).factorial * 12 : ℝ)) < x) :
    L < Real.log x := by
  rw [Real.lt_log_iff_exp_lt hx]
  have := Real.exp_bound hL (n := 12) (by norm_num)
  have h2 := (abs_le.1 this).2
  linarith

/-- Upper bound for `log x` from a lower Taylor bound for `exp L`, `L >= 0`. -/
theorem log_lt_of_exp_bound (x L : ℝ) (hx : 0 < x) (hL : 0 ≤ L)
    (h : x < ∑ i ∈ Finset.range 12, L ^ i / (i.factorial : ℝ)) :
    Real.log x < L := by
  rw [Real.log_lt_iff_lt_exp hx]
  have := Real.sum_le_exp_of_nonneg hL 12
  linarith

/-- `log (0.8867...) > -0.12024`, argument `(b - 0.265)/0.265` at `b = 0.49998`. -/
theorem log_r1_gt : (-0.12024 : ℝ) < Real.log ((0.49998 - 0.265) / 0.265) := by
  apply log_gt_of_exp_bound _ _ (by norm_num) (by norm_num [abs_of_neg])
  rw [abs_of_neg (by norm_num)]
  simp [Finset.sum_range_succ, Nat.factorial]
  norm_num

/-- `log (2.1538...) > 0.76727`, the `J(b)` argument at `b = 0.49998`. -/
theorem log_r2_gt :
    (0.76727 : ℝ) < Real.log (0.24 * (0.49998 - 0.15) / (0.15 * (0.49998 - 0.24))) := by
  apply log_gt_of_exp_bound _ _ (by norm_num) (by norm_num [abs_of_pos])
  rw [abs_of_pos (by norm_num)]
  simp [Finset.sum_range_succ, Nat.factorial]
  norm_num

/-- `log (2.0500...) < 0.71785`, the `J(c)` argument at `c = 0.55999`. -/
theorem log_r3_lt :
    Real.log (0.24 * (0.55999 - 0.15) / (0.15 * (0.55999 - 0.24))) < (0.71785 : ℝ) := by
  apply log_lt_of_exp_bound _ _ (by norm_num) (by norm_num)
  simp [Finset.sum_range_succ, Nat.factorial]
  norm_num

/-- Room 001 lower constant: exceeds `0.024` (numerically `0.024501...`). -/
theorem lower_constant :
    (0.024 : ℝ) < 2 / 0.49998 * Real.log ((0.49998 - 0.265) / 0.265) + J 0.49998 - J 0.55999 := by
  unfold J
  have h1 := log_r1_gt
  have h2 := log_r2_gt
  have h3 := log_r3_lt
  have a : (0 : ℝ) < 2 / 0.49998 := by norm_num
  have c : (0 : ℝ) < 2 / 0.55999 := by norm_num
  have e1 := mul_lt_mul_of_pos_left h1 a
  have e2 := mul_lt_mul_of_pos_left h2 a
  have e3 := mul_lt_mul_of_pos_left h3 c
  norm_num at e1 e2 e3 ⊢
  linarith

/-- Exponent bookkeeping: `b = 0.49999 - lambda`, `c = 0.56 - lambda` for `lambda = 10^-5`,
and the level `0.55 - lambda`. -/
theorem exponent_bookkeeping :
    (0.49999 : ℝ) - 0.00001 = 0.49998 ∧ (0.56 : ℝ) - 0.00001 = 0.55999 ∧
      (0.55 : ℝ) - 0.00001 = 0.54999 := by
  norm_num

/-! ## Room 003: eight-row lower constant at `lambda = 0.005` -/

/-- Lower bound `0.6931471 + L < log x` from `exp L` bound at `x / 2`. -/
theorem log_gt_half (x L : ℝ) (hx : 0 < x) (hL : |L| ≤ 1)
    (h : ∑ i ∈ Finset.range 12, L ^ i / (i.factorial : ℝ) +
      |L| ^ 12 * ((12 : ℕ).succ / ((12 : ℕ).factorial * 12 : ℝ)) < x / 2) :
    (0.6931471 : ℝ) + L < Real.log x := by
  have h1 := log_gt_of_exp_bound (x / 2) L (by positivity) hL h
  have h2 := Real.log_two_gt_d9
  have h3 : Real.log x = Real.log 2 + Real.log (x / 2) := by
    rw [← Real.log_mul (by norm_num) (by positivity)]
    congr 1
    ring
  linarith

/-- Row term `2/c * log (r (c-l) / (l (c-r)))` of room 003. -/
noncomputable def rowTerm (l r c : ℝ) : ℝ := 2 / c * Real.log (r * (c - l) / (l * (c - r)))

/-- `log ((b - 0.13)/0.13) > 0.6931471 + 0.3391882` at `b = 0.49499`. -/
theorem log_b_gt : (0.6931471 : ℝ) + 0.3391882 < Real.log ((0.49499 - 0.13) / 0.13) := by
  apply log_gt_half _ _ (by norm_num) (by rw [abs_of_pos (by norm_num)]; norm_num)
  rw [abs_of_pos (by norm_num)]
  simp [Finset.sum_range_succ, Nat.factorial]
  norm_num

/-- Row 1: `log < 0.0608689`. -/
theorem log_row1_lt :
    Real.log (0.136 * (0.514 - 0.130) / (0.130 * (0.514 - 0.136))) < (0.0608689 : ℝ) := by
  apply log_lt_of_exp_bound _ _ (by norm_num) (by norm_num)
  simp [Finset.sum_range_succ, Nat.factorial]
  norm_num

/-- Row 2: `log < 0.0677562`. -/
theorem log_row2_lt :
    Real.log (0.143 * (0.538 - 0.136) / (0.136 * (0.538 - 0.143))) < (0.0677562 : ℝ) := by
  apply log_lt_of_exp_bound _ _ (by norm_num) (by norm_num)
  simp [Finset.sum_range_succ, Nat.factorial]
  norm_num

/-- Row 3: `log < 0.1708206`. -/
theorem log_row3_lt :
    Real.log (0.162 * (0.565 - 0.143) / (0.143 * (0.565 - 0.162))) < (0.1708206 : ℝ) := by
  apply log_lt_of_exp_bound _ _ (by norm_num) (by norm_num)
  simp [Finset.sum_range_succ, Nat.factorial]
  norm_num

/-- Row 4: `log < 0.1660485`. -/
theorem log_row4_lt :
    Real.log (0.182 * (0.575 - 0.162) / (0.162 * (0.575 - 0.182))) < (0.1660485 : ℝ) := by
  apply log_lt_of_exp_bound _ _ (by norm_num) (by norm_num)
  simp [Finset.sum_range_succ, Nat.factorial]
  norm_num

/-- Row 5: `log < 0.3537213`. -/
theorem log_row5_lt :
    Real.log (0.229 * (0.585 - 0.182) / (0.182 * (0.585 - 0.229))) < (0.3537213 : ℝ) := by
  apply log_lt_of_exp_bound _ _ (by norm_num) (by norm_num)
  simp [Finset.sum_range_succ, Nat.factorial]
  norm_num

/-- Row 6: `log < 0.1071214`. -/
theorem log_row6_lt :
    Real.log (0.244 * (0.580 - 0.229) / (0.229 * (0.580 - 0.244))) < (0.1071214 : ℝ) := by
  apply log_lt_of_exp_bound _ _ (by norm_num) (by norm_num)
  simp [Finset.sum_range_succ, Nat.factorial]
  norm_num

/-- Row 7: `log < 0.1060361`. -/
theorem log_row7_lt :
    Real.log (0.259 * (0.575 - 0.244) / (0.244 * (0.575 - 0.259))) < (0.1060361 : ℝ) := by
  apply log_lt_of_exp_bound _ _ (by norm_num) (by norm_num)
  simp [Finset.sum_range_succ, Nat.factorial]
  norm_num

/-- Row 8: `log < 0.1490576`. -/
theorem log_row8_lt :
    Real.log (0.280 * (0.565 - 0.259) / (0.259 * (0.565 - 0.280))) < (0.1490576 : ℝ) := by
  apply log_lt_of_exp_bound _ _ (by norm_num) (by norm_num)
  simp [Finset.sum_range_succ, Nat.factorial]
  norm_num

/-- Room 003 lower constant (numerically `0.02503365`) exceeds `0.024`. -/
theorem lower_constant_r5 :
    (0.024 : ℝ) < 2 / 0.49499 * Real.log ((0.49499 - 0.13) / 0.13) -
      (rowTerm 0.130 0.136 0.514 +
       rowTerm 0.136 0.143 0.538 +
       rowTerm 0.143 0.162 0.565 +
       rowTerm 0.162 0.182 0.575 +
       rowTerm 0.182 0.229 0.585 +
       rowTerm 0.229 0.244 0.580 +
       rowTerm 0.244 0.259 0.575 +
       rowTerm 0.259 0.280 0.565) := by
  unfold rowTerm
  have hb := log_b_gt
  have h1 := log_row1_lt
  have h2 := log_row2_lt
  have h3 := log_row3_lt
  have h4 := log_row4_lt
  have h5 := log_row5_lt
  have h6 := log_row6_lt
  have h7 := log_row7_lt
  have h8 := log_row8_lt
  have a : (0 : ℝ) < 2 / 0.49499 := by norm_num
  have eb := mul_lt_mul_of_pos_left hb a
  have e1 := mul_lt_mul_of_pos_left h1 (show (0:ℝ) < 2 / 0.514 by norm_num)
  have e2 := mul_lt_mul_of_pos_left h2 (show (0:ℝ) < 2 / 0.538 by norm_num)
  have e3 := mul_lt_mul_of_pos_left h3 (show (0:ℝ) < 2 / 0.565 by norm_num)
  have e4 := mul_lt_mul_of_pos_left h4 (show (0:ℝ) < 2 / 0.575 by norm_num)
  have e5 := mul_lt_mul_of_pos_left h5 (show (0:ℝ) < 2 / 0.585 by norm_num)
  have e6 := mul_lt_mul_of_pos_left h6 (show (0:ℝ) < 2 / 0.580 by norm_num)
  have e7 := mul_lt_mul_of_pos_left h7 (show (0:ℝ) < 2 / 0.575 by norm_num)
  have e8 := mul_lt_mul_of_pos_left h8 (show (0:ℝ) < 2 / 0.565 by norm_num)
  norm_num at eb e1 e2 e3 e4 e5 e6 e7 e8 ⊢
  linarith

/-- Normal split of room 003 for one row: caps `(s, t, B-t-s)` with `s = nu - 0.0001`. -/
def NormalOK (l r B nuMax : ℝ) : Prop :=
  B - 0.005 < 4 * l ∧ ∀ t nu : ℝ, l ≤ t → t ≤ r → nu ≤ nuMax →
    0 ≤ B - t - (nu - 0.0001) ∧ 2 * B - t + 0.0002 ≤ 0.9982 ∧
    3 * B + t + 0.0002 ≤ 1.9992 ∧ 2 * B + 3 * t + 0.0001 ≤ 1.9801

/-- Second split (both `E, p` in the first modulus), rows seven and eight, `nuMin < nu`. -/
def SecondOK (r B nuMin : ℝ) : Prop :=
  ∀ t nu : ℝ, t ≤ r → nuMin ≤ nu → nu ≤ 0.3341 →
    0 ≤ nu - 0.0001 - t - 0.005 ∧ nu + B + 0.0001 ≤ 0.9142 ∧
    4 * B - nu + 0.0003 ≤ 1.9993 ∧ 5 * B - 3 * nu + 0.0004 ≤ 1.9834

/-- All eight rows pass the normal-split caps, with `nu <= 0.3341` on rows 1-6,
`nu <= 0.321` on row 7 and `nu <= 0.289` on row 8. -/
theorem normal_rows :
    NormalOK 0.130 0.136 0.519 0.3341 ∧
    NormalOK 0.136 0.143 0.543 0.3341 ∧
    NormalOK 0.143 0.162 0.570 0.3341 ∧
    NormalOK 0.162 0.182 0.580 0.3341 ∧
    NormalOK 0.182 0.229 0.590 0.3341 ∧
    NormalOK 0.229 0.244 0.585 0.3341 ∧
    NormalOK 0.244 0.259 0.580 0.321 ∧
    NormalOK 0.259 0.280 0.570 0.289 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;>
  refine ⟨by norm_num, fun t nu h1 h2 h3 => ?_⟩ <;>
  refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith

/-- Rows seven and eight pass the second split on the complementary `nu` ranges. -/
theorem second_rows : SecondOK 0.259 0.580 0.321 ∧ SecondOK 0.280 0.570 0.289 := by
  refine ⟨?_, ?_⟩ <;>
  intro t nu h1 h2 h3 <;>
  refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith

/-- Pure primes: total level `0.57 < 4/7` leaves `0.565 > 2 * 0.28`. -/
theorem pure_prime_level : (0.57 : ℝ) < 4 / 7 ∧ (2 : ℝ) * 0.28 < 0.57 - 0.005 := by
  norm_num

/-! ## Room 005: local densities at prime density (algebra only) -/

open Finset in
/-- One prime step: `phi (p E) = (p if p | E else p - 1) * phi E`. -/
theorem totient_step (p E : ℕ) (hp : p.Prime) :
    (p * E).totient = (if p ∣ E then p else p - 1) * E.totient := by
  by_cases h : p ∣ E
  · simp [h, Nat.totient_mul_of_prime_of_dvd hp h]
  · simp [h, Nat.totient_mul_of_prime_of_not_dvd hp h]

open Finset in
/-- Squarefree `d = prod S` against `E`: `phi (E d) = phi E * prod_p (p if p | E else p - 1)`. -/
theorem totient_mul_prod_primes (E : ℕ) (S : Finset ℕ) (hS : ∀ p ∈ S, p.Prime) :
    (E * ∏ p ∈ S, p).totient =
      E.totient * ∏ p ∈ S, (if p ∣ E then p else p - 1) := by
  induction S using Finset.induction_on with
  | empty => simp
  | insert a S ha ih =>
    have hpa : a.Prime := hS a (mem_insert_self a S)
    have hS' : ∀ p ∈ S, p.Prime := fun p hp => hS p (mem_insert_of_mem hp)
    rw [prod_insert ha, prod_insert ha]
    have hnd : ¬ a ∣ ∏ p ∈ S, p := by
      intro hd
      obtain ⟨q, hq, hq2⟩ := (Prime.dvd_finsetProd_iff hpa.prime _).1 hd
      have := (Nat.prime_dvd_prime_iff_eq hpa (hS' q hq)).1 hq2
      exact ha (this ▸ hq)
    have e : E * (a * ∏ p ∈ S, p) = a * (E * ∏ p ∈ S, p) := by ring
    rw [e, totient_step a _ hpa, ih hS']
    have hiff : a ∣ E * ∏ p ∈ S, p ↔ a ∣ E := by
      constructor
      · intro h
        rcases (Nat.Prime.dvd_mul hpa).1 h with h | h
        · exact h
        · exact absurd h hnd
      · intro h; exact h.mul_right _
    simp only [hiff]
    ring

open Finset in
/-- Room 005 density: `phi(E)/phi(E d) = prod_p g_E(p)`, `g_E(p) = 1/p` if `p | E`,
else `1/(p-1)`, for squarefree `d = prod S`. -/
theorem density_eq_prod (E : ℕ) (hE : 0 < E) (S : Finset ℕ) (hS : ∀ p ∈ S, p.Prime) :
    (E.totient : ℚ) / ((E * ∏ p ∈ S, p).totient : ℚ) =
      ∏ p ∈ S, (if p ∣ E then (1 : ℚ) / p else 1 / ((p : ℚ) - 1)) := by
  rw [totient_mul_prod_primes E S hS]
  have hφ : (E.totient : ℚ) ≠ 0 := by exact_mod_cast (Nat.totient_pos.2 hE).ne'
  have hw : ∀ p ∈ S, ((if p ∣ E then p else p - 1 : ℕ) : ℚ) =
      if p ∣ E then (p : ℚ) else (p : ℚ) - 1 := by
    intro p hp
    have h1 : 1 ≤ p := (hS p hp).one_lt.le
    by_cases h : p ∣ E <;> simp [h, Nat.cast_sub h1]
  rw [Nat.cast_mul, Nat.cast_prod, Finset.prod_congr rfl hw]
  have hpos : ∀ p ∈ S, ((if p ∣ E then (p : ℚ) else (p : ℚ) - 1)) ≠ 0 := by
    intro p hp
    have h2 : (2 : ℚ) ≤ p := by exact_mod_cast (hS p hp).two_le
    by_cases h : p ∣ E <;> simp only [h, ite_true, ite_false] <;> intro h0 <;> linarith
  rw [mul_comm (E.totient : ℚ), div_mul_cancel_right₀ hφ]
  rw [← Finset.prod_inv_distrib]
  refine Finset.prod_congr rfl fun p hp => ?_
  by_cases h : p ∣ E <;> simp [h]

/-- Sieve product ratio: `(1 - 1/p) / (1 - 1/(p-1)) = 1 + 1/(p (p-2))`. -/
theorem local_ratio (p : ℚ) (h0 : p ≠ 0) (h1 : p ≠ 1) (h2 : p ≠ 2) :
    (1 - 1 / p) / (1 - 1 / (p - 1)) = 1 + 1 / (p * (p - 2)) := by
  have a : p - 1 ≠ 0 := sub_ne_zero.2 h1
  have b : p - 2 ≠ 0 := sub_ne_zero.2 h2
  have c : (1 - 1 / (p - 1)) = (p - 2) / (p - 1) := by field_simp; ring
  rw [c]
  field_simp
  ring

/-- The local change is `O(p^-2)`: `1/(p (p-2)) <= 3/p^2` for `p >= 3`. -/
theorem local_change_le (p : ℝ) (hp : 3 ≤ p) : 1 / (p * (p - 2)) ≤ 3 / p ^ 2 := by
  have h1 : 0 < p - 2 := by linarith
  have h2 : 0 < p := by linarith
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  nlinarith

/-- Inclusion probability of a prime `p` under weight `1/E`: `(1/p)/(1 + 1/p) = 1/(p+1)`. -/
theorem inclusion_prob (p : ℚ) (hp : 0 < p) : (1 / p) / (1 + 1 / p) = 1 / (p + 1) := by
  field_simp

/-- Mean of the `p`-factor of `E/phi(E)`: `(1 - 1/(p+1)) + (1/(p+1)) p/(p-1) = 1 + 1/(p^2-1)`,
a convergent product. -/
theorem mean_factor (p : ℚ) (hp : 1 < p) :
    (1 - 1 / (p + 1)) + (1 / (p + 1)) * (p / (p - 1)) = 1 + 1 / (p ^ 2 - 1) := by
  have a : p - 1 ≠ 0 := by linarith
  have b : p + 1 ≠ 0 := by linarith
  have c : p ^ 2 - 1 = (p - 1) * (p + 1) := by ring
  rw [c]
  field_simp
  ring

open scoped Pointwise in
/-- Divisor bound `tau(n) <= 2^Omega(n)`, so `tau(r) 2^-Omega(r) <= 1`. -/
theorem card_divisors_le_two_pow (n : ℕ) :
    n.divisors.card ≤ 2 ^ (ArithmeticFunction.cardFactors n) := by
  induction n using Nat.recOnMul with
  | zero => simp
  | one => simp
  | prime p hp =>
    rw [ArithmeticFunction.cardFactors_apply_prime hp, Nat.Prime.divisors hp]
    simp
    rw [Finset.card_pair hp.one_lt.ne]
  | mul a b ha hb =>
    rcases Nat.eq_zero_or_pos a with rfl | ha0
    · simp
    rcases Nat.eq_zero_or_pos b with rfl | hb0
    · simp
    rw [ArithmeticFunction.cardFactors_mul ha0.ne' hb0.ne', pow_add, Nat.divisors_mul]
    calc (a.divisors * b.divisors).card ≤ a.divisors.card * b.divisors.card :=
          Finset.card_mul_le
      _ ≤ _ := Nat.mul_le_mul ha hb

/-- `2^(log R) = R^(log 2)`: `R^(log 2 + o(1))` visible shift divisors from `omega(E) ~ log R`. -/
theorem two_rpow_log (R : ℝ) (hR : 0 < R) : (2 : ℝ) ^ (Real.log R) = R ^ (Real.log 2) := by
  rw [Real.rpow_def_of_pos (by norm_num : (0 : ℝ) < 2), Real.rpow_def_of_pos hR, mul_comm]

/-- `Z = exp (sqrt L)`: `L log Z = L^(3/2)`. -/
theorem L_logZ (L : ℝ) (hL : 0 < L) :
    L * Real.log (Real.exp (Real.sqrt L)) = L ^ (3 / 2 : ℝ) := by
  rw [Real.log_exp, Real.sqrt_eq_rpow]
  have := Real.rpow_add hL 1 (1 / 2)
  rw [Real.rpow_one] at this
  rw [show (3 / 2 : ℝ) = 1 + 1 / 2 by norm_num, this]

/-- Markov: `E log E <= 0.00025 L` and cut `0.005 L` leave failure mass at most `1/20`. -/
theorem markov_fraction : (0.00025 : ℝ) / 0.005 = 1 / 20 := by norm_num

/-! ## Room 007: one-class sieve cost, smooth divisor window, Rankin exponent -/

/-- `(p-1)/(p-2) = p/(p-1) * (1 + 1/(p (p-2)))`: one forbidden class costs `E/phi(E)` up to a
convergent factor. -/
theorem ratio_split (p : ℝ) (h : 3 ≤ p) :
    (p - 1) / (p - 2) = p / (p - 1) * (1 + 1 / (p * (p - 2))) := by
  have a : p - 1 ≠ 0 := by linarith
  have b : p - 2 ≠ 0 := by linarith
  have c : p ≠ 0 := by linarith
  field_simp
  ring

/-- Telescoping: `sum_{k<M} 1/((k+3)(k+1)) = 3/4 - 1/(2(M+1)) - 1/(2(M+2))`. -/
theorem telescope (M : ℕ) :
    ∑ k ∈ Finset.range M, 1 / (((k : ℝ) + 3) * ((k : ℝ) + 1)) =
      3 / 4 - 1 / (2 * ((M : ℝ) + 1)) - 1 / (2 * ((M : ℝ) + 2)) := by
  induction M with
  | zero => norm_num
  | succ M ih =>
    rw [Finset.sum_range_succ, ih]
    push_cast
    have h1 : (M : ℝ) + 1 ≠ 0 := by positivity
    have h2 : (M : ℝ) + 2 ≠ 0 := by positivity
    have h3 : (M : ℝ) + 3 ≠ 0 := by positivity
    field_simp
    ring

/-- Over any set of integers `>= 3`, `sum 1/(n (n-2)) <= 3/4`. -/
theorem sum_inv_le (S : Finset ℕ) (hS : ∀ n ∈ S, 3 ≤ n) :
    ∑ n ∈ S, 1 / ((n : ℝ) * ((n : ℝ) - 2)) ≤ 3 / 4 := by
  set N := S.sup id with hN
  have hsub : S ⊆ Finset.Ico 3 (N + 1) := by
    intro n hn
    rw [Finset.mem_Ico]
    exact ⟨hS n hn, Nat.lt_succ_of_le (Finset.le_sup (f := id) hn)⟩
  have hnn : ∀ n ∈ Finset.Ico 3 (N + 1), 0 ≤ 1 / ((n : ℝ) * ((n : ℝ) - 2)) := by
    intro n hn
    have : (3 : ℝ) ≤ n := by exact_mod_cast (Finset.mem_Ico.1 hn).1
    have h1 : 0 < (n : ℝ) - 2 := by linarith
    positivity
  refine (Finset.sum_le_sum_of_subset_of_nonneg hsub (fun n hn _ => hnn n hn)).trans ?_
  rw [Finset.sum_Ico_eq_sum_range]
  have : ∀ k ∈ Finset.range (N + 1 - 3),
      1 / (((3 + k : ℕ) : ℝ) * (((3 + k : ℕ) : ℝ) - 2)) =
        1 / (((k : ℝ) + 3) * ((k : ℝ) + 1)) := by
    intro k _
    push_cast
    congr 1
    ring
  rw [Finset.sum_congr rfl this, telescope]
  have h1 : 0 < 1 / (2 * (((N + 1 - 3 : ℕ) : ℝ) + 1)) := by positivity
  have h2 : 0 < 1 / (2 * (((N + 1 - 3 : ℕ) : ℝ) + 2)) := by positivity
  linarith

/-- One forbidden class versus two: for any set `S` of odd primes (here, integers `>= 3`),
`prod (p-1)/(p-2) <= exp(3/4) * prod p/(p-1)`. Room 007: `<< E/phi(E)` with constant `e^(3/4)`. -/
theorem one_class_cost (S : Finset ℕ) (hS : ∀ n ∈ S, 3 ≤ n) :
    ∏ p ∈ S, (((p : ℝ) - 1) / ((p : ℝ) - 2)) ≤
      Real.exp (3 / 4) * ∏ p ∈ S, ((p : ℝ) / ((p : ℝ) - 1)) := by
  have h3 : ∀ p ∈ S, (3 : ℝ) ≤ p := fun p hp => by exact_mod_cast hS p hp
  rw [Finset.prod_congr rfl (fun (p : ℕ) hp => ratio_split (p : ℝ) (h3 p hp)),
    Finset.prod_mul_distrib]
  have hA : 0 ≤ ∏ p ∈ S, ((p : ℝ) / ((p : ℝ) - 1)) :=
    Finset.prod_nonneg fun p hp => by
      have := h3 p hp
      have : 0 < (p : ℝ) - 1 := by linarith
      positivity
  have hB : ∏ p ∈ S, (1 + 1 / ((p : ℝ) * ((p : ℝ) - 2))) ≤ Real.exp (3 / 4) := by
    calc ∏ p ∈ S, (1 + 1 / ((p : ℝ) * ((p : ℝ) - 2)))
        ≤ ∏ p ∈ S, Real.exp (1 / ((p : ℝ) * ((p : ℝ) - 2))) := by
          refine Finset.prod_le_prod₀ (fun p hp => ?_) (fun p hp => ?_)
          · have := h3 p hp
            have : 0 < (p : ℝ) - 2 := by linarith
            positivity
          · linarith [Real.add_one_le_exp (1 / ((p : ℝ) * ((p : ℝ) - 2)))]
      _ = Real.exp (∑ p ∈ S, 1 / ((p : ℝ) * ((p : ℝ) - 2))) := by rw [Real.exp_sum]
      _ ≤ Real.exp (3 / 4) := Real.exp_le_exp.2 (sum_inv_le S hS)
  rw [mul_comm (Real.exp (3 / 4))]
  exact mul_le_mul_of_nonneg_left hB hA

/-- A `y`-smooth `n > B` has a divisor `b` with `B < b <= B y` (room 007, large `a`). -/
theorem exists_divisor_window (B y : ℝ) (hB : 1 ≤ B) (hy : 1 ≤ y) :
    ∀ n : ℕ, (∀ p : ℕ, p.Prime → p ∣ n → (p : ℝ) ≤ y) → B < n →
      ∃ b : ℕ, b ∣ n ∧ B < b ∧ (b : ℝ) ≤ B * y := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro hs hn
    have hn1 : n ≠ 1 := by
      rintro rfl
      simp at hn
      linarith
    have hn0 : n ≠ 0 := by
      rintro rfl
      simp at hn
      linarith
    have hp : n.minFac.Prime := Nat.minFac_prime hn1
    obtain ⟨m, hm⟩ := Nat.minFac_dvd n
    have hm0 : 0 < m := by
      rcases Nat.eq_zero_or_pos m with h | h
      · rw [h] at hm; simp at hm; exact absurd hm hn0
      · exact h
    have hmn : m < n := by
      have := hp.two_le
      nlinarith
    by_cases hmB : B < m
    · obtain ⟨b, hb1, hb2, hb3⟩ := ih m hmn
        (fun q hq hqm => hs q hq (hm ▸ dvd_mul_of_dvd_right hqm _)) hmB
      exact ⟨b, hb1.trans (hm ▸ dvd_mul_left m _), hb2, hb3⟩
    · push_neg at hmB
      refine ⟨n, dvd_refl n, hn, ?_⟩
      have hpy : ((n.minFac : ℕ) : ℝ) ≤ y := hs _ hp (Nat.minFac_dvd n)
      have : (n : ℝ) = (n.minFac : ℝ) * m := by exact_mod_cast hm
      rw [this]
      have hm' : (m : ℝ) ≤ B := hmB
      have hp0 : (0 : ℝ) ≤ (n.minFac : ℝ) := by positivity
      calc (n.minFac : ℝ) * m ≤ y * B :=
            mul_le_mul hpy hm' (by positivity) (by linarith)
        _ = B * y := mul_comm _ _

/-- Rankin exponent: `X^(-0.0005/log y)` with `log y = L/(log L)^2` is `exp (-0.0005 (log L)^2)`. -/
theorem rankin_exponent (L : ℝ) (hL : 0 < L) (h1 : L ≠ 1) :
    0.0005 * L / (L / (Real.log L) ^ 2) = 0.0005 * (Real.log L) ^ 2 := by
  have : Real.log L ≠ 0 := Real.log_ne_zero_of_pos_of_ne_one hL h1
  field_simp

/-- Exponent bookkeeping of room 007: `E = a F`, `a <= X^.001`, `F <= X^.004`. -/
theorem capacity_exponents : (0.001 : ℝ) + 0.004 = 0.005 ∧ (0.0005 : ℝ) * 2 = 0.001 := by
  norm_num

/-! ## Rooms 008, 010: exponent bookkeeping, marking factor, wheel density -/

/-- Room 008 lower sieve: `2 nu + 2 (0.49999 - s) = 0.999982` for `s = nu - 0.000001`. -/
theorem lower_sieve_level (nu : ℝ) : 2 * nu + 2 * (0.49999 - (nu - 0.000001)) = 0.999982 := by
  ring

/-- Room 008 ranges: `H_1 < 1` (`Q <= X^.59`, `M >= X^(1-.3341)`) and the rectangle exponents. -/
theorem wheel_ranges :
    (0.59 : ℝ) < 1 - 0.3341 ∧ (1 : ℝ) - 0.3341 = 0.6659 ∧
      (0.028 : ℝ) + 1.5 * 0.59 = 0.913 ∧ (0.913 : ℝ) < 1 ∧ (0.6659 : ℝ) < 1 := by
  norm_num

/-- Room 010 marking: a row marked at `p` with probability `1/(p-1)` survives with
`(p-2)/(p-1)`. -/
theorem marking_survival (p : ℝ) (h : 2 < p) : 1 - 1 / (p - 1) = (p - 2) / (p - 1) := by
  have : p - 1 ≠ 0 := by linarith
  field_simp
  ring

/-- Room 010 upper sieve at `p in S` (no forbidden class): `p/(p-2) = [p/(p-1)] [(p-1)/(p-2)]`. -/
theorem upper_cost_in_S (p : ℝ) (h : 2 < p) :
    p / (p - 2) = p / (p - 1) * ((p - 1) / (p - 2)) := by
  have a : p - 1 ≠ 0 := by linarith
  have b : p - 2 ≠ 0 := by linarith
  field_simp

/-- Room 010 upper sieve at `p not in S`: `(p-1)/(p-2) = p/(p-1) * (1 + 1/(p (p-2)))`
(this is `ratio_split`, the 009 correction). -/
theorem upper_cost_not_in_S (p : ℝ) (h : 3 ≤ p) :
    (p - 1) / (p - 2) = p / (p - 1) * (1 + 1 / (p * (p - 2))) := ratio_split p h

/-- `lcm (a F) W = lcm a W * F` when `F` is coprime to `a` and `W`. -/
theorem lcm_mul_coprime (a F W : ℕ) (ha : 0 < a) (hW : 0 < W) (hFW : Nat.Coprime F W) :
    Nat.lcm (a * F) W = Nat.lcm a W * F := by
  have hg : Nat.gcd (a * F) W = Nat.gcd a W := Nat.Coprime.gcd_mul_right_cancel a hFW
  have h1 := Nat.gcd_mul_lcm (a * F) W
  have h2 := Nat.gcd_mul_lcm a W
  rw [hg] at h1
  have hpos : 0 < Nat.gcd a W := Nat.gcd_pos_of_pos_left _ ha
  apply Nat.eq_of_mul_eq_mul_left hpos
  calc Nat.gcd a W * Nat.lcm (a * F) W = a * F * W := h1
    _ = (Nat.gcd a W * Nat.lcm a W) * F := by rw [h2]; ring
    _ = Nat.gcd a W * (Nat.lcm a W * F) := by ring

/-- Room 010: `phi [aF, W] = phi [a, W] * phi F` for `F` coprime to `a` and `W`,
so `D(aF) = D(a) / phi(F)`. -/
theorem totient_lcm_mul (a F W : ℕ) (ha : 0 < a) (hW : 0 < W) (hFa : Nat.Coprime F a)
    (hFW : Nat.Coprime F W) :
    (Nat.lcm (a * F) W).totient = (Nat.lcm a W).totient * F.totient := by
  rw [lcm_mul_coprime a F W ha hW hFW]
  have hc : Nat.Coprime (Nat.lcm a W) F := by
    have : Nat.Coprime F (Nat.lcm a W) :=
      Nat.Coprime.coprime_dvd_right (Nat.lcm_dvd_mul a W) (Nat.Coprime.mul_right hFa hFW)
    exact this.symm
  exact Nat.totient_mul hc

/-- `D(aF) = D(a) / phi(F)` with any common factor `P` (the product over `S`). -/
theorem D_mul (a F W : ℕ) (ha : 0 < a) (hW : 0 < W) (hF : 0 < F) (hFa : Nat.Coprime F a)
    (hFW : Nat.Coprime F W) (P : ℝ) :
    1 / ((Nat.lcm (a * F) W).totient : ℝ) * P =
      (1 / ((Nat.lcm a W).totient : ℝ) * P) / (F.totient : ℝ) := by
  rw [totient_lcm_mul a F W ha hW hFa hFW]
  push_cast
  have h1 : (F.totient : ℝ) ≠ 0 := by exact_mod_cast (Nat.totient_pos.2 hF).ne'
  have hl : 0 < Nat.lcm a W := Nat.lcm_pos ha hW
  have h2 : ((Nat.lcm a W).totient : ℝ) ≠ 0 := by exact_mod_cast (Nat.totient_pos.2 hl).ne'
  field_simp

/-! ## Rooms 012, 013: selection-lemma arithmetic, wheel size -/

/-- Room 012 "independence gives": if independent events `i` of probabilities `p i` have union
probability `q = 1 - prod (1 - p i) <= 1/2`, then `sum p i <= 2 q`. -/
theorem sum_le_two_union {ι : Type*} (s : Finset ι) (p : ι → ℝ) (h0 : ∀ i ∈ s, 0 ≤ p i)
    (h1 : ∀ i ∈ s, p i ≤ 1) (hq : 1 - ∏ i ∈ s, (1 - p i) ≤ 1 / 2) :
    ∑ i ∈ s, p i ≤ 2 * (1 - ∏ i ∈ s, (1 - p i)) := by
  set P := ∏ i ∈ s, (1 - p i) with hPdef
  have hP : 1 / 2 ≤ P := by linarith
  have hPpos : 0 < P := by linarith
  have hfac : ∀ i ∈ s, 0 < 1 - p i := by
    intro i hi
    rcases (sub_nonneg.2 (h1 i hi)).lt_or_eq with h | h
    · exact h
    · exfalso
      have : P = 0 := Finset.prod_eq_zero hi h.symm
      linarith
  have hlog : Real.log P = ∑ i ∈ s, Real.log (1 - p i) :=
    Real.log_prod (fun i hi => (hfac i hi).ne')
  have hsum : ∑ i ∈ s, p i ≤ -Real.log P := by
    rw [hlog, ← Finset.sum_neg_distrib]
    refine Finset.sum_le_sum fun i hi => ?_
    have := Real.log_le_sub_one_of_pos (hfac i hi)
    linarith
  have hP1 : P ≤ 1 :=
    Finset.prod_le_one₀ (fun i hi => (hfac i hi).le) (fun i hi => by linarith [h0 i hi])
  have hlogP := Real.one_sub_inv_le_log_of_pos hPpos
  have hinv : P⁻¹ - 1 ≤ 2 * (1 - P) := by
    rw [← one_div, div_sub_one hPpos.ne', div_le_iff₀ hPpos]
    nlinarith [mul_nonneg (sub_nonneg.2 hP1) (by linarith : 0 ≤ 2 * P - 1)]
  linarith

/-- Room 012 Trim: `nu M <= 2 sqrt 2 < 3`, Markov at `t = 6` gives `P(M > 6) <= 1/2`,
and `z^2 <= 36 z` on `[0, 36]`. -/
theorem trim_numbers :
    2 * Real.sqrt 2 < 3 ∧ (3 : ℝ) / 6 = 1 / 2 ∧ ∀ z : ℝ, 0 ≤ z → z ≤ 36 → z ^ 2 ≤ 36 * z := by
  refine ⟨?_, by norm_num, fun z h0 h1 => by nlinarith⟩
  have : Real.sqrt 2 < 3 / 2 := by
    rw [Real.sqrt_lt' (by norm_num)]
    norm_num
  linarith

/-- Room 012 end: `S_+ = (|S| + S)/2`, so with `nu |S| = 1` the gap is
`c nu(S_+) - (c/2) nu(S) = c/2`. -/
theorem positive_part_gap (c a m : ℝ) :
    c * ((a + m) / 2) - c / 2 * m = c / 2 * a := by ring

/-- `max s 0 = (|s| + s)/2`. -/
theorem max_zero_eq (s : ℝ) : max s 0 = (|s| + s) / 2 := by
  rcases le_total 0 s with h | h
  · rw [max_eq_left h, abs_of_nonneg h]; ring
  · rw [max_eq_right h, abs_of_nonpos h]; ring

/-- Room 013: `W = lcm(1..floor(log L)) <= L^(log 4 + 4)` (Chebyshev, from Mathlib). -/
theorem wheel_le_rpow (L : ℝ) (hL : 1 ≤ L) :
    (Nat.lcmUpto ⌊Real.log L⌋₊ : ℝ) ≤ L ^ (Real.log 4 + 4) := by
  have hL0 : 0 < L := by linarith
  have hlog : 0 ≤ Real.log L := Real.log_nonneg hL
  set n := ⌊Real.log L⌋₊ with hn
  have hnle : (n : ℝ) ≤ Real.log L := Nat.floor_le hlog
  have h1 := Chebyshev.psi_le_const_mul_self (x := (n : ℝ)) (Nat.cast_nonneg _)
  have h2 := Chebyshev.psi_eq_log_lcmUpto n
  have hc : 0 < Real.log 4 + 4 := by
    have : 0 < Real.log 4 := Real.log_pos (by norm_num)
    linarith
  have h3 : Real.log (Nat.lcmUpto n : ℝ) ≤ (Real.log 4 + 4) * Real.log L := by
    rw [← h2]
    exact h1.trans (mul_le_mul_of_nonneg_left hnle hc.le)
  have hpos : (0 : ℝ) < Nat.lcmUpto n := by exact_mod_cast Nat.lcmUpto_pos n
  calc (Nat.lcmUpto n : ℝ) = Real.exp (Real.log (Nat.lcmUpto n : ℝ)) :=
        (Real.exp_log hpos).symm
    _ ≤ Real.exp ((Real.log 4 + 4) * Real.log L) := Real.exp_le_exp.2 h3
    _ = L ^ (Real.log 4 + 4) := by
        rw [Real.rpow_def_of_pos hL0, mul_comm]

/-! ## Room 014: exp comparison, k = 3 cap arithmetic, door 002 window -/

/-- `log (1316/689) > 0.6471108`. -/
theorem log_a_gt : (0.6471108 : ℝ) < Real.log (1316 / 689) := by
  apply log_gt_of_exp_bound _ _ (by norm_num) (by rw [abs_of_pos (by norm_num)]; norm_num)
  rw [abs_of_pos (by norm_num)]
  simp [Finset.sum_range_succ, Nat.factorial]
  norm_num

/-- `log (41/20) < 0.7178398`. -/
theorem log_b_lt : Real.log (41 / 20) < (0.7178398 : ℝ) := by
  apply log_lt_of_exp_bound _ _ (by norm_num) (by norm_num)
  simp [Finset.sum_range_succ, Nat.factorial]
  norm_num

/-- CB4 012 comparison: `exp (21/125) < (1316/689)^28 / (41/20)^25`
(`28 log a - 25 log b > 0.1731 > 0.168`). -/
theorem exp_comparison :
    Real.exp (21 / 125) < (1316 / 689 : ℝ) ^ 28 / (41 / 20 : ℝ) ^ 25 := by
  have ha := log_a_gt
  have hb := log_b_lt
  have hb0 : (0 : ℝ) < (41 / 20 : ℝ) ^ 25 := by positivity
  rw [lt_div_iff₀ hb0]
  have e1 : (1316 / 689 : ℝ) ^ 28 = Real.exp (28 * Real.log (1316 / 689)) := by
    have := Real.exp_nat_mul (Real.log (1316 / 689)) 28
    push_cast at this
    rw [this, Real.exp_log (by norm_num)]
  have e2 : (41 / 20 : ℝ) ^ 25 = Real.exp (25 * Real.log (41 / 20)) := by
    have := Real.exp_nat_mul (Real.log (41 / 20)) 25
    push_cast at this
    rw [this, Real.exp_log (by norm_num)]
  rw [e1, e2, ← Real.exp_add]
  apply Real.exp_lt_exp.2
  push_cast
  linarith

/-- Stratum-Caliper `k = 3` cap, part 2: values of `t - C(t,2)/3` and the half-term variants
for `m in {2, 4, 6}` (with `t = m - 1` or `t = m`). -/
theorem k3_even_values :
    (2 : ℚ) - 1 / 3 = 5 / 3 ∧
    (3 : ℚ) - 3 / 3 = 2 ∧ (5 : ℚ) - 10 / 3 = 5 / 3 ∧ (4 : ℚ) - 6 / 3 = 2 ∧ (6 : ℚ) - 15 / 3 = 1 ∧
    1 / 2 + ((3 : ℚ) - 3 / 3) = 5 / 2 ∧ 1 / 2 + ((5 : ℚ) - 10 / 3) = 13 / 6 := by
  norm_num

/-- `k = 3` cap, part 3, case `x_1 < 1/2`: `m - C(m-1,2)/3 = 3 - (m-4)(m-5)/6 <= 3`. -/
theorem k3_odd_small (m : ℝ) :
    m - (m - 1) * (m - 2) / 2 / 3 = 3 - (m - 4) * (m - 5) / 6 := by ring

/-- `(m-4)(m-5) >= 0` for naturals `m` (no integer strictly between 4 and 5). -/
theorem k3_odd_small_le (m : ℕ) : (m : ℝ) - ((m : ℝ) - 1) * ((m : ℝ) - 2) / 2 / 3 ≤ 3 := by
  rw [k3_odd_small]
  have : 0 ≤ ((m : ℝ) - 4) * ((m : ℝ) - 5) := by
    rcases Nat.lt_or_ge m 5 with h | h
    · have : m ≤ 4 := by omega
      have h4 : (m : ℝ) ≤ 4 := by exact_mod_cast this
      nlinarith
    · have h5 : (5 : ℝ) ≤ m := by exact_mod_cast h
      nlinarith
  linarith

/-- `k = 3` cap, part 3, case `x_1 >= 1/2`, `m >= 5`: `1/2 + (m-1) - C(m-1,2)/3 <= 5/2`. -/
theorem k3_odd_big_le (m : ℝ) (hm : 5 ≤ m) :
    1 / 2 + (m - 1) - (m - 1) * (m - 2) / 2 / 3 ≤ 5 / 2 := by
  nlinarith

/-- The lower-bound example `mu = (1^8)`: `8 - C(8,2)/3 = -4/3`. -/
theorem k3_tight_example : (8 : ℚ) - 28 / 3 = -4 / 3 := by norm_num

/-- Door 002 window: `W = M - s - 1` covers every weight `w < M/2` when `2 s < M`
(in `Nat`: `2 w < M`), and `M/2` when `M` is even with `M >= 2 s + 2`. -/
theorem door002_window (M s w : ℕ) (hs : 2 * s < M) (hw : 2 * w < M) : w ≤ M - s - 1 := by
  omega

/-- Even `M >= 2 s + 2`: `M/2 <= M - s - 1`. -/
theorem door002_even (M s : ℕ) (hs : 2 * s + 2 ≤ M) (he : Even M) : M / 2 ≤ M - s - 1 := by
  obtain ⟨r, hr⟩ := he
  omega

/-- Final step: `1/2 <= 3 (1/2 - P)` gives `P <= 1/3`. -/
theorem prime_cap_third (P : ℝ) (h : 1 / 2 ≤ 3 * (1 / 2 - P)) : P ≤ 1 / 3 := by linarith

/-! ## Room 017: nine-profile witness at `M = 13`, `s = 5`, weight cap `7` -/

/-- Number of size-`j` sub-multisets (as sublists) of `mu` with total weight at most `7`. -/
def subCount (mu : List ℕ) (j : ℕ) : ℕ :=
  (mu.sublists.filter (fun l => l.length == j && decide (l.sum ≤ 7))).length

/-- Weighted coefficient of `z^j` over a list of `(partition, multiplicity)` rows. -/
def side (rows : List (List ℕ × ℕ)) (j : ℕ) : ℕ :=
  (rows.map fun r => r.2 * subCount r.1 j).sum

/-- Odd-length rows of room 017. -/
def oddRows : List (List ℕ × ℕ) :=
  [([13], 1063592802), ([1, 1, 2, 2, 7], 436960530),
   (List.replicate 6 1 ++ [7], 5379822), (List.replicate 6 1 ++ [2, 2, 3], 23514918),
   (List.replicate 7 1 ++ [2, 4], 11925102), (List.replicate 9 1 ++ [2, 2], 501373),
   (List.replicate 10 1 ++ [3], 958121)]

/-- Even-length rows of room 017. -/
def evenRows : List (List ℕ × ℕ) :=
  [([5, 8], 1397883618), (List.replicate 7 1 ++ [6], 144949050)]

/-- Room 017 table: both sides have the stated coefficients in degrees `0..7`. -/
theorem nine_profile_odd :
    (List.range 8).map (side oddRows) =
      [1542832668, 2557476018, 4058573400, 5073216750, 5073216750, 3043930050, 1014643350,
        144949050] := by
  decide +kernel

/-- Even side of the room 017 table. -/
theorem nine_profile_even :
    (List.range 8).map (side evenRows) =
      [1542832668, 2557476018, 4058573400, 5073216750, 5073216750, 3043930050, 1014643350,
        144949050] := by
  decide +kernel

/-- Every row is a partition of `13`, odd rows have odd length, even rows even length. -/
theorem nine_profile_shape :
    (∀ r ∈ oddRows, r.1.sum = 13 ∧ r.1.length % 2 = 1) ∧
    (∀ r ∈ evenRows, r.1.sum = 13 ∧ r.1.length % 2 = 0) := by
  decide +kernel

/-- The odd singleton fraction exceeds `0.689`. -/
theorem odd_singleton_fraction : (0.689 : ℚ) < 1063592802 / 1542832668 := by norm_num

/-- Exponent windows of room 017. -/
theorem nine_profile_windows :
    (7 : ℚ) / 13 < 0.56 ∧ (0.56 : ℚ) < 8 / 13 ∧ (7 : ℚ) / 13 < 0.558 ∧
      (0.59 : ℚ) < 8 / 13 - 5 * 0.002 ∧ (0.001 : ℚ) < 0.002 - 0.0001 := by
  norm_num

/-- Room 018: the square of a graph of degree `<= Delta` has degree `<= Delta^2`,
so `1 + Delta^2` colors suffice greedily. -/
theorem square_degree (Δ : ℕ) : Δ + Δ * (Δ - 1) = Δ ^ 2 := by
  rcases Nat.eq_zero_or_pos Δ with rfl | h
  · simp
  · obtain ⟨k, rfl⟩ : ∃ k, Δ = k + 1 := ⟨Δ - 1, by omega⟩
    simp
    ring

/-! ## Room 021: charge window and score bounds -/

/-- Room 021 pair charge `c(w) = 1/3 + (1/3 - w)/10 - h/20`. -/
noncomputable def charge (w h : ℝ) : ℝ := 1 / 3 + (1 / 3 - w) / 10 - h / 20

/-- Visible charges lie in `[0.30, 0.37]` for `0 < w <= 1/2 + h`, `0 < h <= 0.06`. -/
theorem charge_window (w h : ℝ) (hw0 : 0 < w) (hw : w ≤ 1 / 2 + h) (h0 : 0 < h)
    (h1 : h ≤ 0.06) : 0.30 ≤ charge w h ∧ charge w h ≤ 0.37 := by
  unfold charge
  constructor <;> linarith

/-- Length-six, all visible: `6 - 15/3 + (5T-5)/10 + 15h/20 >= 1 + 15h/20` for `T >= 1`. -/
theorem length_six_all_visible (T h : ℝ) (hT : 1 ≤ T) :
    1 + 15 * h / 20 ≤ 6 - 15 / 3 + (5 * T - 5) / 10 + 15 * h / 20 := by linarith

/-- Length five with exactly six visible pairs: `<= 3 - h/20` when `eta <= h/8`. -/
theorem length_five_bound (h eta : ℝ) (he : eta ≤ h / 8) :
    3 + 6 * h / 20 + (4 * eta - 4 * h) / 10 ≤ 3 - h / 20 := by linarith

/-- Lengths four and six with one invisible factor, bad triples. -/
theorem even_length_floor :
    (1 : ℝ) ≤ min (3 - 3 * 0.37) (4 - 6 * 0.37) ∧ (1 : ℝ) ≤ 5 - 10 * 0.37 := by
  constructor
  · rw [le_min_iff]; constructor <;> norm_num
  · norm_num

/-- Odd length `m >= 7`: `m - 0.30 C(m-1,2) <= 2.5`. -/
theorem odd_length_seven (m : ℝ) (hm : 7 ≤ m) :
    m - 0.30 * ((m - 1) * (m - 2) / 2) ≤ 2.5 := by nlinarith

/-- Length five with at least seven visible pairs: `5 - 0.30 * 7 = 2.9`. -/
theorem odd_length_five : (5 : ℝ) - 0.30 * 7 = 2.9 := by norm_num

end Conf2Round05Island1
