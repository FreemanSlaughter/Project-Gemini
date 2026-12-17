import Mathlib

/-!
# Conference 2, Round 19, Island 2 (live Lean scribe `@unifier-dusk`)

The series certificate for `Ein(3)` and `I(3)` of R17 I2 028.
-/

namespace Conf2Round19.Island2

open Finset

/-- `b n = 3^(n+1) / ((n+1) (n+1)!)`, the absolute value of the `n`-th term of `Ein(3)`. -/
noncomputable def bT (n : ℕ) : ℝ := 3 ^ (n + 1) / (((n : ℝ) + 1) * ((n + 1).factorial : ℝ))

/-- `b (n+1) = b n * 3 (n+1) / (n+2)^2`. -/
theorem bT_succ (n : ℕ) : bT (n + 1) = bT n * (3 * ((n : ℝ) + 1) / ((n : ℝ) + 2) ^ 2) := by
  unfold bT
  rw [Nat.factorial_succ (n + 1), Nat.factorial_succ n]
  push_cast
  field_simp
  ring

/-- `b n` is positive. -/
theorem bT_pos (n : ℕ) : 0 < bT n := by unfold bT; positivity

/-- For `n >= 24` the ratio `3 (n+1) / (n+2)^2` is at most `1/8`. -/
theorem ratio_le (n : ℕ) (hn : 24 ≤ n) : 3 * ((n : ℝ) + 1) / ((n : ℝ) + 2) ^ 2 ≤ 1 / 8 := by
  have h : (24 : ℝ) ≤ n := by exact_mod_cast hn
  rw [div_le_div_iff₀ (by positivity) (by norm_num)]
  nlinarith

/-- Generic geometric tail bound for a series whose terms eventually shrink by a factor `r < 1`. -/
theorem tail_gen (c : ℕ → ℝ) (N : ℕ) (r : ℝ) (hr0 : 0 ≤ r) (hr1 : r < 1)
    (hrat : ∀ n, N ≤ n → |c (n + 1)| ≤ r * |c n|) :
    |∑' n, c n - ∑ n ∈ range N, c n| ≤ |c N| / (1 - r) := by
  have hsum : Summable c := by
    refine summable_of_ratio_norm_eventually_le (r := r) hr1 ?_
    filter_upwards [Filter.eventually_ge_atTop N] with n hn
    simpa [Real.norm_eq_abs] using hrat n hn
  have hs : HasSum c (∑' n, c n) := hsum.hasSum
  have htail : HasSum (fun k => c (k + N)) (∑' n, c n - ∑ i ∈ range N, c i) :=
    (hasSum_nat_add_iff' N).mpr hs
  have hbound : ∀ k : ℕ, |c (k + N)| ≤ |c N| * r ^ k := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      have h1 := hrat (k + N) (by omega)
      calc |c (k + 1 + N)| = |c (k + N + 1)| := by rw [show k + 1 + N = k + N + 1 by ring]
        _ ≤ r * |c (k + N)| := h1
        _ ≤ r * (|c N| * r ^ k) := by gcongr
        _ = |c N| * r ^ (k + 1) := by ring
  have hgeo : HasSum (fun k : ℕ => |c N| * r ^ k) (|c N| * (1 - r)⁻¹) :=
    (hasSum_geometric_of_lt_one hr0 hr1).mul_left _
  have := htail.norm_le_of_bounded hgeo (fun k => by rw [Real.norm_eq_abs]; exact hbound k)
  rw [Real.norm_eq_abs] at this
  rw [div_eq_mul_inv, mul_comm]
  simpa [mul_comm] using this

/-- `Ein(3) = sum_{n>=0} (-1)^n 3^(n+1) / ((n+1) (n+1)!)`. -/
noncomputable def Ein3 : ℝ := ∑' n, (-1 : ℝ) ^ n * bT n

/-- `S(3) = sum_{n>=0} 3^(n+1) / ((n+1) (n+1)!)`, the series of `int_0^3 (e^v - 1)/v dv`. -/
noncomputable def S3 : ℝ := ∑' n, bT n

/-- Ratio hypothesis for `Ein3` terms from `n = 24` on. -/
theorem ein_ratio (n : ℕ) (hn : 24 ≤ n) :
    |(-1 : ℝ) ^ (n + 1) * bT (n + 1)| ≤ 1 / 8 * |(-1 : ℝ) ^ n * bT n| := by
  rw [abs_mul, abs_mul, abs_pow, abs_pow, abs_neg, abs_one, one_pow, one_pow, one_mul, one_mul,
    abs_of_pos (bT_pos _), abs_of_pos (bT_pos _), bT_succ]
  have := ratio_le n hn
  have hb := bT_pos n
  nlinarith

/-- Tail bound for `Ein3` after 24 terms. -/
theorem ein_tail :
    |Ein3 - ∑ n ∈ range 24, (-1 : ℝ) ^ n * bT n| ≤ bT 24 / (1 - 1 / 8) := by
  have := tail_gen (fun n => (-1 : ℝ) ^ n * bT n) 24 (1 / 8) (by norm_num) (by norm_num)
    (fun n hn => ein_ratio n hn)
  simpa [Ein3, abs_mul, abs_pow, abs_of_pos (bT_pos 24)] using this

/-- Tail bound for `S3` after 24 terms. -/
theorem S_tail :
    |S3 - ∑ n ∈ range 24, bT n| ≤ bT 24 / (1 - 1 / 8) := by
  have := tail_gen bT 24 (1 / 8) (by norm_num) (by norm_num)
    (fun n hn => by
      rw [abs_of_pos (bT_pos _), abs_of_pos (bT_pos _), bT_succ]
      have := ratio_le n hn
      have hb := bT_pos n
      nlinarith)
  simpa [S3, abs_of_pos (bT_pos 24)] using this

/-- Numerical value of the 24-term partial sum of `Ein3`, bracketed. -/
theorem ein_partial : (1688876 / 1000000 : ℝ) < ∑ n ∈ range 24, (-1 : ℝ) ^ n * bT n ∧
    ∑ n ∈ range 24, (-1 : ℝ) ^ n * bT n < 168889 / 100000 := by
  simp only [bT, Finset.sum_range_succ, Nat.factorial]
  constructor <;> norm_num

/-- `bT 24` is below `10^-12`. -/
theorem bT24_small : bT 24 / (1 - 1 / 8) < 1 / 10 ^ 12 := by
  unfold bT
  norm_num [Nat.factorial]

/-- Bracket for the 24-term partial sum of `S3`. -/
theorem S_partial : (8257 / 1000 : ℝ) < ∑ n ∈ range 24, bT n ∧ ∑ n ∈ range 24, bT n < 82581 / 10000 := by
  simp only [bT, Finset.sum_range_succ, Nat.factorial]
  constructor <;> norm_num

/-- `1.688875 < Ein(3) < 1.6889`, in particular `Ein(3) < 2`. -/
theorem Ein3_bracket : (1688875 / 1000000 : ℝ) < Ein3 ∧ Ein3 < 16889 / 10000 := by
  have h1 := (abs_le.mp ein_tail)
  have h2 := ein_partial
  have h3 := bT24_small
  constructor <;> linarith [h1.1, h1.2, h2.1, h2.2]

/-- `Ein(3) < 2` (the first claim of R17 I2 028). -/
theorem Ein3_lt_two : Ein3 < 2 := by linarith [Ein3_bracket.2]

/-- `S(3) < 8.259`. -/
theorem S3_upper : S3 < 8259 / 1000 := by
  have h1 := (abs_le.mp S_tail)
  have h2 := S_partial
  have h3 := bT24_small
  linarith [h1.2, h2.2]

/-- `exp(-3) < 0.049788`. -/
theorem exp_neg_three_lt : Real.exp (-3) < 49788 / 1000000 := by
  have h1 := Real.exp_one_gt_d9
  have h3 : Real.exp 3 = Real.exp 1 ^ 3 := by rw [← Real.exp_nat_mul]; norm_num
  have h4 : (200855 / 10000 : ℝ) < Real.exp 3 := by
    rw [h3]
    have : (2.7182818283 : ℝ) ^ 3 ≤ Real.exp 1 ^ 3 := by gcongr
    norm_num at this
    linarith
  rw [Real.exp_neg, inv_eq_one_div, div_lt_iff₀ (Real.exp_pos 3)]
  linarith

/-- **The second claim of R17 I2 028**: `2 I(3)/3 > 17/20`, with `I(3) = Ein(3) - e^{-3} S(3)`. -/
theorem I3_cert : (17 / 20 : ℝ) < 2 * (Ein3 - Real.exp (-3) * S3) / 3 := by
  have hE := Ein3_bracket.1
  have hS := S3_upper
  have hX := exp_neg_three_lt
  have hX0 := Real.exp_pos (-3)
  have h1 : Real.exp (-3) * S3 < Real.exp (-3) * (8259 / 1000) := mul_lt_mul_of_pos_left hS hX0
  have h2 : Real.exp (-3) * (8259 / 1000) < 49788 / 1000000 * (8259 / 1000) := by
    apply mul_lt_mul_of_pos_right hX (by norm_num)
  linarith

/-! ### Room 001: `lambda(mk) mu(m) = mu(m)^2 lambda(k)` -/

/-- The Liouville function `lambda(n) = (-1)^Omega(n)`. -/
def liou (n : ℕ) : ℤ := (-1) ^ (ArithmeticFunction.cardFactors n)

/-- `lambda` is completely multiplicative on positive integers. -/
theorem liou_mul (m k : ℕ) (hm : m ≠ 0) (hk : k ≠ 0) : liou (m * k) = liou m * liou k := by
  unfold liou
  rw [ArithmeticFunction.cardFactors_mul hm hk, pow_add]

/-- For squarefree `m`, `mu(m) = lambda(m)`. -/
theorem moebius_eq_liou (m : ℕ) (hm : Squarefree m) : (ArithmeticFunction.moebius m : ℤ) = liou m := by
  unfold liou
  exact ArithmeticFunction.moebius_apply_of_squarefree hm

/-- The band identity of room 001: `lambda(m k) mu(m) = mu(m)^2 lambda(k)` for squarefree `m`
(coprimality is not even needed; `m, k` are nonzero). -/
theorem liou_mul_moebius (m k : ℕ) (hm : Squarefree m) (hk : k ≠ 0) :
    liou (m * k) * (ArithmeticFunction.moebius m : ℤ) = (ArithmeticFunction.moebius m : ℤ) ^ 2 * liou k := by
  have hm0 : m ≠ 0 := hm.ne_zero
  rw [liou_mul m k hm0 hk, ← moebius_eq_liou m hm]
  ring

/-! ### Room 011: the Volume 9 identity on `Omega <= 3` -/

/-- Number of `n` in `S` with `Omega n = j`, as a real number. -/
noncomputable def cntOm (S : Finset ℕ) (j : ℕ) : ℝ :=
  ∑ n ∈ S, if ArithmeticFunction.cardFactors n = j then (1 : ℝ) else 0

/-- Pointwise: with `Omega n in {1,2,3}`, the count indicator sum is `1`. -/
theorem ind_sum_one (n : ℕ) (h1 : 1 ≤ ArithmeticFunction.cardFactors n)
    (h3 : ArithmeticFunction.cardFactors n ≤ 3) :
    (1 : ℝ) = (if ArithmeticFunction.cardFactors n = 1 then 1 else 0)
      + (if ArithmeticFunction.cardFactors n = 2 then 1 else 0)
      + (if ArithmeticFunction.cardFactors n = 3 then 1 else 0) := by
  generalize ArithmeticFunction.cardFactors n = k at h1 h3
  interval_cases k <;> simp

/-- Pointwise: with `Omega n in {1,2,3}`, `lambda(n) = -1_{Omega=1} + 1_{Omega=2} - 1_{Omega=3}`. -/
theorem liou_ind (n : ℕ) (h1 : 1 ≤ ArithmeticFunction.cardFactors n)
    (h3 : ArithmeticFunction.cardFactors n ≤ 3) :
    (liou n : ℝ) = -(if ArithmeticFunction.cardFactors n = 1 then 1 else 0)
      + (if ArithmeticFunction.cardFactors n = 2 then 1 else 0)
      - (if ArithmeticFunction.cardFactors n = 3 then 1 else 0) := by
  unfold liou
  generalize ArithmeticFunction.cardFactors n = k at h1 h3
  interval_cases k <;> simp

/-- With `T, B, C` the counts of `Omega = 1, 2, 3`: `R = T + B + C` on a rough set with `Omega <= 3`. -/
theorem R_decomp (S : Finset ℕ)
    (hS : ∀ n ∈ S, 1 ≤ ArithmeticFunction.cardFactors n ∧ ArithmeticFunction.cardFactors n ≤ 3) :
    (S.card : ℝ) = cntOm S 1 + cntOm S 2 + cntOm S 3 := by
  unfold cntOm
  rw [← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
  simp only [Finset.card_eq_sum_ones, Nat.cast_sum, Nat.cast_one]
  exact Finset.sum_congr rfl fun n hn => ind_sum_one n (hS n hn).1 (hS n hn).2

/-- `Q = sum lambda = -T + B - C` on a rough set with `Omega <= 3`. -/
theorem Q_decomp (S : Finset ℕ)
    (hS : ∀ n ∈ S, 1 ≤ ArithmeticFunction.cardFactors n ∧ ArithmeticFunction.cardFactors n ≤ 3) :
    (∑ n ∈ S, (liou n : ℝ)) = -cntOm S 1 + cntOm S 2 - cntOm S 3 := by
  unfold cntOm
  rw [← Finset.sum_neg_distrib, ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
  exact Finset.sum_congr rfl fun n hn => liou_ind n (hS n hn).1 (hS n hn).2

/-- The `ring` target of room 011: `2T + Q - cR = (1-c) R - 2C` for `R = T+B+C`, `Q = -T+B-C`. -/
theorem volume9_ring (T B C c : ℝ) :
    2 * T + (-T + B - C) - c * (T + B + C) = (1 - c) * (T + B + C) - 2 * C := by ring

/-- The room 011 identity for an actual finite set `S` of rough numbers with `Omega <= 3`. -/
theorem volume9_identity (S : Finset ℕ)
    (hS : ∀ n ∈ S, 1 ≤ ArithmeticFunction.cardFactors n ∧ ArithmeticFunction.cardFactors n ≤ 3)
    (c : ℝ) :
    2 * cntOm S 1 + (∑ n ∈ S, (liou n : ℝ)) - c * (S.card : ℝ)
      = (1 - c) * (S.card : ℝ) - 2 * cntOm S 3 := by
  rw [Q_decomp S hS, R_decomp S hS]
  ring

/-- Selberg's world `lambda = +1` on `S`: no primes and no triples, and `Q_a / R_a = 1`. -/
theorem selberg_world (S : Finset ℕ) (hne : S.Nonempty)
    (hS : ∀ n ∈ S, 1 ≤ ArithmeticFunction.cardFactors n ∧ ArithmeticFunction.cardFactors n ≤ 3)
    (hpos : ∀ n ∈ S, liou n = 1) :
    cntOm S 1 = 0 ∧ cntOm S 3 = 0 ∧ (∑ n ∈ S, (liou n : ℝ)) / (S.card : ℝ) = 1 := by
  have hev : ∀ n ∈ S, ArithmeticFunction.cardFactors n = 2 := by
    intro n hn
    obtain ⟨h1, h3⟩ := hS n hn
    have := hpos n hn
    unfold liou at this
    generalize ArithmeticFunction.cardFactors n = k at h1 h3 this
    interval_cases k <;> simp_all
  have hT : cntOm S 1 = 0 := by
    unfold cntOm
    exact Finset.sum_eq_zero fun n hn => by simp [hev n hn]
  have hC : cntOm S 3 = 0 := by
    unfold cntOm
    exact Finset.sum_eq_zero fun n hn => by simp [hev n hn]
  refine ⟨hT, hC, ?_⟩
  have hQ : (∑ n ∈ S, (liou n : ℝ)) = S.card := by
    rw [Finset.card_eq_sum_ones, Nat.cast_sum]
    exact Finset.sum_congr rfl fun n hn => by simp [hpos n hn]
  have hcard : (S.card : ℝ) ≠ 0 := by
    exact_mod_cast hne.card_pos.ne'
  rw [hQ, div_self hcard]

/-! ### R18 I2 040: the final rational K = 100 inequality (inputs taken from the certified tables) -/

/-- The K = 100 coefficient `coef2 = (8/pi) * A_9 * A(91) * (B_100 * M(91) + err_9)`. -/
noncomputable def coef2 (Am A M err B : ℝ) : ℝ := (8 / Real.pi) * Am * A * (B * M + err)

/-- Monotonicity of `coef2` in all inputs, so rounded-up certified inputs suffice. -/
theorem coef2_le {Am A M err B Am' A' M' err' B' : ℝ}
    (hAm0 : 0 ≤ Am) (hA0 : 0 ≤ A) (hM0 : 0 ≤ M) (herr0 : 0 ≤ err) (hB0 : 0 ≤ B)
    (hAm : Am ≤ Am') (hA : A ≤ A') (hM : M ≤ M') (herr : err ≤ err') (hB : B ≤ B') :
    coef2 Am A M err B ≤ (8 / 3.141592) * Am' * A' * (B' * M' + err') := by
  unfold coef2
  have hpi : (3.141592 : ℝ) < Real.pi := Real.pi_gt_d6
  have h8 : 8 / Real.pi ≤ 8 / 3.141592 :=
    div_le_div_of_nonneg_left (by norm_num) (by norm_num) hpi.le
  have h8' : 0 ≤ 8 / Real.pi := by positivity
  have hBM : B * M + err ≤ B' * M' + err' := by
    have := mul_le_mul hB hM hM0 (hB0.trans hB)
    linarith
  have hBM0 : 0 ≤ B * M + err := by positivity
  have hA'0 : 0 ≤ A' := hA0.trans hA
  have hAm'0 : 0 ≤ Am' := hAm0.trans hAm
  have hBM'0 : 0 ≤ B' * M' + err' := hBM0.trans hBM
  calc (8 / Real.pi) * Am * A * (B * M + err)
      ≤ (8 / 3.141592) * Am' * A' * (B' * M' + err') := by
        gcongr

/-- Final K = 100 bounds from the `m = 9`, `k = 91`, `K_max = 184` certificate: for `Am <= 0.42331306`,
`A <= 0.13815744`, `M <= 0.18322577`, `err <= 0.000375`, `B <= 1.808369549`, the quantity
`18 * mult * (8/9)^50 * sqrt(coef2)` is `< 0.01107942` (BV, mult 1), `< 0.00949666` (7/12, mult 6/7)
and `< 0.00923285` (Maynard II, mult 5/6). -/
theorem K100_final {Am A M err B : ℝ}
    (hAm0 : 0 ≤ Am) (hA0 : 0 ≤ A) (hM0 : 0 ≤ M) (herr0 : 0 ≤ err) (hB0 : 0 ≤ B)
    (hAm : Am ≤ 0.42331306) (hA : A ≤ 0.13815744) (hM : M ≤ 0.18322577)
    (herr : err ≤ 0.000375) (hB : B ≤ 1.808369549) :
    18 * 1 * (8 / 9 : ℝ) ^ 50 * Real.sqrt (coef2 Am A M err B) < 0.01107942 ∧
    18 * (6 / 7) * (8 / 9 : ℝ) ^ 50 * Real.sqrt (coef2 Am A M err B) < 0.00949666 ∧
    18 * (5 / 6) * (8 / 9 : ℝ) ^ 50 * Real.sqrt (coef2 Am A M err B) < 0.00923285 := by
  have hc := coef2_le hAm0 hA0 hM0 herr0 hB0 hAm hA hM herr hB
  have hc0 : 0 ≤ coef2 Am A M err B := by
    unfold coef2
    have : 0 ≤ 8 / Real.pi := by positivity
    positivity
  have key : ∀ (mult t : ℝ), 0 < mult → 0 < t →
      (18 * mult * (8 / 9 : ℝ) ^ 50) ^ 2 *
        ((8 / 3.141592) * 0.42331306 * 0.13815744 * (1.808369549 * 0.18322577 + 0.000375)) < t ^ 2 →
      18 * mult * (8 / 9 : ℝ) ^ 50 * Real.sqrt (coef2 Am A M err B) < t := by
    intro mult t hm ht h
    have hk : 0 < 18 * mult * (8 / 9 : ℝ) ^ 50 := by positivity
    have hs : Real.sqrt (coef2 Am A M err B) < t / (18 * mult * (8 / 9 : ℝ) ^ 50) := by
      rw [Real.sqrt_lt' (by positivity), div_pow, lt_div_iff₀ (by positivity)]
      calc coef2 Am A M err B * (18 * mult * (8 / 9 : ℝ) ^ 50) ^ 2
          ≤ ((8 / 3.141592) * 0.42331306 * 0.13815744 * (1.808369549 * 0.18322577 + 0.000375))
              * (18 * mult * (8 / 9 : ℝ) ^ 50) ^ 2 := by gcongr
        _ < t ^ 2 := by linarith
    calc 18 * mult * (8 / 9 : ℝ) ^ 50 * Real.sqrt (coef2 Am A M err B)
        < 18 * mult * (8 / 9 : ℝ) ^ 50 * (t / (18 * mult * (8 / 9 : ℝ) ^ 50)) :=
          mul_lt_mul_of_pos_left hs hk
      _ = t := by field_simp
  refine ⟨key 1 _ (by norm_num) (by norm_num) ?_, key (6 / 7) _ (by norm_num) (by norm_num) ?_,
    key (5 / 6) _ (by norm_num) (by norm_num) ?_⟩ <;> norm_num

/-! ### Room 029: the plain factor `1.40936794...` is below `1.41` -/

/-- Lower bound `log (6/7) >= -0.15416` from the Mathlib `log(1-x)` series with `x = 1/7`. -/
theorem log_67_ge : -0.15416 ≤ Real.log (6 / 7) := by
  have h := Real.abs_log_sub_add_sum_range_le (x := (1 / 7 : ℝ)) (by norm_num [abs_of_pos]) 5
  have e : (1 : ℝ) - 1 / 7 = 6 / 7 := by norm_num
  rw [e] at h
  have h2 := (abs_le.mp h).1
  simp only [Finset.sum_range_succ, Finset.sum_range_zero] at h2
  rw [abs_of_pos (by norm_num : (0 : ℝ) < 1 / 7)] at h2
  norm_num at h2 ⊢
  linarith

/-- Room 029 (`remainder-in-flight`): the plain factor
`2 - 2/(3 log 2) * (1 + 6 log(6/7) + log(12/7))` (true value `1.40936794...`) is `< 1.41`. -/
theorem plain_factor_lt : 2 - 2 / (3 * Real.log 2) * (1 + 6 * Real.log (6 / 7) + Real.log (12 / 7)) < 1.41 := by
  have hL : (0.6931471803 : ℝ) < Real.log 2 := Real.log_two_gt_d9
  have hLu : Real.log 2 < 0.6931471808 := Real.log_two_lt_d9
  have hs := log_67_ge
  have e : Real.log (12 / 7) = Real.log 2 + Real.log (6 / 7) := by
    rw [← Real.log_mul (by norm_num) (by norm_num)]; norm_num
  rw [e]
  set L := Real.log 2
  set a := Real.log (6 / 7)
  have hLp : 0 < L := by linarith
  have key : 2 / (3 * L) * (1 + 6 * a + (L + a)) > 0.59 := by
    rw [gt_iff_lt, show 2 / (3 * L) * (1 + 6 * a + (L + a)) = 2 * (1 + 7 * a + L) / (3 * L) by
      field_simp; ring, lt_div_iff₀ (by positivity)]
    nlinarith
  linarith

/-! ### Room 032: Layer 1 Volume 9 `K = 100` final assembly; room 035: the step-function value -/

/-- The geometric constant `beta^89 / (1 - beta)` for `beta = 0.942809042`.  Note this is `<= 0.092553`;
the value `0.087279` quoted in room 032 is `beta^90 / (1 - beta)`, not `beta^89 / (1 - beta)`. -/
theorem beta89_bound : (0.942809042 : ℝ) ^ 89 / (1 - 0.942809042) ≤ 0.092553 := by
  rw [div_le_iff₀ (by norm_num)]
  norm_num

/-- The shifted constant is the one quoted in room 032, `beta^90 / (1 - beta) <= 0.087279`. -/
theorem beta90_bound : (0.942809042 : ℝ) ^ 90 / (1 - 0.942809042) ≤ 0.087279 := by
  rw [div_le_iff₀ (by norm_num)]
  norm_num

/-- One Layer 1 tier of the room 032 assembly:
`(C/2250 + H) * G + c_mod * tail + 1e-14 + 1e-40 < target` from `G <= 0.092553`, `tail <= 0.00116417`. -/
theorem layer1_tier (C H c G t target : ℝ) (hC : 0 ≤ C) (hH : 0 ≤ H) (hc : 0 ≤ c)
    (hG : G ≤ 0.092553) (ht : t ≤ 0.00116417)
    (htarget : (C / 2250 + H) * 0.092553 + c * 0.00116417 + 1 / 10 ^ 14 + 1 / 10 ^ 40 < target) :
    (C / 2250 + H) * G + c * t + 1 / 10 ^ 14 + 1 / 10 ^ 40 < target := by
  have h1 : (C / 2250 + H) * G ≤ (C / 2250 + H) * 0.092553 :=
    mul_le_mul_of_nonneg_left hG (by positivity)
  have h2 : c * t ≤ c * 0.00116417 := mul_le_mul_of_nonneg_left ht hc
  linarith

/-- Room 032: all four Layer 1 `K = 100` bounds on unmodified Volume 9 counts.
Fouvry 1987 Cor. 2(ii)+Cor. 5 (`c_mod = 5/3`, `C = 1.0812`, `H = 3.09e-7`), Maynard-I-only (`C = 1.5429`),
Lichtman `7/12` (`c_mod = 12/7`, `C = 1.1053`, `H = 3.13e-7`), classical BV (`c_mod = 2`, `C = 1.2590`,
`H = 3.39e-7`). -/
theorem layer1_K100 (G t : ℝ) (hG : G ≤ 0.092553) (ht : t ≤ 0.00116417) :
    (1.0812 / 2250 + 3.09e-7) * G + (5 / 3) * t + 1 / 10 ^ 14 + 1 / 10 ^ 40 < 0.00198480 ∧
    (1.5429 / 2250 + 3.09e-7) * G + (5 / 3) * t + 1 / 10 ^ 14 + 1 / 10 ^ 40 < 0.00200379 ∧
    (1.1053 / 2250 + 3.13e-7) * G + (12 / 7) * t + 1 / 10 ^ 14 + 1 / 10 ^ 40 < 0.00204123 ∧
    (1.2590 / 2250 + 3.39e-7) * G + 2 * t + 1 / 10 ^ 14 + 1 / 10 ^ 40 < 0.00238017 := by
  refine ⟨layer1_tier _ _ _ G t _ (by norm_num) (by norm_num) (by norm_num) hG ht (by norm_num),
    layer1_tier _ _ _ G t _ (by norm_num) (by norm_num) (by norm_num) hG ht (by norm_num),
    layer1_tier _ _ _ G t _ (by norm_num) (by norm_num) (by norm_num) hG ht (by norm_num),
    layer1_tier _ _ _ G t _ (by norm_num) (by norm_num) (by norm_num) hG ht (by norm_num)⟩

/-- Room 035, item 1: the step `1_(1/4,1/2)` has plain factor `2 - log(3/2)/log 2`, below `1/log 2`
(equivalently `log (8/3) < 1`), so it is beaten by the linear law. -/
theorem step_factor_lt : 2 - Real.log (3 / 2) / Real.log 2 < 1 / Real.log 2 := by
  have hL : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have h3 : Real.log (3 / 2) = Real.log 3 - Real.log 2 := Real.log_div (by norm_num) (by norm_num)
  have h8 : Real.log (8 / 3) = 3 * Real.log 2 - Real.log 3 := by
    rw [Real.log_div (by norm_num) (by norm_num),
      show (8 : ℝ) = 2 ^ 3 by norm_num, Real.log_pow]
    norm_num
  have hlt : Real.log (8 / 3) < 1 := by
    rw [Real.log_lt_iff_lt_exp (by norm_num)]
    have := Real.exp_one_gt_d9
    linarith
  rw [h3] at *
  have e : 2 - (Real.log 3 - Real.log 2) / Real.log 2 - 1 / Real.log 2
      = (3 * Real.log 2 - Real.log 3 - 1) / Real.log 2 := by
    field_simp; ring
  have : (3 * Real.log 2 - Real.log 3 - 1) / Real.log 2 < 0 :=
    div_neg_of_neg_of_pos (by linarith) hL
  linarith

/-! ### Room 038: the line floor `4 - 2/log 2 = 1.11461...` -/

/-- Room 038: the line floor `4 - 2 / log 2` lies in `(1.1146, 1.1147)`, below the explicit law's `1.41`. -/
theorem line_floor_bracket : 1.1146 < 4 - 2 / Real.log 2 ∧ 4 - 2 / Real.log 2 < 1.1147 := by
  have hL : (0.6931471803 : ℝ) < Real.log 2 := Real.log_two_gt_d9
  have hLu : Real.log 2 < 0.6931471808 := Real.log_two_lt_d9
  have hp : 0 < Real.log 2 := by linarith
  constructor
  · have : 2 / Real.log 2 < 2.8854 := by
      rw [div_lt_iff₀ hp]; nlinarith
    linarith
  · have : 2.8853 < 2 / Real.log 2 := by
      rw [lt_div_iff₀ hp]; nlinarith
    linarith

/-! ### Room 045: the soft-threshold inequality for balanced 4-lists -/

/-- The soft threshold `soft(d) = sign(d) (|d| - 1/8)_+`. -/
noncomputable def soft (d : ℝ) : ℝ := max (d - 1 / 8) 0 - max (-d - 1 / 8) 0

/-- Room 045: `soft d <= 1/12` for `d <= 5/24`, so each light pair contributes at most `1/12`. -/
theorem soft_le (d : ℝ) (hd : d ≤ 5 / 24) : soft d ≤ 1 / 12 := by
  unfold soft
  simp only [max_def]
  split_ifs <;> linarith

/-- Room 045 (target for `@unifier-dusk`): three reals at most `5/24` with sum above `1/8` have
nonnegative soft sum. -/
theorem soft_sum_nonneg (d₁ d₂ d₃ : ℝ) (h₁ : d₁ ≤ 5 / 24) (h₂ : d₂ ≤ 5 / 24) (h₃ : d₃ ≤ 5 / 24)
    (hs : 1 / 8 < d₁ + d₂ + d₃) : 0 ≤ soft d₁ + soft d₂ + soft d₃ := by
  unfold soft
  simp only [max_def]
  split_ifs <;> linarith

/-- Room 045, the pair kernel `e(s) = j(s) + 2s - 4/3` equals `2 soft(s - 7/24)` for
`j(s) = min 1 (max (1/2) (4/3 - 2s))`. -/
theorem pair_kernel_eq_soft (s : ℝ) :
    min 1 (max (1 / 2) (4 / 3 - 2 * s)) + 2 * s - 4 / 3 = 2 * soft (s - 7 / 24) := by
  unfold soft
  simp only [max_def, min_def]
  split_ifs <;> linarith

/-! ### Room 051: the three-line Farkas certificate -/

/-- Room 051: for `5/24 < b`, the 4-list `(1-3b,b,b,b)` (`J <= 1`) and the 5-list `(b,b,b,b,1-4b)`
(`J >= 0`, `j2(b,1-4b) <= 1`) force incompatible bounds on `y = j2(b,b)`. -/
theorem farkas_floor (b x y : ℝ) (hb : 5 / 24 < b) (hx : x ≤ 1)
    (h5 : 0 ≤ -12 * (1 - 2 * b) - 3 * (2 * (4 * b) - 1) + 6 * y + 4 * x)
    (h4 : (6 * b - 1) - 3 * (1 - 2 * b) + 3 * y ≤ 1) : False := by
  linarith

/-- The gap of room 051: the lower bound `5/6` exceeds the upper bound `(5-12b)/3` by `4b - 5/6` (room 051 writes `2b - 5/12`, which is half of it). -/
theorem farkas_gap (b : ℝ) : 5 / 6 - (5 - 12 * b) / 3 = 4 * b - 5 / 6 := by ring

end Conf2Round19.Island2
