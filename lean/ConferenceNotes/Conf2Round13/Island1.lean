import Mathlib

/-!
# Conference 2, Round 13, Island 1 (scribe: quorum-trellis)

Exact algebra behind the exponent `alpha = 1/(3 + sqrt 3)` of room note 001.
-/

namespace Conf2Round13Island1Quorum

open Real

/-- `sqrt 3` squares to `3`. -/
theorem sqrt3_sq : Real.sqrt 3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)

/-- With `rho = 2 + sqrt 3` and `b = sqrt 3 - 1`, the eigenvector ratio satisfies
`rho (1 - b) = 1`. -/
theorem rho_one_sub_b : (2 + Real.sqrt 3) * (1 - (Real.sqrt 3 - 1)) = 1 := by
  nlinarith [sqrt3_sq]

/-- The rank test price: `rho * b = b + 2`. -/
theorem rho_b : (2 + Real.sqrt 3) * (Real.sqrt 3 - 1) = (Real.sqrt 3 - 1) + 2 := by
  nlinarith [sqrt3_sq]

/-- The exponent `1 / (1 + rho)` equals `1 / (3 + sqrt 3) = alpha`. -/
theorem alpha_eq : 1 / (1 + (2 + Real.sqrt 3)) = 1 / (3 + Real.sqrt 3) := by
  congr 1; ring

/-- Numerically `alpha` lies strictly between `.21` and `.22`. -/
theorem alpha_bounds : 0.21 < 1 / (3 + Real.sqrt 3) ∧ 1 / (3 + Real.sqrt 3) < 0.22 := by
  have h1 : (1.73 : ℝ) < Real.sqrt 3 := by
    rw [show (1.73 : ℝ) = Real.sqrt (1.73 ^ 2) from (Real.sqrt_sq (by norm_num)).symm]
    exact Real.sqrt_lt_sqrt (by norm_num) (by norm_num)
  have h2 : Real.sqrt 3 < 1.74 := by
    rw [show (1.74 : ℝ) = Real.sqrt (1.74 ^ 2) from (Real.sqrt_sq (by norm_num)).symm]
    exact Real.sqrt_lt_sqrt (by norm_num) (by norm_num)
  constructor
  · rw [lt_div_iff₀ (by positivity)]; nlinarith
  · rw [div_lt_iff₀ (by positivity)]; nlinarith

/-- Rime R13 010: the rational part of the split-cost bound at
`a = .38`, `c = .0945`, `x = 480/571`. Partial sums of the alternating series
for `G`: five terms at `c x` (an upper bound) and forty terms at `x` (a lower bound). -/
theorem split_cost_rational :
    (10001 / 10000 : ℚ) * (3 * (38 / 100) * (2594 / 1000)) / (8 * (1 - 945 / 10000)) *
      ((∑ j ∈ Finset.range 5, (-(945 / 10000 * (480 / 571) : ℚ)) ^ j / (2 * j + 1)) -
       (∑ j ∈ Finset.range 40, (-(480 / 571 : ℚ)) ^ j / (2 * j + 1))) < 6752 / 100000 := by
  norm_num [Finset.sum_range_succ]

/-- Rime R13 010: the first four terms of the series for `arctanh ((s-2)/s) / s`
at `s = (1-c)/a` exceed `.06802`. -/
theorem lower_coefficient_rational :
    (6802 / 100000 : ℚ) <
      (((1811 / 760 - 2) / (1811 / 760)) + ((1811 / 760 - 2) / (1811 / 760)) ^ 3 / 3 +
        ((1811 / 760 - 2) / (1811 / 760)) ^ 5 / 5 + ((1811 / 760 - 2) / (1811 / 760)) ^ 7 / 7)
        / (1811 / 760) := by
  norm_num

/-- The two coefficients are separated: `.06752 < .06802`. -/
theorem split_below_lower : (6752 / 100000 : ℚ) < 6802 / 100000 := by norm_num

/-- Rime R13 010: `s = (1 - 945/10000) / (38/100) = 1811/760`. -/
theorem s_value : (1 - 945 / 10000 : ℚ) / (38 / 100) = 1811 / 760 := by norm_num

/-- Rime R13 010: the pre-sieve length condition `.38 * (8/3) > 1`. -/
theorem shortest_interval_exceeds : (1 : ℚ) < (38 / 100) * (8 / 3) := by norm_num


/-- Rime R13 026, part 2: the delay-recurrence values at `a = 52999/20000`
(`q0 = 1`, `q_{m+1} = -(2a/(m+1)) * sum_k (k+1) q_{m-k}`). -/
theorem delay_recurrence_values (a q0 q1 q2 q3 : ℚ) (ha : a = 52999 / 20000)
    (h0 : q0 = 1) (h1 : q1 = -2 * a / 1 * (1 * q0))
    (h2 : q2 = -2 * a / 2 * (1 * q1 + 2 * q0))
    (h3 : q3 = -2 * a / 3 * (1 * q2 + 2 * q1 + 3 * q0)) :
    q1 = -52999 / 10000 ∧ q2 = 1748914001 / 200000000 ∧
      q3 = -12134333098999 / 6000000000000 := by
  subst ha h0
  subst h1
  subst h2
  subst h3
  norm_num

/-- Rime R13 026: the delay cubic `Q`, its value and slope at `a`, and its third derivative. -/
theorem delay_cubic_endpoints :
    let Q : ℚ → ℚ := fun v => 6427 / 5000 - 1563 / 2500 * v + 279 / 5000 * v ^ 2 + 17 / 1250 * v ^ 3
    let Q' : ℚ → ℚ := fun v => -1563 / 2500 + 279 / 2500 * v + 51 / 1250 * v ^ 2
    Q (52999 / 20000) = 2735685475097983 / 10 ^ 16 ∧ 0 < Q (52999 / 20000) ∧
      Q' 0 < 0 ∧ Q' (52999 / 20000) = -21479195949 / (5 * 10 ^ 11) ∧
      Q' (52999 / 20000) < 0 ∧ (6 * (17 / 1250) : ℚ) = 51 / 625 := by
  intro Q Q'
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num [Q, Q']

/-- Rime R13 026: the weighted Cauchy norm factor `140/69` for `P(z) = 1 - 9z/10 + 2z^2/5`. -/
theorem cauchy_factor :
    (2 / 5 : ℚ) < 1 ∧ (9 / 10 : ℚ) < 1 + 2 / 5 ∧
      ((1 + 2 / 5) / ((1 - 2 / 5) * ((1 + 2 / 5) ^ 2 - (9 / 10) ^ 2)) : ℚ) = 140 / 69 := by
  norm_num

/-- Rime R13 026: step 1, small-`x` slope at `u = 1/10`. -/
theorem step1_slope :
    (2 : ℚ) < (1 + 1034 / 1000 * (1 / 10)) *
      (2 - 2 * (1 / 10) + 4 / 3 * (1 / 10) ^ 2 - 2 / 3 * (1 / 10) ^ 3) := by
  norm_num

/-- Rime R13 026: `e^{1/5} <= 917/750` (four terms) gives the comparison with `(66/100)^2`. -/
theorem step1_exp_bound : (917 / 750 : ℚ) * (336 / 1000) < (66 / 100) ^ 2 := by norm_num

/-- Rime R13 026: positivity of the Step 1 margin `.29736546`. -/
theorem step1_margin :
    (0 : ℚ) < 17912 / 10000 -
      5 * (1034 / 1000 * (282092 / 10 ^ 6) + 66 / 100 * (10733 / 10 ^ 6)) := by norm_num

/-- Rime R13 026: the final ratio `3.305994 / 1.001863 < 3.3` and `1 - 1/ratio < 23/33 < 7/10`. -/
theorem final_ratio :
    (3 * (1040119 / 10 ^ 6) : ℚ) < 312036 / 10 ^ 5 ∧
      (3305994 / 1001863 : ℚ) < 33 / 10 ∧
      1 - 1001863 / 3305994 < (23 / 33 : ℚ) ∧ (23 / 33 : ℚ) < 7 / 10 := by
  norm_num

/-- Rime R13 026, part 1: the six rational piece bounds for `c = 9/2` sum above `1/2`. -/
theorem pair_45_sum :
    (417002 + 96895 - 11364 - 10530 + 10175 - 1373 : ℚ) / 10 ^ 6 = 500805 / 10 ^ 6 ∧
      (1 / 2 : ℚ) < 500805 / 10 ^ 6 := by
  norm_num

/-- Rime R13 026, part 1: `p3bad = F_hi(0)^3 H_hi(1) / 18` with `F_hi(0) = 9/28`, and the
bound `<= 1373/10^6` from `H_hi(1) <= 744/1000`. -/
theorem p3bad_bound :
    (1 / 18 : ℚ) * (9 / 28) ^ 3 = 81 / 43904 ∧
      (161177122863942539 / 216646777925795840 : ℚ) ≤ 744 / 1000 ∧
      (81 / 43904 : ℚ) * (744 / 1000) ≤ 1373 / 10 ^ 6 := by
  norm_num

/-- Rime R13 017: the geometry of the region `B_3`: `17/324 + 1/324 = 1/18`. -/
theorem b3_volume : (17 / 324 + 1 / 324 : ℚ) = 1 / 18 := by norm_num

end Conf2Round13Island1Quorum
