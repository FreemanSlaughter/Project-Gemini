import Mathlib

/-!
# Round 33, Room 1: the triangle relaxation floor `K - 1`

Finite real arithmetic for the relaxation in room note 001. The variational argument (the
solution `F = a + g(x) + g(y)`, the Cauchy lower bound) stays on paper; only the closed-form
value `K = 49 / (32 log(4/3) - 7)` and its numerical bounds are sealed here.
-/

namespace Conf2Round33Island1

/-- Upper bound `log (4/3) ≤ 0.2876820725`, via the exponential series with 12 terms. -/
theorem log_four_thirds_le : Real.log (4 / 3) ≤ 2876820725 / 10 ^ 10 := by
  have hx : (0 : ℝ) ≤ 2876820725 / 10 ^ 10 := by norm_num
  have h := Real.sum_le_exp_of_nonneg hx 12
  have h2 : (4 / 3 : ℝ) ≤ Real.exp (2876820725 / 10 ^ 10) := by
    refine le_trans ?_ h
    simp [Finset.sum_range_succ, Nat.factorial]
    norm_num
  exact (Real.log_le_iff_le_exp (by norm_num)).mpr h2

/-- Lower bound `log (4/3) ≥ 1/4`, from `log x ≥ 1 - 1/x`. -/
theorem log_four_thirds_ge : (1 : ℝ) / 4 ≤ Real.log (4 / 3) := by
  have := Real.one_sub_inv_le_log_of_pos (show (0 : ℝ) < 4 / 3 by norm_num)
  norm_num at this
  linarith

/-- The relaxation floor: `K - 1 > 21.213897` with `K = 49 / (32 log (4/3) - 7)`. -/
theorem relaxation_floor :
    (21213897 : ℝ) / 10 ^ 6 < 49 / (32 * Real.log (4 / 3) - 7) - 1 := by
  have h1 := log_four_thirds_le
  have h2 := log_four_thirds_ge
  have hpos : 0 < 32 * Real.log (4 / 3) - 7 := by linarith
  have : (22213897 : ℝ) / 10 ^ 6 < 49 / (32 * Real.log (4 / 3) - 7) := by
    rw [lt_div_iff₀ hpos]; nlinarith
  linarith

/-- The saving over the no-twins baseline `297/14` is below `0.000389`. -/
theorem relaxation_saving :
    (297 : ℝ) / 14 - (49 / (32 * Real.log (4 / 3) - 7) - 1) < 389 / 10 ^ 6 := by
  have := relaxation_floor
  have h : (297 : ℝ) / 14 < 21213897 / 10 ^ 6 + 389 / 10 ^ 6 := by norm_num
  linarith

/-- The baseline `297/14` lies above the floor, so the relaxation does save something but
less than `0.000389`; also `297/14 = 21.2142857...`. -/
theorem baseline_bounds : (21214285 : ℝ) / 10 ^ 6 < 297 / 14 ∧ (297 : ℝ) / 14 < 21214286 / 10 ^ 6 := by
  constructor <;> norm_num

/-- Echo's budget: `0.70604 + 0.063 + 0.018 + 0.132 + 0.26 = 1.17904 < 1.18`. -/
theorem budget_sum :
    (70604 : ℚ) / 100000 + 63 / 1000 + 18 / 1000 + 132 / 1000 + 26 / 100 = 117904 / 100000 ∧
      (117904 : ℚ) / 100000 < 118 / 100 := by
  constructor <;> norm_num

/-- The layering constant: `16 (1 + log 250) < 105`, since `log 250 < log 256 = 8 log 2`. -/
theorem layering_coeff : 16 * (1 + Real.log 250) < 105 := by
  have h2 : Real.log 2 < (6931472 : ℝ) / 10000000 := by
    have := Real.log_two_lt_d9; linarith
  have h256 : Real.log 250 < Real.log 256 := Real.log_lt_log (by norm_num) (by norm_num)
  have : Real.log 256 = 8 * Real.log 2 := by
    rw [show (256 : ℝ) = 2 ^ 8 by norm_num, Real.log_pow]; norm_num
  linarith

/-- `0 ≤ log (1601/1599) ≤ 2/1599`. -/
theorem log_ratio_le : 0 ≤ Real.log (1601 / 1599) ∧ Real.log (1601 / 1599) ≤ 2 / 1599 := by
  constructor
  · exact Real.log_nonneg (by norm_num)
  · have := Real.log_le_sub_one_of_pos (show (0 : ℝ) < 1601 / 1599 by norm_num)
    linarith

/-- The band removal costs `16 (1 + log 250) log (1601/1599) < 0.132`. -/
theorem band_cost :
    16 * (1 + Real.log 250) * Real.log (1601 / 1599) < 132 / 1000 := by
  obtain ⟨h0, h1⟩ := log_ratio_le
  have hc := layering_coeff
  have : 16 * (1 + Real.log 250) * Real.log (1601 / 1599) ≤ 105 * (2 / 1599) := by
    nlinarith
  have h2 : (105 : ℝ) * (2 / 1599) < 132 / 1000 := by norm_num
  linarith

/-- Halation's referee counts: Ink's identity `A - B - 2C = 2T` holds exactly at
`X = 10^6, 10^7, 10^8` for `n_k = (6702, 7713, 1674, 30)`, `(48427, 60255, 14050, 270)`,
`(373059, 465131, 102491, 1542)`, where `A = Σ n_k`, `B = -n₁ + n₂ - n₃ + n₄`, `C = n₃`,
`T = n₁`. -/
theorem referee_identity :
    ((6702 + 7713 + 1674 + 30 : ℤ) - (-6702 + 7713 - 1674 + 30) - 2 * 1674 = 2 * 6702) ∧
      ((48427 + 60255 + 14050 + 270 : ℤ) - (-48427 + 60255 - 14050 + 270) - 2 * 14050
        = 2 * 48427) ∧
      ((373059 + 465131 + 102491 + 1542 : ℤ) - (-373059 + 465131 - 102491 + 1542)
        - 2 * 102491 = 2 * 373059) := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- The ratios `B/A`: `-633/16119`, `-1952/123002`, `-8877/942223`, matching `-0.039, -0.016,
-0.0094`; and the twin-deleted ratio `(B+T)/(A-T)` at `10^8` is above `0.639`. -/
theorem referee_ratios :
    (-633 : ℚ) / 16119 < -39 / 1000 + 1 / 10000 ∧ (-633 : ℚ) / 16119 > -40 / 1000 ∧
      (-1952 : ℚ) / 123002 < -158 / 10000 ∧ (-1952 : ℚ) / 123002 > -160 / 10000 ∧
      (-8877 : ℚ) / 942223 < -94 / 10000 ∧ (-8877 : ℚ) / 942223 > -95 / 10000 ∧
      (639 : ℚ) / 1000 < (-8877 + 373059) / (942223 - 373059) ∧
      ((-8877 + 373059 : ℚ) / (942223 - 373059)) < 640 / 1000 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- The doubling cycle at `p = 7`: `2^3 ≡ 1`, `2 ≢ 1`, `4 ≢ 1`, so `r = 3`; `N = 36`, the rank
`N (1 - 1/r) = 24`, and `2^r ≥ p + 1`. -/
theorem atg_p7_rank :
    (2 ^ 3 : ℕ) % 7 = 1 ∧ (2 ^ 1 : ℕ) % 7 ≠ 1 ∧ (2 ^ 2 : ℕ) % 7 ≠ 1 ∧ (7 - 1) ^ 2 = (36 : ℕ) ∧
      (36 : ℚ) * (1 - 1 / 3) = 24 ∧ 2 ^ 3 ≥ 7 + 1 := by
  refine ⟨by decide, by decide, by decide, by norm_num, by norm_num, by norm_num⟩

/-- The `s` of the minor bound at `p = 7`, `ε = 1/4`: `20 - (1/16)·36·5/7 = 20 - 45/28`, whose
ceiling is `19` (the value lies in `(18, 19]`). -/
theorem atg_p7_s :
    (18 : ℚ) < 5 * 4 - (1 / 4) ^ 2 * 36 * 5 / 7 ∧ (5 * 4 - (1 / 4) ^ 2 * 36 * 5 / 7 : ℚ) ≤ 19 := by
  constructor <;> norm_num

/-- The rank bound `R ≥ 15`: with `q = 8`, `s = 19`, if `2^(8 (19 - R)) ≤ ((5/4)² · 180/19)^(19/2)`,
that is `2^(16 (19 - R)) ≤ ((5/4)² · 180/19)^19`, then `R ≥ 15`. -/
theorem atg_p7_rank_bound (R : ℕ) (hR : R ≤ 19)
    (h : (2 : ℚ) ^ (16 * (19 - R)) ≤ ((5 / 4) ^ 2 * (180 / 19)) ^ 19) : 15 ≤ R := by
  by_contra hcon
  replace hcon := not_le.mp hcon
  have h1 : 5 ≤ 19 - R := by omega
  have h2 : (2 : ℚ) ^ 80 ≤ 2 ^ (16 * (19 - R)) :=
    pow_le_pow_right₀ (by norm_num) (by omega)
  have h3 : ((5 / 4 : ℚ) ^ 2 * (180 / 19)) ^ 19 < 2 ^ 80 := by norm_num
  linarith

/-- The two prime boxes at `X = 724`, `p = 1453`: the product sets, the single gap-2 pair
`869, 871 = 11·79 + 2 = 13·67`, the absence of gap-2 pairs in the second set, the dilation
`240 · (79, 67) ≡ (71, 97) (mod 1453)`, and `1453 > 2X + 3`. -/
theorem boxes_example :
    Nat.Prime 1453 ∧ 2 * 724 + 3 < 1453 ∧
      11 * 67 = 737 ∧ 11 * 79 = 869 ∧ 13 * 67 = 871 ∧ 13 * 79 = 1027 ∧
      11 * 79 + 2 = 13 * 67 ∧
      11 * 71 = 781 ∧ 13 * 71 = 923 ∧ 11 * 97 = 1067 ∧ 13 * 97 = 1261 ∧
      (240 * 79) % 1453 = 71 ∧ (240 * 67) % 1453 = 97 ∧
      (1 + 724 < 737 ∧ 1261 ≤ 2 * 724 + 1) := by
  refine ⟨by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num,
    by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num,
    by norm_num⟩

/-- Gaps in the second product set `{781, 923, 1067, 1261}` are all above 2. -/
theorem boxes_second_set_no_gap_two :
    923 - 781 = 142 ∧ 1067 - 923 = 144 ∧ 1261 - 1067 = 194 := by
  refine ⟨by norm_num, by norm_num, by norm_num⟩

/-- Room 010: the allowed loss factor `R(s) = f(s) / (1 - e^γ / (2 s))`, with `e^γ` taken as the
numeric input `1.781072418` and `f(3.826) = 0.9672`, lies in `(1.2605, 1.2607)`; and the sieve
upper-bound constant `4` exceeds the budget `1.26` by a factor above `3.17`. -/
theorem sieve_budget :
    (12605 : ℚ) / 10000 < (9672 / 10000) / (1 - (1781072418 / 10 ^ 9) / (2 * (3826 / 1000))) ∧
      (9672 / 10000 : ℚ) / (1 - (1781072418 / 10 ^ 9) / (2 * (3826 / 1000))) < 12607 / 10000 ∧
      (317 : ℚ) / 100 < 4 / (12606 / 10000) := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- The Hardy-Littlewood sizing `T/M = e^γ ζ` against the measured values, using the same input
`e^γ = 1.781072418`: at `ζ = 1/8, 1/6, 2/9` it gives `0.2226..., 0.2968..., 0.3957...`. -/
theorem sieve_sizing :
    (2226 : ℚ) / 10000 < 1781072418 / 10 ^ 9 / 8 ∧ 1781072418 / 10 ^ 9 / 8 < (2227 : ℚ) / 10000 ∧
      (2968 : ℚ) / 10000 < 1781072418 / 10 ^ 9 / 6 ∧ 1781072418 / 10 ^ 9 / 6 < (2969 : ℚ) / 10000 ∧
      (3957 : ℚ) / 10000 < 1781072418 / 10 ^ 9 * (2 / 9) ∧
        1781072418 / 10 ^ 9 * (2 / 9) < (3958 : ℚ) / 10000 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Room 011, the `H = 135` path: the four primes `(139,149), (167,179), (223,239), (251,269)` lie on
`v + i e` with `e = (28, 30)` at indices `0, 1, 3, 4`; the determinant `c d - a b` between indices `i`
and `j` is `2 (j - i)`, giving shifts `2, 4, 2, 8` as claimed; and all eight coordinates are prime. -/
theorem path_h135 :
    (167 - 139 = 28 ∧ 179 - 149 = 30) ∧ (223 - 139 = 3 * 28 ∧ 239 - 149 = 3 * 30) ∧
      (251 - 139 = 4 * 28 ∧ 269 - 149 = 4 * 30) ∧
      (149 * 167 - 139 * 179 = (2 : ℤ)) ∧ (179 * 223 - 167 * 239 = (4 : ℤ)) ∧
      (239 * 251 - 223 * 269 = (2 : ℤ)) ∧ (149 * 251 - 139 * 269 = (8 : ℤ)) ∧
      Nat.Prime 139 ∧ Nat.Prime 149 ∧ Nat.Prime 167 ∧ Nat.Prime 179 ∧
      Nat.Prime 223 ∧ Nat.Prime 239 ∧ Nat.Prime 251 ∧ Nat.Prime 269 := by
  refine ⟨⟨by norm_num, by norm_num⟩, ⟨by norm_num, by norm_num⟩, ⟨by norm_num, by norm_num⟩,
    by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num,
    by norm_num, by norm_num, by norm_num, by norm_num, by norm_num⟩

/-- The golden-ratio crossing norm: the block `[[1,1],[0,1]]` has `MᵀM = [[1,1],[1,2]]` with top
eigenvalue `(3 + √5)/2 = φ²`, where `φ = (1 + √5)/2`, so its norm is `φ`. -/
theorem golden_norm :
    ((1 + Real.sqrt 5) / 2) ^ 2 = (3 + Real.sqrt 5) / 2 ∧
      ((1 + Real.sqrt 5) / 2) ^ 2 = (1 + Real.sqrt 5) / 2 + 1 := by
  have h5 : Real.sqrt 5 ^ 2 = 5 := Real.sq_sqrt (by norm_num)
  constructor <;> nlinarith

/-- The H = 120 count: `634 - 652 = 332 - 350 = -18`. -/
theorem path_h120_count : (634 : ℤ) - 652 = 332 - 350 := by norm_num

/-- Room 015, exactly two: with `g = e^γ > 0` and `u > 2`, `f(u) = 2 g log (u-1) / u` and
`Comp/M = g (ω(u) - 1/u) = g log (u-1) / u` where `ω(u) = (1 + log (u-1)) / u`; the ratio is `2`. -/
theorem parity_price_two (g u : ℝ) (hg : 0 < g) (hu : 2 < u) :
    g * ((1 + Real.log (u - 1)) / u - 1 / u) = g * Real.log (u - 1) / u ∧
      (2 * g * Real.log (u - 1) / u) / (g * Real.log (u - 1) / u) = 2 := by
  have hu0 : 0 < u := by linarith
  have hlog : 0 < Real.log (u - 1) := Real.log_pos (by linarith)
  constructor
  · field_simp; ring
  · field_simp

/-- The simplex integral `I₂(u)`: the antiderivative `log x - log (1-x)` gives
`I₂(u) = log (u-1)` for `u > 2` (evaluated between `1/u` and `1/2`). -/
theorem simplex_I2 (u : ℝ) (hu : 2 < u) :
    (Real.log (1 / 2) - Real.log (1 - 1 / 2)) - (Real.log (1 / u) - Real.log (1 - 1 / u)) =
      Real.log (u - 1) := by
  have hu0 : 0 < u := by linarith
  have h1 : (1 : ℝ) - 1 / u = (u - 1) / u := by field_simp
  have h2 : Real.log (1 / 2) - Real.log (1 - 1 / 2) = 0 := by norm_num
  have h3 : Real.log (1 / u) = -Real.log u := by rw [one_div, Real.log_inv]
  have h4 : Real.log ((u - 1) / u) = Real.log (u - 1) - Real.log u :=
    Real.log_div (by linarith) hu0.ne'
  rw [h1, h2, h3, h4]
  ring

/-- Room 014: `φ - 1/25000 < 1.618`, with `φ = (1 + √5)/2`, and `φ > 1.618`; and
`φ - √2 ≥ 0.2037`. -/
theorem golden_gap :
    (1 + Real.sqrt 5) / 2 - 1 / 25000 < 1618 / 1000 ∧ 1618 / 1000 < (1 + Real.sqrt 5) / 2 ∧
      (2037 : ℝ) / 10000 ≤ (1 + Real.sqrt 5) / 2 - Real.sqrt 2 := by
  have h5u : Real.sqrt 5 < 2236068 / 10 ^ 6 := by
    rw [Real.sqrt_lt' (by norm_num)]; norm_num
  have h5l : (2236 : ℝ) / 1000 < Real.sqrt 5 := by
    rw [Real.lt_sqrt (by norm_num)]; norm_num
  have h2u : Real.sqrt 2 < 14143 / 10 ^ 4 := by
    rw [Real.sqrt_lt' (by norm_num)]; norm_num
  refine ⟨by linarith, by linarith, by linarith⟩

/-- Room 014: the leaf norm bound. If `0 ≤ m ≤ 1` and `m ≤ 0.62 (√(1 - m²) + 0.01) + 0.008`
then `m < 0.54`. -/
theorem leaf_norm (m : ℝ) (h0 : 0 ≤ m) (h1 : m ≤ 1)
    (h : m ≤ 62 / 100 * (Real.sqrt (1 - m ^ 2) + 1 / 100) + 8 / 1000) : m < 54 / 100 := by
  by_contra hcon
  replace hcon := not_lt.mp hcon
  have hs : Real.sqrt (1 - m ^ 2) ≤ 842 / 1000 := by
    rw [Real.sqrt_le_left (by norm_num)]
    nlinarith
  linarith

/-- Room 014 numerics with `δ ≤ 1/25000`: `1 - 80 δ - 0.54² - 0.01²/2 > 0.704`;
`0.61² · 0.704 - 2 (0.62)(0.008) - 0.008² > 0.25`; `0.25²/8 > 160 δ = 0.0064`;
`10 √2 < 15`; and `16 / 0.2037 ≤ 80`. -/
theorem recombine_numerics :
    (704 : ℚ) / 1000 < 1 - 80 * (1 / 25000) - (54 / 100) ^ 2 - (1 / 100) ^ 2 / 2 ∧
      (25 : ℚ) / 100 < (61 / 100) ^ 2 * (704 / 1000) - 2 * (62 / 100) * (8 / 1000) - (8 / 1000) ^ 2 ∧
      (160 : ℚ) * (1 / 25000) < (25 / 100) ^ 2 / 8 ∧ (160 : ℚ) * (1 / 25000) = 64 / 10000 ∧
      (16 : ℚ) / (2037 / 10000) ≤ 80 := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Room 020, the weighted rough test at `δ = 1/200`: `α = (1/2 - δ)/2 = 99/400`,
`A ≥ 1/α - δ/α² = 38800/9801`, `I ≤ 1/α - 1 = 301/99`, and
`38800/9801 - (13/10)(301/99) = 613/98010 > 0`. At `1.31` the difference is negative. -/
theorem weighted_rough :
    ((1 : ℚ) / 2 - 1 / 200) / 2 = 99 / 400 ∧ 1 / (99 / 400 : ℚ) - (1 / 200) / (99 / 400) ^ 2 = 38800 / 9801 ∧
      1 / (99 / 400 : ℚ) - 1 = 301 / 99 ∧
      (38800 : ℚ) / 9801 - 13 / 10 * (301 / 99) = 613 / 98010 ∧ (0 : ℚ) < 613 / 98010 ∧
      (38800 : ℚ) / 9801 - 131 / 100 * (301 / 99) < 0 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- The allowance tends to `4/3` as `α → 1/4`: `(1/α)/(1/α - 1) = 4/3` at `α = 1/4`. -/
theorem allowance_limit : (1 / (1 / 4 : ℚ)) / (1 / (1 / 4 : ℚ) - 1) = 4 / 3 := by norm_num

/-- Room 018, the sharp family at width `L²/H → 32`: for `a = 2 x y - 1`, `a_i = a + 2 i y`,
`c_i = a + 2 x + 2 i (y + 1)`, the bracket `c_i a_j - a_i c_j` equals `2 (j - i)` when `x, y`
are arbitrary integers (using only `a = 2 x y - 1`). -/
theorem sharp32_bracket (x y i j : ℤ) :
    (2 * x * y - 1 + 2 * x + 2 * i * (y + 1)) * (2 * x * y - 1 + 2 * j * y) -
        (2 * x * y - 1 + 2 * i * y) * (2 * x * y - 1 + 2 * x + 2 * j * (y + 1)) =
      2 * (j - i) := by
  ring

/-- With `x = 4 y - 6`: `a - 1 = 8 y² - 12 y - 2 = H`, `L = 16 y - 3`, and `H + L` equals the top
coordinate `a + 2 x + 8 (y + 1) = 8 y² + 4 y - 5`. -/
theorem sharp32_dimensions (y : ℤ) :
    2 * (4 * y - 6) * y - 1 - 1 = 8 * y ^ 2 - 12 * y - 2 ∧
      (2 * (4 * y - 6) * y - 1 + 2 * (4 * y - 6) + 8 * (y + 1)) - (8 * y ^ 2 - 12 * y - 2) =
        16 * y - 3 ∧
      2 * (4 * y - 6) * y - 1 + 2 * (4 * y - 6) + 8 * (y + 1) = 8 * y ^ 2 + 4 * y - 5 := by
  refine ⟨by ring, by ring, by ring⟩

/-- `L²/H → 32`: the discrepancy `(16 y - 3)² - 32 H` equals `288 y + 73`, which is of lower order
than `H ~ 8 y²`, so `L² / H → 32` from above. -/
theorem sharp32_ratio (y : ℤ) :
    (16 * y - 3) ^ 2 - 32 * (8 * y ^ 2 - 12 * y - 2) = 288 * y + 73 := by
  ring

/-- Room 021, the grid `v_i = (2 y (x + i) - 1, 2 (y + 1)(x + i) - 1)`: the bracket is `2 (j - i)`
and the width `c_4 - a_0 = 2 x + 8 y + 8`. -/
theorem grid_bracket (x y i j : ℤ) :
    (2 * (y + 1) * (x + i) - 1) * (2 * y * (x + j) - 1) -
        (2 * y * (x + i) - 1) * (2 * (y + 1) * (x + j) - 1) = 2 * (j - i) := by
  ring

theorem grid_width (x y : ℤ) :
    (2 * (y + 1) * (x + 4) - 1) - (2 * y * (x + 0) - 1) = 2 * x + 8 * y + 8 := by
  ring

/-- The sieve block constant `8 log 2 < 5.6`, and `∑ (18 + 2 j) 2^{-j}` over `j < m` is below `40`. -/
theorem sieve_block_constants :
    8 * Real.log 2 < 56 / 10 ∧ (∑ j ∈ Finset.range 10, (18 + 2 * (j : ℚ)) / 2 ^ j) < 40 := by
  have h2 : Real.log 2 < (6931472 : ℝ) / 10000000 := by
    have := Real.log_two_lt_d9; linarith
  constructor
  · linarith
  · norm_num [Finset.sum_range_succ]

/-- Room 024 row `δ = 1 / 64`, `r = 13 / 10`: `A = B - E = 32128 / 7569`, `I = B - E - 1 + D = 74125 / 22707`, twin margin
`A - r I = 43 / 45414`. -/
theorem taper_row_64 :
    ((((1 : ℚ) / 4 - (1 / 64) / 2) - 4 * (1 / 64) / 3) / (((1 : ℚ) / 4 - (1 / 64) / 2) - (1 / 64)) ^ 2) - ((2 * (1 / 64) / 9) / (((1 : ℚ) / 4 - (1 / 64) / 2) - (1 / 64)) ^ 2) = 32128 / 7569 ∧ ((((1 : ℚ) / 4 - (1 / 64) / 2) - 4 * (1 / 64) / 3) / (((1 : ℚ) / 4 - (1 / 64) / 2) - (1 / 64)) ^ 2) - ((2 * (1 / 64) / 9) / (((1 : ℚ) / 4 - (1 / 64) / 2) - (1 / 64)) ^ 2) - 1 + ((7 * (1 / 64) / 108) / (((1 : ℚ) / 4 - (1 / 64) / 2) - (1 / 64)) ^ 2) = 74125 / 22707 ∧
      (((((1 : ℚ) / 4 - (1 / 64) / 2) - 4 * (1 / 64) / 3) / (((1 : ℚ) / 4 - (1 / 64) / 2) - (1 / 64)) ^ 2) - ((2 * (1 / 64) / 9) / (((1 : ℚ) / 4 - (1 / 64) / 2) - (1 / 64)) ^ 2)) - 13 / 10 * (((((1 : ℚ) / 4 - (1 / 64) / 2) - 4 * (1 / 64) / 3) / (((1 : ℚ) / 4 - (1 / 64) / 2) - (1 / 64)) ^ 2) - ((2 * (1 / 64) / 9) / (((1 : ℚ) / 4 - (1 / 64) / 2) - (1 / 64)) ^ 2) - 1 + ((7 * (1 / 64) / 108) / (((1 : ℚ) / 4 - (1 / 64) / 2) - (1 / 64)) ^ 2)) = 43 / 45414 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- Room 024 row `δ = 1 / 100`, `r = 131 / 100`: `A = B - E = 82600 / 19881`, `I = B - E - 1 + D = 188857 / 59643`, twin margin
`A - r I = 39733 / 5964300`. -/
theorem taper_row_100 :
    ((((1 : ℚ) / 4 - (1 / 100) / 2) - 4 * (1 / 100) / 3) / (((1 : ℚ) / 4 - (1 / 100) / 2) - (1 / 100)) ^ 2) - ((2 * (1 / 100) / 9) / (((1 : ℚ) / 4 - (1 / 100) / 2) - (1 / 100)) ^ 2) = 82600 / 19881 ∧ ((((1 : ℚ) / 4 - (1 / 100) / 2) - 4 * (1 / 100) / 3) / (((1 : ℚ) / 4 - (1 / 100) / 2) - (1 / 100)) ^ 2) - ((2 * (1 / 100) / 9) / (((1 : ℚ) / 4 - (1 / 100) / 2) - (1 / 100)) ^ 2) - 1 + ((7 * (1 / 100) / 108) / (((1 : ℚ) / 4 - (1 / 100) / 2) - (1 / 100)) ^ 2) = 188857 / 59643 ∧
      (((((1 : ℚ) / 4 - (1 / 100) / 2) - 4 * (1 / 100) / 3) / (((1 : ℚ) / 4 - (1 / 100) / 2) - (1 / 100)) ^ 2) - ((2 * (1 / 100) / 9) / (((1 : ℚ) / 4 - (1 / 100) / 2) - (1 / 100)) ^ 2)) - 131 / 100 * (((((1 : ℚ) / 4 - (1 / 100) / 2) - 4 * (1 / 100) / 3) / (((1 : ℚ) / 4 - (1 / 100) / 2) - (1 / 100)) ^ 2) - ((2 * (1 / 100) / 9) / (((1 : ℚ) / 4 - (1 / 100) / 2) - (1 / 100)) ^ 2) - 1 + ((7 * (1 / 100) / 108) / (((1 : ℚ) / 4 - (1 / 100) / 2) - (1 / 100)) ^ 2)) = 39733 / 5964300 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- Room 024 row `δ = 1 / 200`, `r = 132 / 100`: `A = B - E = 345200 / 84681`, `I = B - E - 1 + D = 782957 / 254043`, twin margin
`A - r I = 17473 / 2117025`. -/
theorem taper_row_200 :
    ((((1 : ℚ) / 4 - (1 / 200) / 2) - 4 * (1 / 200) / 3) / (((1 : ℚ) / 4 - (1 / 200) / 2) - (1 / 200)) ^ 2) - ((2 * (1 / 200) / 9) / (((1 : ℚ) / 4 - (1 / 200) / 2) - (1 / 200)) ^ 2) = 345200 / 84681 ∧ ((((1 : ℚ) / 4 - (1 / 200) / 2) - 4 * (1 / 200) / 3) / (((1 : ℚ) / 4 - (1 / 200) / 2) - (1 / 200)) ^ 2) - ((2 * (1 / 200) / 9) / (((1 : ℚ) / 4 - (1 / 200) / 2) - (1 / 200)) ^ 2) - 1 + ((7 * (1 / 200) / 108) / (((1 : ℚ) / 4 - (1 / 200) / 2) - (1 / 200)) ^ 2) = 782957 / 254043 ∧
      (((((1 : ℚ) / 4 - (1 / 200) / 2) - 4 * (1 / 200) / 3) / (((1 : ℚ) / 4 - (1 / 200) / 2) - (1 / 200)) ^ 2) - ((2 * (1 / 200) / 9) / (((1 : ℚ) / 4 - (1 / 200) / 2) - (1 / 200)) ^ 2)) - 132 / 100 * (((((1 : ℚ) / 4 - (1 / 200) / 2) - 4 * (1 / 200) / 3) / (((1 : ℚ) / 4 - (1 / 200) / 2) - (1 / 200)) ^ 2) - ((2 * (1 / 200) / 9) / (((1 : ℚ) / 4 - (1 / 200) / 2) - (1 / 200)) ^ 2) - 1 + ((7 * (1 / 200) / 108) / (((1 : ℚ) / 4 - (1 / 200) / 2) - (1 / 200)) ^ 2)) = 17473 / 2117025 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- Room 026: the two-by-two system `G b = m` with `G = [[1, 25/12], [25/12, 92/15]]`,
`m = (1/2, 2/3)` has solution `b = (1208, -270)/1291`; the saving is `b · m = 424/1291`; and the twin
margin at `δ = 1/200`, `α = 99/400` with `r = 1.313` is `24391283/12653091000 > 0`. -/
theorem fourmarks :
    (1 : ℚ) * (1208 / 1291) + 25 / 12 * (-270 / 1291) = 1 / 2 ∧
      25 / 12 * (1208 / 1291) + 92 / 15 * (-270 / 1291) = (2 : ℚ) / 3 ∧
      (1208 / 1291 : ℚ) * (1 / 2) + (-270 / 1291) * (2 / 3) = 424 / 1291 ∧
      (38800 - (1313 / 1000 : ℚ) * (29799 - 800 * (424 / 1291))) / 9801 =
        24391283 / 12653091000 ∧ (0 : ℚ) < 24391283 / 12653091000 ∧
      (1 : ℚ) / 4 < 424 / 1291 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Room 026 moments: `M²: 1/3 + 2/3 = 1`, `MV: 2 (5/12) + 5/4 = 25/12`,
`V²: 2 (4/15) + 4 (23/30) + 38/15 = 92/15`, and the uniform means `1/2, 2/3, 13/16, 14/15`
via `A_j = 4 ∑_{i ≤ j/2} (-1)^i C(j,i) (j/2 - i)^{j+1} / (j+1)!`. -/
theorem fourmarks_moments :
    (1 : ℚ) / 3 + 2 / 3 = 1 ∧ 2 * (5 / 12 : ℚ) + 5 / 4 = 25 / 12 ∧
      2 * (4 / 15 : ℚ) + 4 * (23 / 30) + 38 / 15 = 92 / 15 ∧
      4 * ((1 / 2 : ℚ) ^ 2 / 2) = 1 / 2 ∧
      4 * ((1 : ℚ) ^ 3 / 6 - 2 * 0 ^ 3 / 6) = 2 / 3 ∧
      -8 * (-(4 : ℚ) * (1 / 2) + 6 * (2 / 3) - 4 * (13 / 16) + 14 / 15) = 38 / 15 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Room 028, the shared-density closure: if `A ≥ 2P - e₁`, `S ≤ 2P + e₂`, `n₂ = S - Π₂` and
`A = T + n₂`, then `T ≥ Π₂ - e₁ - e₂`. -/
theorem switching_closure (A S P T n2 Pi2 e1 e2 : ℝ) (hA : 2 * P - e1 ≤ A) (hS : S ≤ 2 * P + e2)
    (hn : n2 = S - Pi2) (hT : A = T + n2) : Pi2 - e1 - e2 ≤ T := by
  linarith

/-- Room 028, the two main terms agree: `(2 g L₀ / u)(1)(2 C / g · u) = 4 C L₀ = (2 g / 3)(L₀)(2 C 3 / g)`
for `g, u > 0`, where `L₀ = log (u-1)`. -/
theorem shared_main_term (g u C L0 : ℝ) (hg : 0 < g) (hu : 0 < u) :
    (2 * g * L0 / u) * (2 * C * g⁻¹ * u) = 4 * C * L0 ∧
      (2 * g / 3) * L0 * (2 * C * g⁻¹ * 3) = 4 * C * L0 := by
  constructor <;> field_simp <;> ring

/-- Room 023: `(log 2)² < 0.49 < 1`, so `log 2 · log ((1 - ζ)/ζ) < 1` at `ζ = 1/3`; and the
Type II band estimate `1/(x (1-x)) ≥ 4` for `0 < x < 1`. -/
theorem consistency_check :
    Real.log 2 * Real.log 2 < 49 / 100 ∧ Real.log 2 * Real.log 2 < 1 := by
  have h2 : Real.log 2 < (6931472 : ℝ) / 10000000 := by
    have := Real.log_two_lt_d9; linarith
  have h0 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  constructor <;> nlinarith

theorem band_density (x : ℝ) (h0 : 0 < x) (h1 : x < 1) : 4 ≤ 1 / (x * (1 - x)) := by
  have hp : 0 < x * (1 - x) := mul_pos h0 (by linarith)
  rw [le_div_iff₀ hp]
  nlinarith [sq_nonneg (x - 1 / 2)]

/-- Room 027 data: `3297/4565`, `24322/34237` and `T/Π₂ = 6702/3297, 48427/24322`, and
`1/(log 2)² = 2.081`: ratios lie in the stated intervals. -/
theorem pi2_data :
    (722 : ℚ) / 1000 < 3297 / 4565 ∧ (3297 : ℚ) / 4565 < 723 / 1000 ∧
      (710 : ℚ) / 1000 < 24322 / 34237 ∧ (24322 : ℚ) / 34237 < 711 / 1000 ∧
      (2032 : ℚ) / 1000 < 6702 / 3297 ∧ (6702 : ℚ) / 3297 < 2033 / 1000 ∧
      (1991 : ℚ) / 1000 < 48427 / 24322 ∧ (48427 : ℚ) / 24322 < 1992 / 1000 ∧
      (681 : ℚ) / 1000 < 4565 / 6702 ∧ (4565 : ℚ) / 6702 < 682 / 1000 ∧
      (706 : ℚ) / 1000 < 34237 / 48427 ∧ (34237 : ℚ) / 48427 < 707 / 1000 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Room 022: the exact-two simplex mass `½ ∫_{1/u}^{1-1/u} dx/(x(1-x)) = log (u-1)`, via the
antiderivative `log x - log (1-x)`: `(F (1 - 1/u) - F (1/u)) / 2 = log (u - 1)`. -/
theorem simplex_half (u : ℝ) (hu : 2 < u) :
    ((Real.log (1 - 1 / u) - Real.log (1 - (1 - 1 / u))) - (Real.log (1 / u) - Real.log (1 - 1 / u))) / 2 =
      Real.log (u - 1) := by
  have hu0 : 0 < u := by linarith
  have h1 : (1 : ℝ) - 1 / u = (u - 1) / u := by field_simp
  have h2 : (1 : ℝ) - (1 - 1 / u) = 1 / u := by ring
  have h3 : Real.log (1 / u) = -Real.log u := by rw [one_div, Real.log_inv]
  have h4 : Real.log ((u - 1) / u) = Real.log (u - 1) - Real.log u :=
    Real.log_div (by linarith) hu0.ne'
  rw [h2, h1, h3, h4]
  ring

/-- Room 022, level one half: `8 e^{-γ} f(4) / 3.5 > 5/4` with `e^γ = 1.781072418`, `f(4) = 0.9784`. -/
theorem half_level_ratio :
    (5 : ℚ) / 4 < 8 * (9784 / 10000) / ((1781072418 / 10 ^ 9) * (7 / 2)) := by
  norm_num

/-- Room 029, the overlap identity: from `b ≤ T + C ≤ m`, `b - 1 ≤ I ≤ m - 1`,
`b I ≤ C + P ≤ m I` and `0 ≤ b ≤ m`, we get `b (b - 1) - m ≤ P - T ≤ m (m - 1) - b`. -/
theorem overlap_bounds (b m T C I P : ℝ) (hb : 0 ≤ b) (hbm : b ≤ m)
    (hT1 : b ≤ T + C) (hT2 : T + C ≤ m) (hI1 : b - 1 ≤ I) (hI2 : I ≤ m - 1)
    (hP1 : b * I ≤ C + P) (hP2 : C + P ≤ m * I) :
    b * (b - 1) - m ≤ P - T ∧ P - T ≤ m * (m - 1) - b := by
  have h1 : b * (b - 1) ≤ b * I := mul_le_mul_of_nonneg_left hI1 hb
  have h2 : m * I ≤ m * (m - 1) := mul_le_mul_of_nonneg_left hI2 (le_trans hb hbm)
  constructor <;> linarith

/-- Room 029, baselines: at `θ = 1/2` (`m = 4`) the baseline `(2/θ - 1)² - 1 = 8`; at `θ = 1` it is
`0`; and when `a = 1/2 - δ`, `m = 1/a`, we have `m (m - 1) - (m - δ m²) = 3 δ m²`. -/
theorem overlap_baselines :
    (2 / (1 / 2 : ℚ) - 1) ^ 2 - 1 = 8 ∧ (2 / (1 : ℚ) - 1) ^ 2 - 1 = 0 ∧
      ∀ δ m : ℚ, m * (1 - 2 * δ) = 2 → m * (m - 1) - (m - δ * m ^ 2) = 3 * δ * m ^ 2 := by
  refine ⟨by norm_num, by norm_num, ?_⟩
  intro δ m h
  have h2 : m * (m - 2) = 2 * δ * m ^ 2 := by
    rw [show m - 2 = 2 * δ * m by linarith]; ring
  have h3 : m * (m - 1) - (m - δ * m ^ 2) = m * (m - 2) + δ * m ^ 2 := by ring
  rw [h3, h2]; ring

/-- Room 029, the every-share consequence: the two sides each have weight `min (1, η/a)²` with
`a = 1/2`, giving `(2η)² (2η)² = (2η)⁴`; at `η = 1/4` this is `1/16`. -/
theorem every_share_weight (η : ℚ) : (η / (1 / 2)) ^ 2 * (η / (1 / 2)) ^ 2 = (2 * η) ^ 4 ∧
    (2 * (1 / 4 : ℚ)) ^ 4 = 1 / 16 := by
  constructor
  · ring
  · norm_num

/-- Room 032, the Ink budget at `z = X^{2/9}` with `a = f(18/7) M = 0.6261 M`: the three budgets
`a - 2c` for `c = 0.109, 0.2149, 0.3615` are `0.4081, 0.1963, -0.0969` (to `10^-4`), and the
threshold factor `0.6261 / (2 · 0.1075) = 2.912`, against the best published `3.36`. -/
theorem ink_budget :
    (4081 : ℚ) / 10000 ≤ 6261 / 10000 - 2 * (109 / 1000) ∧
      (6261 : ℚ) / 10000 - 2 * (109 / 1000) < 4082 / 10000 ∧
      (1963 : ℚ) / 10000 ≤ 6261 / 10000 - 2 * (2149 / 10000) ∧
      (6261 : ℚ) / 10000 - 2 * (2149 / 10000) < 1964 / 10000 ∧
      (6261 : ℚ) / 10000 - 2 * (3615 / 10000) ≤ -969 / 10000 ∧
      (-970 : ℚ) / 10000 < 6261 / 10000 - 2 * (3615 / 10000) ∧
      (2911 : ℚ) / 1000 < (6261 / 10000) / (2 * (1075 / 10000)) ∧
      (6261 : ℚ) / 10000 / (2 * (1075 / 10000)) < 2913 / 1000 ∧
      (114 : ℚ) / 100 < (336 / 100) / (291 / 100) ∧ (336 : ℚ) / 100 / (291 / 100) < 116 / 100 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Room 033, the taper at `δ = 1/60` in units of `log z`: `a = 29/2`, `J = 27/2`, `B = 79/6`; the
bounds `A ≥ 60 (B - 2/9) / J² = 9320/2187`, `I + 1 ≤ 60 (B - 69/400) / J² = 15593/3645`, so
`I ≤ 11948/3645`, and the twin margin `A - 1.3 I = 14/54675`. -/
theorem variance_taper :
    (27 : ℚ) / 2 = 25 / 2 + 1 ∧ (79 : ℚ) / 6 = 25 / 2 + 2 / 3 ∧
      60 * ((79 : ℚ) / 6 - 2 / 9) / ((27 : ℚ) / 2) ^ 2 = 9320 / 2187 ∧
      60 * ((79 : ℚ) / 6 - 69 / 400) / ((27 : ℚ) / 2) ^ 2 = 15593 / 3645 ∧
      (15593 : ℚ) / 3645 - 1 = 11948 / 3645 ∧
      (9320 : ℚ) / 2187 - 13 / 10 * (11948 / 3645) = 14 / 54675 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Room 033, the variance lower bound: the polynomial identity
`16 t⁶ - 432 t⁴ + 6075 t² - 13122 t + 8019 = (t - 3)² (2 t - 3)² (4 t² + 36 t + 99)` (nonnegative
for `t ≥ 0`), the moment arithmetic giving `E T³ ≤ 1.7581 < 44/25`, and
`1.78 · 0.55 · (1/4 - (44/25)/24 - 10⁻⁵) > 0.1729`. -/
theorem variance_bound :
    (∀ t : ℝ, 16 * t ^ 6 - 432 * t ^ 4 + 6075 * t ^ 2 - 13122 * t + 8019 =
      (t - 3) ^ 2 * (2 * t - 3) ^ 2 * (4 * t ^ 2 + 36 * t + 99)) ∧
      (16 * (685 / 3 : ℚ) - 432 * (137 / 6) + 6075 * (7 / 2) + 8019) / 13122 < 44 / 25 ∧
      (1729 : ℚ) / 10000 < 178 / 100 * (55 / 100) * (1 / 4 - (44 / 25) / 24 - 1 / 100000) := by
  refine ⟨fun t => by ring, by norm_num, by norm_num⟩

/-- Room 034, the triple weights: `h(x) + h(y) + h(z) ≤ 2` for `x + y + z = 1` holds with `h = 2/3`,
`h(t) = 1 - t`, and `h(t) = 2 - 4 t`; the coefficient `(2/3)² = 4/9`. -/
theorem triple_weights (x y z : ℚ) (hs : x + y + z = 1) :
    2 / 3 + 2 / 3 + 2 / 3 ≤ (2 : ℚ) ∧ (1 - x) + (1 - y) + (1 - z) ≤ 2 ∧
      (2 - 4 * x) + (2 - 4 * y) + (2 - 4 * z) ≤ 2 ∧ (2 / 3 : ℚ) ^ 2 = 4 / 9 := by
  refine ⟨by norm_num, by linarith, by linarith, by norm_num⟩

/-- Room 035 numerics: `2(a + 12) = 47 < 48` and `2a + 1 = 24` at `a = 23/2`;
`7772/9375 + 577/3125 < 1.014`; `E T³ < 44/25` gives `∫ P < E T³/12 - 1/18 < 0.092`; the budget
`11.5 + 0.96 - 1.02 (1.014 + 10 · 0.092 / 3) - 0.002 > 11.11`; and `1.30 > 14.4/11.10`. -/
theorem adapt_numerics :
    2 * ((23 : ℚ) / 2 + 12) = 47 ∧ 47 < (48 : ℚ) ∧ 2 * ((23 : ℚ) / 2) + 1 = 24 ∧
      (7772 : ℚ) / 9375 + 577 / 3125 < 1014 / 1000 ∧
      ((44 : ℚ) / 25) / 12 - 1 / 18 < 92 / 1000 ∧
      (1111 : ℚ) / 100 < 115 / 10 + 96 / 100 - 102 / 100 * (1014 / 1000 + 10 * (92 / 1000) / 3) - 2 / 1000 ∧
      (144 : ℚ) / 10 / (1110 / 100) < 130 / 100 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Room 035: `N² / Q ≥ 2 N - Q` for `Q > 0`, since `(N - Q)² ≥ 0`. -/
theorem sq_over_ge (N Q : ℝ) (hQ : 0 < Q) : 2 * N - Q ≤ N ^ 2 / Q := by
  rw [le_div_iff₀ hQ]
  nlinarith [sq_nonneg (N - Q)]

/-- Room 037: upper bound `log 9 < 2.1973` via the exponential series with 21 terms. -/
theorem log_nine_lt : Real.log 9 < 21973 / 10000 := by
  have hx : (0 : ℝ) ≤ 21973 / 10000 := by norm_num
  have h := Real.sum_le_exp_of_nonneg hx 21
  have h2 : (9 : ℝ) < Real.exp (21973 / 10000) := by
    refine lt_of_lt_of_le ?_ h
    simp [Finset.sum_range_succ, Nat.factorial]
    norm_num
  exact (Real.log_lt_iff_lt_exp (by norm_num)).mpr h2

/-- Room 037: lower bound `log 9 > 2.19`, from `log 9 = log (9/8) + 3 log 2`,
`log (9/8) ≥ 1 - 8/9`, and `log 2 > 0.6931471`. -/
theorem log_nine_gt : (219 : ℝ) / 100 < Real.log 9 := by
  have h1 : (1 : ℝ) - 8 / 9 ≤ Real.log (9 / 8) := by
    have := Real.one_sub_inv_le_log_of_pos (show (0 : ℝ) < 9 / 8 by norm_num)
    norm_num at this ⊢
    linarith
  have h2 : (6931471 : ℝ) / 10000000 < Real.log 2 := by
    have := Real.log_two_gt_d9; linarith
  have h3 : Real.log 9 = Real.log (9 / 8) + 3 * Real.log 2 := by
    rw [show (9 : ℝ) = 9 / 8 * 2 ^ 3 by norm_num, Real.log_mul (by norm_num) (by norm_num),
      Real.log_pow]
    norm_num
  rw [h3]; linarith

/-- Room 037: the pair-type sizes. With `ℓ = log 9`, the E₂,E₂ cell `ℓ²` is `< 4.829`, and the
mixed cell bound `4 ℓ < 8.79` (twice `2 ℓ`); the lower bounds `ℓ² > 4.79`, `4 ℓ > 8.76` follow from
`ℓ > 2.19`. -/
theorem ggpy_cells :
    Real.log 9 ^ 2 < 4829 / 1000 ∧ 4 * Real.log 9 < 879 / 100 ∧
      479 / 100 < Real.log 9 ^ 2 ∧ 876 / 100 < 4 * Real.log 9 := by
  have hu := log_nine_lt
  have hl := log_nine_gt
  refine ⟨by nlinarith, by linarith, by nlinarith, by linarith⟩

/-- Room 042: the clipped ramp `h_c(t) = min (1, 2/3 + c (t - 1/3))`. For `0 ≤ c ≤ 8` it is
nonnegative on `t ≥ 1/4`, at most one, and the triple sum is at most `2` when `x + y + z = 1`. -/
theorem clipped_ramp_admissible (c x y z : ℝ) (hc0 : 0 ≤ c) (hc8 : c ≤ 8) (hx : 1 / 4 ≤ x)
    (hy : 1 / 4 ≤ y) (hz : 1 / 4 ≤ z) (hs : x + y + z = 1) :
    (0 ≤ min 1 (2 / 3 + c * (x - 1 / 3)) ∧ min 1 (2 / 3 + c * (x - 1 / 3)) ≤ 1) ∧
      min 1 (2 / 3 + c * (x - 1 / 3)) + min 1 (2 / 3 + c * (y - 1 / 3)) +
        min 1 (2 / 3 + c * (z - 1 / 3)) ≤ 2 := by
  have hxa : min 1 (2 / 3 + c * (x - 1 / 3)) ≤ 2 / 3 + c * (x - 1 / 3) := min_le_right _ _
  have hya : min 1 (2 / 3 + c * (y - 1 / 3)) ≤ 2 / 3 + c * (y - 1 / 3) := min_le_right _ _
  have hza : min 1 (2 / 3 + c * (z - 1 / 3)) ≤ 2 / 3 + c * (z - 1 / 3) := min_le_right _ _
  refine ⟨⟨?_, min_le_left _ _⟩, ?_⟩
  · apply le_min (by norm_num)
    nlinarith
  · have : c * (x - 1 / 3) + c * (y - 1 / 3) + c * (z - 1 / 3) = 0 := by
      have : z = 1 - x - y := by linarith
      subst this; ring
    linarith

/-- Room 042: the optimal clip. With `s = √13`, `t* = (7 - s)/8` satisfies `64 t* (1 - t*)² = 9`;
the slope `c = 2 + 6/s` makes `2/3 + c (t* - 1/3) = 1`; and `h(1/4) = 1/2 - 1/(2 s)`. -/
theorem optimal_clip :
    let s := Real.sqrt 13
    64 * ((7 - s) / 8) * (1 - (7 - s) / 8) ^ 2 = 9 ∧
      2 / 3 + (2 + 6 / s) * ((7 - s) / 8 - 1 / 3) = 1 ∧
      2 / 3 + (2 + 6 / s) * (1 / 4 - 1 / 3) = 1 / 2 - 1 / (2 * s) := by
  intro s
  have hs : s ^ 2 = 13 := Real.sq_sqrt (by norm_num)
  have hs0 : 0 < s := Real.sqrt_pos.mpr (by norm_num)
  refine ⟨?_, ?_, ?_⟩
  · have : s ^ 3 = 13 * s := by rw [pow_succ, hs]
    nlinarith
  · field_simp
    nlinarith
  · field_simp
    ring

/-- Room 041, the finite gate: for `Y ⊆ B`, the signed sum over subsets `S ⊇ Y` of `B` (parametrised
as `Y ∪ U` for `U ⊆ B \ Y`) of `(-1)^|U|` is zero unless `B = Y`, in which case it is one. -/
theorem prefix_superset_sum {α : Type*} [DecidableEq α] (B Y : Finset α) (hY : Y ⊆ B) :
    ∑ U ∈ (B \ Y).powerset, (-1 : ℤ) ^ U.card = if B = Y then 1 else 0 := by
  rw [Finset.sum_powerset_neg_one_pow_card]
  by_cases h : B = Y
  · subst h; simp
  · have : B \ Y ≠ ∅ := by
      intro h0
      apply h
      exact Finset.Subset.antisymm (Finset.sdiff_eq_empty_iff_subset.mp h0) hY
    simp [h, this]

/-- Room 039, the trial ratio `log (4/3) + (19846/225 - 32 log 2)/(1391/15) < 0.99966`, using
`log (4/3) ≤ 0.2876820725` and `log 2 > 0.6931471`. -/
theorem trial_ratio :
    Real.log (4 / 3) + (19846 / 225 - 32 * Real.log 2) / (1391 / 15) < 99966 / 100000 := by
  have h1 := log_four_thirds_le
  have h2 : (6931471 : ℝ) / 10000000 < Real.log 2 := by
    have := Real.log_two_gt_d9; linarith
  have : (19846 / 225 - 32 * Real.log 2) / (1391 / 15 : ℝ) ≤
      (19846 / 225 - 32 * (6931471 / 10000000)) / (1391 / 15) := by
    apply div_le_div_of_nonneg_right _ (by norm_num)
    linarith
  have h3 : (2876820725 : ℝ) / 10 ^ 10 +
      (19846 / 225 - 32 * (6931471 / 10000000)) / (1391 / 15) < 99966 / 100000 := by
    norm_num
  linarith

/-- Room 043: the trial quotient. With `log 2 > 0.6931471803`,
`(391985612533/92207808 - (827689/180) log 2) / (248663519/166320) < 0.711550`. -/
theorem split_trial_quotient :
    (391985612533 / 92207808 - (827689 / 180) * Real.log 2) / (248663519 / 166320) <
      711550 / 1000000 := by
  have h2 : (6931471803 : ℝ) / 10 ^ 10 < Real.log 2 := by
    have := Real.log_two_gt_d9; linarith
  rw [div_lt_iff₀ (by norm_num)]
  norm_num
  linarith

/-- Room 043: the threshold ordering: the trial quotient `0.711550` is below the target
`1 + log y = 0.7115576386`, which is below the radial lower bound `0.711570`; and
`E (2 H₁₂ - 0.71157) > R` with `E > 9223`, `R < 43395`, `H₁₂ = 86021/27720`. -/
theorem split_threshold :
    (711550 : ℚ) / 1000000 < 7115576386 / 10 ^ 10 ∧ (7115576386 : ℚ) / 10 ^ 10 < 711570 / 1000000 ∧
      (∑ k ∈ Finset.Icc (1 : ℕ) 12, (1 : ℚ) / k) = 86021 / 27720 ∧
      (43395 : ℚ) < 9223 * (2 * (86021 / 27720) - 71157 / 100000) := by
  refine ⟨by norm_num, by norm_num, ?_, by norm_num⟩
  norm_num [Finset.sum_Icc_succ_top]

/-- Room 045: the quadratic weight `w(S) = v (v - δ) / (1 - δ)`, `v = 1 - Σ_S`. On a length-two list
with shares `t, 1 - t` the second difference is `w(∅) - w({t}) - w({1-t}) + w(all) =
2 t (1 - t) / (1 - δ)`, using `w(all) = 0`. -/
theorem quadratic_length_two (t δ : ℝ) (hδ : δ ≠ 1) :
    (1 * (1 - δ) / (1 - δ)) - ((1 - t) * (1 - t - δ) / (1 - δ)) - (t * (t - δ) / (1 - δ)) + 0 =
      2 * t * (1 - t) / (1 - δ) := by
  have : (1 - δ) ≠ 0 := sub_ne_zero.mpr (Ne.symm hδ)
  field_simp
  ring

/-- Room 045: on a length-three list with shares `a, b, c` (`a + b + c = 1`), the mixed difference
of the quadratic `v (v - δ)` vanishes: `w(∅) - Σ w(single) + Σ w(pair) - w(all) = 0`. -/
theorem quadratic_length_three (a b c δ : ℝ) (h : a + b + c = 1) :
    let w : ℝ → ℝ := fun v => v * (v - δ)
    w 1 - (w (1 - a) + w (1 - b) + w (1 - c)) +
        (w (1 - a - b) + w (1 - a - c) + w (1 - b - c)) - w 0 = 0 := by
  intro w
  simp only [w]
  have hc : c = 1 - a - b := by linarith
  subst hc
  ring

/-- Room 045: `P = (2/(1-δ)) (1/2 - δ) = (1-2δ)/(1-δ)`, `2 (1 - P) + 2 P (1 - P) = 2 (1 - P²)`, and
at `δ = 1/10`: `P = 8/9`, the weight at `t = δ` is `1/5`, giving `1/25`. -/
theorem weighted_identity (δ P : ℝ) (hδ : δ ≠ 1) (hP : P = (1 - 2 * δ) / (1 - δ)) :
    2 / (1 - δ) * (1 / 2 - δ) = P ∧ 2 * (1 - P) + 2 * P * (1 - P) = 2 * (1 - P ^ 2) := by
  have : (1 - δ) ≠ 0 := sub_ne_zero.mpr (Ne.symm hδ)
  constructor
  · rw [hP]; field_simp
  · ring

theorem weighted_tenth :
    (1 - 2 * (1 / 10 : ℚ)) / (1 - 1 / 10) = 8 / 9 ∧ 2 * (1 / 10 : ℚ) * (1 - 1 / 10) / (1 - 1 / 10) = 1 / 5 ∧
      (1 / 5 : ℚ) ^ 2 = 1 / 25 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- Room 045: the four-band mixture. `b_i = 20 i / (9 (i+1)²)`, `1 + Σ_{i=6}^{9} (b₅ - b_i) =
3714769/2857680`, `b₅ / (1 + S) = 882000/3714769`, and its square lies in `(0.05637, 0.05638)`. -/
theorem band_mixture :
    (1 : ℚ) + ∑ i ∈ Finset.Icc (6 : ℕ) 9, (20 * 5 / (9 * 6 ^ 2) - 20 * (i : ℚ) / (9 * ((i : ℚ) + 1) ^ 2)) =
        3714769 / 2857680 ∧
      (20 * 5 / (9 * 6 ^ 2) : ℚ) / (3714769 / 2857680) = 882000 / 3714769 ∧
      (5637 : ℚ) / 100000 < (882000 / 3714769) ^ 2 ∧ ((882000 : ℚ) / 3714769) ^ 2 < 5638 / 100000 := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · norm_num [Finset.sum_Icc_succ_top]
  · norm_num
  · norm_num
  · norm_num

/-- Room 046, the label-moving field for `d = 1, 2, 3` (that is, `d + 1 = 2, 3, 4` tags): with
`V_i = 1 / ∏_{j ≠ i} (u_i - u_j)`, the sums `∑ V_i u_i^k` vanish for `k ≤ d - 1`, so
`∑ V_i p'(u_i) = 0` for `p(u) = (u, ..., u^d)`. -/
theorem moving_field_two (a b : ℝ) (hab : a ≠ b) :
    1 / (a - b) + 1 / (b - a) = 0 := by
  have : a - b ≠ 0 := sub_ne_zero.mpr hab
  have h2 : b - a ≠ 0 := sub_ne_zero.mpr (Ne.symm hab)
  field_simp
  ring

theorem moving_field_three (a b c : ℝ) (hab : a ≠ b) (hac : a ≠ c) (hbc : b ≠ c) :
    (1 / ((a - b) * (a - c)) + 1 / ((b - a) * (b - c)) + 1 / ((c - a) * (c - b)) = 0) ∧
      (a / ((a - b) * (a - c)) + b / ((b - a) * (b - c)) + c / ((c - a) * (c - b)) = 0) := by
  have h1 : a - b ≠ 0 := sub_ne_zero.mpr hab
  have h2 : a - c ≠ 0 := sub_ne_zero.mpr hac
  have h3 : b - c ≠ 0 := sub_ne_zero.mpr hbc
  have h4 : b - a ≠ 0 := sub_ne_zero.mpr (Ne.symm hab)
  have h5 : c - a ≠ 0 := sub_ne_zero.mpr (Ne.symm hac)
  have h6 : c - b ≠ 0 := sub_ne_zero.mpr (Ne.symm hbc)
  constructor <;> (field_simp; ring)

theorem moving_field_four (a b c e : ℝ) (hab : a ≠ b) (hac : a ≠ c) (hae : a ≠ e) (hbc : b ≠ c)
    (hbe : b ≠ e) (hce : c ≠ e) :
    a ^ 2 / ((a - b) * (a - c) * (a - e)) + b ^ 2 / ((b - a) * (b - c) * (b - e)) +
        c ^ 2 / ((c - a) * (c - b) * (c - e)) + e ^ 2 / ((e - a) * (e - b) * (e - c)) = 0 := by
  have h1 : a - b ≠ 0 := sub_ne_zero.mpr hab
  have h2 : a - c ≠ 0 := sub_ne_zero.mpr hac
  have h3 : a - e ≠ 0 := sub_ne_zero.mpr hae
  have h4 : b - c ≠ 0 := sub_ne_zero.mpr hbc
  have h5 : b - e ≠ 0 := sub_ne_zero.mpr hbe
  have h6 : c - e ≠ 0 := sub_ne_zero.mpr hce
  have h7 : b - a ≠ 0 := sub_ne_zero.mpr (Ne.symm hab)
  have h8 : c - a ≠ 0 := sub_ne_zero.mpr (Ne.symm hac)
  have h9 : e - a ≠ 0 := sub_ne_zero.mpr (Ne.symm hae)
  have h10 : c - b ≠ 0 := sub_ne_zero.mpr (Ne.symm hbc)
  have h11 : e - b ≠ 0 := sub_ne_zero.mpr (Ne.symm hbe)
  have h12 : e - c ≠ 0 := sub_ne_zero.mpr (Ne.symm hce)
  field_simp
  ring

/-- Room 047: the exponent `2 - 4/π` lies in `(0.7, 0.75)`, so it is positive. -/
theorem endpoint_exponent : 7 / 10 < 2 - 4 / Real.pi ∧ 2 - 4 / Real.pi < 75 / 100 := by
  have h1 := Real.pi_gt_d2
  have h2 := Real.pi_lt_d2
  have hp : 0 < Real.pi := Real.pi_pos
  constructor
  · have : 4 / Real.pi < 13 / 10 := by
      rw [div_lt_iff₀ hp]; linarith
    linarith
  · have : 5 / 4 < 4 / Real.pi := by
      rw [lt_div_iff₀ hp]; linarith
    linarith

/-- Room 047: `(b - u_d)² L² = log² (n/d)` when `b = log n / L`, `u_d = log d / L`, `L ≠ 0`. -/
theorem kernel_identity (L ln ld : ℝ) (hL : L ≠ 0) :
    (ln / L - ld / L) ^ 2 * L ^ 2 = (ln - ld) ^ 2 := by
  field_simp

/-- Room 049: with `ε > 0`, `ρ = (1 - ε)²` and `m = d / (1 - ε)`, a point count mean `m x` with
`x < ρ` is below `d (1 - ε)`. -/
theorem sampling_mean (d ε x : ℝ) (hε : 0 < ε) (hε1 : ε < 1) (hd : 0 ≤ d) (hx : x < (1 - ε) ^ 2) :
    d / (1 - ε) * x ≤ d * (1 - ε) := by
  have h1 : 0 < 1 - ε := by linarith
  rw [div_mul_eq_mul_div, div_le_iff₀ h1]
  nlinarith

/-- Room 050: the odd Euler factor at a prime `p > 2` in the two-variable constant is
`(1 - 2/p)/(1 - 1/p)^2 = 1 - 1/(p-1)^2`, which is why `B(0,0) = 2𝔖`. -/
theorem euler_factor_twin (p : ℝ) (hp : 2 < p) :
    (1 - 2 / p) / (1 - 1 / p) ^ 2 = 1 - 1 / (p - 1) ^ 2 := by
  have h1 : p ≠ 0 := by linarith
  have h2 : p - 1 ≠ 0 := by linarith
  have h3 : (1 - 1 / p) ≠ 0 := by
    have : 1 - 1 / p = (p - 1) / p := by field_simp
    rw [this]; exact div_ne_zero h2 h1
  field_simp
  ring

/-- Room 050: the squared-kernel second difference vanishes on a prime and on a list of three
shares, and equals `1/2 - 2 (x - 1/2)^2` on a semiprime `(x, 1-x)`. -/
theorem second_difference_kernel (x y z : ℝ) (hxyz : x + y + z = 1) :
    ((1 / 2 - 0) ^ 2 - (1 / 2 - 1) ^ 2 = 0) ∧
    ((1 / 2 - 0) ^ 2 - (1 / 2 - x) ^ 2 - (1 / 2 - (1 - x)) ^ 2 + (1 / 2 - 1) ^ 2
        = 1 / 2 - 2 * (x - 1 / 2) ^ 2) ∧
    ((1 / 2 - 0) ^ 2 - (1 / 2 - x) ^ 2 - (1 / 2 - y) ^ 2 - (1 / 2 - z) ^ 2
        + (1 / 2 - (x + y)) ^ 2 + (1 / 2 - (x + z)) ^ 2 + (1 / 2 - (y + z)) ^ 2
        - (1 / 2 - 1) ^ 2 = 0) := by
  refine ⟨by norm_num, by ring, ?_⟩
  have hz : z = 1 - x - y := by linarith
  subst hz
  ring

/-- Room 052: the deficit `1 - V` of the hierarchy LP times `δ^{-3}` is not constant. From the
rounded table values it rises from about 10.5 at `δ = 1/4` to about 12.3 at `δ = 1/10`. -/
theorem deficit_cubic_drift :
    (10 : ℚ) < (1 - 8341 / 10000) * 64 ∧ (1 - 8341 / 10000 : ℚ) * 64 < 11 ∧
    (12 : ℚ) < (1 - 9877 / 10000) * 1000 ∧ (1 - 9877 / 10000 : ℚ) * 1000 < 13 := by
  norm_num

/-- Room 053: the degree budget `2 m l ≤ d` with `m = r D` and `D ≤ d / (2 l r)`. -/
theorem degree_budget (l r D d : ℕ) (hD : D * (2 * l * r) ≤ d) : 2 * (r * D) * l ≤ d := by
  calc 2 * (r * D) * l = D * (2 * l * r) := by ring
    _ ≤ d := hD

/-- Room 053: on `N ≥ l` one has `9^N ≤ 2^{-l} 18^N`, the pointwise step before the Poisson
moment `E 18^N = exp(17 H)`. -/
theorem nine_pow_tail (N l : ℕ) (h : l ≤ N) : (9 : ℝ) ^ N ≤ (1 / 2) ^ l * 18 ^ N := by
  have h2 : (2 : ℝ) ^ l ≤ 2 ^ N := pow_le_pow_right₀ (by norm_num) h
  have h18 : (18 : ℝ) ^ N = 9 ^ N * 2 ^ N := by
    rw [← mul_pow]; norm_num
  rw [h18, one_div, inv_pow]
  have hp : (0 : ℝ) < 2 ^ l := by positivity
  have h9 : (0 : ℝ) < 9 ^ N := by positivity
  rw [inv_mul_eq_div, le_div_iff₀ hp]
  nlinarith [mul_le_mul_of_nonneg_left h2 h9.le]

/-- Room 055: degree and exponent bookkeeping for the decoder polynomial
`P(z) = z^{⌊d/2⌋} ∏ (z - v)^2` with at most `⌊d/8⌋` roots. -/
theorem decoder_degree (d : ℕ) :
    d / 2 + 2 * (d / 8) ≤ d ∧ 4 * (d / 2 + 6 * (d / 8)) ≤ 5 * d := by
  omega

/-- Room 057: the smoothed divisor weight on a triple with small shares `x, y` is
`1 - Φ x - Φ y + Φ (x+y)`, negative exactly when `Φ x + Φ y > 1 + Φ (x+y)`. -/
theorem adverse_triple_test (Φx Φy Φxy : ℝ) :
    1 - Φx - Φy + Φxy < 0 ↔ 1 + Φxy < Φx + Φy := by
  constructor <;> intro h <;> linarith

/-- Room 057: with a single small prime of share `u` the weight `1 - Φ(u)` is nonnegative
whenever the survival function is at most one. -/
theorem single_prime_nonneg (Φu : ℝ) (h : Φu ≤ 1) : 0 ≤ 1 - Φu := by linarith

/-- Room 059: the adverse-sign cost `2 · 0.714²` equals `1.019592`, above the unit margin. -/
theorem adverse_cost : (2 : ℚ) * (714 / 1000) ^ 2 = 1019592 / 1000000 ∧
    (1 : ℚ) < 2 * (714 / 1000) ^ 2 := by
  norm_num

/-- Room 059: the negative triple mass `π²/12` minus the Jensen loss `0.105` exceeds `0.717`. -/
theorem triple_negative_mass : (717 : ℝ) / 1000 < Real.pi ^ 2 / 12 - 105 / 1000 := by
  have h := Real.pi_gt_d4
  nlinarith [Real.pi_pos]

/-- Room 059: if the positive mass `p = p₀ + r` is below `0.714` and `p₀ ≥ log 2`, then the
excess `r` is below `0.021`. -/
theorem excess_below (p p0 r : ℝ) (hp : p = p0 + r) (hlt : p < 714 / 1000)
    (h0 : Real.log 2 ≤ p0) : r < 21 / 1000 := by
  have := Real.log_two_gt_d9
  linarith

/-- Room 064 input: `log 3 > 1.0986`, from `log 3 = 2 log 2 - log (4/3)`. -/
theorem log_three_gt : (10986 : ℝ) / 10000 < Real.log 3 := by
  have h43 := log_four_thirds_le
  have h2 := Real.log_two_gt_d9
  have hd : Real.log (4 / 3) = Real.log 4 - Real.log 3 := Real.log_div (by norm_num) (by norm_num)
  have h4 : Real.log 4 = 2 * Real.log 2 := by
    rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.log_pow]; norm_num
  linarith

/-- Room 064: with `p = log 3`, the switch table has `p > 1`, `0.17 < 1 - 1/p²` and
`1 + 1/p < 1.911`; also `2 p² > 2.41` (room 059, quarter tag). -/
theorem switch_table :
    1 < Real.log 3 ∧ (17 : ℝ) / 100 < 1 - 1 / Real.log 3 ^ 2 ∧
    1 + 1 / Real.log 3 < 1911 / 1000 ∧ (241 : ℝ) / 100 < 2 * Real.log 3 ^ 2 := by
  have h := log_three_gt
  have hp : (0 : ℝ) < Real.log 3 := by linarith
  refine ⟨by linarith, ?_, ?_, by nlinarith⟩
  · have : 1 / Real.log 3 ^ 2 < 83 / 100 := by
      rw [div_lt_iff₀ (by positivity)]; nlinarith
    linarith
  · have : 1 / Real.log 3 < 911 / 1000 := by
      rw [div_lt_iff₀ hp]; nlinarith
    linarith

/-- Room 063: the Maynard exponent tests for the factorization `h ≤ X^.047`, `k ≤ X^.475`. -/
theorem maynard_tests :
    (47 : ℚ) / 1000 + 2 * (475 / 1000) < 1 ∧ (12 : ℚ) * (47 / 1000) + 7 * (475 / 1000) < 4 ∧
    (20 : ℚ) * (47 / 1000) + 19 * (475 / 1000) < 10 ∧
    (47 : ℚ) / 1000 + 475 / 1000 = 522 / 1000 := by
  norm_num

/-- Room 063: the Bettin–Chandee determinant exponent `(22·.522 + 17·.5)/20 = .9992`, and the
failure `22·.523 + 17·.5 = 20.006 > 20`. -/
theorem determinant_exponent :
    (22 * (522 / 1000) + 17 * (1 / 2)) / 20 = (9992 : ℚ) / 10000 ∧
    (20 : ℚ) < 22 * (523 / 1000) + 17 * (1 / 2) := by
  norm_num

/-- Room 063: the symmetric choice `U = X^.48`, `V = X^.032` gives `.992, 3.744, 9.76` and the
determinant test `39 · .512 = 19.968 < 20`. -/
theorem symmetric_tests :
    (32 : ℚ) / 1000 + 2 * (480 / 1000) = 992 / 1000 ∧
    (12 : ℚ) * (32 / 1000) + 7 * (480 / 1000) = 3744 / 1000 ∧
    (20 : ℚ) * (32 / 1000) + 19 * (480 / 1000) = 976 / 100 ∧
    39 * ((32 : ℚ) / 1000 + 480 / 1000) = 19968 / 1000 ∧ 39 * ((32 : ℚ) / 1000 + 480 / 1000) < 20 := by
  norm_num

/-- Room 061: normalization of the marked square: `w(A) = c - 4(1-r)(c/4) = r c = 1` when `c = 1/r`. -/
theorem marked_square_price (r : ℝ) (hr : r ≠ 0) :
    1 / r - 4 * (1 - r) * ((1 / r) / 4) = 1 := by
  field_simp
  ring

/-- Room 067 input: `log (13/12) < 0.0801`, via the exponential series with 5 terms. -/
theorem log_thirteen_twelfths_lt : Real.log (13 / 12) < 801 / 10000 := by
  have hx : (0 : ℝ) ≤ 801 / 10000 := by norm_num
  have h := Real.sum_le_exp_of_nonneg hx 5
  have h2 : (13 / 12 : ℝ) < Real.exp (801 / 10000) := by
    refine lt_of_lt_of_le ?_ h
    simp [Finset.sum_range_succ, Nat.factorial]
    norm_num
  exact (Real.log_lt_iff_lt_exp (by norm_num)).mpr h2

/-- Room 067: at `u = .01, v = .48` the double reading drops by `(1 - log(13/12)/log 3)^2 > .859`. -/
theorem swap_drop : (859 : ℝ) / 1000 < (1 - Real.log (13 / 12) / Real.log 3) ^ 2 := by
  have h1 := log_thirteen_twelfths_lt
  have h3 := log_three_gt
  have hp : (0 : ℝ) < Real.log 3 := by linarith
  have hq : Real.log (13 / 12) / Real.log 3 < 731 / 10000 := by
    rw [div_lt_iff₀ hp]; nlinarith
  nlinarith

/-- Room 067: the three readings of an equal triple give `0 + (-1) - 1 = -2`. -/
theorem equal_triple_reading : (0 : ℤ) + (-1) - 1 = -2 := by norm_num

/-- Room 068: the surviving weighted semiprime mass `Q = 1 - (1 - 2 r²)²` at `r = .477`. -/
theorem switch_survival :
    (703038 : ℚ) / 1000000 < 1 - (1 - 2 * (477 / 1000) ^ 2) ^ 2 ∧
    1 - (1 - 2 * (477 / 1000) ^ 2) ^ 2 < (703039 : ℚ) / 1000000 := by
  norm_num

/-- Room 065: the bracket widths `2 (1 - V²)` from the rounded `V²` entries of room 052. -/
theorem bracket_widths :
    (6 : ℚ) / 10 < 2 * (1 - 6957 / 10000) ∧ 2 * (1 - 6957 / 10000) < (61 : ℚ) / 100 ∧
    (32 : ℚ) / 100 < 2 * (1 - 8388 / 10000) ∧ 2 * (1 - 8388 / 10000) < (33 : ℚ) / 100 ∧
    (9 : ℚ) / 100 < 2 * (1 - 9533 / 10000) ∧ 2 * (1 - 9533 / 10000) < (10 : ℚ) / 100 ∧
    (48 : ℚ) / 1000 < 2 * (1 - 9755 / 10000) ∧ 2 * (1 - 9755 / 10000) < (5 : ℚ) / 100 := by
  norm_num

/-- Room 069: the odds ratio from the 10^7–10^8 counts is in `(.979, .9793)`, giving
`-.0053 < c < -.0052` for `((1+c)/(1-c))² = ` that ratio. -/
theorem odds_ratio :
    (979 : ℚ) / 1000 < (7624 / 10000) / ((8823 / 10000) * (8824 / 10000)) ∧
    (7624 / 10000) / ((8823 / 10000) * (8824 / 10000)) < (9793 : ℚ) / 10000 ∧
    ((9895 : ℚ) / 10000) ^ 2 < (7624 / 10000) / ((8823 / 10000) * (8824 / 10000)) ∧
    (7624 / 10000) / ((8823 / 10000) * (8824 / 10000)) < ((9896 : ℚ) / 10000) ^ 2 ∧
    (-53 : ℚ) / 10000 < (9895 / 10000 - 1) / (9895 / 10000 + 1) ∧
    (9896 / 10000 - 1) / ((9896 : ℚ) / 10000 + 1) < -52 / 10000 := by
  norm_num

/-- Room 072: the two-term switch keeps `Q = 2 - 2 (1 - r²)²` at `r = .477`, which is `0.80657710...`,
and the first packing step has `a = 1/2 - r = .023`. -/
theorem two_term_survival :
    (806577 : ℚ) / 1000000 < 2 - 2 * (1 - (477 / 1000) ^ 2) ^ 2 ∧
    2 - 2 * (1 - (477 / 1000) ^ 2) ^ 2 < (806578 : ℚ) / 1000000 ∧
    (1 : ℚ) / 2 - 477 / 1000 = 23 / 1000 := by
  norm_num

end Conf2Round33Island1
