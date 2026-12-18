import Mathlib

/-!
# Round 27, Island 3: the degree-8 Newton-cone dual `(31/16, -23/8, 3, -1)`

Algebra only, for the profile `g(s) = 31/16 T^2 - 23/8 T^4 + 3 T^6 - T^8` with `T = 1/2 - s`.
The four-part sign and the semiprime (second-derivative) sign are sealed. A scope correction is
recorded in `c8_constant`: the eight-part constant is `-1/10080`, not `0`.
-/

namespace Conf2Round27Island3

/-- The degree-8 Newton-cone dual in untruncated polynomial form. -/
noncomputable def gD8 (s : ℝ) : ℝ :=
  31 / 16 * (1 / 2 - s) ^ 2 - 23 / 8 * (1 / 2 - s) ^ 4 + 3 * (1 / 2 - s) ^ 6
    - (1 / 2 - s) ^ 8

/-- Semiprime sign: `g''(s) = 8 s^2 (1-s)^2 (6 + 7 s (1-s))`, written with `T = 1/2 - s`, and it is
nonnegative on `[0,1]`. -/
theorem gD8_second_deriv (s : ℝ) (h0 : 0 ≤ s) (h1 : s ≤ 1) :
    2 * (31 / 16) + 12 * (-23 / 8) * (1 / 2 - s) ^ 2 + 30 * 3 * (1 / 2 - s) ^ 4
        + 56 * (-1) * (1 / 2 - s) ^ 6 = 8 * s ^ 2 * (1 - s) ^ 2 * (6 + 7 * (s * (1 - s))) ∧
      0 ≤ 8 * s ^ 2 * (1 - s) ^ 2 * (6 + 7 * (s * (1 - s))) := by
  refine ⟨by ring, ?_⟩
  have : 0 ≤ s * (1 - s) := mul_nonneg h0 (by linarith)
  positivity

/-- Four-part identity: on `a + b + c + d = 1`, with `e2, e3` the elementary symmetric functions,
`(1/2) sum_S (-1)^|S| g(x_S) = -abcd (48 e2 - 28 e3 + 28 abcd + 56 e2^2)`. -/
theorem gD8_k4_exact (a b c d : ℝ) (hs : a + b + c + d = 1) :
    1 / 2 * (gD8 0 - gD8 (a) - gD8 (b) - gD8 (c) - gD8 (d) + gD8 (a + b) + gD8 (a + c) + gD8 (a + d) + gD8 (b + c) + gD8 (b + d) + gD8 (c + d) - gD8 (a + b + c) - gD8 (a + b + d) - gD8 (a + c + d) - gD8 (b + c + d) + gD8 (a + b + c + d)) =
      -(a * b * c * d * (48 * (a * b + a * c + a * d + b * c + b * d + c * d)
        - 28 * (a * b * c + a * b * d + a * c * d + b * c * d) + 28 * (a * b * c * d)
        + 56 * (a * b + a * c + a * d + b * c + b * d + c * d) ^ 2)) := by
  have hd : d = 1 - a - b - c := by linarith
  subst hd
  unfold gD8
  ring

/-- Four-part sign: the bracket is nonnegative, so the four-part score is nonpositive. Uses
`3 e3 <= e2` when the parts sum to one. -/
theorem gD8_k4_nonpos (a b c d : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d)
    (hs : a + b + c + d = 1) :
    -(a * b * c * d * (48 * (a * b + a * c + a * d + b * c + b * d + c * d)
        - 28 * (a * b * c + a * b * d + a * c * d + b * c * d) + 28 * (a * b * c * d)
        + 56 * (a * b + a * c + a * d + b * c + b * d + c * d) ^ 2)) ≤ 0 := by
  have hd' : d = 1 - a - b - c := by linarith
  have h3 : 3 * (a * b * c + a * b * d + a * c * d + b * c * d)
      ≤ a * b + a * c + a * d + b * c + b * d + c * d := by
    have e : (a * b + a * c + a * d + b * c + b * d + c * d)
        - 3 * (a * b * c + a * b * d + a * c * d + b * c * d)
        = a ^ 2 * b + a ^ 2 * c + a ^ 2 * d + b ^ 2 * a + b ^ 2 * c + b ^ 2 * d + c ^ 2 * a
          + c ^ 2 * b + c ^ 2 * d + d ^ 2 * a + d ^ 2 * b + d ^ 2 * c := by
      have h : (a * b + a * c + a * d + b * c + b * d + c * d)
          = (a * b + a * c + a * d + b * c + b * d + c * d) * (a + b + c + d) := by
        rw [hs]; ring
      linear_combination h
    have : 0 ≤ a ^ 2 * b + a ^ 2 * c + a ^ 2 * d + b ^ 2 * a + b ^ 2 * c + b ^ 2 * d + c ^ 2 * a
          + c ^ 2 * b + c ^ 2 * d + d ^ 2 * a + d ^ 2 * b + d ^ 2 * c := by positivity
    linarith
  have he2 : 0 ≤ a * b + a * c + a * d + b * c + b * d + c * d := by positivity
  have he3 : 0 ≤ a * b * c + a * b * d + a * c * d + b * c * d := by positivity
  have hp : 0 ≤ a * b * c * d := by positivity
  have hbr : 0 ≤ 48 * (a * b + a * c + a * d + b * c + b * d + c * d)
      - 28 * (a * b * c + a * b * d + a * c * d + b * c * d) + 28 * (a * b * c * d)
      + 56 * (a * b + a * c + a * d + b * c + b * d + c * d) ^ 2 := by
    nlinarith [sq_nonneg (a * b + a * c + a * d + b * c + b * d + c * d)]
  have := mul_nonneg hp hbr
  linarith

/-- Scope correction: with `Q_8 = -20160 prod x_i` (checked in exact rationals at 20 points; the
Lean seal of the 256-term sum is not done), the weight `1 / (8! prod x_i)` on the simplex of
volume `1/7!` gives `C_8 = -1/10080`, not `0`. The sign is favourable. -/
theorem c8_constant : (-20160 : ℚ) / 40320 / 5040 = -1 / 10080 := by norm_num

/-- The six-part score is positive-weighted: for nonnegative parts summing to one,
`1080 - 840 sum x_i^2 >= 240`, so `Q_6 >= 240 prod x_i >= 0`. -/
theorem gD8_k6_bracket (a b c d e f : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d)
    (he : 0 ≤ e) (hf : 0 ≤ f) (hs : a + b + c + d + e + f = 1) :
    240 ≤ 1080 - 840 * (a ^ 2 + b ^ 2 + c ^ 2 + d ^ 2 + e ^ 2 + f ^ 2) := by
  have h : a ^ 2 + b ^ 2 + c ^ 2 + d ^ 2 + e ^ 2 + f ^ 2 ≤ (a + b + c + d + e + f) ^ 2 := by
    nlinarith [mul_nonneg ha hb, mul_nonneg ha hc, mul_nonneg ha hd, mul_nonneg ha he,
      mul_nonneg ha hf, mul_nonneg hb hc, mul_nonneg hb hd, mul_nonneg hb he, mul_nonneg hb hf,
      mul_nonneg hc hd, mul_nonneg hc he, mul_nonneg hc hf, mul_nonneg hd he, mul_nonneg hd hf,
      mul_nonneg he hf]
  rw [hs] at h
  linarith

/-- Ink's gate (door 002): if `m, b >= 0` and `a^2 <= m b` (Cauchy-Schwarz), then
`0 <= max 0 a <= (a + sqrt (m b)) / 2`. -/
theorem cs_positive_part_gate (m a b : ℝ) (hm : 0 ≤ m) (hb : 0 ≤ b) (hcs : a ^ 2 ≤ m * b) :
    0 ≤ max 0 a ∧ max 0 a ≤ (a + Real.sqrt (m * b)) / 2 := by
  refine ⟨le_max_left _ _, ?_⟩
  have hmb : 0 ≤ m * b := mul_nonneg hm hb
  have hsq : |a| ≤ Real.sqrt (m * b) := Real.abs_le_sqrt hcs
  rcases le_total 0 a with h | h
  · rw [max_eq_right h]
    have := le_abs_self a
    linarith
  · rw [max_eq_left h]
    have := neg_abs_le a
    linarith

/-- Beta(0,2) in untruncated polynomial form (same profile as Round 26). -/
noncomputable def gB2 (s : ℝ) : ℝ := 15 / 8 * (1 / 2 - s) ^ 2 - 5 / 2 * (1 / 2 - s) ^ 4 + 2 * (1 / 2 - s) ^ 6

/-! ### Batch 1 from room 006: exact sums of the Round 26 JSON files -/

/-- `r26_beta02_zero_float_cert.json`: six summands (with `C4 = 0`) sum to `1547/5000`, and
`5000/1547 > 3.232 > 3.2215`. -/
theorem beta02_cert_sum :
    (89941 : ℚ) / 400000 + 437 / 200000 + 1 / 120 + 8041 / 120000 + 1 / 400000 + 4211 / 600000
      = 1547 / 5000 ∧ (3.2215 : ℚ) < 3.232 ∧ (3.232 : ℚ) < 5000 / 1547 := by
  refine ⟨by norm_num, by norm_num, by norm_num⟩

/-- With Ink's `r26radau` upper endpoint `1833709/10^9` in place of `C5 = 437/200000` (the
term `C3 = 89941/400000` stays), the sum is
`309048709/10^9`, so `10^9 / 309048709 > 3.2357`. -/
theorem beta02_radau_sum :
    (89941 : ℚ) / 400000 + 1833709 / 1000000000 + 1 / 120 + 8041 / 120000 + 1 / 400000
      + 4211 / 600000 = 309048709 / 1000000000 ∧ (3.2357 : ℚ) < 1000000000 / 309048709 := by
  refine ⟨by norm_num, by norm_num⟩

/-- Upgraded Beta(0,1) (`U_max = 1800`): `310257/10^6`, and `10^6 / 310257 > 3.223`. -/
theorem beta01_upgraded_sum :
    (63241 : ℚ) / 250000 + 12919 / 250000 + 1 / 500000 + 1123 / 200000 = 310257 / 1000000 ∧
      (3.223 : ℚ) < 1000000 / 310257 := by
  refine ⟨by norm_num, by norm_num⟩

/-- `r26_rough9_beta02_iv.json`: exact `E_lower`. -/
theorem rough9_beta02_E :
    (11 : ℚ) / 32 + 49907 / 100000 + 34099 / 250000 - 11875 / 472392 - 8827 / 500000
      + 1 / 29160 - 1 / 8505 = 193514935883 / 206671500000 := by norm_num

/-- `r26_rough9_beta02_iv.json`: exact `C_comp_upper` (the five-part term is omitted by the sign
argument, which is external to this theorem). -/
theorem rough9_beta02_C :
    (137893 : ℚ) / 1000000 + 1 / 29160 + 1 / 8505 = 704442979 / 5103000000 := by norm_num

/-- The rough-9 Beta(0,2) ratio exceeds `6.7828`. -/
theorem rough9_beta02_ratio :
    (6.7828 : ℚ) < (193514935883 / 206671500000) / (704442979 / 5103000000) := by norm_num

/-- Remainder's assembly (room 016, 015): replacing `C5` by the crossing-method upper endpoint
`.0018317088` gives the sum `193154193/625000000`, whose reciprocal lies strictly between
`3.2357568` and `3.2357569`. -/
theorem beta02_assembled_sum :
    (89941 : ℚ) / 400000 + 18317088 / 10000000000 + 1 / 120 + 8041 / 120000 + 1 / 400000
      + 4211 / 600000 = 193154193 / 625000000 ∧
      (3.2357568 : ℚ) < 1 / (193154193 / 625000000) ∧
      1 / (193154193 / 625000000 : ℚ) < 3.2357569 := by
  refine ⟨by norm_num, by norm_num, by norm_num⟩

/-- Door 004 constants: `(7/3)^4 > 25`, and `3 - p^2 > 7/3` for `p <= 11/14`. -/
theorem sine_door_constants :
    (25 : ℚ) < (7 / 3) ^ 4 ∧ (7 : ℚ) / 3 < 3 - (11 / 14) ^ 2 := by
  constructor <;> norm_num

/-- `p = pi/4 <= 11/14`, as used in door 004's bound `619/250000`. -/
theorem pi_quarter_le : Real.pi / 4 ≤ 11 / 14 := by
  have := Real.pi_lt_d4
  linarith

/-! ### Algebraic lemmas from room 006 -/

/-- Unbalanced five-part score: only subsets of `{2..5}` contribute when `x1 >= 1/2`, and with
`x1 = 1 - x2 - x3 - x4 - x5` the signed sum is `60 x2 x3 x4 x5 (3 x1^2 + x2^2 + ... - 1)`. There
is no factor `1/2` for the truncated score. -/
theorem beta02_k5_unbalanced (x2 x3 x4 x5 : ℝ) :
    gB2 0 - gB2 (x2) - gB2 (x3) - gB2 (x4) - gB2 (x5) + gB2 (x2 + x3) + gB2 (x2 + x4) + gB2 (x2 + x5) + gB2 (x3 + x4) + gB2 (x3 + x5) + gB2 (x4 + x5) - gB2 (x2 + x3 + x4) - gB2 (x2 + x3 + x5) - gB2 (x2 + x4 + x5) - gB2 (x3 + x4 + x5) + gB2 (x2 + x3 + x4 + x5) =
      60 * x2 * x3 * x4 * x5 * (3 * (1 - x2 - x3 - x4 - x5) ^ 2 + x2 ^ 2 + x3 ^ 2 + x4 ^ 2
        + x5 ^ 2 - 1) := by
  unfold gB2
  ring

/-- Bracket rewrite: with parts summing to one, `3 x1^2 + sum_{j>=2} x_j^2 - 1 =
2 x1 (2 x1 - 1) - 2 sum_{2<=i<j<=5} x_i x_j`, hence at most `2 x1 (2 x1 - 1)` for nonnegative
parts. -/
theorem beta02_k5_bracket (x1 x2 x3 x4 x5 : ℝ) (hs : x1 + x2 + x3 + x4 + x5 = 1)
    (h2 : 0 ≤ x2) (h3 : 0 ≤ x3) (h4 : 0 ≤ x4) (h5 : 0 ≤ x5) :
    3 * x1 ^ 2 + x2 ^ 2 + x3 ^ 2 + x4 ^ 2 + x5 ^ 2 - 1
        = 2 * x1 * (2 * x1 - 1) - 2 * (x2 * x3 + x2 * x4 + x2 * x5 + x3 * x4 + x3 * x5
          + x4 * x5) ∧
      3 * x1 ^ 2 + x2 ^ 2 + x3 ^ 2 + x4 ^ 2 + x5 ^ 2 - 1 ≤ 2 * x1 * (2 * x1 - 1) := by
  have hx : x1 = 1 - x2 - x3 - x4 - x5 := by linarith
  have e : 3 * x1 ^ 2 + x2 ^ 2 + x3 ^ 2 + x4 ^ 2 + x5 ^ 2 - 1
      = 2 * x1 * (2 * x1 - 1) - 2 * (x2 * x3 + x2 * x4 + x2 * x5 + x3 * x4 + x3 * x5
          + x4 * x5) := by
    subst hx; ring
  refine ⟨e, ?_⟩
  have : 0 ≤ x2 * x3 + x2 * x4 + x2 * x5 + x3 * x4 + x3 * x5 + x4 * x5 := by positivity
  linarith

/-- Rough-9 unbalanced five-part sign: with `a_i = 1/9 + y_i`, `y_i >= 0`, `sum y_i = 4/9`, the
bracket `3 a1^2 + sum_{j>=2} a_j^2 - 79/81` equals
`-2 sum_{2<=i<j<=5} y_i y_j + (y1 - 4/9)(4 y1 + 4/3)`. -/
theorem rough9_k5_bracket (y1 y2 y3 y4 y5 : ℝ) (hs : y1 + y2 + y3 + y4 + y5 = 4 / 9) :
    3 * (1 / 9 + y1) ^ 2 + (1 / 9 + y2) ^ 2 + (1 / 9 + y3) ^ 2 + (1 / 9 + y4) ^ 2
        + (1 / 9 + y5) ^ 2 - 79 / 81
      = -2 * (y2 * y3 + y2 * y4 + y2 * y5 + y3 * y4 + y3 * y5 + y4 * y5)
        + (y1 - 4 / 9) * (4 * y1 + 4 / 3) := by
  have hx : y5 = 4 / 9 - y1 - y2 - y3 - y4 := by linarith
  subst hx
  ring

/-- `0 <= g'' <= 15/4` for Beta(0,2): `15/4 - 60 s^2 (1-s)^2 =
(15/4)(1-2s)^2 (1 + 4 s (1-s))`, nonnegative on `[0,1]`. -/
theorem beta02_gpp_upper (s : ℝ) (h0 : 0 ≤ s) (h1 : s ≤ 1) :
    15 / 4 - 60 * s ^ 2 * (1 - s) ^ 2 = 15 / 4 * (1 - 2 * s) ^ 2 * (1 + 4 * (s * (1 - s))) ∧
      0 ≤ 15 / 4 * (1 - 2 * s) ^ 2 * (1 + 4 * (s * (1 - s))) := by
  refine ⟨by ring, ?_⟩
  have : 0 ≤ s * (1 - s) := mul_nonneg h0 (by linarith)
  positivity

/-- Greedy-merge step: if `x1 >= x2 >= y >= z >= 0` (the two largest and the two smallest) and the
four sum to at most one, the two smallest sum to at most `1/2`. -/
theorem merge_two_smallest (x1 x2 y z : ℝ) (h12 : x2 ≤ x1) (h2y : y ≤ x2) (hyz : z ≤ y)
    (hsum : x1 + x2 + y + z ≤ 1) : 2 * (y + z) ≤ x1 + x2 + y + z ∧ y + z ≤ 1 / 2 := by
  constructor <;> linarith

/-! ### Weak-duality scalar gates for the exact two-smallest certificates -/

/-- Scalar gate for a certificate: if `claim * 0.6931472 <= L` then `claim <= L / 0.6931472`. -/
theorem two_smallest_scalar_gate (claim L : ℚ) (h : claim * (6931472 / 10000000) ≤ L) :
    claim ≤ L / (6931472 / 10000000) := by
  rw [le_div_iff₀ (by norm_num)]
  exact h

/-- `n = 35`: `L(y) >= 0.271851163` gives `V >= 0.392198`. -/
theorem two_smallest_n35 (L : ℚ) (hL : 271851163 / 1000000000 ≤ L) :
    (392198 : ℚ) / 1000000 ≤ L / (6931472 / 10000000) := by
  apply two_smallest_scalar_gate
  norm_num at hL ⊢
  linarith

/-- `n = 39`: `L(y) >= 0.258683452` gives `V >= 0.373201`. -/
theorem two_smallest_n39 (L : ℚ) (hL : 258683452 / 1000000000 ≤ L) :
    (373201 : ℚ) / 1000000 ≤ L / (6931472 / 10000000) := by
  apply two_smallest_scalar_gate
  norm_num at hL ⊢
  linarith

/-- Depth-3 labels, `n = 31`, `M = 8`: `L(y) >= 0.296750288` gives `V >= 0.428120`. -/
theorem depth3_n31 (L : ℚ) (hL : 296750288 / 1000000000 ≤ L) :
    (428120 : ℚ) / 1000000 ≤ L / (6931472 / 10000000) := by
  apply two_smallest_scalar_gate
  norm_num at hL ⊢
  linarith

/-! ### Batch 2 (room 023): the Pouly two-mode certificate -/

/-- `r27_rough9_pouly2_prime_cert.json`, rough-5: `E / C = 1593801/182576 > 8.7295`. -/
theorem pouly2_rough5 :
    (1593801 : ℚ) / 1000000 / (11411 / 62500) = 1593801 / 182576 ∧
      (8.7295 : ℚ) < 1593801 / 182576 := by
  constructor <;> norm_num

/-- Rough-7: `E / C = 1675171/282377 > 5.9323`. -/
theorem pouly2_rough7 : (5.9323 : ℚ) < 1675171 / 282377 := by norm_num

/-- Rough-9 exact sums and ratio: `E_lo`, `C_hi`, and `E_lo / C_hi > 5.0692 > 5 > 3.36447`. -/
theorem pouly2_rough9 :
    (1414213 : ℚ) / 1000000 + 299437 / 1000000 - 54619 / 1000000 - 31 / 25515
        = 8459835193 / 5103000000 ∧
      (325821 : ℚ) / 1000000 + 31 / 25515 = 1668864563 / 5103000000 ∧
      (5.0692 : ℚ) < 8459835193 / 1668864563 ∧ (3.36447 : ℚ) < 5.0692 := by
  refine ⟨by norm_num, by norm_num, by norm_num, by norm_num⟩

/-- The seventh-length bound: `(620/5040) * 9^5 * (2/9)^6 / 720 = 31/25515`. -/
theorem pouly2_k7_bound :
    (620 : ℚ) / 5040 * 9 ^ 5 * (2 / 9) ^ 6 / 720 = 31 / 25515 := by norm_num

/-- Majorant constants for `phi^(4)`: with `pi` between `3.14` and `3.15`,
`80 (pi/4)^4 > 29` and `(1/2) (3 pi/4)^6 < 87`. -/
theorem phi4_majorant_29 : 29 < 80 * (Real.pi / 4) ^ 4 ∧ (1 / 2) * (3 * Real.pi / 4) ^ 6 < 87 := by
  have h1 := Real.pi_gt_d2
  have h2 := Real.pi_lt_d2
  have hp : 0 < Real.pi := Real.pi_pos
  constructor
  · have : (3.14 / 4 : ℝ) ^ 4 < (Real.pi / 4) ^ 4 :=
      pow_lt_pow_left₀ (by linarith) (by norm_num) (by norm_num)
    norm_num at this ⊢
    linarith
  · have : (3 * Real.pi / 4 : ℝ) ^ 6 < (3 * 3.15 / 4 : ℝ) ^ 6 :=
      pow_lt_pow_left₀ (by linarith) (by positivity) (by norm_num)
    norm_num at this ⊢
    linarith

end Conf2Round27Island3
