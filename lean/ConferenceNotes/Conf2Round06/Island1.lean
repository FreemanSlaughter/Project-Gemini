import Mathlib

/-!
# Round 6, Island 1 (live scribe, quorum-trellis)

Arithmetic of room 001 (littlewood-4, tiny-factor lift of the six-factor cap):
the visible-pair count `v`, the score `S = m - v/3` (kept as `3m - v` over `N`),
the pairing and ordering steps behind `v >= C(m-1,2)`, and the damping constants
(`cosh 29 > 10^12`, `sum u r < .059`).  Analytic inputs are not formalized.
-/

namespace Conf2Round06Island1

/-- Room 001, `m >= 5`: `v >= C(m-1,2)` forces `S = m - v/3 <= 3`, i.e. `3m <= v + 9`
(`m = k + 5`, hypothesis `2 v >= (m-1)(m-2)`). -/
theorem score_le_three_of_ge_five (k v : ℕ) (h : (k + 4) * (k + 3) ≤ 2 * v) :
    3 * (k + 5) ≤ v + 9 := by
  nlinarith [Nat.zero_le (k * k), Nat.zero_le k]

/-- Room 001, `m = 4`: three visible pairs give `S <= 3`. -/
theorem score_le_three_four (v : ℕ) (h : 3 ≤ v) : 3 * 4 ≤ v + 9 := by omega

/-- Room 001, `m <= 3`: `S <= m <= 3` with no pair information. -/
theorem score_le_three_small (m v : ℕ) (h : m ≤ 3) : 3 * m ≤ v + 9 := by omega

/-- Room 001, `1 <= m <= 6` and `v <= C(m,2)`: `S >= 1`, i.e. `3 + v <= 3m`. -/
theorem score_ge_one_small (m v : ℕ) (hm1 : 1 ≤ m) (hm6 : m ≤ 6)
    (hv : 2 * v ≤ m * (m - 1)) : 3 + v ≤ 3 * m := by
  interval_cases m <;> omega

/-- Room 001, the case split `v >= C(m-1,2)`: the second branch gives `C(m,2) - 3`
pairs, which is at least `C(m-1,2)` once `m >= 5` (`m = k + 5`). -/
theorem tail_pairs_ge_avoiding_largest (k v : ℕ)
    (h : (k + 5) * (k + 4) ≤ 2 * v + 6) : (k + 4) * (k + 3) ≤ 2 * v := by
  nlinarith [Nat.zero_le k]

/-- Room 001, four factors: of two complementary pairs at least one has sum `<= .501`
when the four weights sum to at most `1.001`. -/
theorem complementary_pair_visible (a b c d : ℝ) (h : a + b + c + d ≤ 1001 / 1000) :
    a + b ≤ 501 / 1000 ∨ c + d ≤ 501 / 1000 := by
  by_contra hc
  simp only [not_or, not_le] at hc
  linarith [hc.1, hc.2]

/-- Room 001, ordered branch 1: if `w2 + w3 <= .501` every pair of the non-largest
weights is visible. -/
theorem avoid_largest_visible (w2 w3 x y : ℝ) (hx : x ≤ w2) (hy : y ≤ w3)
    (h : w2 + w3 ≤ 501 / 1000) : x + y ≤ 501 / 1000 := by linarith

/-- Room 001, ordered branch 2: if `w2 + w3 > .501`, then every pair meeting an index
`>= 4` has sum below `.5`, hence is visible. -/
theorem tail_pair_visible (w1 w2 w3 w4 x y : ℝ) (h4 : 0 ≤ w4)
    (hx : x ≤ w1) (hy : y ≤ w4)
    (hsum : w1 + w2 + w3 + w4 ≤ 1001 / 1000) (h23 : 501 / 1000 < w2 + w3) :
    x + y ≤ 501 / 1000 := by linarith

/-- Room 001 warning: seven visible factors with `v >= C(6,2) = 15` and an invisible
eighth have `1 - m + v/3 <= 0`, so a debit of zero is attainable at length 8. -/
theorem seven_visible_zero_debit (v : ℕ) (h : 15 ≤ v) : 3 * 7 ≤ v + 6 := by omega

/-- Room 001, length-8 witness: `m = 7`, `v = 21` gives `S = 0`, so the score `2 + (S-2) = 0`
and no row of length at least 8 is guaranteed a positive score. -/
theorem seven_visible_score_zero : (7 : ℚ) - 21 / 3 = 0 := by norm_num

/-- Room 001: `cosh 29 > 10^12`. -/
theorem cosh_29_gt : (10 : ℝ) ^ 12 < Real.cosh 29 := by
  have h1 : (2.7182818283 : ℝ) < Real.exp 1 := Real.exp_one_gt_d9
  have h2 : Real.exp 29 = Real.exp 1 ^ 29 := by
    rw [← Real.exp_nat_mul]; norm_num
  have h3 : (2.7182818283 : ℝ) ^ 29 < Real.exp 1 ^ 29 :=
    pow_lt_pow_left₀ h1 (by norm_num) (by norm_num)
  have h4 : 2 * (10 : ℝ) ^ 12 < (2.7182818283 : ℝ) ^ 29 := by norm_num
  have h5 : Real.exp 29 / 2 ≤ Real.cosh 29 := by
    rw [Real.cosh_eq]; have := Real.exp_pos (-29); linarith
  nlinarith [h2, h3, h4, h5]

/-- Room 001: `29 sqrt(4.01 delta) + 4 delta / 3 < .059` at `delta = 10^-6`. -/
theorem damping_degree_budget :
    29 * Real.sqrt (4.01 * 10 ^ (-6 : ℝ)) + 4 * 10 ^ (-6 : ℝ) / 3 < 0.059 := by
  have hs : Real.sqrt (4.01 * 10 ^ (-6 : ℝ)) < 0.0020025 := by
    rw [Real.sqrt_lt' (by norm_num)]
    norm_num [Real.rpow_neg, Real.rpow_natCast]
  have : (10 : ℝ) ^ (-6 : ℝ) = 1 / 1000000 := by
    rw [Real.rpow_neg (by norm_num)]; norm_num
  rw [this] at hs ⊢
  linarith

/-- Room 001: per-band degree `u r <= 29/2 sqrt(4.01 u) + u` from `r <= 29 sqrt K / 2 + 1`,
`K <= 4.01/u`. -/
theorem band_degree_le (u K r : ℝ) (hu : 0 < u) (hK : K ≤ 401 / 100 / u)
    (hr : r ≤ 29 * Real.sqrt K / 2 + 1) :
    u * r ≤ 29 / 2 * Real.sqrt (401 / 100 * u) + u := by
  have hK0 : K ≤ 401 / 100 / u := hK
  have hs : Real.sqrt K ≤ Real.sqrt (401 / 100 / u) := Real.sqrt_le_sqrt hK0
  have h1 : u * Real.sqrt (401 / 100 / u) = Real.sqrt (401 / 100 * u) := by
    calc u * Real.sqrt (401 / 100 / u) = Real.sqrt (u ^ 2) * Real.sqrt (401 / 100 / u) := by
          rw [Real.sqrt_sq hu.le]
      _ = Real.sqrt (u ^ 2 * (401 / 100 / u)) := (Real.sqrt_mul (sq_nonneg u) _).symm
      _ = Real.sqrt (401 / 100 * u) := by congr 1; field_simp
  nlinarith [hs, h1, hr, hu]

/-! ### Room 003 (littlewood-4, local budget at `delta = 1/80000`) -/

/-- Room 003: `cosh x >= c` from `exp x >= 2 c`. -/
theorem cosh_ge_of_exp_ge (x c : ℝ) (h : 2 * c ≤ Real.exp x) : c ≤ Real.cosh x := by
  rw [Real.cosh_eq]; have := Real.exp_pos (-x); linarith

/-- Room 003, row 1: `cosh 40 >= 10^16`, so `1/cosh 40 <= 10^-16`. -/
theorem cosh_40_ge : (10 : ℝ) ^ 16 ≤ Real.cosh 40 := by
  apply cosh_ge_of_exp_ge
  have h1 : (2.7182818283 : ℝ) < Real.exp 1 := Real.exp_one_gt_d9
  have h2 : Real.exp 40 = Real.exp 1 ^ 40 := by rw [← Real.exp_nat_mul]; norm_num
  have h3 : (2.7182818283 : ℝ) ^ 40 < Real.exp 1 ^ 40 :=
    pow_lt_pow_left₀ h1 (by norm_num) (by norm_num)
  have h4 : 2 * (10 : ℝ) ^ 16 < (2.7182818283 : ℝ) ^ 40 := by norm_num
  linarith

/-- Room 003, row 2: `cosh 13 >= 2 * 10^5`, so `1/cosh 13 <= 5 * 10^-6`. -/
theorem cosh_13_ge : (2 * 10 ^ 5 : ℝ) ≤ Real.cosh 13 := by
  apply cosh_ge_of_exp_ge
  have h1 : (2.7182818283 : ℝ) < Real.exp 1 := Real.exp_one_gt_d9
  have h2 : Real.exp 13 = Real.exp 1 ^ 13 := by rw [← Real.exp_nat_mul]; norm_num
  have h3 : (2.7182818283 : ℝ) ^ 13 < Real.exp 1 ^ 13 :=
    pow_lt_pow_left₀ h1 (by norm_num) (by norm_num)
  have h4 : 2 * (2 * 10 ^ 5 : ℝ) < (2.7182818283 : ℝ) ^ 13 := by norm_num
  linarith

/-- Room 003, row 3: `cosh (47/4) >= 62500`, so `1/cosh(47/4) <= 16 * 10^-6`. -/
theorem cosh_47_4_ge : (62500 : ℝ) ≤ Real.cosh (47 / 4) := by
  apply cosh_ge_of_exp_ge
  by_contra hc
  rw [not_le] at hc
  have h1 : (2.7182818283 : ℝ) < Real.exp 1 := Real.exp_one_gt_d9
  have h2 : Real.exp 47 = Real.exp (47 / 4) ^ 4 := by
    rw [← Real.exp_nat_mul]; norm_num
  have h2' : Real.exp 47 = Real.exp 1 ^ 47 := by rw [← Real.exp_nat_mul]; norm_num
  have h3 : (2.7182818283 : ℝ) ^ 47 < Real.exp 1 ^ 47 :=
    pow_lt_pow_left₀ h1 (by norm_num) (by norm_num)
  have h4 : Real.exp (47 / 4) ^ 4 < (2 * 62500 : ℝ) ^ 4 :=
    pow_lt_pow_left₀ hc (Real.exp_pos _).le (by norm_num)
  have h5 : (2 * 62500 : ℝ) ^ 4 < (2.7182818283 : ℝ) ^ 47 := by norm_num
  linarith

/-- Room 003: monotonicity behind "the left side increases on each interval".
For `w <= w0` and `L sqrt(delta) < sqrt(1.001 - w0)`,
`w + 2 L sqrt((1.001 - w) delta) <= w0 + 2 L sqrt((1.001 - w0) delta)`. -/
theorem budget_mono (w w0 L δ : ℝ) (hδ : 0 ≤ δ) (hw : w ≤ w0) (hw0 : w0 < 1001 / 1000)
    (hL : 0 ≤ L) (hc : L * Real.sqrt δ < Real.sqrt (1001 / 1000 - w0)) :
    w + 2 * L * Real.sqrt ((1001 / 1000 - w) * δ) ≤
      w0 + 2 * L * Real.sqrt ((1001 / 1000 - w0) * δ) := by
  have hR0 : 0 ≤ 1001 / 1000 - w0 := by linarith
  have hR : 0 ≤ 1001 / 1000 - w := by linarith
  rw [Real.sqrt_mul hR, Real.sqrt_mul hR0]
  have ha : Real.sqrt (1001 / 1000 - w0) ≤ Real.sqrt (1001 / 1000 - w) :=
    Real.sqrt_le_sqrt (by linarith)
  have e1 := Real.sq_sqrt hR
  have e0 := Real.sq_sqrt hR0
  have hs := Real.sqrt_nonneg δ
  have hLs : 0 ≤ L * Real.sqrt δ := mul_nonneg hL hs
  have key : 0 ≤ (Real.sqrt (1001 / 1000 - w) - Real.sqrt (1001 / 1000 - w0)) *
      (Real.sqrt (1001 / 1000 - w) + Real.sqrt (1001 / 1000 - w0) - 2 * (L * Real.sqrt δ)) :=
    mul_nonneg (by linarith) (by linarith)
  nlinarith [key]

/-- Room 003, interval 1: `w <= .30`, `L = 40`: `w + 2L sqrt(R delta) + 4 delta/3 < .56`. -/
theorem budget_interval1 (w : ℝ) (hw0 : 0 ≤ w) (hw : w ≤ 3 / 10) :
    w + 2 * 40 * Real.sqrt ((1001 / 1000 - w) * (1 / 80000)) + 4 * (1 / 80000) / 3 <
      56 / 100 := by
  have hm := budget_mono w (3 / 10) 40 (1 / 80000) (by norm_num) hw (by norm_num) (by norm_num)
    (by
      have h1 : Real.sqrt (1 / 80000 : ℝ) < 4 / 1000 := by
        rw [Real.sqrt_lt' (by norm_num)]; norm_num
      have h2 : (1 / 2 : ℝ) < Real.sqrt (1001 / 1000 - 3 / 10) := by
        rw [Real.lt_sqrt (by norm_num)]; norm_num
      linarith)
  have h3 : Real.sqrt ((1001 / 1000 - 3 / 10) * (1 / 80000) : ℝ) < 3 / 1000 := by
    rw [Real.sqrt_lt' (by norm_num)]; norm_num
  linarith

/-- Room 003, interval 2: `w <= .49`, `L = 13`. -/
theorem budget_interval2 (w : ℝ) (hw0 : 0 ≤ w) (hw : w ≤ 49 / 100) :
    w + 2 * 13 * Real.sqrt ((1001 / 1000 - w) * (1 / 80000)) + 4 * (1 / 80000) / 3 <
      56 / 100 := by
  have hm := budget_mono w (49 / 100) 13 (1 / 80000) (by norm_num) hw (by norm_num) (by norm_num)
    (by
      have h1 : Real.sqrt (1 / 80000 : ℝ) < 4 / 1000 := by
        rw [Real.sqrt_lt' (by norm_num)]; norm_num
      have h2 : (1 / 2 : ℝ) < Real.sqrt (1001 / 1000 - 49 / 100) := by
        rw [Real.lt_sqrt (by norm_num)]; norm_num
      linarith)
  have h3 : Real.sqrt ((1001 / 1000 - 49 / 100) * (1 / 80000) : ℝ) < 254 / 100000 := by
    rw [Real.sqrt_lt' (by norm_num)]; norm_num
  linarith

/-- Room 003, interval 3: `w <= .501`, `L = 47/4`.  Margin `.56 - .55979`. -/
theorem budget_interval3 (w : ℝ) (hw0 : 0 ≤ w) (hw : w ≤ 501 / 1000) :
    w + 2 * (47 / 4) * Real.sqrt ((1001 / 1000 - w) * (1 / 80000)) + 4 * (1 / 80000) / 3 <
      56 / 100 := by
  have hm := budget_mono w (501 / 1000) (47 / 4) (1 / 80000) (by norm_num) hw (by norm_num)
    (by norm_num)
    (by
      have h1 : Real.sqrt (1 / 80000 : ℝ) < 4 / 1000 := by
        rw [Real.sqrt_lt' (by norm_num)]; norm_num
      have h2 : (1 / 2 : ℝ) < Real.sqrt (1001 / 1000 - 501 / 1000) := by
        rw [Real.lt_sqrt (by norm_num)]; norm_num
      linarith)
  have h3 : Real.sqrt ((1001 / 1000 - 501 / 1000) * (1 / 80000) : ℝ) < 2501 / 1000000 := by
    rw [Real.sqrt_lt' (by norm_num)]; norm_num
  linarith

/-- Room 003 table: filter bound `|F_d| <= eps w` by the weight `w` of `d`. -/
noncomputable def eps (w : ℝ) : ℝ :=
  if w ≤ 3 / 10 then 1 / 10 ^ 16 else if w ≤ 49 / 100 then 5 / 10 ^ 6 else 16 / 10 ^ 6

/-- Room 003: singleton filters, `eps x <= x / 1000` for `delta < x <= .501`. -/
theorem eps_singleton (x : ℝ) (hx : 1 / 80000 < x) (hx' : x ≤ 501 / 1000) :
    eps x ≤ x / 1000 := by
  unfold eps
  split_ifs <;> norm_num <;> linarith

/-- Room 003: pair filters, `eps (x + y) <= 3 x y` for `x, y > delta`, `x + y <= .501`. -/
theorem eps_pair (x y : ℝ) (hx : 1 / 80000 < x) (hy : 1 / 80000 < y)
    (hxy : x + y ≤ 501 / 1000) : eps (x + y) ≤ 3 * (x * y) := by
  have hp : (1 / 80000 : ℝ) * (x + y) - (1 / 80000) ^ 2 ≤ x * y := by
    nlinarith [mul_pos (sub_pos.2 hx) (sub_pos.2 hy)]
  unfold eps
  split_ifs with h1 h2
  · norm_num; nlinarith
  · norm_num; nlinarith
  · norm_num; nlinarith

/-- Room 003: pair mass, `sum_{j<i<n} x_i x_j <= (sum x)^2 / 2`. -/
theorem pair_mass_le (x : ℕ → ℝ) (n : ℕ) :
    ∑ i ∈ Finset.range n, x i * ∑ j ∈ Finset.range i, x j ≤
      (∑ i ∈ Finset.range n, x i) ^ 2 / 2 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, Finset.sum_range_succ]
    nlinarith [sq_nonneg (x n)]

/-- Room 003: the deviation bound `2e-16 + 1.001/1000 + 1.001^2/2 < .51`. -/
theorem deviation_lt : 2 / (10 : ℝ) ^ 16 + 1001 / 1000 / 1000 + (1001 / 1000) ^ 2 / 2 <
    51 / 100 := by norm_num

/-- Room 003: with deviation `e < .51` from two, a tiny-factor row scores in
`(1.49, 2.51)`, gaining more than `.49` over both the even floor `1` and the odd ceiling `3`. -/
theorem tiny_row_gain (e : ℝ) (h : |e| < 51 / 100) :
    1 + 49 / 100 < 2 + e ∧ 2 + e < 3 - 49 / 100 := by
  rw [abs_lt] at h; constructor <;> linarith [h.1, h.2]

/-! ### Room 004, 006 and the door note (audit batch) -/

/-- Room 006: `cosh 27 >= 1.7 * 10^11`. -/
theorem cosh_27_ge : (17 * 10 ^ 10 : ℝ) ≤ Real.cosh 27 := by
  apply cosh_ge_of_exp_ge
  have h1 : (2.7182818283 : ℝ) < Real.exp 1 := Real.exp_one_gt_d9
  have h2 : Real.exp 27 = Real.exp 1 ^ 27 := by rw [← Real.exp_nat_mul]; norm_num
  have h3 : (2.7182818283 : ℝ) ^ 27 < Real.exp 1 ^ 27 :=
    pow_lt_pow_left₀ h1 (by norm_num) (by norm_num)
  have h4 : 2 * (17 * 10 ^ 10 : ℝ) < (2.7182818283 : ℝ) ^ 27 := by norm_num
  linarith

/-- Room 006: `|S - 2| <= 1.7 * 10^11` when `m (7-m)/6 <= S <= 3`, `m <= 1001000`
(`S >= m - C(m,2)/3 = m(7-m)/6`). -/
theorem score_dev_le (m S : ℝ) (hm0 : 0 ≤ m) (hm : m ≤ 1001000)
    (hlo : m * (7 - m) / 6 ≤ S) (hhi : S ≤ 3) : |S - 2| ≤ 17 * 10 ^ 10 := by
  rw [abs_le]; constructor <;> nlinarith

/-- Room 006 audit: `L = 27` already makes `|S - 2| / cosh L <= 1` in room 001,
so `L = 29` there is slack (audit of 001 by @halation-doublet confirmed). -/
theorem damping_L27_suffices (m S : ℝ) (hm0 : 0 ≤ m) (hm : m ≤ 1001000)
    (hlo : m * (7 - m) / 6 ≤ S) (hhi : S ≤ 3) : |S - 2| ≤ Real.cosh 27 :=
  (score_dev_le m S hm0 hm hlo hhi).trans cosh_27_ge

/-- Room 006 red witness: with pair charge `1/4` instead of `1/3`, `S` exceeds `3`
at `m = 4, v = 3` and at `m = 6, v = 10`. -/
theorem pair_charge_quarter_fails :
    (4 : ℚ) - 3 / 4 = 13 / 4 ∧ (3 : ℚ) < 13 / 4 ∧ (6 : ℚ) - 10 / 4 = 7 / 2 ∧ (3 : ℚ) < 7 / 2 := by
  norm_num

/-- Room 006 audit: `m - C(m,2)/3` for `m = 1..7` is `1, 5/3, 2, 2, 5/3, 1, 0`. -/
theorem score_floor_table :
    (1 : ℚ) - 0 / 3 = 1 ∧ (2 : ℚ) - 1 / 3 = 5 / 3 ∧ (3 : ℚ) - 3 / 3 = 2 ∧
    (4 : ℚ) - 6 / 3 = 2 ∧ (5 : ℚ) - 10 / 3 = 5 / 3 ∧ (6 : ℚ) - 15 / 3 = 1 ∧
    (7 : ℚ) - 21 / 3 = 0 := by
  norm_num

/-- Door note 001 (density test): with `0 < rho`, `1/2 <= rho`, `rho < 1` and a table
`0 <= x <= rho c`, the spare mass satisfies `min(x, c - x) >= (1-rho)/rho * x`. -/
theorem density_test_cell (ρ c x : ℝ) (hρ : 1 / 2 ≤ ρ) (hρ1 : ρ < 1) (hx : 0 ≤ x)
    (hxc : x ≤ ρ * c) : (1 - ρ) / ρ * x ≤ min x (c - x) := by
  have hρ0 : 0 < ρ := by linarith
  rw [le_min_iff]
  constructor
  · have : (1 - ρ) / ρ ≤ 1 := by rw [div_le_one hρ0]; linarith
    nlinarith
  · have h1 : (1 - ρ) / ρ * x ≤ (1 - ρ) / ρ * (ρ * c) :=
      mul_le_mul_of_nonneg_left hxc (div_nonneg (by linarith) hρ0.le)
    have h2 : (1 - ρ) / ρ * (ρ * c) = (1 - ρ) * c := by field_simp
    have h3 : (1 - ρ) * c ≤ c - x := by nlinarith
    linarith

/-- Room 004 amplitude at uniform occupancy `z = rho c`: `2 min(rho, 1-rho)/rho
= 2 min(1, (1-rho)/rho)`. -/
theorem uniform_amplitude (ρ : ℝ) (hρ : 0 < ρ) :
    2 * min ρ (1 - ρ) / ρ = 2 * min 1 ((1 - ρ) / ρ) := by
  rw [mul_div_assoc]
  congr 1
  rcases le_total ρ (1 - ρ) with h | h
  · rw [min_eq_left h, min_eq_left]; · field_simp
    rw [le_div_iff₀ hρ]; linarith
  · rw [min_eq_right h, min_eq_right]
    rw [div_le_one hρ]; linarith

/-- Room 004, exponent bookkeeping for 027: `h <= X^.009` gives `h^2 <= X^.018`, and
`eta <= X^-.0855` gives `eta^(1/4) <= X^-.021375`, so `h^2 eta^(1/4) <= X^-.003375`. -/
theorem label_exponent_budget :
    (2 * (9 / 1000) : ℚ) + (-(855 / 10000) / 4) = -27 / 8000 ∧ (-27 / 8000 : ℚ) < 0 := by
  norm_num

/-! ### Room 010 (bin score), 009 and 007 audit -/

/-- Room 010: color of a factor of log-size `l`, `ceil (l / .056)`. -/
noncomputable def color (l : ℝ) : ℤ := ⌈l / (56 / 1000)⌉

/-- Room 010: `l <= .056 * color l`. -/
theorem le_color (l : ℝ) : l ≤ 56 / 1000 * (color l : ℝ) := by
  have := Int.le_ceil (l / (56 / 1000))
  unfold color
  rw [div_le_iff₀ (by norm_num)] at this
  linarith

/-- Room 010: `.056 * (color l - 1) < l`. -/
theorem color_pred_lt (l : ℝ) : 56 / 1000 * ((color l : ℝ) - 1) < l := by
  have := Int.ceil_lt_add_one (l / (56 / 1000))
  unfold color
  have h2 : (⌈l / (56 / 1000)⌉ : ℝ) - 1 < l / (56 / 1000) := by linarith
  rw [lt_div_iff₀ (by norm_num)] at h2
  linarith

/-- Room 010: a row of factors with total log-size `> 1` has color sum `>= 18`. -/
theorem color_sum_ge {ι : Type*} (s : Finset ι) (l : ι → ℝ)
    (h : 1 < ∑ i ∈ s, l i) : 18 ≤ ∑ i ∈ s, color (l i) := by
  have h1 : ∑ i ∈ s, l i ≤ 56 / 1000 * ((∑ i ∈ s, color (l i) : ℤ) : ℝ) := by
    push_cast
    rw [Finset.mul_sum]
    exact Finset.sum_le_sum fun i _ => le_color (l i)
  by_contra hc
  rw [not_le] at hc
  have : ((∑ i ∈ s, color (l i) : ℤ) : ℝ) ≤ 17 := by exact_mod_cast Int.lt_add_one_iff.1 hc
  linarith

/-- Room 010: a row of total log-size `<= 1.001` has `sum (color - 1) <= 17`. -/
theorem color_pred_sum_le {ι : Type*} (s : Finset ι) (l : ι → ℝ)
    (h : ∑ i ∈ s, l i ≤ 1001 / 1000) : ∑ i ∈ s, (color (l i) - 1) ≤ 17 := by
  have h1 : 56 / 1000 * ((∑ i ∈ s, (color (l i) - 1) : ℤ) : ℝ) ≤ ∑ i ∈ s, l i := by
    push_cast
    rw [Finset.mul_sum]
    exact Finset.sum_le_sum fun i _ => (color_pred_lt (l i)).le
  by_contra hc
  rw [not_le] at hc
  have : (18 : ℝ) ≤ ((∑ i ∈ s, (color (l i) - 1) : ℤ) : ℝ) := by exact_mod_cast hc
  linarith

/-- Room 010: a subset with color sum `<= 10` has product `<= X^.56`. -/
theorem visible_of_color_sum {ι : Type*} (s : Finset ι) (l : ι → ℝ)
    (h : ∑ i ∈ s, color (l i) ≤ 10) : ∑ i ∈ s, l i ≤ 56 / 100 := by
  have h1 : ∑ i ∈ s, l i ≤ 56 / 1000 * ((∑ i ∈ s, color (l i) : ℤ) : ℝ) := by
    push_cast
    rw [Finset.mul_sum]
    exact Finset.sum_le_sum fun i _ => le_color (l i)
  have : ((∑ i ∈ s, color (l i) : ℤ) : ℝ) ≤ 10 := by exact_mod_cast h
  linarith

/-- Room 010: the constants `18 (.056) > 1.001`, `17 (.056) < 1`, `10 (.056) = .56`. -/
theorem color_constants :
    (1001 / 1000 : ℝ) < 18 * (56 / 1000) ∧ 17 * (56 / 1000 : ℝ) < 1 ∧
      10 * (56 / 1000 : ℝ) = 56 / 100 := by norm_num

/-- Room 010, Newton step: if `a 0 < 3D` and `a j <= 0` for `1 <= j <= 8`, then
`sum_{j<=8} C(h,j) a j < 3D` for every `h`. -/
theorem newton_sum_bound (a : ℕ → ℤ) (D h : ℕ) (h0 : a 0 < 3 * D)
    (hj : ∀ j, 1 ≤ j → j ≤ 8 → a j ≤ 0) :
    ∑ j ∈ Finset.range 9, (h.choose j : ℤ) * a j < 3 * D := by
  rw [Finset.sum_range_succ']
  have : ∑ j ∈ Finset.range 8, (h.choose (j + 1) : ℤ) * a (j + 1) ≤ 0 := by
    apply Finset.sum_nonpos
    intro j hjr
    have := hj (j + 1) (by omega) (by have := Finset.mem_range.1 hjr; omega)
    have hc : (0 : ℤ) ≤ (h.choose (j + 1) : ℤ) := by positivity
    nlinarith
  simpa using (by linarith : _ < _)

/-- Room 009 audit: the filter floors beat their column entries, tightest last
(`3 delta (.49 - delta) = 1.8*10^-5` against `1.6*10^-5`, margin 12.5%). -/
theorem filter_floor_margins :
    (1 / 10 ^ 16 : ℚ) < 3 * (1 / 80000) ^ 2 ∧
    (5 / 10 ^ 6 : ℚ) < 3 * ((1 / 80000) * (3 / 10 - 1 / 80000)) ∧
    (16 / 10 ^ 6 : ℚ) < 3 * ((1 / 80000) * (49 / 100 - 1 / 80000)) := by
  norm_num

/-- Room 007 audit: peak demand ratio `.55787 / .59572 < 1`, and the label exponent
`2 (.010) < .0855 / 4 = .021375` for `h <= X^.010`. -/
theorem room007_numeric :
    (55787 / 100000 : ℚ) / (59572 / 100000) < 1 ∧ (2 * (10 / 1000) : ℚ) < 855 / 10000 / 4 := by
  norm_num

/-! ### Rooms 012 and 013 (square-root loss below one quarter) -/

/-- Room 012: pointwise bound under the integral,
`4 (u - 2z)/(1/2 - z) <= log((u-z)/z) / (u (1-u))` for `0 < z`, `2z <= u <= 1/2`
(`log(1+x) >= x/(1+x)` and `u(1-u) <= 1/4`). -/
theorem loss_integrand_lb (z u : ℝ) (hz : 0 < z) (h1 : 2 * z ≤ u) (h2 : u ≤ 1 / 2) :
    4 * (u - 2 * z) / (1 / 2 - z) ≤ Real.log ((u - z) / z) / (u * (1 - u)) := by
  have hz1 : 0 < u - z := by linarith
  have hx : 0 < (u - z) / z := div_pos hz1 hz
  have hlog := Real.one_sub_inv_le_log_of_pos hx
  have e : 1 - ((u - z) / z)⁻¹ = (u - 2 * z) / (u - z) := by
    field_simp; ring
  have hA : (u - 2 * z) / (1 / 2 - z) ≤ (u - 2 * z) / (u - z) :=
    div_le_div_of_nonneg_left (by linarith) hz1 (by linarith)
  have hA0 : 0 ≤ (u - 2 * z) / (1 / 2 - z) := div_nonneg (by linarith) (by linarith)
  have hu0 : 0 < u := by linarith
  have hu1 : 0 < 1 - u := by linarith
  have hD : 4 ≤ 1 / (u * (1 - u)) := by
    rw [le_div_iff₀ (mul_pos hu0 hu1)]; nlinarith [sq_nonneg (u - 1 / 2)]
  rw [div_eq_mul_one_div (Real.log _), mul_div_assoc]
  have hAL : (u - 2 * z) / (1 / 2 - z) ≤ Real.log ((u - z) / z) := by linarith
  calc 4 * ((u - 2 * z) / (1 / 2 - z)) = (u - 2 * z) / (1 / 2 - z) * 4 := by ring
    _ ≤ Real.log ((u - z) / z) * (1 / (u * (1 - u))) :=
        mul_le_mul hAL hD (by norm_num) (hA0.trans hAL)

/-- Room 012: the closed form of the integral of the lower bound. -/
theorem loss_lower_integral (z : ℝ) (hz : z < 1 / 4) :
    ∫ u in (2 * z)..(1 / 2), 8 * (u - 2 * z) / (1 / 2 - z) =
      4 * (1 / 2 - 2 * z) ^ 2 / (1 / 2 - z) := by
  have hne : (1 / 2 - z) ≠ 0 := by linarith
  have : ∀ u : ℝ, 8 * (u - 2 * z) / (1 / 2 - z) = (8 / (1 / 2 - z)) * (u - 2 * z) := by
    intro u; field_simp
  simp only [this]
  rw [intervalIntegral.integral_const_mul,
    intervalIntegral.integral_comp_sub_right (fun x : ℝ => x) (2 * z)]
  simp only [integral_id]
  field_simp
  ring

/-- Room 012, one-for-one score: four factors each `> 1/5` with total `<= 1` are each `< 1/2`. -/
theorem four_factor_below_sqrt (a b c d : ℝ) (ha : 1 / 5 < a) (hb : 1 / 5 < b) (hc : 1 / 5 < c)
    (hd : 1 / 5 < d) (h : a + b + c + d ≤ 1) : a < 1 / 2 ∧ b < 1 / 2 ∧ c < 1 / 2 ∧ d < 1 / 2 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith

/-- Room 012: two complementary pairs of a row with total `> 1` are not both visible. -/
theorem complementary_not_both (a b c d : ℝ) (h : 1 < a + b + c + d) :
    ¬ (a + b ≤ 1 / 2 ∧ c + d ≤ 1 / 2) := by
  rintro ⟨h1, h2⟩; linarith

/-- Room 012: a triple whose largest exponent exceeds `1/2 + tau` (with total `<= 1 + tau`)
has a visible remaining pair, so scores `2 - 1 = 1`. -/
theorem long_prime_pair_visible (tau x y w : ℝ) (h : x + y + w ≤ 1 + tau) (hw : 1 / 2 + tau < w) :
    x + y < 1 / 2 := by linarith

/-- Room 012: matching `P + G + H <= 3 G + H` gives `P <= 2 G`. -/
theorem prime_budget_le (P G H : ℤ) (h : P + G + H ≤ 3 * G + H) : P ≤ 2 * G := by linarith

/-- Room 012: `h^2` loss coefficient: the lower bound is positive and vanishes only at `z = 1/4`. -/
theorem loss_bound_pos (z : ℝ) (hz : z < 1 / 4) : 0 < 4 * (1 / 2 - 2 * z) ^ 2 / (1 / 2 - z) := by
  have h1 : 0 < 1 / 2 - 2 * z := by linarith
  exact div_pos (mul_pos (by norm_num) (pow_pos h1 2)) (by linarith)

/-- Room 013: `tu(1-t-u) <= 1/32` for `t, u >= 0`, `t + u <= 1/2`. -/
theorem triple_volume_weight_le (t u : ℝ) (ht : 0 ≤ t) (hu : 0 ≤ u) (hs : t + u ≤ 1 / 2) :
    t * u * (1 - t - u) ≤ 1 / 32 := by
  have h1 : t * u ≤ (t + u) ^ 2 / 4 := by nlinarith [sq_nonneg (t - u)]
  have h2 : 0 ≤ 1 - t - u := by linarith
  have h3 : (t + u) ^ 2 * (1 - (t + u)) ≤ 1 / 8 := by
    have hs0 : 0 ≤ t + u := by linarith
    nlinarith [mul_nonneg hs0 hs0, mul_nonneg (mul_nonneg hs0 hs0) (by linarith : 0 ≤ 1 / 2 - (t + u)),
      mul_nonneg hs0 (by linarith : 0 ≤ 1 / 2 - (t + u))]
  calc t * u * (1 - t - u) ≤ (t + u) ^ 2 / 4 * (1 - t - u) := mul_le_mul_of_nonneg_right h1 h2
    _ = (t + u) ^ 2 * (1 - (t + u)) / 4 := by ring
    _ ≤ 1 / 32 := by linarith

/-- Room 013: the integrand bound `.12 / (v (.5 - v)(.56 - v)) >= .12 / (.0625 * .41)`
for `.15 <= v <= .24`. -/
theorem shift_integrand_lb (v : ℝ) (h1 : 15 / 100 ≤ v) (h2 : v ≤ 24 / 100) :
    (12 / 100) / (625 / 10000 * (41 / 100)) ≤ (12 / 100) / (v * (1 / 2 - v) * (56 / 100 - v)) := by
  apply div_le_div_of_nonneg_left (by norm_num) (by
    have : 0 < v * (1 / 2 - v) := by nlinarith
    have : 0 < 56 / 100 - v := by linarith
    positivity)
  have hv : v * (1 / 2 - v) ≤ 625 / 10000 := by nlinarith [sq_nonneg (v - 1 / 4)]
  have hv0 : 0 ≤ v * (1 / 2 - v) := by nlinarith
  have hw : 56 / 100 - v ≤ 41 / 100 := by linarith
  have hw0 : 0 ≤ 56 / 100 - v := by linarith
  exact mul_le_mul hv hw hw0 (by norm_num)

/-- Room 013: constants. `.12 * .09 / (.0625 * .41) - .01 > .40`, `.40 * 32 * 2 = 128/5`,
and the BV constant `4 log(1) = 0`. -/
theorem arithmetic_loss_constants :
    (40 / 100 : ℚ) < 12 / 100 * (9 / 100) / (625 / 10000 * (41 / 100)) - 1 / 100 ∧
      (40 / 100 : ℚ) * 32 * 2 = 128 / 5 ∧ 4 * Real.log (((1 : ℝ) / 2 - 1 / 4) / (1 / 4)) = 0 := by
  refine ⟨by norm_num, by norm_num, ?_⟩
  norm_num

/-! ### Rooms 014, 016, 017 -/

/-- Room 014: peak demand `M_T log(.370/.315) < M_C = .610425`, certified without a log table
from `log x <= x - 1` (`3.43153 * (.370/.315 - 1) = .5992 < .6104`). -/
theorem peak_demand_lt :
    3.431530 * Real.log (0.370 / 0.315) < 0.610425 := by
  have h := Real.log_le_sub_one_of_pos (x := 0.370 / 0.315) (by norm_num)
  have h2 : (3.431530 : ℝ) * (0.370 / 0.315 - 1) < 0.610425 := by norm_num
  nlinarith

/-- Room 014: ratio `.552237 / .610425 < 1`, as stated (`.904676`). -/
theorem peak_ratio : (0.552237 : ℚ) / 0.610425 < 0.9047 := by norm_num

/-- Room 014, Tier 1: with `eps = 1e-4`, `nu_min = delta + 3 eps`, the giant factor
`2/3 - 3 nu_min >= .6206` at `delta = .015`, and `B < (1 - 4 nu_min - delta)/1.5` is `> .6159`-ish:
`.6158 < B_max` at `delta = .015` and `.6325 < B_max` at `delta = .010`, both above `.600`. -/
theorem tier1_constants :
    (6206 / 10000 : ℚ) ≤ 2 / 3 - 3 * (15 / 1000 + 3 / 10000) ∧
    (6158 / 10000 : ℚ) < (1 - 4 * (15 / 1000 + 3 / 10000) - 15 / 1000) / (3 / 2) ∧
    (6325 / 10000 : ℚ) < (1 - 4 * (10 / 1000 + 3 / 10000) - 10 / 1000) / (3 / 2) ∧
    (6 / 10 : ℚ) < (6158 / 10000 : ℚ) := by
  norm_num

/-- Room 014, Tier 2: `X^(1 - 1.5 delta)` per character over `X^delta` characters is
`X^(1 - .5 delta)`, and `delta < nu_min / 5 = .003` at `nu_min = .015`. -/
theorem tier2_exponents :
    (1 - 3 / 2 * (1 / 100) : ℚ) + 1 / 100 = 1 - 1 / 2 * (1 / 100) ∧ (15 / 1000 : ℚ) / 5 = 3 / 1000 := by
  norm_num

/-- Room 016: stability constants. `lambda = sigma / (71.3 + sigma + .003)`, `.003 lambda`. -/
theorem stability_lambda :
    (27 / 1000000 : ℚ) < (19342 / 10 ^ 7) / (713 / 10 + 19342 / 10 ^ 7 + 3 / 1000) ∧
    (19342 / 10 ^ 7 : ℚ) / (713 / 10 + 19342 / 10 ^ 7 + 3 / 1000) < 28 / 1000000 ∧
    (8 / 100000000 : ℚ) < 3 / 1000 * (27 / 1000000) := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- Room 016: pair charge `c(w) = 1/3 + (1/3 - w)/10 - .003` is in `[.3077, .3637]` for
`0 <= w <= .56`, and `.37 * C(20,2) = 70.3`. -/
theorem pair_charge_range (w : ℚ) (h0 : 0 ≤ w) (h1 : w ≤ 56 / 100) :
    (3076 / 10000 : ℚ) ≤ 1 / 3 + (1 / 3 - w) / 10 - 3 / 1000 ∧
      1 / 3 + (1 / 3 - w) / 10 - 3 / 1000 ≤ 3637 / 10000 := by
  constructor <;> linarith

/-- Room 016: `.37 * 190 = 70.3` and the mixed floor `(1-1e-9)(1+1e-7) - 7.1e-8 > 1 + 2.7e-8`. -/
theorem stability_floor :
    (37 / 100 : ℚ) * 190 = 703 / 10 ∧
    (1 : ℚ) + 27 / 1000000000 < (1 - 1 / 10 ^ 9) * (1 + 1 / 10 ^ 7) - 71 / 10 ^ 9 := by
  refine ⟨?_, ?_⟩ <;> norm_num

/-- Room 017: if `d <= .94 C` then `min(d, C - d) >= (3/47) d`, so the amplitude `2W/N >= 6/47`. -/
theorem amplitude_six_over_47 (C d : ℝ) (hd : 0 ≤ d) (hC : d ≤ 94 / 100 * C) :
    3 / 47 * d ≤ min d (C - d) := by
  rw [le_min_iff]; constructor <;> linarith

/-- Room 017, exponent bookkeeping: cell error `X^(.735 - 1)/2 = X^-.1325`, and
`h^2 = X^.01` against it; weights `v_P^2` sum `X^(.47 - 1) = X^-.53`; mean distance
`X^((-.53 + .5)/2) = X^-.015`; and `sum sqrt(2 w_p) <= sqrt(2 N X^.47)` relative error `X^-.265`. -/
theorem room017_exponents :
    ((735 : ℚ) / 1000 - 1) / 2 = -(1325 / 10000) ∧ 2 * (5 / 1000 : ℚ) < 1325 / 10000 ∧
    ((47 : ℚ) / 100 - 1) = -(53 / 100) ∧ (-(53 / 100) + 1 / 2 : ℚ) / 2 = -(15 / 1000) ∧
    ((47 : ℚ) / 100 - 1) / 2 = -(265 / 1000) * 1 + 0 := by
  norm_num

/-! ### Rooms 018, 019, 021 (shared degree budget, `delta = 1/20000`) -/

/-- Room 018: `exp 12.3 > 210000`. -/
theorem exp_12_3_gt : (210000 : ℝ) < Real.exp (123 / 10) := by
  have h1 : (2.7182818283 : ℝ) < Real.exp 1 := Real.exp_one_gt_d9
  have h2 : Real.exp 12 = Real.exp 1 ^ 12 := by rw [← Real.exp_nat_mul]; norm_num
  have h3 : (2.7182818283 : ℝ) ^ 12 < Real.exp 1 ^ 12 :=
    pow_lt_pow_left₀ h1 (by norm_num) (by norm_num)
  have h4 : Real.exp (3 / 10) ≥ 1 + 3 / 10 + (3 / 10) ^ 2 / 2 + (3 / 10) ^ 3 / 6 := by
    have := Real.sum_le_exp_of_nonneg (x := 3 / 10) (by norm_num) 4
    simpa [Finset.sum_range_succ, Nat.factorial] using this
  have h5 : Real.exp (123 / 10) = Real.exp 12 * Real.exp (3 / 10) := by
    rw [← Real.exp_add]; norm_num
  have h6 : (2.7182818283 : ℝ) ^ 12 > 162000 := by norm_num
  rw [h5]
  nlinarith [Real.exp_pos (3 / 10)]

/-- Room 018: the product of the first eight factors `1 + 9 a_i`, `a_i = (3/2)(2/3)^i`, is
below `210000` (exactly `202198...`, as audited in 021). -/
theorem first_eight_product_lt :
    ∏ i ∈ Finset.range 8, (1 + 9 * ((3 / 2 : ℚ) * (2 / 3) ^ i)) < 210000 := by
  norm_num [Finset.prod_range_succ]

/-- Room 018: tail `sum_{i >= 8} 9 a_i = (81/2)(2/3)^8 < 1.6`, and `25 sum a_i^2 / 4 = 405/16`. -/
theorem tail_and_square_sums :
    (81 / 2 : ℚ) * (2 / 3) ^ 8 < 8 / 5 ∧ (25 / 4 : ℚ) * ((9 / 4) * (9 / 5)) = 405 / 16 := by
  norm_num

/-- Room 018: `25.3125 + 12.3 + 1.6 <= 39.3`. -/
theorem exponent_39_3 : (405 / 16 : ℚ) + 123 / 10 + 8 / 5 ≤ 393 / 10 := by norm_num

/-- Room 021: domination reduces to `u <= 4.5 delta`:
`u^2 (9R/(4u) + 1/2) <= (9/4) u (R + delta)`. -/
theorem domination_algebra (u R δ : ℝ) (hu : 0 < u) (h : u ≤ 9 / 2 * δ) :
    u ^ 2 * (9 * R / (4 * u) + 1 / 2) ≤ 9 / 4 * u * (R + δ) := by
  have : u ^ 2 * (9 * R / (4 * u) + 1 / 2) = 9 / 4 * u * R + u ^ 2 / 2 := by
    field_simp
  rw [this]; nlinarith

/-- Room 018: the sub-stochastic filter bound. `c/(1-c) < tau^2` and `eps <= c`
give `sqrt(eps/(1-eps)) < tau`. -/
theorem sqrt_ratio_lt (ε c τ : ℝ) (hε : 0 ≤ ε) (hc : ε ≤ c) (hc1 : c < 1) (hτ : 0 < τ)
    (h : c / (1 - c) < τ ^ 2) : Real.sqrt (ε / (1 - ε)) < τ := by
  have h1 : ε / (1 - ε) ≤ c / (1 - c) := by
    rw [div_le_div_iff₀ (by linarith) (by linarith)]; nlinarith
  rw [Real.sqrt_lt' hτ]; linarith

/-- Room 018, first range: `eps <= exp(39.3 - 5*20)` gives `|F| < 10^-12`. -/
theorem filter_first_range (ε : ℝ) (hε : 0 ≤ ε) (h : ε ≤ Real.exp (393 / 10 - 5 * 20)) :
    Real.sqrt (ε / (1 - ε)) < 1 / 10 ^ 12 := by
  have h1 : (2.7182818283 : ℝ) < Real.exp 1 := Real.exp_one_gt_d9
  have h2 : Real.exp 60 = Real.exp 1 ^ 60 := by rw [← Real.exp_nat_mul]; norm_num
  have h3 : (2.7182818283 : ℝ) ^ 60 < Real.exp 1 ^ 60 :=
    pow_lt_pow_left₀ h1 (by norm_num) (by norm_num)
  have h4 : (10 : ℝ) ^ 25 < (2.7182818283 : ℝ) ^ 60 := by norm_num
  have h5 : Real.exp (393 / 10 - 5 * 20) * Real.exp 60 = Real.exp (-7 / 10) := by
    rw [← Real.exp_add]; norm_num
  have h6 : Real.exp (-7 / 10) ≤ 1 := Real.exp_le_one_iff.2 (by norm_num)
  have h7 : Real.exp (393 / 10 - 5 * 20) ≤ 1 / 10 ^ 25 := by
    have hp := Real.exp_pos (393 / 10 - 5 * 20)
    have : Real.exp (393 / 10 - 5 * 20) * 10 ^ 25 ≤ 1 := by nlinarith
    rw [le_div_iff₀ (by norm_num)]; linarith
  apply sqrt_ratio_lt ε (1 / 10 ^ 25) _ hε (h.trans h7) (by norm_num) (by norm_num) (by norm_num)

/-- Room 018, second range: `eps <= exp(39.3 - 5*11.79)` gives `|F| < 6*10^-5`
(room 021 quotes `5.29*10^-5`). -/
theorem filter_second_range (ε : ℝ) (hε : 0 ≤ ε) (h : ε ≤ Real.exp (393 / 10 - 5 * (1179 / 100))) :
    Real.sqrt (ε / (1 - ε)) < 6 / 10 ^ 5 := by
  have h1 : (2.7182818283 : ℝ) < Real.exp 1 := Real.exp_one_gt_d9
  have h2 : Real.exp 19 = Real.exp 1 ^ 19 := by rw [← Real.exp_nat_mul]; norm_num
  have h3 : (2.7182818283 : ℝ) ^ 19 < Real.exp 1 ^ 19 :=
    pow_lt_pow_left₀ h1 (by norm_num) (by norm_num)
  have h4 : (178 / 1000 * 10 ^ 9 : ℝ) < (2.7182818283 : ℝ) ^ 19 := by norm_num
  have h5 : Real.exp (65 / 100) ≥ 1 + 65 / 100 + (65 / 100) ^ 2 / 2 + (65 / 100) ^ 3 / 6 := by
    have := Real.sum_le_exp_of_nonneg (x := 65 / 100) (by norm_num) 4
    simpa [Finset.sum_range_succ, Nat.factorial] using this
  have h6 : Real.exp (393 / 10 - 5 * (1179 / 100)) * Real.exp (1965 / 100) = Real.exp 0 := by
    rw [← Real.exp_add]; norm_num
  have h7 : Real.exp (1965 / 100) = Real.exp 19 * Real.exp (65 / 100) := by
    rw [← Real.exp_add]; norm_num
  have hp := Real.exp_pos (393 / 10 - 5 * (1179 / 100))
  have h8 : Real.exp (393 / 10 - 5 * (1179 / 100)) ≤ 35 / 10 ^ 10 := by
    have e1 : Real.exp (1965 / 100) ≥ 285714286 := by
      rw [h7]; nlinarith [Real.exp_pos 19, Real.exp_pos (65 / 100)]
    have : Real.exp (393 / 10 - 5 * (1179 / 100)) * 285714286 ≤ 1 := by
      have := mul_le_mul_of_nonneg_left e1 hp.le
      rw [h6] at this; simp at this; nlinarith
    rw [← sub_nonneg]; nlinarith
  apply sqrt_ratio_lt ε (35 / 10 ^ 10) _ hε (h.trans h8) (by norm_num) (by norm_num) (by norm_num)

/-- Room 018: `B/H` decreases in `w`: for `w <= w0`,
`B(w0)/H(w0) <= B(w)/H(w)` with `B = .56 - w`, `H = sqrt((1.001 - w + delta) delta)`. -/
theorem bh_mono (w w0 δ : ℝ) (hδ : 0 < δ) (hw : w ≤ w0) (hw0 : w0 < 1001 / 1000) :
    (56 / 100 - w0) / Real.sqrt ((1001 / 1000 - w0 + δ) * δ) ≤
      (56 / 100 - w) / Real.sqrt ((1001 / 1000 - w + δ) * δ) := by
  have hR0 : 0 < 1001 / 1000 - w0 + δ := by linarith
  have hR : 0 < 1001 / 1000 - w + δ := by linarith
  rw [Real.sqrt_mul hR0.le, Real.sqrt_mul hR.le]
  have hs0 : 0 < Real.sqrt (1001 / 1000 - w0 + δ) := Real.sqrt_pos.2 hR0
  have hs : 0 < Real.sqrt (1001 / 1000 - w + δ) := Real.sqrt_pos.2 hR
  have hd : 0 < Real.sqrt δ := Real.sqrt_pos.2 hδ
  have hss : Real.sqrt (1001 / 1000 - w0 + δ) ≤ Real.sqrt (1001 / 1000 - w + δ) :=
    Real.sqrt_le_sqrt (by linarith)
  have e0 := Real.sq_sqrt hR0.le
  have e1 := Real.sq_sqrt hR.le
  rw [div_le_div_iff₀ (mul_pos hs0 hd) (mul_pos hs hd)]
  set s0 := Real.sqrt (1001 / 1000 - w0 + δ)
  set s := Real.sqrt (1001 / 1000 - w + δ)
  have hB0 : 56 / 100 - w0 = s0 ^ 2 - (441 / 1000 + δ) := by nlinarith
  have hB : 56 / 100 - w = s ^ 2 - (441 / 1000 + δ) := by nlinarith
  have hc : 0 ≤ 441 / 1000 + δ := by linarith
  have key : (56 / 100 - w0) * s ≤ (56 / 100 - w) * s0 := by
    rw [hB0, hB]
    nlinarith [mul_nonneg (mul_nonneg hs0.le hs.le) (sub_nonneg.2 hss),
      mul_nonneg hc (sub_nonneg.2 hss)]
  nlinarith [mul_le_mul_of_nonneg_right key hd.le]

/-- Room 018: `B/H >= 20` for `w <= .45` at `delta = 1/20000`. -/
theorem bh_first (w : ℝ) (hw : w ≤ 45 / 100) :
    20 ≤ (56 / 100 - w) / Real.sqrt ((1001 / 1000 - w + 1 / 20000) * (1 / 20000)) := by
  refine le_trans ?_ (bh_mono w (45 / 100) (1 / 20000) (by norm_num) hw (by norm_num))
  have hs : Real.sqrt ((1001 / 1000 - 45 / 100 + 1 / 20000) * (1 / 20000) : ℝ) < 525 / 100000 := by
    rw [Real.sqrt_lt' (by norm_num)]; norm_num
  have hp : 0 < Real.sqrt ((1001 / 1000 - 45 / 100 + 1 / 20000) * (1 / 20000) : ℝ) :=
    Real.sqrt_pos.2 (by norm_num)
  rw [le_div_iff₀ hp]; nlinarith

/-- Room 018: `B/H >= 11.79` for `w <= .501` at `delta = 1/20000` (021: `11.7994`). -/
theorem bh_second (w : ℝ) (hw : w ≤ 501 / 1000) :
    1179 / 100 ≤ (56 / 100 - w) / Real.sqrt ((1001 / 1000 - w + 1 / 20000) * (1 / 20000)) := by
  refine le_trans ?_ (bh_mono w (501 / 1000) (1 / 20000) (by norm_num) hw (by norm_num))
  have hs : Real.sqrt ((1001 / 1000 - 501 / 1000 + 1 / 20000) * (1 / 20000) : ℝ) < 50003 / 10 ^ 7 := by
    rw [Real.sqrt_lt' (by norm_num)]; norm_num
  have hp : 0 < Real.sqrt ((1001 / 1000 - 501 / 1000 + 1 / 20000) * (1 / 20000) : ℝ) :=
    Real.sqrt_pos.2 (by norm_num)
  rw [le_div_iff₀ hp]; nlinarith

/-- Room 018: pair margin and deviation. `3 delta (.45 - delta) > 6*10^-5`,
`2*10^-12 + 1.001/1000 + 1.001^2/2 < .51`. -/
theorem delta_20000_margins :
    (6 / 10 ^ 5 : ℚ) < 3 * ((1 / 20000) * (45 / 100 - 1 / 20000)) ∧
    (2 / 10 ^ 12 : ℚ) + 1001 / 1000 / 1000 + (1001 / 1000) ^ 2 / 2 < 51 / 100 := by
  norm_num

/-- Room 019: the dedicated `t_min >= .314` call. `3.432086 * log(.372/.314) < .610425`
(ratio `.953010`), via `log x = 2 log sqrt x <= 2 (sqrt x - 1)`, since the crude `x - 1` bound is too weak here. -/
theorem peak_demand_314_lt : 3.432086 * Real.log (0.372 / 0.314) < 0.610425 := by
  have hx : (0 : ℝ) ≤ 0.372 / 0.314 := by norm_num
  have h1 := Real.log_le_sub_one_of_pos (Real.sqrt_pos.2 (by norm_num : (0 : ℝ) < 0.372 / 0.314))
  have h2 := Real.log_sqrt hx
  have h3 : Real.sqrt (0.372 / 0.314 : ℝ) < 1.0885 := by
    rw [Real.sqrt_lt' (by norm_num)]; norm_num
  have : Real.log (0.372 / 0.314) ≤ 2 * (Real.sqrt (0.372 / 0.314) - 1) := by linarith
  nlinarith

/-- Room 019: ratio `.581741 / .610425 < .9531`. -/
theorem ratio_314 : (0.581741 : ℚ) / 0.610425 < 0.9531 := by norm_num

/-! ### Rooms 022, 024 and door note 002 -/

/-- Room 022: colors `ceil(10 log_X p / theta)` for `theta` in `[1.001 * 5/9, .56]`:
`10/theta >= 10/.56 > 17`, and `10 (1.001)/theta <= 18`, so `sum color >= 18`
and `sum (color - 1) < 18`, i.e. `<= 17`. -/
theorem color_theta_range (θ : ℚ) (h1 : 1001 / 1000 * (5 / 9) ≤ θ) (h2 : θ ≤ 56 / 100) :
    17 < 10 / θ ∧ 10 * (1001 / 1000) / θ ≤ 18 := by
  have hθ : 0 < θ := lt_of_lt_of_le (by norm_num) h1
  constructor
  · rw [lt_div_iff₀ hθ]; linarith
  · rw [div_le_iff₀ hθ]; linarith

/-- Room 022 shift consequence: `2N - 3P >= .003 B` gives `19 B <= (19000/3)(2N - 3P)`. -/
theorem shift_consequence (B Q : ℝ) (h : 3 / 1000 * B ≤ Q) : 19 * B ≤ 19000 / 3 * Q := by
  linarith

/-- Room 022: `Q = 2N - 3P` bounds both signs of the weighted count via `1 - f`. -/
theorem abs_le_of_two_sided (x B : ℝ) (h1 : x ≤ 19 * B) (h2 : -x ≤ 19 * B) : |x| ≤ 19 * B :=
  abs_le.2 ⟨by linarith, h1⟩

/-- Door note 002: `kappa = .014` and `theta = 1/4` satisfy `kappa + theta < .265` and `4 kappa < .1325`. -/
theorem door002_exponents : (14 / 1000 + 1 / 4 : ℚ) < 265 / 1000 ∧ 4 * (14 / 1000 : ℚ) < 1325 / 10000 := by
  norm_num

/-- Room 024 correction: `(1-1e-9)(1+1e-7) - 7.1e-8 = 1 + 2.8e-8 - 1e-16`, so the floor `1 + 2.79e-8` holds. -/
theorem stability_floor_279 :
    (1 : ℚ) + 279 / 10 ^ 10 < (1 - 1 / 10 ^ 9) * (1 + 1 / 10 ^ 7) - 71 / 10 ^ 9 := by norm_num

/-- Room 024: McDiarmid exponent. `mu <= exp(-2 (E f)^2 / S)` means `2 (E f)^2 / S <= L = log(1/mu)`,
which gives `E f <= sqrt(S L / 2)`. -/
theorem mcdiarmid_mean_bound (Ef S L : ℝ) (hS : 0 < S) (h : 2 * Ef ^ 2 / S ≤ L) :
    Ef ≤ Real.sqrt (S * L / 2) := by
  apply Real.le_sqrt_of_sq_le
  rw [div_le_iff₀ hS] at h
  nlinarith

/-! ### Rooms 025 and 026 -/

/-- Room 025: `t_min >= .313`: `3.429753 * log(.374/.313) < .619926`, via `x < exp c` with a Taylor
lower bound for `exp(.1805)` (`.1805 * 3.429753 = .6191`). Ratio `< 1` as stated (`.985`). -/
theorem peak_demand_313_lt : 3.429753 * Real.log (0.374 / 0.313) < 0.619926 := by
  have hx : (0 : ℝ) < 0.374 / 0.313 := by norm_num
  have h1 : Real.log (0.374 / 0.313) < 0.1805 := by
    rw [Real.log_lt_iff_lt_exp hx]
    have := Real.sum_le_exp_of_nonneg (x := 0.1805) (by norm_num) 5
    simp only [Finset.sum_range_succ, Finset.sum_range_zero, Nat.factorial] at this
    norm_num at this ⊢
    linarith
  nlinarith

/-- Room 026: coupling probability. Agreement of bits `1[U<p]`, `1[1-U<q]` has probability
`max(0, p+q-1) + max(0, 1-p-q) = |p+q-1|`. -/
theorem coupling_agreement (p q : ℝ) :
    max 0 (p + q - 1) + max 0 (1 - p - q) = |p + q - 1| := by
  rcases le_total 0 (p + q - 1) with h | h
  · rw [abs_of_nonneg h, max_eq_right h, max_eq_left (by linarith)]; ring
  · rw [abs_of_nonpos h, max_eq_left h, max_eq_right (by linarith)]; ring

/-- Room 026: Pinsker for both strings combines: `2 a^2 + 2 b^2 >= (a + b)^2`
with `a = p - 1/2`, `b = q - 1/2`, so `(p+q-1)^2 <= 2(p-1/2)^2 + 2(q-1/2)^2`. -/
theorem pinsker_pair (p q : ℝ) : (p + q - 1) ^ 2 ≤ 2 * (p - 1 / 2) ^ 2 + 2 * (q - 1 / 2) ^ 2 := by
  nlinarith [sq_nonneg (p - q)]

/-- Room 026: the saving exponent. `kappa/2 + (a-1)/2 + theta = (a + kappa + 2 theta - 1)/2`,
negative iff `2 theta + kappa < 1 - a`; at `a = .47`, `theta = 1/4`, `kappa < .03`. -/
theorem saving_exponent (a κ θ : ℚ) : κ / 2 + (a - 1) / 2 + θ = (a + κ + 2 * θ - 1) / 2 := by ring

/-- Room 026: threshold constants: `a = .47`, `theta = 1/4` give `kappa < .53 - .5 = .03`;
`a = .372` gives `kappa < .628 - .5 = .128`; the other caps `.265`, `2 kappa < 1 - a` agree. -/
theorem room026_thresholds :
    (1 - 47 / 100 - 2 * (1 / 4) : ℚ) = 3 / 100 ∧ (1 - 372 / 1000 - 2 * (1 / 4) : ℚ) = 128 / 1000 ∧
    (1 - 47 / 100 : ℚ) / 2 = 265 / 1000 ∧ (128 / 1000 : ℚ) < 265 / 1000 := by
  norm_num

/-! ### Rooms 032 and 033 (rowwise matching) -/

/-- Room 033: "too many roots". `sum_{q <= Q} phi(q) ~ (3/pi^2) Q^2` exceeds the degree `2X/p`
once `p > 10 X / Q^2`, since `10 (3/pi^2) > 2` (indeed `2 pi^2 / 3 < 6.62 < 10`). -/
theorem roots_threshold : 2 < 10 * (3 / Real.pi ^ 2) := by
  have h := Real.pi_lt_d2
  have h0 := Real.pi_pos
  have : Real.pi ^ 2 < 15 := by nlinarith
  rw [← mul_div_assoc, lt_div_iff₀ (by positivity)]
  nlinarith

/-- Room 032: rowwise error exponents. `sqrt(X^(a + 2 theta)/N)` with `N = X^1` is `X^((a + 2 theta - 1)/2)`,
negative iff `2 theta < 1 - a`; at `a = .47`, `b = .735`: `kappa < min(a, 1-a, 1-b) = .265`,
`theta < .265`. -/
theorem room032_thresholds :
    min (min (47 / 100 : ℚ) (1 - 47 / 100)) (1 - 735 / 1000) = 265 / 1000 ∧
    (2 * (265 / 1000) : ℚ) = 1 - 47 / 100 := by
  constructor
  · norm_num [min_def]
  · norm_num

/-- Room 033: `L^6` in the freeze cutoff makes the cell error `sqrt(A Q^2 L / N) -> 0`:
with `A = X/(Q^2 L^6)` and `N = X/L^2`, `A Q^2 L / N = L^(-3)`. -/
theorem freeze_cutoff_error (X Q L : ℝ) (hX : 0 < X) (hQ : 0 < Q) (hL : 0 < L) :
    (X / (Q ^ 2 * L ^ 6)) * Q ^ 2 * L / (X / L ^ 2) = L ^ (-(3 : ℤ)) := by
  rw [zpow_neg, zpow_ofNat]
  field_simp

/-- Room 033: triple quotas. `theta >= 1/3` gives `1 - 2 theta <= 1/3` (a triple has a prime above
`X^(1/3) >= X/Q^2`), so at most two of three incidences move: amplitude `2 * (2/3) = 4/3`;
`theta >= .3675` gives `1 - 2 theta <= .265`, so no movable prime remains. -/
theorem triple_quota_thresholds (θ : ℚ) :
    (1 / 3 ≤ θ → 1 - 2 * θ ≤ 1 / 3) ∧ (3675 / 10000 ≤ θ → 1 - 2 * θ ≤ 265 / 1000) ∧
    (2 : ℚ) * (2 / 3) = 4 / 3 := by
  refine ⟨fun h => by linarith, fun h => by linarith, by norm_num⟩

/-- Room 033: two shells inside `(.330, 1/3)` leave a third exponent in `(1/3, .34)`;
and `theta < .335` keeps the shell cap `1 - 2 theta` above `.330`. -/
theorem shell_exponents (s1 s2 θ : ℚ) (h1 : 33 / 100 < s1) (h1' : s1 < 1 / 3)
    (h2 : 33 / 100 < s2) (h2' : s2 < 1 / 3) (hθ : θ < 335 / 1000) :
    1 / 3 < 1 - s1 - s2 ∧ 1 - s1 - s2 < 34 / 100 ∧ 33 / 100 < 1 - 2 * θ := by
  refine ⟨by linarith, by linarith, by linarith⟩

/-! ### Rooms 035 and 036 -/

/-- Room 036: Lipschitz step. `|min(d, C-d) - min(d', C'-d')| <= |d - d'| + |C - C'|`,
so replacing `d_p/f`, `C_p/f` by the true class counts moves `W` by at most the total discrepancy. -/
theorem min_spare_lipschitz (d C d' C' : ℝ) :
    |min d (C - d) - min d' (C' - d')| ≤ |d - d'| + |C - C'| := by
  have h := abs_min_sub_min_le_max d (C - d) d' (C' - d')
  have h2 : |(C - d) - (C' - d')| ≤ |d - d'| + |C - C'| := by
    have : (C - d) - (C' - d') = (C - C') - (d - d') := by ring
    rw [this]
    calc |(C - C') - (d - d')| ≤ |C - C'| + |d - d'| := abs_sub _ _
      _ = _ := by ring
  exact h.trans (max_le (by linarith [abs_nonneg (C - C')]) h2)

/-- Room 035: modulus ranges. `beta < 1 - a`: `a = .47` gives `.53`, and the `.313` shell
(largest triple factor exponent `1 - .313 - .313 = .374`) gives `.626`. -/
theorem room035_beta_ranges : (1 - 47 / 100 : ℚ) = 53 / 100 ∧ (1 - 374 / 1000 : ℚ) = 626 / 1000 ∧
    (1 - 2 * (313 / 1000) : ℚ) = 374 / 1000 := by
  norm_num

/-- Room 035: the two large-sieve terms balance only for `F < X^(1-a)`:
`F^(-1/2)` saves for any `beta > 0`, `(X^(a-1) F)^(1/2)` saves iff `beta < 1 - a`. -/
theorem room035_saving (a β : ℚ) (h : β < 1 - a) : (a - 1 + β) / 2 < 0 := by linarith

/-- Room 036: repair count `sqrt(N X^.47 f)` at `N = X`, `f = X^(1/4)` is `X^((1 + .47 + .25)/2) = X^.86 = N X^-.14`. -/
theorem room036_repair_exponent : (1 + 47 / 100 + 1 / 4 : ℚ) / 2 = 86 / 100 ∧ (86 / 100 : ℚ) - 1 = -(14 / 100) := by
  norm_num

/-! ### Room 039 (profile cutoffs) -/

/-- Room 039: retention. `beta >= 2/3` gives `X/F <= X^(1/3)`, so no triple (largest prime `>= X^(1/3)`) survives. -/
theorem retention_cutoff (β : ℚ) (h : 2 / 3 ≤ β) : 1 - β ≤ 1 / 3 := by linarith

/-- Room 039: amplitude two near `1/3`. Joint version `beta + 2 theta < 2/3` makes the movable cap
`1 - beta - 2 theta` exceed `1/3`. Separate version `max(beta, 2 theta) < 2/3` makes `1 - max(...)` exceed `1/3`.
The joint hypothesis implies the separate one for `beta, theta >= 0`. -/
theorem amplitude_two_conditions (β θ : ℚ) (hβ : 0 ≤ β) (hθ : 0 ≤ θ) (h : β + 2 * θ < 2 / 3) :
    1 / 3 < 1 - β - 2 * θ ∧ max β (2 * θ) < 2 / 3 ∧ 1 / 3 < 1 - max β (2 * θ) := by
  refine ⟨by linarith, ?_, ?_⟩
  · rw [max_lt_iff]; constructor <;> linarith
  · have : max β (2 * θ) < 2 / 3 := by rw [max_lt_iff]; constructor <;> linarith
    linarith

/-- Room 039: profile cost. With `A_0 = X/(F Q^2 L^6)`, `N' = X/L^2`, modulus `f`:
`A_0 f Q^2 L / N' = (f/F) L^-3`, so the cell error still tends to 0 for `f <= 2F`. -/
theorem profile_cost_error (X F Q L f : ℝ) (hX : 0 < X) (hF : 0 < F) (hQ : 0 < Q) (hL : 0 < L) :
    (X / (F * Q ^ 2 * L ^ 6)) * f * Q ^ 2 * L / (X / L ^ 2) = f / F * L ^ (-(3 : ℤ)) := by
  rw [zpow_neg, zpow_ofNat]
  field_simp

/-- Room 039: trimming at `A = X/(F L^10)` gives `A F = X/L^10`, so `sqrt(A F X) = X L^-5`,
and with the `sqrt L` averaging factor the exponent is `-5 + 1/2 < -2` (against `N = X/L^2`). -/
theorem trim_error (X F L : ℝ) (hX : 0 < X) (hF : 0 < F) (hL : 0 < L) :
    X / (F * L ^ 10) * F = X / L ^ 10 ∧ ((-5 : ℚ) + 1 / 2 < -2) := by
  refine ⟨by field_simp, by norm_num⟩

/-! ### Rooms 043 and 044 (global matching) -/

/-- Room 043: heavy-row bookkeeping. `.64 - .1 - .36 = .18`; `3 / .1 = 30`;
a deleted triple with `j` heavy factors has `j <= 1 + C(j,2)`. -/
theorem heavy_row_constants : (64 / 100 : ℚ) - 1 / 10 - 36 / 100 = 18 / 100 ∧ (3 : ℚ) / (1 / 10) = 30 := by
  norm_num

theorem heavy_factor_count (j : ℕ) : j ≤ 1 + j.choose 2 := by
  induction j with
  | zero => simp
  | succ n ih =>
    have h := Nat.choose_succ_succ' n 1
    rw [Nat.choose_one_right] at h
    norm_num at h
    omega

/-- Room 043: class thresholds at the means `t = M/f`, `s = 3M/f`, `B = 4M/f`:
`1/3 < .36` and `3 < 4`. Room 044 (`|B| = 2M`): `.5 * 3 < 2`. -/
theorem class_thresholds : (1 / 3 : ℚ) < 36 / 100 ∧ (3 : ℚ) < 4 ∧ (1 / 2 : ℚ) * 3 < 2 := by norm_num

/-- Room 044: the reserve margin. With `|B| - 2M >= 2 X^(1-gamma)` and `M <= X`, the mean of
`B_b + t_b - s_b` is `2 X^(1-gamma)/f`, which beats `lambda t_b = lambda M/f` (`lambda X = X^(1-gamma)`):
`lambda M <= c <= 2c`. -/
theorem reserve_margin (lam M X c : ℝ) (hlam : 0 ≤ lam) (hM : M ≤ X) (hc : lam * X = c) (hc0 : 0 ≤ c) :
    lam * M ≤ 2 * c := by nlinarith

/-- Room 043/044: exponents. `E = X^(1-11 gamma)`, `lambda = X^-gamma`: `E / lambda^2 = X^(1 - 9 gamma)`;
Markov from `X^(1-10 gamma)` to `X^(1-6 gamma)` saves `X^(-4 gamma)`. -/
theorem global_exponents (γ : ℚ) :
    (1 - 11 * γ) - 2 * (-γ) = 1 - 9 * γ ∧ (1 - 6 * γ) - (1 - 10 * γ) = 4 * γ := by
  constructor <;> ring

end Conf2Round06Island1
