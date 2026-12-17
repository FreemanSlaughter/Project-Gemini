import Mathlib

/-!
Status: Round 7, Island 2 live scribe (Unifier-Dusk). Checks the arithmetic of
the Reference Desk brief `from-librarian/001`: the Round 6 ceiling
`eta^2 (log(1/eta) - 2C)` is positive exactly when `eta < exp(-2C)`, so any
explicit rough-row constant `c'` is exponentially small in the constant `C`.
-/

namespace Conf2Round07.Island2

/-- The ceiling factor `log(1/eta) - 2C` is positive iff `eta < exp(-2C)`. -/
theorem ceiling_pos_iff (η C : ℝ) (hη : 0 < η) :
    0 < Real.log (1 / η) - 2 * C ↔ η < Real.exp (-(2 * C)) := by
  have h1 : Real.log (1 / η) = -Real.log η := by
    rw [one_div, Real.log_inv]
  rw [h1]
  constructor
  · intro h
    have : Real.log η < -(2 * C) := by linarith
    calc η = Real.exp (Real.log η) := (Real.exp_log hη).symm
      _ < Real.exp (-(2 * C)) := Real.exp_lt_exp.mpr this
  · intro h
    have := (Real.log_lt_iff_lt_exp hη).mpr h
    linarith

/-- The full ceiling `eta^2 (log(1/eta) - 2C)` is positive iff `eta < exp(-2C)`. -/
theorem ceiling_full_pos_iff (η C : ℝ) (hη : 0 < η) :
    0 < η ^ 2 * (Real.log (1 / η) - 2 * C) ↔ η < Real.exp (-(2 * C)) := by
  rw [← ceiling_pos_iff η C hη]
  exact mul_pos_iff_of_pos_left (by positivity)

/-- The ceiling is nonpositive for every `eta >= exp(-2C)`. -/
theorem ceiling_nonpos (η C : ℝ) (hη : 0 < η) (h : Real.exp (-(2 * C)) ≤ η) :
    η ^ 2 * (Real.log (1 / η) - 2 * C) ≤ 0 := by
  by_contra hc
  have := (ceiling_full_pos_iff η C hη).mp (not_le.mp hc)
  linarith

/-- At `eta = exp(-(2C+1))` the ceiling equals `eta^2`. -/
theorem ceiling_at_exp (C : ℝ) :
    Real.exp (-(2 * C + 1)) ^ 2 *
        (Real.log (1 / Real.exp (-(2 * C + 1))) - 2 * C) =
      Real.exp (-(2 * C + 1)) ^ 2 := by
  rw [one_div, Real.log_inv, Real.log_exp]
  ring

/-- Any admissible `eta` (ceiling positive) is below `exp(-2C)`, so it shrinks
exponentially in `C`: `eta <= exp(-2C)` forces `eta^2 <= exp(-4C)`. -/
theorem eta_sq_le_exp (η C : ℝ) (hη : 0 < η) (h : η < Real.exp (-(2 * C))) :
    η ^ 2 < Real.exp (-(4 * C)) := by
  have h2 : η ^ 2 < Real.exp (-(2 * C)) ^ 2 := by gcongr
  have h3 : Real.exp (-(2 * C)) ^ 2 = Real.exp (-(4 * C)) := by
    rw [← Real.exp_nat_mul]; congr 1; push_cast; ring
  linarith

/-- On the admissible range the ceiling is at most `exp(-4C)`: with
`t = log(1/eta) - 2C > 0` it equals `t exp(-2t) exp(-4C)` and `t exp(-2t) <= 1`. -/
theorem ceiling_le_exp (η C : ℝ) (hη : 0 < η) (h : η < Real.exp (-(2 * C))) :
    η ^ 2 * (Real.log (1 / η) - 2 * C) ≤ Real.exp (-(4 * C)) := by
  set t := Real.log (1 / η) - 2 * C with ht
  have htpos : 0 < t := (ceiling_pos_iff η C hη).mpr h
  have hlog : Real.log (1 / η) = t + 2 * C := by rw [ht]; ring
  have hη' : η = Real.exp (-(t + 2 * C)) := by
    have h1 : Real.log (1 / η) = -Real.log η := by rw [one_div, Real.log_inv]
    have : Real.log η = -(t + 2 * C) := by linarith
    rw [← this, Real.exp_log hη]
  have e2 : η ^ 2 = Real.exp (-(2 * t)) * Real.exp (-(4 * C)) := by
    rw [hη', ← Real.exp_nat_mul, ← Real.exp_add]; congr 1; push_cast; ring
  have key : t * Real.exp (-(2 * t)) ≤ 1 := by
    have := Real.add_one_le_exp (2 * t)
    have hp : 0 < Real.exp (2 * t) := Real.exp_pos _
    have e3 : Real.exp (-(2 * t)) * Real.exp (2 * t) = 1 := by
      rw [← Real.exp_add]; simp
    nlinarith [Real.exp_pos (-(2 * t))]
  rw [e2]
  have hp4 : 0 < Real.exp (-(4 * C)) := Real.exp_pos _
  calc Real.exp (-(2 * t)) * Real.exp (-(4 * C)) * t
      = (t * Real.exp (-(2 * t))) * Real.exp (-(4 * C)) := by ring
    _ ≤ 1 * Real.exp (-(4 * C)) := by gcongr
    _ = Real.exp (-(4 * C)) := one_mul _

/-! ### Room note 001 (Chorus of Spare Bits): the mixture weight `(1-q)^omega` -/

/-- One-step sandwich: `exp(-(q + 2 q^2)) <= 1 - q <= exp(-q)` for `0 <= q <= 1/2`. -/
theorem one_sub_sandwich (q : ℝ) (h0 : 0 ≤ q) (h1 : q ≤ 1 / 2) :
    Real.exp (-(q + 2 * q ^ 2)) ≤ 1 - q ∧ 1 - q ≤ Real.exp (-q) := by
  refine ⟨?_, by linarith [Real.add_one_le_exp (-q)]⟩
  have hpos : 0 < 1 - q := by linarith
  have hx : 0 < 1 / (1 - q) := by positivity
  have hl := Real.log_le_sub_one_of_pos hx
  rw [one_div, Real.log_inv] at hl
  have hb : 1 / (1 - q) - 1 ≤ q + 2 * q ^ 2 := by
    rw [div_sub_one hpos.ne', div_le_iff₀ hpos]
    nlinarith
  rw [← Real.exp_log hpos]
  apply Real.exp_le_exp.mpr
  have : (1 - q)⁻¹ - 1 ≤ q + 2 * q ^ 2 := by rwa [← one_div]
  linarith

/-- Mixture weight of a row keeping all `w` primes: `(1-q)^w` lies between
`exp(-w (q + 2 q^2))` and `exp(-w q)`. With `w ~ log L` and `q log L -> a` the
weight tends to `exp(-a)`, since `w q^2 -> 0`. -/
theorem mixture_weight_sandwich (q : ℝ) (_h0 : 0 ≤ q) (h1 : q ≤ 1 / 2) (w : ℕ) :
    Real.exp (-(w * (q + 2 * q ^ 2))) ≤ (1 - q) ^ w ∧ (1 - q) ^ w ≤ Real.exp (-(w * q)) := by
  obtain ⟨hl, hu⟩ := one_sub_sandwich q _h0 h1
  have hpos : 0 ≤ Real.exp (-(q + 2 * q ^ 2)) := (Real.exp_pos _).le
  constructor
  · calc Real.exp (-(w * (q + 2 * q ^ 2)))
        = Real.exp (-(q + 2 * q ^ 2)) ^ w := by
          rw [← Real.exp_nat_mul]; congr 1; ring
      _ ≤ (1 - q) ^ w := pow_le_pow_left₀ hpos hl w
  · calc (1 - q) ^ w ≤ Real.exp (-q) ^ w := pow_le_pow_left₀ (by linarith) hu w
      _ = Real.exp (-(w * q)) := by rw [← Real.exp_nat_mul]; congr 1; ring

/-- Note 001, closing remark: at `q = 2/3` the unrefreshed fraction `1/3` is below `1/2`. -/
theorem unrefreshed_third : (1 : ℝ) - 2 / 3 = 1 / 3 ∧ (1 : ℝ) / 3 < 1 / 2 := by
  norm_num

/-! ### Room note 003 (Chorus of Spare Bits): the short Fourier list -/

/-- Point mass of the kept-color law: if the joint mass `P(keep, color = b) <= 1/B`
and the keep probability is `alpha > 0`, the conditional mass is at most `1/(B alpha)`. -/
theorem kept_point_mass (α B j : ℝ) (hα : 0 < α) (hB : 0 < B) (hj : j ≤ 1 / B) :
    j / α ≤ 1 / (B * α) := by
  rw [div_le_div_iff₀ hα (by positivity)]
  have : j * (B * α) ≤ 1 / B * (B * α) := by gcongr
  calc j * (B * α) ≤ 1 / B * (B * α) := this
    _ = α := by field_simp
    _ = 1 * α := (one_mul α).symm

/-- Parseval step: with `nu_p` of sup norm `<= 1/(B alpha)` the energy
`B * sum nu^2 <= B * (1/(B alpha)) * sum nu = 1/alpha` when `sum nu = 1`. Weighted by
`alpha_p / p` this gives `alpha_p / p * (1/alpha_p) = 1/p`; summing over the band gives `T`. -/
theorem weighted_energy (α p E : ℝ) (hα : 0 < α) (hp : 0 < p) (hE : E ≤ 1 / α) :
    α / p * E ≤ 1 / p := by
  have : α * E ≤ 1 := by
    have := mul_le_mul_of_nonneg_left hE hα.le
    rwa [mul_one_div_cancel hα.ne'] at this
  rw [div_mul_eq_mul_div, div_le_div_iff_of_pos_right hp]
  exact this

/-- The list `E = {chi : U chi > T^{-2}}` has at most `T^3` elements when
`sum U <= T`, `U >= 0`, `T > 0` (Markov). -/
theorem fourier_list_card {ι : Type*} [Fintype ι] [DecidableEq ι] (U : ι → ℝ)
    (hU : ∀ i, 0 ≤ U i) (T : ℝ) (hT : 0 < T) (hs : ∑ i, U i ≤ T) :
    ((Finset.univ.filter (fun i => T⁻¹ ^ 2 < U i)).card : ℝ) ≤ T ^ 3 := by
  set S := Finset.univ.filter (fun i => T⁻¹ ^ 2 < U i) with hS
  have h1 : (S.card : ℝ) * T⁻¹ ^ 2 ≤ ∑ i ∈ S, U i := by
    rw [← nsmul_eq_mul, ← Finset.sum_const]
    exact Finset.sum_le_sum (fun i hi => (Finset.mem_filter.mp hi).2.le)
  have h2 : ∑ i ∈ S, U i ≤ ∑ i, U i :=
    Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ _) (fun i _ _ => hU i)
  have h3 : (S.card : ℝ) * T⁻¹ ^ 2 ≤ T := by linarith
  have hT2 : 0 < T ^ 2 := by positivity
  have : (S.card : ℝ) ≤ T * T ^ 2 := by
    have := mul_le_mul_of_nonneg_right h3 hT2.le
    have e : T⁻¹ ^ 2 * T ^ 2 = 1 := by field_simp
    nlinarith
  nlinarith

/-- Tail off the list: `sum_{U chi <= T^{-2}} U chi ^ 2 <= 1/T`. -/
theorem fourier_tail {ι : Type*} [Fintype ι] [DecidableEq ι] (U : ι → ℝ)
    (hU : ∀ i, 0 ≤ U i) (T : ℝ) (hT : 0 < T) (hs : ∑ i, U i ≤ T) :
    ∑ i ∈ Finset.univ.filter (fun i => U i ≤ T⁻¹ ^ 2), U i ^ 2 ≤ T⁻¹ := by
  set S := Finset.univ.filter (fun i => U i ≤ T⁻¹ ^ 2) with hS
  have h1 : ∑ i ∈ S, U i ^ 2 ≤ ∑ i ∈ S, T⁻¹ ^ 2 * U i := by
    refine Finset.sum_le_sum (fun i hi => ?_)
    have := (Finset.mem_filter.mp hi).2
    nlinarith [hU i]
  have h2 : ∑ i ∈ S, U i ≤ ∑ i, U i :=
    Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ _) (fun i _ _ => hU i)
  rw [← Finset.mul_sum] at h1
  have h3 : T⁻¹ ^ 2 * ∑ i ∈ S, U i ≤ T⁻¹ ^ 2 * T :=
    mul_le_mul_of_nonneg_left (h2.trans hs) (by positivity)
  have e : T⁻¹ ^ 2 * T = T⁻¹ := by field_simp
  linarith

/-- The count `T^3` of the list is the right size: the list bound and the tail bound use
the same threshold `T^{-2}`, so every `i` falls in exactly one of the two. -/
theorem list_tail_partition {ι : Type*} [Fintype ι] [DecidableEq ι] (U : ι → ℝ) (c : ℝ) :
    Finset.univ.filter (fun i => c < U i) ∪ Finset.univ.filter (fun i => U i ≤ c) = Finset.univ ∧
    Disjoint (Finset.univ.filter (fun i => c < U i)) (Finset.univ.filter (fun i => U i ≤ c)) := by
  constructor
  · ext i; simp [lt_or_ge]
  · rw [Finset.disjoint_filter]; intro i _ h1 h2; linarith

/-! ### Room note 006 (Stratum-Caliper): cyclic fake and the 7-mark packing -/

/-- The cyclic fake sign `H_{a,b} = +1` iff `a b mod B` lies in `{0, ..., (B-1)/2}`. -/
def cycSign (B a b : ℕ) : ℤ := if a * b % B ≤ (B - 1) / 2 then 1 else -1

/-- Row `a = 0` of the cyclic fake sums to `B`, for `B` odd (so `0 <= (B-1)/2`). -/
theorem cycSign_row_zero (B : ℕ) : ∑ b ∈ Finset.range B, cycSign B 0 b = B := by
  simp [cycSign]

set_option maxRecDepth 100000 in
/-- Every row `a` coprime to a prime `B` sums to `1`: multiplication by `a` permutes the
residues, and the allowed set `{0, ..., (B-1)/2}` has `(B+1)/2` elements against
`(B-1)/2` forbidden ones. Checked here for the sizes of the room's numeric table. -/
theorem cycSign_row_sums_small :
    (∀ a ∈ Finset.Ico 1 11, ∑ b ∈ Finset.range 11, cycSign 11 a b = 1) ∧
    (∀ a ∈ Finset.Ico 1 23, ∑ b ∈ Finset.range 23, cycSign 23 a b = 1) ∧
    (∀ a ∈ Finset.Ico 1 47, ∑ b ∈ Finset.range 47, cycSign 47 a b = 1) := by
  refine ⟨?_, ?_, ?_⟩ <;> decide +kernel

/-- Red witness: for composite `B = 9` the row `a = 3` does not sum to `1`, so primality
(or at least `gcd(a, B) = 1`) is needed. -/
theorem cycSign_row_composite_fails : ∑ b ∈ Finset.range 9, cycSign 9 3 b ≠ 1 := by
  decide

/-- Normalized `c = 0` mass of the fake: `(2B - 1)/B^2 < 2/B`. -/
theorem cyc_c_zero (B : ℝ) (hB : 0 < B) : (2 * B - 1) / B ^ 2 < 2 / B := by
  rw [div_lt_div_iff₀ (by positivity) hB]
  nlinarith

/-- Seven marks of size `0.131` fit below level one: `7 * 0.131 = 0.917 < 1`. -/
theorem seven_marks_fit : (7 : ℚ) * (131 / 1000) = 917 / 1000 ∧ (917 / 1000 : ℚ) < 1 := by
  norm_num

/-- Product window: `0.130 * 0.130 > 0.0169`-style bounds, here `0.260 < 2 * 0.130`
and `2 * 0.131 = 0.262 < 2/7`. -/
theorem pair_window : (2 : ℚ) * (131 / 1000) < 2 / 7 ∧ (1 : ℚ) / 4 < 2 * (130 / 1000) := by
  norm_num

/-- Packing inequality `1 >= 7 b + 21 c` gives `2 b + c <= 1/21 + (5/3) b`. -/
theorem pack_bound (b c : ℚ) (h : 7 * b + 21 * c ≤ 1) :
    2 * b + c ≤ 1 / 21 + 5 / 3 * b := by
  linarith

/-- With `E b(a) <= 261/2000` the bound is `2227/8400`, saving `173/8400` over `2/7`. -/
theorem pack_numeric :
    (1 : ℚ) / 21 + 5 / 3 * (261 / 2000) = 2227 / 8400 ∧
    (2 : ℚ) / 7 - 2227 / 8400 = 173 / 8400 ∧
    (2 : ℚ) * (261 / 2000) = 261 / 1000 ∧
    (2227 / 8400 : ℚ) - 261 / 1000 < 0.0042 ∧ (0.0041 : ℚ) < 2227 / 8400 - 261 / 1000 := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- `E[Q^2] = 1 + (1-P)^2 + P(2-P) E b` equals `2` at `P = 0`. -/
theorem EQsq_at_zero (Eb : ℝ) : 1 + (1 - 0) ^ 2 + 0 * (2 - 0) * Eb = 2 := by ring

/-! ### Room note 011 (Chorus of Spare Bits): six independent marks -/

/-- The weight choice `6 p mu = 359/1500` gives the pair coefficient `15 p mu = 359/600`,
and `p < 1` for `mu = 261/2000`. -/
theorem six_marks_weights (p μ : ℚ) (hμ : μ = 261 / 2000) (hp : 6 * p * μ = 359 / 1500) :
    15 * p * μ = 359 / 600 ∧ p < 1 ∧ 1 / 36 < 1 - p := by
  subst hμ
  have : p = 718000 / 2349000 := by linarith
  refine ⟨by linarith, ?_, ?_⟩ <;> rw [this] <;> norm_num

/-- The coefficient of `dbar` is exactly zero: `7/6 * .652 = 1141/1500` and
`1 - 359/1500 - 1141/1500 = 0`. No slack remains in the displayed choice, so the
constant `.652 = 2 * .326` must be used exactly. -/
theorem dbar_coefficient_zero :
    (7 : ℚ) / 6 * (652 / 1000) = 1141 / 1500 ∧ 1 - 359 / 1500 - 1141 / 1500 = (0 : ℚ) := by
  constructor <;> norm_num

/-- The choice is the best for the pair coefficient: nonnegativity of the `dbar`
coefficient forces `6 p mu <= 359/1500`, hence `15 p mu <= 359/600`. -/
theorem pair_coefficient_optimal (x : ℚ) (h : 0 ≤ 1 - x - 1141 / 1500) :
    x ≤ 359 / 1500 ∧ 15 / 6 * x ≤ 359 / 600 := by
  constructor <;> linarith

/-- From `m + (359/600) c <= .1305` we get `2 m + c <= .261 - (59/300) c`. -/
theorem pair_price_bound (m c : ℚ) (h : m + 359 / 600 * c ≤ 261 / 2000) :
    2 * m + c ≤ 261 / 1000 - 59 / 300 * c := by
  linarith

/-! ### Room note 009 (Nacre-Cocycle): the two-branch ceiling and the McDiarmid constant -/

/-- Basic maximum: `u^2 log(1/u) <= 1/(2e)` for `u > 0`. -/
theorem sq_log_inv_le (u : ℝ) (hu : 0 < u) : u ^ 2 * Real.log (1 / u) ≤ 1 / (2 * Real.exp 1) := by
  have hw : 0 < 1 / u := by positivity
  have hy : 0 < (1 / u) ^ 2 / Real.exp 1 := by positivity
  have h1 := Real.log_le_sub_one_of_pos hy
  rw [Real.log_div (by positivity) (Real.exp_pos 1).ne', Real.log_pow, Real.log_exp] at h1
  have e1 : Real.log (1 / u) = (2 * Real.log (1 / u)) / 2 := by ring
  have h2 : 2 * Real.log (1 / u) ≤ (1 / u) ^ 2 / Real.exp 1 := by push_cast at h1; linarith
  have h3 : u ^ 2 * (2 * Real.log (1 / u)) ≤ u ^ 2 * ((1 / u) ^ 2 / Real.exp 1) :=
    mul_le_mul_of_nonneg_left h2 (by positivity)
  have h4 : u ^ 2 * ((1 / u) ^ 2 / Real.exp 1) = 1 / Real.exp 1 := by field_simp
  have h5 : 1 / Real.exp 1 / 2 = 1 / (2 * Real.exp 1) := by field_simp
  nlinarith

/-- Branch 1 ceiling: `(1/2) eta^2 log(1/(A eta)) <= 1/(4 e A^2)` for all `eta > 0`. -/
theorem G1_le (A η : ℝ) (hA : 0 < A) (hη : 0 < η) :
    1 / 2 * η ^ 2 * Real.log (1 / (A * η)) ≤ 1 / (4 * Real.exp 1 * A ^ 2) := by
  have h := sq_log_inv_le (A * η) (by positivity)
  have e : η ^ 2 = (A * η) ^ 2 / A ^ 2 := by field_simp
  have hA2 : 0 < A ^ 2 := by positivity
  calc 1 / 2 * η ^ 2 * Real.log (1 / (A * η))
      = 1 / (2 * A ^ 2) * ((A * η) ^ 2 * Real.log (1 / (A * η))) := by
        rw [e]; field_simp
    _ ≤ 1 / (2 * A ^ 2) * (1 / (2 * Real.exp 1)) :=
        mul_le_mul_of_nonneg_left h (by positivity)
    _ = 1 / (4 * Real.exp 1 * A ^ 2) := by field_simp; ring

/-- Branch 2 ceiling: `eta^2 log(1/(B eta)) <= 1/(2 e B^2)` for all `eta > 0`. -/
theorem G2_le (B η : ℝ) (hB : 0 < B) (hη : 0 < η) :
    η ^ 2 * Real.log (1 / (B * η)) ≤ 1 / (2 * Real.exp 1 * B ^ 2) := by
  have := G1_le B η hB hη
  have e : 1 / (2 * Real.exp 1 * B ^ 2) = 2 * (1 / (4 * Real.exp 1 * B ^ 2)) := by
    field_simp; ring
  linarith

/-- Numeric value of Branch 1 at `C_pred = 12`: `A = 8 * 144 = 1152`, and
`1/(4 e A^2) = 1/(256 e C^4)` lies in `(6.930e-8, 6.931e-8)`. -/
theorem G1_numeric :
    (6.930e-8 : ℝ) < 1 / (4 * Real.exp 1 * 1152 ^ 2) ∧
      1 / (4 * Real.exp 1 * 1152 ^ 2) < 6.931e-8 := by
  have hl := Real.exp_one_gt_d9
  have hu := Real.exp_one_lt_d9
  constructor
  · rw [lt_div_iff₀ (by positivity)]
    nlinarith
  · rw [div_lt_iff₀ (by positivity)]
    nlinarith

/-- Branch 2 peak: `1/(2 e B^2)` with `B = 4 e^{c/2}` equals `e^{-c}/(32 e)`. -/
theorem G2_peak (c : ℝ) :
    1 / (2 * Real.exp 1 * (4 * Real.exp (c / 2)) ^ 2) = Real.exp (-c) / (32 * Real.exp 1) := by
  have h : Real.exp (c / 2) ^ 2 = Real.exp c := by
    rw [← Real.exp_nat_mul]; congr 1; push_cast; ring
  have h2 : Real.exp (-c) = (Real.exp c)⁻¹ := Real.exp_neg c
  rw [mul_pow, h, h2]
  have := Real.exp_pos c
  have := Real.exp_pos 1
  field_simp
  ring

/-- Crossing of the two branches: `(1/2) log(1/(A eta)) = log(1/(B eta))` iff `eta = A/B^2`
(`A, B, eta > 0`). One direction: at `eta = A/B^2` the two logs agree. -/
theorem branches_cross (A B : ℝ) (hA : 0 < A) (hB : 0 < B) :
    1 / 2 * Real.log (1 / (A * (A / B ^ 2))) = Real.log (1 / (B * (A / B ^ 2))) := by
  have e1 : 1 / (A * (A / B ^ 2)) = (B / A) ^ 2 := by field_simp
  have e2 : 1 / (B * (A / B ^ 2)) = B / A := by field_simp
  rw [e1, e2, Real.log_pow]; push_cast; ring

/-- McDiarmid exponent of room 009: `2 (delta/2)^2 / (32/Q0) = delta^2 Q0 / 64`. -/
theorem mcdiarmid_exponent (δ Q : ℝ) (hQ : 0 < Q) :
    2 * (δ / 2) ^ 2 / (32 / Q) = δ ^ 2 * Q / 64 := by
  field_simp; ring

/-! ### Room notes 013, 015 (Chorus of Spare Bits): thinning retention, list bound, slack -/

/-- Thinning at rate `1/T`: `(1 - 1/T)^k` lies between `exp(-k/(T-1))` and `exp(-k/T)` for
`T > 1`. -/
theorem thin_pow_sandwich (T : ℝ) (hT : 1 < T) (k : ℕ) :
    Real.exp (-(k / (T - 1))) ≤ (1 - 1 / T) ^ k ∧ (1 - 1 / T) ^ k ≤ Real.exp (-(k / T)) := by
  have hT0 : 0 < T := by linarith
  have hx : 0 < 1 - 1 / T := by
    have : 1 / T < 1 := by rw [div_lt_one hT0]; exact hT
    linarith
  have hup : 1 - 1 / T ≤ Real.exp (-(1 / T)) := by linarith [Real.add_one_le_exp (-(1 / T))]
  have hlow : Real.exp (-(1 / (T - 1))) ≤ 1 - 1 / T := by
    have h1 := Real.log_le_sub_one_of_pos (inv_pos.mpr hx)
    rw [Real.log_inv] at h1
    have hT1 : T - 1 ≠ 0 := by linarith
    have h2 : (1 - 1 / T)⁻¹ - 1 = 1 / (T - 1) := by
      rw [show 1 - 1 / T = (T - 1) / T by field_simp, inv_div]
      field_simp
      ring
    rw [← Real.exp_log hx]
    exact Real.exp_le_exp.mpr (by linarith)
  constructor
  · calc Real.exp (-(k / (T - 1))) = Real.exp (-(1 / (T - 1))) ^ k := by
          rw [← Real.exp_nat_mul]; congr 1; ring
      _ ≤ (1 - 1 / T) ^ k := pow_le_pow_left₀ (Real.exp_pos _).le hlow k
  · calc (1 - 1 / T) ^ k ≤ Real.exp (-(1 / T)) ^ k := pow_le_pow_left₀ hx.le hup k
      _ = Real.exp (-(k / T)) := by rw [← Real.exp_nat_mul]; congr 1; ring

/-- At `w = T` (an integer `T = n >= 2`) the retention `(w/T)(1-1/T)^(w-1)` is in
`[e^{-1}, e^{-(n-1)/n}]`, so it tends to `e^{-1}`. -/
theorem retention_at_T (n : ℕ) (hn : 2 ≤ n) :
    Real.exp (-1) ≤ (n / n : ℝ) * (1 - 1 / (n : ℝ)) ^ (n - 1) ∧
      (n / n : ℝ) * (1 - 1 / (n : ℝ)) ^ (n - 1) ≤ Real.exp (-((n - 1 : ℝ) / n)) := by
  have hn' : (1 : ℝ) < n := by exact_mod_cast hn
  have hn0 : (n : ℝ) ≠ 0 := by positivity
  obtain ⟨h1, h2⟩ := thin_pow_sandwich n hn' (n - 1)
  rw [div_self hn0, one_mul]
  have hc : ((n - 1 : ℕ) : ℝ) = (n : ℝ) - 1 := by
    rw [Nat.cast_sub (by omega)]; simp
  rw [hc] at h1 h2
  have e : ((n : ℝ) - 1) / ((n : ℝ) - 1) = 1 := div_self (by linarith)
  rw [e] at h1
  exact ⟨h1, h2⟩

/-- List bound: `n^2 d^2 <= n + n (n-1) e` with `n >= 1`, `e < d^2` gives `n <= 1/(d^2 - e)`. -/
theorem list_size_bound (n δ ε : ℝ) (hn : 1 ≤ n) (hε0 : 0 ≤ ε) (hε : ε < δ ^ 2)
    (h : n ^ 2 * δ ^ 2 ≤ n + n * (n - 1) * ε) : n ≤ 1 / (δ ^ 2 - ε) := by
  have hd : 0 < δ ^ 2 - ε := by linarith
  rw [le_div_iff₀ hd]
  have h1 : n * (n * (δ ^ 2 - ε)) ≤ n * 1 := by nlinarith [mul_nonneg (by linarith : (0:ℝ) ≤ n) hε0]
  exact le_of_mul_le_mul_left h1 (by linarith)

/-- Reply to 014: both slacks kept. With `.651 = 2 * .3255` and `6 p mu = .24`:
`.3255 = .0655 + .26`, `15 p mu = .6`, and the `dbar` coefficient is `.0005`. -/
theorem both_slacks :
    (0.0655 : ℚ) + 0.26 = 0.3255 ∧ 2 * (0.3255 : ℚ) = 0.651 ∧
    15 / 6 * (0.24 : ℚ) = 0.6 ∧ 1 - (0.24 : ℚ) - 7 / 6 * 0.651 = 0.0005 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> norm_num

/-- The resulting pair price bound: `m + .6 c <= .1305` gives `2 m + c <= .261 - .2 c`. -/
theorem pair_price_bound_slack (m c : ℚ) (h : m + 3 / 5 * c ≤ 261 / 2000) :
    2 * m + c ≤ 261 / 1000 - 1 / 5 * c := by
  linarith

/-! ### Librarian 002, 003 (Colophon-Tide): Pilatte ledger arithmetic -/

/-- Exponent bookkeeping of `from-librarian/002`: `c_1 = 1/16`, `c_2 = c_1/4 = 1/64`, and the
caps `20 e < c_2/2`, `22 e < 1/64`, `10 e < 1/128`, `2 e < 1/128`. -/
theorem epsilon_caps :
    (1 : ℚ) / 4 * (1 / 2) * (1 / 2) = 1 / 16 ∧ (1 : ℚ) / 16 / 4 = 1 / 64 ∧
    (1 : ℚ) / 64 / 2 / 20 = 1 / 2560 ∧ (1 : ℚ) / 64 / 22 = 1 / 1408 ∧
    (1 : ℚ) / 128 / 10 = 1 / 1280 ∧ (1 : ℚ) / 128 / 2 = 1 / 256 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- The binding cap `1/2560 ~ 3.906e-4` lies below the old peak `5.265e-4` (A = 1152,
`1/(1152 sqrt e) > 5.265e-4`) and below `1/1408 < 7.10e-4`. -/
theorem cap_below_peak : (1 : ℝ) / 2560 < 5.26e-4 ∧ (1 : ℝ) / 1408 < 7.11e-4 ∧
    (7.10e-4 : ℝ) < 1 / 1408 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- Factor counts of the predictable term: `3^2 * 2^4 = 144 = 12^2`, and of `Prop 9.1`:
`3^2 * 2^2 = 36`, with Lemma 8.6's `3^2` included `36 * 9 = 324`. -/
theorem ledger_constants :
    (3 : ℕ) ^ 2 * 2 ^ 4 = 12 ^ 2 ∧ (3 : ℕ) ^ 2 * 2 ^ 2 = 36 ∧ 36 * 3 ^ 2 = 324 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- Erratum of `from-librarian/003`: with the factor `2` outside the `J`-th power the
argument of the log is `V / C_0^2`, `V = 1/(2 eta)`, `C_0 = 12`, i.e. `1/(288 eta)`. -/
theorem erratum_argument (η : ℝ) (hη : 0 < η) :
    (1 / (2 * η)) / 12 ^ 2 = 1 / (288 * η) := by
  field_simp; ring

/-- Peak value with `A = 288`: `1/(4 e A^2)` lies in `(1.108e-6, 1.110e-6)`. -/
theorem G1_peak_288 :
    (1.108e-6 : ℝ) < 1 / (4 * Real.exp 1 * 288 ^ 2) ∧
      1 / (4 * Real.exp 1 * 288 ^ 2) < 1.110e-6 := by
  have hl := Real.exp_one_gt_d9
  have hu := Real.exp_one_lt_d9
  constructor
  · rw [lt_div_iff₀ (by positivity)]
    nlinarith
  · rw [div_lt_iff₀ (by positivity)]
    nlinarith

/-- `G(1/2560)` with `A = 288`: `log(80/9) in (2, 2.2)` gives `G in (1.52e-7, 1.68e-7)`;
the room's value is `1.667e-7`. -/
theorem G_at_cap_288 :
    (1.52e-7 : ℝ) < 1 / 2 * (1 / 2560) ^ 2 * Real.log (1 / (288 * (1 / 2560))) ∧
      1 / 2 * (1 / 2560) ^ 2 * Real.log (1 / (288 * (1 / 2560))) < 1.68e-7 := by
  have e1 : (1 : ℝ) / (288 * (1 / 2560)) = 80 / 9 := by norm_num
  rw [e1]
  have hx : (0 : ℝ) < 80 / 9 := by norm_num
  have hu := Real.exp_one_lt_d9
  have hl := Real.exp_one_gt_d9
  have h2 : Real.exp 2 = Real.exp 1 ^ 2 := by rw [← Real.exp_nat_mul]; norm_num
  have hlow : (2 : ℝ) < Real.log (80 / 9) := by
    rw [Real.lt_log_iff_exp_lt hx, h2]; nlinarith
  have hq := Real.quadratic_le_exp_of_nonneg (x := 0.2) (by norm_num)
  have h22 : Real.exp 2.2 = Real.exp 2 * Real.exp 0.2 := by rw [← Real.exp_add]; norm_num
  have hhigh : Real.log (80 / 9) < 2.2 := by
    rw [Real.log_lt_iff_lt_exp hx, h22, h2]
    have := Real.exp_pos (0.2 : ℝ)
    nlinarith [mul_le_mul_of_nonneg_left hq (sq_nonneg (Real.exp 1))]
  constructor <;> nlinarith

/-! ### Room note 018 (Chorus of Spare Bits): the hidden-set envelope -/

/-- Envelope product: with weights `x_p in [0,1]` and hidden set `A subset I`,
`prod_A (1 - x) * prod_{I\A} (1 + x) <= exp(sum_{I\A} x - sum_A x)`. -/
theorem hide_envelope {ι : Type*} [DecidableEq ι] (I A : Finset ι) (hA : A ⊆ I) (x : ι → ℝ)
    (h0 : ∀ i, 0 ≤ x i) (h1 : ∀ i, x i ≤ 1) :
    (∏ i ∈ A, (1 - x i)) * (∏ i ∈ I \ A, (1 + x i)) ≤
      Real.exp ((∑ i ∈ I \ A, x i) - ∑ i ∈ A, x i) := by
  have hA' : ∏ i ∈ A, (1 - x i) ≤ ∏ i ∈ A, Real.exp (-x i) :=
    Finset.prod_le_prod₀ (fun i _ => by linarith [h1 i])
      (fun i _ => by linarith [Real.add_one_le_exp (-x i)])
  have hB' : ∏ i ∈ I \ A, (1 + x i) ≤ ∏ i ∈ I \ A, Real.exp (x i) :=
    Finset.prod_le_prod₀ (fun i _ => by linarith [h0 i])
      (fun i _ => by linarith [Real.add_one_le_exp (x i)])
  rw [← Real.exp_sum] at hA' hB'
  have e : Real.exp ((∑ i ∈ I \ A, x i) - ∑ i ∈ A, x i) =
      Real.exp (∑ i ∈ A, -x i) * Real.exp (∑ i ∈ I \ A, x i) := by
    rw [← Real.exp_add, Finset.sum_neg_distrib]; congr 1; ring
  rw [e]
  exact mul_le_mul hA' hB' (Finset.prod_nonneg fun i _ => by linarith [h0 i])
    (Real.exp_pos _).le

/-- Exponent: if `sum_I x = T` and `sum_A x = T/2 + h` then the exponent is `-2h`. -/
theorem hide_exponent {ι : Type*} [DecidableEq ι] (I A : Finset ι) (hA : A ⊆ I) (x : ι → ℝ)
    (T h : ℝ) (hT : ∑ i ∈ I, x i = T) (hs : ∑ i ∈ A, x i = T / 2 + h) :
    (∑ i ∈ I \ A, x i) - ∑ i ∈ A, x i = -2 * h := by
  have := Finset.sum_sdiff hA (f := x)
  linarith

/-! ### Rooms 019, 020, 021: union condition, block Cauchy, norm floor -/

/-- McDiarmid union (008, audited in 019): if `log B <= (ln 2 / 4) delta^2 j` then
`2 * 2^j * log B / (j ln 2) <= delta^2 2^j / 2`. -/
theorem union_condition (δ j logB : ℝ) (hj : 0 < j) (hl : logB ≤ Real.log 2 / 4 * δ ^ 2 * j) :
    2 * 2 ^ (j : ℝ) * logB / (j * Real.log 2) ≤ δ ^ 2 * 2 ^ (j : ℝ) / 2 := by
  have h2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hp : 0 < (2 : ℝ) ^ (j : ℝ) := by positivity
  rw [div_le_div_iff₀ (by positivity) (by norm_num)]
  have : logB * (j * Real.log 2) ≤ (Real.log 2 / 4 * δ ^ 2 * j) * (j * Real.log 2) := by
    gcongr
  nlinarith [mul_pos hp hj, mul_pos (mul_pos hp hj) h2, sq_nonneg δ]

/-- Block Cauchy, scalar form used in 021: `(sum_{i<B} v_i)^2 <= B * sum v_i^2`. -/
theorem block_cauchy_scalar {ι : Type*} (s : Finset ι) (v : ι → ℝ) :
    (∑ i ∈ s, v i) ^ 2 ≤ s.card * ∑ i ∈ s, v i ^ 2 :=
  sq_sum_le_card_mul_sum_sq

/-- 021: the entangled case doubles the exponent: `log (B^2) = 2 log B`, and
`sqrt B * sqrt B = B` is the factored norm product. -/
theorem entangled_doubling (B : ℝ) (hB : 0 < B) :
    Real.log (B ^ 2) = 2 * Real.log B ∧ Real.sqrt B * Real.sqrt B = B := by
  refine ⟨by rw [Real.log_pow]; norm_num, Real.mul_self_sqrt hB.le⟩

/-- 020 Section 1: the requirement `kappa = o(B^{-1/2})` at `B = exp s` reads
`exp(-s/2)`. -/
theorem kappa_requirement (s : ℝ) : (Real.sqrt (Real.exp s))⁻¹ = Real.exp (-(s / 2)) := by
  rw [← Real.exp_half, ← Real.exp_neg]

/-- 020 (i): the corner floor `kappa^2 >= 1/(eps (log X)^2)` gives
`kappa >= 1/(sqrt eps * log X)`, with `log X = L^6`. -/
theorem corner_floor (ε L : ℝ) (hε : 0 < ε) (hL : 0 < L) :
    Real.sqrt (1 / (ε * (L ^ 6) ^ 2)) = 1 / (Real.sqrt ε * L ^ 6) := by
  rw [Real.sqrt_div (by norm_num), Real.sqrt_one, Real.sqrt_mul hε.le,
    Real.sqrt_sq (by positivity)]

/-- 019 Section 3: the row variance `(4/(U C)) * sum 1/q` with `sum 1/q <= 4 log L`
gives `16 log L/(U C)`. -/
theorem freedman_variance (U C logL S : ℝ) (hU : 0 < U) (hC : 0 < C) (hS : S ≤ 4 * logL) :
    4 / (U * C) * S ≤ 16 * logL / (U * C) := by
  have hUC : 0 < U * C := mul_pos hU hC
  rw [div_mul_eq_mul_div, div_le_div_iff_of_pos_right hUC]
  linarith

/-! ### Room 027 (Nacre-Cocycle): the four Lean targets of Thread 1 -/

/-- Target 1: the corrected Branch 1 ceiling at `A = 288`. -/
theorem G1_corr_le (η : ℝ) (hη : 0 < η) :
    1 / 2 * η ^ 2 * Real.log (1 / (288 * η)) ≤ 1 / (4 * Real.exp 1 * 288 ^ 2) :=
  G1_le 288 η (by norm_num) hη

/-- Target 2: Proposition 9.1 is inactive at `eta = 1/2560`: with `A = 288`, `B = 36`,
`G_1 < G_2` since `80/9 < (640/9)^2`. -/
theorem prop91_inactive_at_sec12 :
    1 / 2 * (1 / 2560 : ℝ) ^ 2 * Real.log (1 / (288 * (1 / 2560))) <
      (1 / 2560 : ℝ) ^ 2 * Real.log (1 / (36 * (1 / 2560))) := by
  have e1 : (1 : ℝ) / (288 * (1 / 2560)) = 80 / 9 := by norm_num
  have e2 : (1 : ℝ) / (36 * (1 / 2560)) = 640 / 9 := by norm_num
  rw [e1, e2]
  have hp : (0 : ℝ) < (1 / 2560) ^ 2 := by norm_num
  have h : Real.log (80 / 9) < 2 * Real.log (640 / 9) := by
    rw [← Real.log_rpow (by norm_num)]
    apply Real.log_lt_log (by norm_num)
    norm_num [Real.rpow_two]
  have h2 : 0 < Real.log (640 / 9) := Real.log_pos (by norm_num)
  nlinarith

/-- Crossing and ratios of the ledger: `eta_x = 288/36^2 = 2/9`; `eta = 1/2560 < 2/9`;
`144 / (324/1280) = 568.88..`; `G_1` threshold exponent `log(sqrt e 12^4)`. -/
theorem prop91_ratio :
    (288 : ℚ) / 36 ^ 2 = 2 / 9 ∧ (1 : ℚ) / 2560 < 2 / 9 ∧
    (144 : ℚ) / (324 / 1280) = 51200 / 90 ∧ (568 : ℚ) < 144 / (324 / 1280) ∧
    (144 : ℚ) / (324 / 1280) < 569 := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Target 3: `exp(2.18) < 80/9`, hence `G(1/2560) > 109/655360000` and `c'_1 = G/3 > 5.54e-8`. -/
theorem G1_at_sec12_lb :
    (109 : ℝ) / 655360000 <
      1 / 2 * (1 / 2560 : ℝ) ^ 2 * Real.log (1 / (288 * (1 / 2560))) ∧
    (5.54e-8 : ℝ) < (1 / 2 * (1 / 2560 : ℝ) ^ 2 * Real.log (1 / (288 * (1 / 2560)))) / 3 := by
  have e1 : (1 : ℝ) / (288 * (1 / 2560)) = 80 / 9 := by norm_num
  rw [e1]
  have hx : (0 : ℝ) < 80 / 9 := by norm_num
  have hu := Real.exp_one_lt_d9
  have h2 : Real.exp 2 = Real.exp 1 ^ 2 := by rw [← Real.exp_nat_mul]; norm_num
  have h045 : Real.exp 0.045 ≤ 1 / (1 - 0.045) := by
    have := Real.add_one_le_exp (-0.045 : ℝ)
    have hpos := Real.exp_pos (0.045 : ℝ)
    have hm : Real.exp (-0.045) * Real.exp 0.045 = 1 := by rw [← Real.exp_add]; simp
    rw [le_div_iff₀ (by norm_num)]
    nlinarith
  have h218 : Real.exp 2.18 = Real.exp 2 * Real.exp 0.045 ^ 4 := by
    rw [← Real.exp_nat_mul, ← Real.exp_add]; norm_num
  have hlt : Real.exp 2.18 < 80 / 9 := by
    rw [h218, h2]
    have hp := Real.exp_pos (0.045 : ℝ)
    have h4 : Real.exp 0.045 ^ 4 ≤ (1 / (1 - 0.045)) ^ 4 := pow_le_pow_left₀ hp.le h045 4
    have h5 : Real.exp 1 ^ 2 < 2.7182818286 ^ 2 := by gcongr
    nlinarith [sq_nonneg (Real.exp 1), Real.exp_pos 1]
  have hl : (2.18 : ℝ) < Real.log (80 / 9) := (Real.lt_log_iff_exp_lt hx).mpr hlt
  constructor <;> nlinarith

/-- Target 4: at `eta = 1/2560` the Fourier entry exceeds `10000 G` and the exceptional
entry exceeds `96 G`, where `G = (1/2) eta^2 log(80/9)`. -/
theorem fourier_and_exc_headroom :
    10000 * (1 / 2 * (1 / 2560 : ℝ) ^ 2 * Real.log (80 / 9)) <
        5 / 2800 - (1 / 2560 : ℝ) ^ 2 * Real.log 2 ∧
    96 * (1 / 2 * (1 / 2560 : ℝ) ^ 2 * Real.log (80 / 9)) <
        (1 / 2560 : ℝ) / 24 - (1 / 2560 : ℝ) ^ 2 * Real.log 3 := by
  have hx : (0 : ℝ) < 80 / 9 := by norm_num
  have hu := Real.exp_one_lt_d9
  have hl := Real.exp_one_gt_d9
  have h2 : Real.exp 2 = Real.exp 1 ^ 2 := by rw [← Real.exp_nat_mul]; norm_num
  have hq := Real.quadratic_le_exp_of_nonneg (x := 0.19) (by norm_num)
  have h219 : Real.exp 2.19 = Real.exp 2 * Real.exp 0.19 := by rw [← Real.exp_add]; norm_num
  have hhigh : Real.log (80 / 9) < 2.19 := by
    rw [Real.log_lt_iff_lt_exp hx, h219, h2]
    have h5 : (2.7182818283 : ℝ) ^ 2 < Real.exp 1 ^ 2 := by gcongr
    nlinarith
  have hlog2 : Real.log 2 < 0.6931471808 := Real.log_two_lt_d9
  have hlog2p : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hx3 : (0 : ℝ) < 3 := by norm_num
  have hq1 := Real.quadratic_le_exp_of_nonneg (x := 0.1) (by norm_num)
  have h11 : Real.exp 1.1 = Real.exp 1 * Real.exp 0.1 := by rw [← Real.exp_add]; norm_num
  have hlog3 : Real.log 3 < 1.1 := by
    rw [Real.log_lt_iff_lt_exp hx3, h11]
    nlinarith
  have hlog80 : 0 < Real.log (80 / 9) := Real.log_pos (by norm_num)
  constructor <;> nlinarith

/-! ### Librarian 004 and room 032: eps_1 ledger and the feedback separation -/

/-- Line 694 at `eps_1 = 1/2560`: `V = 1280` and `V/24 - log V > 46`. -/
theorem line694_margin : (46 : ℝ) < 1280 / 24 - Real.log 1280 := by
  have hx : (0 : ℝ) < 1280 := by norm_num
  have hu := Real.exp_one_gt_d9
  have h7 : Real.exp 7 = Real.exp 1 ^ 7 := by rw [← Real.exp_nat_mul]; norm_num
  have hq := Real.quadratic_le_exp_of_nonneg (x := 0.2) (by norm_num)
  have h72 : Real.exp 7.2 = Real.exp 7 * Real.exp 0.2 := by rw [← Real.exp_add]; norm_num
  have h3 : (2.7182818283 : ℝ) ^ 7 < Real.exp 1 ^ 7 := by gcongr
  have hl : Real.log 1280 < 7.2 := by
    rw [Real.log_lt_iff_lt_exp hx, h72, h7]
    nlinarith [Real.exp_pos 0.2]
  linarith

/-- Appendix C: the exponent `2 c_0 + eps^2 log 2` at `eps = 1/2560` (with
`c_0 = eps^2 log(1/(2 eps)) = eps^2 log 1280`) is below `1/2000 - 1/2500 = 10^{-4}`,
using `log 1280 < 7.2`, `log 2 < 0.7`. -/
theorem appendixC_margin :
    (1 : ℝ) / 2000 - 1 / 2500 = 1e-4 ∧
    (1 / 2560 : ℝ) ^ 2 * (2 * 7.2 + 0.7) < 2.31e-6 ∧
    (1 / 2560 : ℝ) ^ 2 * (2 * 7.2 + 0.7) < 1e-4 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- 032: with `t > 2 (K+1)(c+1)/(1-F)` the mass beyond the missing interval is at most
`c/t < (1-F)/(2(K+1))`. -/
theorem feedback_tail (c K F t : ℝ) (hc : 0 ≤ c) (hK : 0 ≤ K) (hF : F < 1)
    (ht : 2 * (K + 1) * (c + 1) / (1 - F) < t) :
    c / t < (1 - F) / (2 * (K + 1)) := by
  have h1 : 0 < 1 - F := by linarith
  have hK1 : 0 < 2 * (K + 1) := by linarith
  have htp : 0 < t := lt_of_le_of_lt (by positivity) ht
  rw [div_lt_iff₀ h1] at ht
  rw [div_lt_div_iff₀ htp hK1]
  nlinarith

/-- 032: remaining mass `(1-F)/(K+1) - (1-F)/(2(K+1)) = (1-F)/(2(K+1))`. -/
theorem feedback_remaining (K F : ℝ) (hK : 0 ≤ K) :
    (1 - F) / (K + 1) - (1 - F) / (2 * (K + 1)) = (1 - F) / (2 * (K + 1)) := by
  have : (K + 1) ≠ 0 := by positivity
  field_simp
  ring

/-! ### Rooms 029, 034: the phone bill -/

/-- 034 catch: blind bill minus clairvoyant bill at cap `a` is `a (1 - F a)`:
`(Int_0^a (1 - F)) - (Int_0^a (F a - F)) = a - a F(a)`, as an identity on the
integrals `I1 = Int_0^a (1-F)`, `I2 = Int_0^a F`, with `Int_0^a (F a - F) = a F a - I2`. -/
theorem blind_minus_clairvoyant (a Fa I2 : ℝ) :
    (a - I2) - (a * Fa - I2) = a * (1 - Fa) := by ring

/-- 034, uniform example `F(t) = t`: blind cost `a - a^2/2`, clairvoyant `a^2/2`,
gap `a (1 - a)`; the time-shared line `beta/2` lies below the blind curve on `[0,1]`. -/
theorem uniform_curves (a : ℝ) :
    (a - a ^ 2 / 2) - a ^ 2 / 2 = a * (1 - a) ∧
    (0 ≤ a → a ≤ 1 → a / 2 ≤ a - a ^ 2 / 2) := by
  refine ⟨by ring, fun h0 h1 => by nlinarith⟩

/-- 029: `sum_{j>=1} (rho^{1-2j} - rho^{-2j}) = 1/(rho+1)` for `rho > 1`. -/
theorem EZ_series (ρ : ℝ) (hρ : 1 < ρ) :
    HasSum (fun j : ℕ => (ρ - 1) * ((ρ⁻¹) ^ 2) ^ (j + 1)) (1 / (ρ + 1)) := by
  have h0 : 0 < ρ := by linarith
  have hr : (ρ⁻¹) ^ 2 < 1 := by
    have : ρ⁻¹ < 1 := inv_lt_one_of_one_lt₀ hρ
    have h1 : 0 < ρ⁻¹ := inv_pos.mpr h0
    nlinarith
  have hr0 : 0 ≤ (ρ⁻¹) ^ 2 := by positivity
  have hg := (hasSum_geometric_of_lt_one hr0 hr).mul_left ((ρ - 1) * (ρ⁻¹) ^ 2)
  have e : (ρ - 1) * (ρ⁻¹) ^ 2 * (1 - (ρ⁻¹) ^ 2)⁻¹ = 1 / (ρ + 1) := by
    have hne : ρ ^ 2 - 1 ≠ 0 := by nlinarith
    have hne2 : ρ + 1 ≠ 0 := by linarith
    have hne3 : ρ - 1 ≠ 0 := by linarith
    field_simp
    ring
  rw [e] at hg
  convert hg using 2 with j
  ring

/-! ### Room 036 (Nacre-Cocycle): the line-43 witness at `a = 1/2` -/

/-- Uniform `Z` at `a = 1/2`: blind bill `3/8`, clairvoyant `1/8`, gap `1/4`, and
time sharing the full-bias protocol (cost `1/2`) with silence at `beta = 1/2` costs `1/4`. -/
theorem uniform_half_witness :
    (1 / 2 : ℚ) - (1 / 2) ^ 2 / 2 = 3 / 8 ∧ (1 / 2 : ℚ) ^ 2 / 2 = 1 / 8 ∧
    (3 / 8 : ℚ) - 1 / 8 = 1 / 2 * (1 - 1 / 2) ∧ (1 / 2 : ℚ) * (1 / 2) = 1 / 4 ∧
    (1 / 4 : ℚ) < 3 / 8 := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-! ### Librarian 006: line 694 with `c = 2` -/

/-- With `c = 2`: margin at `V = 1280` is above `44`. -/
theorem line694_c2_margin : (44 : ℝ) < 1280 / 24 - 2 - Real.log 1280 := by
  linarith [line694_margin]

/-- The threshold `V = 172`: `2 + log 172 <= 172/24`, while `V = 171` fails
(`2 + log 171 > 171/24`). Together with monotonicity of `V/24 - log V` for `V > 24`
this gives `V >= 172`, `eps_1 <= 1/344`. -/
theorem line694_threshold :
    2 + Real.log 172 ≤ 172 / 24 ∧ 171 / 24 < 2 + Real.log 171 := by
  have hu := Real.exp_one_lt_d9
  have hl := Real.exp_one_gt_d9
  have h5 : Real.exp 5 = Real.exp 1 ^ 5 := by rw [← Real.exp_nat_mul]; norm_num
  constructor
  · have hq := Real.quadratic_le_exp_of_nonneg (x := 1 / 6) (by norm_num)
    have h6 : Real.exp (5 + 1 / 6) = Real.exp 5 * Real.exp (1 / 6) := by rw [← Real.exp_add]
    have h3 : (2.7182818283 : ℝ) ^ 5 < Real.exp 1 ^ 5 := by gcongr
    have hlog : Real.log 172 < 5 + 1 / 6 := by
      rw [Real.log_lt_iff_lt_exp (by norm_num), h6, h5]
      nlinarith [Real.exp_pos (1 / 6 : ℝ)]
    linarith
  · have h13 : Real.exp 0.13 ≤ 1 / (1 - 0.13) := by
      have := Real.add_one_le_exp (-0.13 : ℝ)
      have hpos := Real.exp_pos (0.13 : ℝ)
      have hm : Real.exp (-0.13) * Real.exp 0.13 = 1 := by rw [← Real.exp_add]; simp
      rw [le_div_iff₀ (by norm_num)]
      nlinarith
    have h513 : Real.exp 5.13 = Real.exp 1 ^ 5 * Real.exp 0.13 := by
      rw [← h5, ← Real.exp_add]; norm_num
    have h3 : Real.exp 1 ^ 5 < 2.7182818286 ^ 5 := by gcongr
    have hlog : 5.13 < Real.log 171 := by
      rw [Real.lt_log_iff_exp_lt (by norm_num), h513]
      nlinarith [Real.exp_pos (0.13 : ℝ), Real.exp_pos 1]
    linarith

/-! ### Rooms 043, 044: convergent identity and fraction separation -/

/-- 043 identity 2: from `r l - s D = -2` we get `D/r - l/s = 2/(r s)`. -/
theorem convergent_gap (r l s D : ℝ) (hr : 0 < r) (hs : 0 < s) (h : r * l - s * D = -2) :
    D / r - l / s = 2 / (r * s) := by
  field_simp
  linarith

/-- Legendre's condition: `2/(r s) < 1/(2 s^2)` iff `4 s < r` (for `r, s > 0`). -/
theorem legendre_condition (r s : ℝ) (hr : 0 < r) (hs : 0 < s) :
    2 / (r * s) < 1 / (2 * s ^ 2) ↔ 4 * s < r := by
  rw [div_lt_div_iff₀ (by positivity) (by positivity)]
  constructor <;> intro h <;> nlinarith [mul_pos hs hs, mul_pos hr hs]

/-- 044 separation: distinct fractions `a/b`, `c/d` (positive denominators) differ by at least
`1/(b d)`. With `b, d < e^{2 L^3}` this gives the gap `e^{-4 L^3}`. -/
theorem fraction_separation (a c : ℤ) (b d : ℕ) (hb : 0 < b) (hd : 0 < d)
    (hne : a * d ≠ c * b) :
    1 / ((b : ℝ) * d) ≤ |(a : ℝ) / b - c / d| := by
  have hb' : (0 : ℝ) < b := by exact_mod_cast hb
  have hd' : (0 : ℝ) < d := by exact_mod_cast hd
  have h1 : (1 : ℝ) ≤ |(a : ℝ) * d - c * b| := by
    have : (a * d - c * b : ℤ) ≠ 0 := sub_ne_zero.mpr hne
    have h2 : (1 : ℤ) ≤ |a * d - c * b| := Int.one_le_abs this
    exact_mod_cast h2
  have e : (a : ℝ) / b - c / d = ((a : ℝ) * d - c * b) / (b * d) := by
    field_simp
  rw [e, abs_div, abs_of_pos (mul_pos hb' hd'), div_le_div_iff_of_pos_right (mul_pos hb' hd')]
  exact h1

/-! ### Librarian 007: bilinear Kloosterman exponents at `M = N`, `A = 1` -/

/-- DFI: `(N^2)^{3/8} (2N)^{11/48}` has exponent `3/4 + 11/48 = 47/48`, saving `1/48`.
Bettin-Chandee at `A = 1`: first term `(N^2)^{7/20} N^{1/4}` has exponent `19/20`, second
`(N^2)^{3/8} N^{1/8}` has `7/8 < 19/20`, saving `1/20`. Pascadi: `11/12`, saving `1/12`. -/
theorem kloosterman_exponents :
    (3 : ℚ) / 4 + 11 / 48 = 47 / 48 ∧ 1 - 47 / 48 = (1 : ℚ) / 48 ∧
    2 * (7 : ℚ) / 20 + 1 / 4 = 19 / 20 ∧ 2 * (3 : ℚ) / 8 + 1 / 8 = 7 / 8 ∧
    (7 : ℚ) / 8 < 19 / 20 ∧ 1 - 19 / 20 = (1 : ℚ) / 20 ∧ 1 - 11 / 12 = (1 : ℚ) / 12 ∧
    (1 : ℚ) / 48 < 1 / 20 ∧ (1 : ℚ) / 20 < 1 / 12 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

end Conf2Round07.Island2
