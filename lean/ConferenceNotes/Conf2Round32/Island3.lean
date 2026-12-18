import Mathlib

namespace Conf2Round32Island3Quorum

/-- One step of the product floor: if `P ≥ a^k + a^(k-1) S` with `S, y ≥ 0`, then
`P (a+y) ≥ a^(k+1) + a^k (S+y)`. -/
theorem product_floor_step (a P S y : ℝ) (k : ℕ) (ha : 0 ≤ a) (hS : 0 ≤ S) (hy : 0 ≤ y)
    (h : a ^ (k + 1) + a ^ k * S ≤ P) :
    a ^ (k + 2) + a ^ (k + 1) * (S + y) ≤ P * (a + y) := by
  have h1 : (a ^ (k + 1) + a ^ k * S) * (a + y) ≤ P * (a + y) :=
    mul_le_mul_of_nonneg_right h (by linarith)
  have h2 : 0 ≤ a ^ k * S * y := by positivity
  nlinarith [h1, h2, pow_succ a (k + 1), pow_succ a k]

/-- Six-factor product floor on the shifted simplex `x_i = 1/8 + y_i`, `y_i ≥ 0`, `Σ y_i = 1/4`:
`∏ (1/8 + y_i) ≥ 3/262144`. -/
theorem six_factor_product_floor (y₁ y₂ y₃ y₄ y₅ y₆ : ℝ)
    (h1 : 0 ≤ y₁) (h2 : 0 ≤ y₂) (h3 : 0 ≤ y₃) (h4 : 0 ≤ y₄) (h5 : 0 ≤ y₅) (h6 : 0 ≤ y₆)
    (hs : y₁ + y₂ + y₃ + y₄ + y₅ + y₆ = 1 / 4) :
    (3 : ℝ) / 262144 ≤ (1/8 + y₁) * (1/8 + y₂) * (1/8 + y₃) * (1/8 + y₄) * (1/8 + y₅) * (1/8 + y₆) := by
  have a0 : (0 : ℝ) ≤ 1 / 8 := by norm_num
  have s1 : ((1:ℝ)/8) ^ (0+1) + (1/8) ^ 0 * y₁ ≤ 1/8 + y₁ := by norm_num
  have s2 := product_floor_step (1/8) _ _ y₂ 0 a0 h1 h2 s1
  have s3 := product_floor_step (1/8) _ _ y₃ 1 a0 (by linarith) h3 s2
  have s4 := product_floor_step (1/8) _ _ y₄ 2 a0 (by linarith) h4 s3
  have s5 := product_floor_step (1/8) _ _ y₅ 3 a0 (by linarith) h5 s4
  have s6 := product_floor_step (1/8) _ _ y₆ 4 a0 (by linarith) h6 s5
  have : ((1:ℝ)/8) ^ (4 + 2) + (1/8) ^ (4 + 1) * (y₁ + y₂ + y₃ + y₄ + y₅ + y₆) = 3 / 262144 := by
    rw [hs]; norm_num
  linarith

/-- Exact rational values behind the floor: `(1/8)^6 + (1/8)^5 (1/4) = 3/262144`, and
the stated constant. -/
theorem six_factor_floor_value :
    ((1:ℚ)/8) ^ 6 + (1/8) ^ 5 * (1/4) = 3 / 262144 := by norm_num

/-- Rime's `U^(4)`, `U^(6)`, `U^(8)` budgets and Ball thresholds as exact rationals. -/
theorem u_hierarchy_scalar_gates :
    (4 : ℚ) - 4 * (71/100) - 2 * (3/10) = 14/25 ∧
    (6 : ℚ) - 6 * (3/5) - 4 * (25/48) = 19/60 ∧
    (8 : ℚ) - 8 * (1/2) - 6 * (21/32) = 1/16 ∧
    (1/2 : ℚ) < (71/100) ^ 2 ∧ (1/3 : ℚ) < (3/5) ^ 2 ∧ (1/2 : ℚ) ^ 2 = 2/8 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- `k = 2` sum-of-squares certificates for `U^(4)`, `U^(6)`, `U^(8)` with `u ≥ 0`. -/
theorem u_q2_sos (u : ℝ) (hu : 0 ≤ u) :
    (-1 - u + 29 * u ^ 2 - 71 * u ^ 3 = -(1 - 2 * u) ^ 2 - u * (71 * u ^ 2 - 33 * u + 5)) ∧
    (-1 - u + 29 * u ^ 2 - 71 * u ^ 3 < 0) ∧
    (-29 * (1 + u + u ^ 2 + u ^ 3) + 96 * u ^ 4 - 144 * u ^ 5 < 0) ∧
    (-5 * (1 + u + u ^ 2 + u ^ 3 + u ^ 4 + u ^ 5) + 16 * u ^ 6 - 16 * u ^ 7 < 0) := by
  have hq1 : 0 < 71 * u ^ 2 - 33 * u + 5 := by nlinarith [sq_nonneg (u - 33/142)]
  have hq2 : 0 < 144 * u ^ 2 - 96 * u + 29 := by nlinarith [sq_nonneg (u - 1/3)]
  have hq3 : 0 < 16 * u ^ 2 - 16 * u + 5 := by nlinarith [sq_nonneg (u - 1/2)]
  have u3 : 0 ≤ u ^ 3 := by positivity
  have u5 : 0 ≤ u ^ 5 := by positivity
  refine ⟨by ring, ?_, ?_, ?_⟩
  · nlinarith [sq_nonneg (1 - 2 * u), mul_nonneg hu hq1.le, sq_nonneg u, u3]
  · nlinarith [mul_nonneg u3 hq2.le, sq_nonneg u, sq_nonneg (u ^ 2), sq_nonneg u]
  · nlinarith [mul_nonneg u5 hq3.le, sq_nonneg u, pow_nonneg hu 3, pow_nonneg hu 4]

/-- `U^(6)` at `k = 4`: the `U₁`-conditioning bound and the single negative square. -/
theorem u6_k4_rational_square (t r : ℝ) (ht1 : 1/2 ≤ t) (ht2 : t ≤ 1) :
    t / 3 + 1 / (6 * t) ≤ 1 / 2 ∧
    480 * r - 960 * (3/5) * r ^ 2 - 192 * (25/48) = -576 * (r - 5/12) ^ 2 := by
  constructor
  · have ht : 0 < t := by linarith
    rw [div_add_div _ _ (by norm_num) (by positivity), div_le_div_iff₀ (by positivity) (by norm_num)]
    nlinarith [mul_nonneg (sub_nonneg.2 ht1) (sub_nonneg.2 ht2)]
  · ring

/-- `U^(8)` at `k = 4`: the exact `8/9` cancellation of the common quartic factor. -/
theorem u8_k4_exact_eight_ninths :
    (6720 : ℚ) ^ 2 * (1/45) = 1003520 ∧
    (4 : ℚ) * (1/2) * 896 * 960 * (21/32) = 1128960 ∧
    (1003520 : ℚ) / 1128960 = 8/9 ∧ (1003520 : ℚ) < 1128960 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> norm_num

/-- `U^(8)` at `k = 6`: Heron-type identity for the Khintchine defect `D(a,b,c)`. -/
theorem u8_k6_khintchine_D_identity (a b c : ℝ) :
    48 * a * b * c - ((a + b + c) ^ 4 - (a + b - c) ^ 4 - (a - b + c) ^ 4 - (-a + b + c) ^ 4)
      - 4 * (2 * (a * b + a * c + b * c) - (a ^ 2 + b ^ 2 + c ^ 2)) * (1 - a ^ 2 - b ^ 2 - c ^ 2)
    = (2 * (a + b + c) ^ 2 - 4) * (2 * (a * b + a * c + b * c) - (a ^ 2 + b ^ 2 + c ^ 2))
      + (48 - 32 * (a + b + c)) * a * b * c := by
  ring

/-- Schur's inequality in the form `9abc ≥ (a+b+c)(2(ab+ac+bc) - (a²+b²+c²))`. -/
theorem schur_p_form (a b c : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) :
    (a + b + c) * (2 * (a * b + a * c + b * c) - (a ^ 2 + b ^ 2 + c ^ 2)) ≤ 9 * (a * b * c) := by
  rcases le_total a b with h1 | h1 <;> rcases le_total b c with h2 | h2 <;>
    rcases le_total a c with h3 | h3 <;>
    nlinarith [mul_nonneg ha hb, mul_nonneg hb hc, mul_nonneg ha hc,
      mul_nonneg (sub_nonneg.2 h1) (sub_nonneg.2 h2), mul_nonneg (sub_nonneg.2 h1) (sub_nonneg.2 h3),
      mul_nonneg (sub_nonneg.2 h2) (sub_nonneg.2 h3), sq_nonneg (a - b), sq_nonneg (b - c),
      sq_nonneg (a - c), mul_nonneg ha (sq_nonneg (b - c)), mul_nonneg hb (sq_nonneg (a - c)),
      mul_nonneg hc (sq_nonneg (a - b))]

/-- Subcase 2a: for `s ∈ [9/8, 3/2]` the defect `D ≥ (p/9)(-14 s² + 48 s - 36) > 0`. -/
theorem u8_k6_subcase_2a (s p e : ℝ) (hp : 0 < p) (hs1 : 9/8 ≤ s) (hs2 : s ≤ 3/2)
    (hschur : s * p ≤ 9 * e) :
    0 < -14 * s ^ 2 + 48 * s - 36 ∧
    (p / 9) * (-14 * s ^ 2 + 48 * s - 36) ≤ (2 * s ^ 2 - 4) * p + (48 - 32 * s) * e := by
  have hpos : 0 < -14 * s ^ 2 + 48 * s - 36 := by nlinarith
  refine ⟨hpos, ?_⟩
  have h48 : 0 ≤ 48 - 32 * s := by linarith
  nlinarith [mul_le_mul_of_nonneg_left hschur h48]

/-- Subcase 2b endpoint gates: `2c² - (5/4)c + 9/64 ≤ -7/576` on `[1/6, 3/8]`. -/
theorem u8_k6_subcase_2b_quadratic (c : ℝ) (h1 : 1/6 ≤ c) (h2 : c ≤ 3/8) :
    2 * c ^ 2 - (5/4) * c + 9/64 ≤ -7/576 := by
  nlinarith [mul_nonneg (sub_nonneg.2 h1) (sub_nonneg.2 h2)]

/-- Scalar gates for `W^(7)` from Round 31 target 037: budget, Ball, AM-GM identity,
Selberg gap and the `8,871.06` floor. -/
theorem w7_scalar_seal :
    (6 : ℚ) - 6 * (27/50) - 4 * (35/54) = 113/675 ∧ (2/7 : ℚ) < (27/50) ^ 2 ∧
    (11520 : ℚ) ^ 2 * (49/180) = 36126720 ∧
    (4 : ℚ) * (13440 * (27/50)) * (1920 * (35/54)) = 36126720 ∧
    (113/675 : ℚ) / (59/3125000) = 14125000/1593 ∧ (88669/10 : ℚ) < 14125000/1593 ∧
    (1673/10000 : ℚ) < 113/675 - 4 * (59/3125000) ∧
    (4 * (59/3125000) : ℚ) / 12 < 7/1000000 ∧ (443553/50 : ℚ) = 8871.06 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- `W^(7)` at `k = 5`: `E ≥ 0`, `E² ≤ (49/180) r²` imply `11520 E ≤ 13440 b₇ r² + 1920 b₅`. -/
theorem w7_u1_negative_square (E r : ℝ) (hE : 0 ≤ E) (h : E ^ 2 ≤ (49/180) * r ^ 2) :
    11520 * E - 13440 * (27/50) * r ^ 2 - 1920 * (35/54) ≤ 0 := by
  by_contra hc
  push_neg at hc
  have hA : 0 ≤ 13440 * (27/50) * r ^ 2 + 1920 * (35/54) := by positivity
  nlinarith [sq_nonneg (13440 * (27/50) * r ^ 2 - 1920 * (35/54))]

/-- `W^(7)` `U₁`-conditioning scalar: `(5t²-1)(4t²-5) ≤ 0` for `t ∈ [1/2, 1]`. -/
theorem w7_u1_t_gate (t : ℝ) (h1 : 1/2 ≤ t) (h2 : t ≤ 1) :
    (5 * t ^ 2 - 1) * (4 * t ^ 2 - 5) ≤ 0 := by
  have a : 0 ≤ 5 * t ^ 2 - 1 := by nlinarith
  have b : 4 * t ^ 2 - 5 ≤ 0 := by nlinarith
  exact mul_nonpos_of_nonneg_of_nonpos a b

/-- Core lemma behind the global cap `T_6 ≤ 2`: three pair-positive parts are dominated by the triple part. -/
theorem t6_triple_pair_ineq (a b c : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (ha2 : a ≤ 1/2) (hb2 : b ≤ 1/2) (hc2 : c ≤ 1/2) (habc : a + b + c ≤ 1) :
    max 0 (2 * (a + b) - 1) + max 0 (2 * (a + c) - 1) + max 0 (2 * (b + c) - 1)
      ≤ max 0 (2 * (a + b + c) - 1) := by
  simp only [max_def]
  split_ifs <;> linarith

/-- The global cap step `2 + 2P - T ≤ 2` and the rough lower bound `2 - 10(1-6ν) = 60ν - 8`. -/
theorem t6_global_cap_and_rough_lower (P T ν : ℝ) (hP : 0 ≤ P) (hPT : 4 * P ≤ T) :
    2 + 2 * P - T ≤ 2 ∧ 2 - 10 * (1 - 6 * ν) = 60 * ν - 8 ∧ (0 : ℚ) < 60 * (1/7) - 8 := by
  refine ⟨by linarith, by ring, by norm_num⟩

/-- `T_8` bracket on the rough `1/10` simplex: `-5 ≤ -5 + S ≤ 2` when `0 ≤ S ≤ 35/5`. -/
theorem t8_rough10_bracket (S : ℝ) (h0 : 0 ≤ S) (h1 : S ≤ 35 * (1/5)) :
    -5 ≤ -5 + S ∧ -5 + S ≤ 2 := by
  constructor <;> linarith

/-- Normalised simplex measure upper bound `μ_ub(k, ν)`. -/
def muUB (k : ℕ) (ν : ℚ) : ℚ :=
  ((1 - k * ν) ^ (k - 1) / ((k - 1).factorial : ℚ)) /
    ((k.factorial : ℚ) * ν ^ (k - 1) * (1 - (k - 1) * ν))

/-- The six exact `μ_ub` rationals for the sub-`1/6` phase diagram. -/
theorem simplex_mu_volume_normalizations :
    muUB 6 (1/7) = 7/172800 ∧ muUB 6 (1/8) = 2/2025 ∧ muUB 6 (1/9) = 81/12800 ∧
    muUB 6 (1/10) = 16/675 ∧ muUB 8 (1/9) = 1/45158400 ∧ muUB 8 (1/10) = 1/476280 ∧
    (2 / 2025 : ℚ) = 1 / (2025 / 2) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;>
    simp [muUB, Nat.factorial] <;> norm_num

/-- Widder `E₁⁺` convexity multipliers all lie below `4`. -/
theorem widder_e1_convexity_multipliers :
    6 * (5/6 : ℚ) ^ 4 = 625/216 ∧ 6 * (5/6 : ℚ) ^ 6 = 15625/7776 ∧
    6 * (5/6 : ℚ) ^ 8 = 390625/279936 ∧
    6 * (5/6 : ℚ) ^ 4 < 4 ∧ 6 * (5/6 : ℚ) ^ 6 < 4 ∧ 6 * (5/6 : ℚ) ^ 8 < 4 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Rational rollups `1 + base/pos` and `base - 3 pos` for the sub-`1/6` phase table. -/
theorem sub16_phase_rollup_gates :
    -- ν = 1/7
    (6706 : ℚ) < 1 + (108652058383/200000000000) / (81018519/10^12) ∧
    (543/1000 : ℚ) < 108652058383/200000000000 - 3 * (81018519/10^12) ∧
    (6537 : ℚ) < 1 + (529553229799/10^12) / (81018519/10^12) ∧
    (529/1000 : ℚ) < 529553229799/10^12 - 3 * (81018519/10^12) ∧
    -- ν = 1/8
    (238 : ℚ) < 1 + (468864856581/10^12) / (987654321/500000000000) ∧
    (462/1000 : ℚ) < 468864856581/10^12 - 3 * (987654321/500000000000) ∧
    (230 : ℚ) < 1 + (18117349221/40000000000) / (987654321/500000000000) ∧
    (447/1000 : ℚ) < 18117349221/40000000000 - 3 * (987654321/500000000000) ∧
    -- ν = 1/9
    (32 : ℚ) < 1 + (199763699969/500000000000) / (12656294289/10^12) ∧
    (361/1000 : ℚ) < 199763699969/500000000000 - 3 * (12656294289/10^12) ∧
    (31 : ℚ) < 1 + (76324474709/200000000000) / (12656294289/10^12) ∧
    (343/1000 : ℚ) < 76324474709/200000000000 - 3 * (12656294289/10^12) ∧
    -- ν = 1/10
    (751/100 : ℚ) < 1 + (308883383077/10^12) / (23705803309/500000000000) ∧
    (166/1000 : ℚ) < 308883383077/10^12 - 3 * (23705803309/500000000000) ∧
    (709/100 : ℚ) < 1 + (72300973179/250000000000) / (23705803309/500000000000) ∧
    (146/1000 : ℚ) < 72300973179/250000000000 - 3 * (23705803309/500000000000) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- `P_15` normalisation: `E_odd = 1` and `P_15(0) = 104/125`. -/
theorem p15_norm_and_value :
    (1/1000 : ℚ) * (3 * 6969 + 5 * (-30696) + 7 * 77974 + 9 * (-117062) + 11 * 102706
      + 13 * (-48716) + 15 * 9657) = 1 ∧
    (1/1000 : ℚ) * (6969 + (-30696) + 77974 + (-117062) + 102706 + (-48716) + 9657) = 104/125 := by
  constructor <;> norm_num

/-- Degree-6 Bernstein form of `P_15 / (1-2s)^3` in `t = (1-2s)^2`. -/
theorem p15_bernstein_identity (t : ℝ) :
    (1/1000 : ℝ) * (6969 + (-30696) * t + 77974 * t ^ 2 + (-117062) * t ^ 3 + 102706 * t ^ 4
      + (-48716) * t ^ 5 + 9657 * t ^ 6)
    = 6969/1000 * (1 - t) ^ 6 + 1853/1000 * (6 * t * (1 - t) ^ 5)
      + 29029/15000 * (15 * t ^ 2 * (1 - t) ^ 4) + 13627/10000 * (20 * t ^ 3 * (1 - t) ^ 3)
      + 16939/15000 * (15 * t ^ 4 * (1 - t) ^ 2) + 287/300 * (6 * t ^ 5 * (1 - t))
      + 104/125 * t ^ 6 := by
  ring

/-- Positivity of `P_15`: `P_15(s) ≥ (104/125)(1-2s)^3` for `u = 1 - 2s ∈ [0,1]`. -/
theorem p15_lower_bound (u : ℝ) (hu0 : 0 ≤ u) (hu1 : u ≤ 1) :
    104/125 * u ^ 3 ≤ (1/1000 : ℝ) * (6969 * u ^ 3 + (-30696) * u ^ 5 + 77974 * u ^ 7
      + (-117062) * u ^ 9 + 102706 * u ^ 11 + (-48716) * u ^ 13 + 9657 * u ^ 15) := by
  have ht0 : 0 ≤ u ^ 2 := by positivity
  have ht1 : u ^ 2 ≤ 1 := by nlinarith
  have key := p15_bernstein_identity (u ^ 2)
  generalize hv : 1 - u ^ 2 = v at key
  have hv0 : 0 ≤ v := by rw [← hv]; linarith
  have hb : 104/125 ≤ (1/1000 : ℝ) * (6969 + (-30696) * (u ^ 2) + 77974 * (u ^ 2) ^ 2
      + (-117062) * (u ^ 2) ^ 3 + 102706 * (u ^ 2) ^ 4 + (-48716) * (u ^ 2) ^ 5
      + 9657 * (u ^ 2) ^ 6) := by
    rw [key]
    have hsum : (1 - u ^ 2) ^ 0 = 1 := by norm_num
    have e : (1:ℝ) = (u ^ 2 + v) ^ 6 := by rw [← hv]; ring
    set t := u ^ 2 with ht
    have : 104/125 * (t + v) ^ 6 = 104/125 * t ^ 6 + 104/125 * (6 * t ^ 5 * v) + 104/125 * (15 * t ^ 4 * v ^ 2)
        + 104/125 * (20 * t ^ 3 * v ^ 3) + 104/125 * (15 * t ^ 2 * v ^ 4) + 104/125 * (6 * t * v ^ 5)
        + 104/125 * v ^ 6 := by ring
    have h1 : 0 ≤ t ^ 5 * v := by positivity
    have h2 : 0 ≤ t ^ 4 * v ^ 2 := by positivity
    have h3 : 0 ≤ t ^ 3 * v ^ 3 := by positivity
    have h4 : 0 ≤ t ^ 2 * v ^ 4 := by positivity
    have h5 : 0 ≤ t * v ^ 5 := by positivity
    have h6 : 0 ≤ v ^ 6 := by positivity
    rw [← e] at this
    nlinarith [this, h1, h2, h3, h4, h5, h6]
  have hu3 : 0 ≤ u ^ 3 := by positivity
  have := mul_le_mul_of_nonneg_left hb hu3
  nlinarith [this]

/-- Sum rule and rollup for the `P_15` zero-tail certificate. -/
theorem p15_sum_rule_and_rollup :
    (104/125 + 621017083/2364862500 - 7132198/58471875 + 163601/5315625 - 183409/49612500
      + 1574/5315625 - 431/116943750 + 1073/591215625 : ℚ) = 1 ∧
    (27838691/100000000 + 20933301/100000000 : ℚ) = 6096499/12500000 ∧
    (11935343/100000000 + 1589261/20000000 + 232451/25000000 + 117231/100000000
      + 1109/25000000 + 91/50000000 : ℚ) = 20933301/100000000 ∧
    (205/100 : ℚ) < 12500000/6096499 ∧
    (1 - 2 * (6096499/12500000)) / (104/125) = (153501/5200000 : ℚ) ∧
    (29/1000 : ℚ) < 153501/5200000 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Local squarefree factor `(q-1)^2/(q^2-q-1) < 1` for `q ≥ 3`, with exact rational values. -/
theorem local_sqf_factor_lt_one (q : ℝ) (hq : 3 ≤ q) :
    (q - 1) ^ 2 < q ^ 2 - q - 1 ∧ 0 < q ^ 2 - q - 1 ∧
    (q - 1) ^ 2 / (q ^ 2 - q - 1) = 1 - (q - 2) / (q ^ 2 - q - 1) := by
  have hpos : 0 < q ^ 2 - q - 1 := by nlinarith
  refine ⟨by nlinarith, hpos, ?_⟩
  have hne := hpos.ne'
  rw [eq_sub_iff_add_eq, ← add_div, div_eq_one_iff_eq hne]
  ring

/-- Exact values of the local factor at `q = 3, 5, 7, 11, 13`. -/
theorem local_sqf_factor_values :
    ((3:ℚ) - 1) ^ 2 / (3 ^ 2 - 3 - 1) = 4/5 ∧ ((5:ℚ) - 1) ^ 2 / (5 ^ 2 - 5 - 1) = 16/19 ∧
    ((7:ℚ) - 1) ^ 2 / (7 ^ 2 - 7 - 1) = 36/41 ∧ ((11:ℚ) - 1) ^ 2 / (11 ^ 2 - 11 - 1) = 100/109 ∧
    ((13:ℚ) - 1) ^ 2 / (13 ^ 2 - 13 - 1) = 144/155 := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- The shifted-prime squarefree Euler product over `3 ≤ q ≤ 67` is below `3/4`. -/
theorem shifted_prime_sqf_euler_lt_three_quarters :
    ([3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67].map
        (fun q : ℚ => 1 - 1 / (q * (q - 1)))).prod
      = 1030477780188359044222110907855355879 / 1374002897853948851412006628101193728 ∧
    (1030477780188359044222110907855355879 / 1374002897853948851412006628101193728 : ℚ) < 3/4 := by
  constructor
  · simp only [List.map, List.prod_cons, List.prod_nil]
    norm_num
  · norm_num

/-- Near-half obstruction integral `J(m₂, η) = (1-2η)^(m₂+1) / (2(m₂+1))`. -/
def nearHalfJ (m2 : ℕ) (η : ℚ) : ℚ := (1 - 2 * η) ^ (m2 + 1) / (2 * (m2 + 1))

/-- Exact values of `J` at `η = 3/8` and `η = 1/4`. -/
theorem near_half_obstruction_integrals :
    nearHalfJ 2 (3/8) = 1/384 ∧ nearHalfJ 4 (3/8) = 1/10240 ∧ nearHalfJ 6 (3/8) = 1/229376 ∧
    0 < nearHalfJ 2 (3/8) ∧ 0 < nearHalfJ 4 (3/8) ∧ 0 < nearHalfJ 6 (3/8) ∧
    nearHalfJ 2 (1/4) = 1/48 ∧ nearHalfJ 4 (1/4) = 1/320 ∧ nearHalfJ 6 (1/4) = 1/1792 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num [nearHalfJ]

/-- Global `Δ₄` identity, case `x₂ + x₃ < 1/2`: the signed sum is `-2(1-2x₁)`, below `4x₄`. -/
theorem t4_exact_min_case_one (x₁ x₂ x₃ x₄ : ℝ) (hs : x₁ + x₂ + x₃ + x₄ = 1)
    (h : x₂ + x₃ < 1/2) :
    1 - (1 - 2 * x₁) - (1 - 2 * x₂) - (1 - 2 * x₃) - (1 - 2 * x₄) + (1 - 2 * (x₃ + x₄))
      + (1 - 2 * (x₂ + x₄)) + (1 - 2 * (x₂ + x₃)) = -2 * (1 - 2 * x₁) ∧
    2 * (1 - 2 * x₁) < 4 * x₄ := by
  constructor
  · have : x₄ = 1 - x₁ - x₂ - x₃ := by linarith
    subst this; ring
  · linarith

/-- Global `Δ₄` identity, case `x₁ + x₄ ≤ 1/2`: the signed sum is `-4x₄`, with `4x₄ ≤ 2(1-2x₁)`. -/
theorem t4_exact_min_case_two (x₁ x₂ x₃ x₄ : ℝ) (hs : x₁ + x₂ + x₃ + x₄ = 1)
    (h : x₁ + x₄ ≤ 1/2) :
    1 - (1 - 2 * x₁) - (1 - 2 * x₂) - (1 - 2 * x₃) - (1 - 2 * x₄) + (1 - 2 * (x₃ + x₄))
      + (1 - 2 * (x₂ + x₄)) + (1 - 2 * (x₁ + x₄)) = -4 * x₄ ∧
    4 * x₄ ≤ 2 * (1 - 2 * x₁) := by
  constructor
  · have : x₃ = 1 - x₁ - x₂ - x₄ := by linarith
    subst this; ring
  · linarith

/-- Ink's rectangle gate: the alternating sum of cubes over the signs of `e, u, h` is `48 e u h`. -/
theorem ink_signed_cube_sum (d e u h : ℝ) :
    (d + e + u + h) ^ 3 - (d - e + u + h) ^ 3 - (d + e - u + h) ^ 3 - (d + e + u - h) ^ 3
      + (d - e - u + h) ^ 3 + (d - e + u - h) ^ 3 + (d + e - u - h) ^ 3 - (d - e - u - h) ^ 3
    = 48 * e * u * h := by
  ring

/-- Step 3 of Subcase 2b: the exact `ring` identity for the Khintchine defect. -/
theorem u8_k6_subcase_2b_identity (a b c : ℝ) :
    (2 * (a + b + c) ^ 2 - 4) * (2 * (a * b + a * c + b * c) - (a ^ 2 + b ^ 2 + c ^ 2))
      + (48 - 32 * (a + b + c)) * a * b * c
    = c * (2 * c - 2 * c ^ 3 - 4 * (1 - (a + b)) + 4 * (1 - (a + b)) * c
        - 2 * c * (1 - (a + b)) ^ 2 + 4 * (1 - (a + b)) ^ 3)
      + ((4 - 2 * (a + b + c) ^ 2) - (12 - 8 * (a + b + c)) * c) * (a - b) ^ 2 := by
  ring

/-- Steps 1 and 2 of Subcase 2b: `c < 1/6` and `t ≤ (12/11) c² + (6/11) d²`. -/
theorem u8_k6_subcase_2b_steps12 (a b c : ℝ) (hc : 0 < c) (hcb : c ≤ b) (hba : b ≤ a)
    (ha : a ≤ 1/2) (hs1 : 1 ≤ a + b + c) (hs2 : a + b + c ≤ 9/8)
    (hsq : 1/2 ≤ a ^ 2 + b ^ 2 + c ^ 2) :
    c < 1/6 ∧ 0 ≤ 1 - (a + b) ∧ 1 - (a + b) ≤ c ∧
    1 - (a + b) ≤ (12/11) * c ^ 2 + (6/11) * (a - b) ^ 2 := by
  have hc38 : c ≤ 3/8 := by linarith
  have hc16 : c < 1/6 := by
    by_contra hcon
    push_neg at hcon
    have q := u8_k6_subcase_2b_quadratic c hcon hc38
    have h1 : 0 ≤ (1/2 - a) * (1/2 - b) := mul_nonneg (by linarith) (by linarith)
    have h2 : (a + b - 1/2) ^ 2 ≤ (5/8 - c) ^ 2 := by
      apply pow_le_pow_left₀ <;> linarith
    nlinarith
  have ht0 : 0 ≤ 1 - (a + b) := by linarith
  have htc : 1 - (a + b) ≤ c := by linarith
  refine ⟨hc16, ht0, htc, ?_⟩
  set t := 1 - (a + b) with htdef
  have hkey : t * (2 - t) ≤ 2 * c ^ 2 + (a - b) ^ 2 := by
    have : a + b = 1 - t := by rw [htdef]; ring
    nlinarith
  nlinarith [mul_nonneg ht0 (by linarith : (0:ℝ) ≤ 1/6 - t)]

/-- Step 4 of Subcase 2b: positivity with margins `115/99` on `c²` and `463/1056` on `d²`. -/
theorem u8_k6_subcase_2b_positivity (a b c : ℝ) (hc : 0 < c) (hcb : c ≤ b) (hba : b ≤ a)
    (ha : a ≤ 1/2) (hs1 : 1 ≤ a + b + c) (hs2 : a + b + c ≤ 9/8)
    (hsq : 1/2 ≤ a ^ 2 + b ^ 2 + c ^ 2) :
    (115/99) * c ^ 2 + (463/1056) * (a - b) ^ 2 ≤
      (2 * (a + b + c) ^ 2 - 4) * (2 * (a * b + a * c + b * c) - (a ^ 2 + b ^ 2 + c ^ 2))
        + (48 - 32 * (a + b + c)) * a * b * c := by
  obtain ⟨hc16, ht0, htc, hT⟩ := u8_k6_subcase_2b_steps12 a b c hc hcb hba ha hs1 hs2 hsq
  rw [u8_k6_subcase_2b_identity]
  set t := 1 - (a + b) with htdef
  set d := a - b with hd
  set s := a + b + c with hsdef
  have hd2 : 0 ≤ d ^ 2 := sq_nonneg d
  have hc2 : 0 ≤ c ^ 2 := sq_nonneg c
  have h1 : 0 ≤ 4 * t * c + 4 * t ^ 3 := by positivity
  have h2 : c * t ≤ c * ((6/11) * (2 * c ^ 2 + d ^ 2)) := by
    apply mul_le_mul_of_nonneg_left _ hc.le; linarith
  have h3 : c ^ 3 ≤ c ^ 2 / 6 := by nlinarith [mul_nonneg hc2 (by linarith : (0:ℝ) ≤ 1/6 - c)]
  have htt : t ^ 2 ≤ c ^ 2 := by nlinarith
  have hc36 : c ^ 2 ≤ 1/36 := by nlinarith
  have h4 : c * t ^ 2 * c ≤ c ^ 2 / 36 := by
    have : c ^ 2 * t ^ 2 ≤ c ^ 2 * c ^ 2 := mul_le_mul_of_nonneg_left htt hc2
    nlinarith [mul_nonneg hc2 (by linarith : (0:ℝ) ≤ 1/36 - c ^ 2)]
  have h5 : c ^ 4 ≤ c ^ 2 / 36 := by nlinarith [mul_nonneg hc2 (by linarith : (0:ℝ) ≤ 1/36 - c ^ 2)]
  have h6 : c * d ^ 2 ≤ d ^ 2 / 6 := by nlinarith [mul_nonneg hd2 (by linarith : (0:ℝ) ≤ 1/6 - c)]
  have hs2sq : s ^ 2 ≤ (9/8) ^ 2 := pow_le_pow_left₀ (by linarith) hs2 2
  have hF1 : (12 - 8 * s) * c ≤ 4 * c := mul_le_mul_of_nonneg_right (by linarith) hc.le
  have hF : 47/32 - 2/3 ≤ (4 - 2 * s ^ 2) - (12 - 8 * s) * c := by
    norm_num at hs2sq; linarith
  have h7 := mul_le_mul_of_nonneg_right hF hd2
  have h1' : 0 ≤ c * (4 * t * c + 4 * t ^ 3) := mul_nonneg hc.le h1
  have h2' : c * t ≤ (12/11) * c ^ 3 + (6/11) * (c * d ^ 2) := by
    have e : c * ((6/11) * (2 * c ^ 2 + d ^ 2)) = (12/11) * c ^ 3 + (6/11) * (c * d ^ 2) := by ring
    linarith
  have hexp : c * (2 * c - 2 * c ^ 3 - 4 * t + 4 * t * c - 2 * c * t ^ 2 + 4 * t ^ 3)
      + ((4 - 2 * s ^ 2) - (12 - 8 * s) * c) * d ^ 2
      = 2 * c ^ 2 - 2 * c ^ 4 - 4 * (c * t) - 2 * (c * t ^ 2 * c) + c * (4 * t * c + 4 * t ^ 3)
        + ((4 - 2 * s ^ 2) - (12 - 8 * s) * c) * d ^ 2 := by ring
  rw [hexp]
  have h7' : (47/32 - 2/3) * d ^ 2 ≤ ((4 - 2 * s ^ 2) - (12 - 8 * s) * c) * d ^ 2 := h7
  linarith [h1', h2', h3, h4, h5, h6, h7']

/-- The `U^(8)` `k = 6` negative square `80640 r - 107520 r² - 14490 = -107520 (r - 3/8)²`. -/
theorem u8_k6_negative_square (r : ℝ) :
    80640 * r - 215040 * (1/2) * r ^ 2 - 23040 * (21/32) = -107520 * (r - 3/8) ^ 2 := by
  ring

/-- Ceiled rollups for `U^(4)`, `U^(6)`, `U^(8)` from the zero-float certificate. -/
theorem u_hierarchy_cert_rollups :
    (4111/100 : ℚ) < (14/25) / (68099/5000000) ∧
    (6319/12500 : ℚ) < 14/25 - 4 * (68099/5000000) ∧
    (4 * (68099/5000000) : ℚ) / 6 < 91/10000 ∧
    (53164/25 : ℚ) < (19/60) / (14891/100000000) ∧
    (31607/100000 : ℚ) < 19/60 - 4 * (14891/100000000) ∧
    (4 * (14891/100000000) : ℚ) / 10 < 6/100000 ∧
    (111957/4 : ℚ) < (1/16) / (2233/1000000000) ∧
    (62491/1000000 : ℚ) < 1/16 - 4 * (2233/1000000000) ∧
    (4 * (2233/1000000000) : ℚ) / 14 < 7/10000000 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Odd-power annihilation: the odd-power kink difference is the plain odd power. -/
theorem odd_power_annihilation_global (s : ℝ) (r : ℕ) :
    (max 0 (1 - 2 * s)) ^ (2 * r + 1) - (max 0 (1 - 2 * (1 - s))) ^ (2 * r + 1)
      = (1 - 2 * s) ^ (2 * r + 1) := by
  have hodd : Odd (2 * r + 1) := ⟨r, rfl⟩
  by_cases h : 0 ≤ 1 - 2 * s
  · have h2 : 1 - 2 * (1 - s) ≤ 0 := by linarith
    rw [max_eq_right h, max_eq_left h2, zero_pow (by omega)]
    ring
  · push_neg at h
    have h2 : 0 ≤ 1 - 2 * (1 - s) := by linarith
    rw [max_eq_left h.le, max_eq_right h2, zero_pow (by omega)]
    have : (1 - 2 * s) = -(1 - 2 * (1 - s)) := by ring
    rw [this, Odd.neg_pow hodd]
    ring

/-- Two-sided nonnegativity gives the global envelope `max 0 t ≤ Φ`. -/
theorem max_zero_le_of_pair (t Φ : ℝ) (h1 : 0 ≤ Φ) (h2 : 0 ≤ Φ - t) : max 0 t ≤ Φ :=
  max_le h1 (by linarith)

/-- Quartic weighted-SOS envelope for `k = 3`. -/
theorem p15_phi3_sos (t : ℝ) :
    27/1000 + (11/20) * t + (5/2) * t ^ 2 - (93/20) * t ^ 3 + (11/4) * t ^ 4
      = (11/4) * (t ^ 2 - (93/110) * t - 2/25) ^ 2 + (4287/4400) * (t + 1958/21435) ^ 2
        + 27227/21435000 ∧
    27/1000 + (11/20) * t + (5/2) * t ^ 2 - (93/20) * t ^ 3 + (11/4) * t ^ 4 - t
      = (11/4) * (t ^ 2 - (93/110) * t + 12/125) ^ 2 + (139/22000) * (t - 198/695) ^ 2
        + 19863/17375000 ∧
    max 0 t ≤ 27/1000 + (11/20) * t + (5/2) * t ^ 2 - (93/20) * t ^ 3 + (11/4) * t ^ 4 := by
  have e1 : 27/1000 + (11/20) * t + (5/2) * t ^ 2 - (93/20) * t ^ 3 + (11/4) * t ^ 4
      = (11/4) * (t ^ 2 - (93/110) * t - 2/25) ^ 2 + (4287/4400) * (t + 1958/21435) ^ 2
        + 27227/21435000 := by ring
  have e2 : 27/1000 + (11/20) * t + (5/2) * t ^ 2 - (93/20) * t ^ 3 + (11/4) * t ^ 4 - t
      = (11/4) * (t ^ 2 - (93/110) * t + 12/125) ^ 2 + (139/22000) * (t - 198/695) ^ 2
        + 19863/17375000 := by ring
  refine ⟨e1, e2, max_zero_le_of_pair _ _ ?_ ?_⟩
  · rw [e1]; positivity
  · rw [e2]; positivity

/-- Quartic weighted-SOS envelope for `k = 5`. -/
theorem p15_phi5_sos (t : ℝ) :
    9/125 + (11/25) * t + (91/100) * t ^ 2 + (7/10) * t ^ 3 + (9/50) * t ^ 4
      = (9/50) * (t ^ 2 + (35/18) * t + 31/50) ^ 2 + (281/45000) * (t + 135/281) ^ 2
        + 24003/17562500 ∧
    9/125 + (11/25) * t + (91/100) * t ^ 2 + (7/10) * t ^ 3 + (9/50) * t ^ 4 - t
      = (9/50) * (t ^ 2 + (35/18) * t - 1/2) ^ 2 + (737/1800) * (t - 189/737) ^ 2
        + 27/368500 ∧
    max 0 t ≤ 9/125 + (11/25) * t + (91/100) * t ^ 2 + (7/10) * t ^ 3 + (9/50) * t ^ 4 := by
  have e1 : 9/125 + (11/25) * t + (91/100) * t ^ 2 + (7/10) * t ^ 3 + (9/50) * t ^ 4
      = (9/50) * (t ^ 2 + (35/18) * t + 31/50) ^ 2 + (281/45000) * (t + 135/281) ^ 2
        + 24003/17562500 := by ring
  have e2 : 9/125 + (11/25) * t + (91/100) * t ^ 2 + (7/10) * t ^ 3 + (9/50) * t ^ 4 - t
      = (9/50) * (t ^ 2 + (35/18) * t - 1/2) ^ 2 + (737/1800) * (t - 189/737) ^ 2
        + 27/368500 := by ring
  refine ⟨e1, e2, max_zero_le_of_pair _ _ ?_ ?_⟩
  · rw [e1]; positivity
  · rw [e2]; positivity

/-- Generic quadratic envelope: `Φ₂(s,t) = s/4 + t/2 + t²/(4s) = (t+s)²/(4s)` and `Φ₂ - t = (t-s)²/(4s)`. -/
theorem quad_sos_max_le (s t : ℝ) (hs : 0 < s) :
    s / 4 + t / 2 + t ^ 2 / (4 * s) = (t + s) ^ 2 / (4 * s) ∧
    s / 4 + t / 2 + t ^ 2 / (4 * s) - t = (t - s) ^ 2 / (4 * s) ∧
    max 0 t ≤ s / 4 + t / 2 + t ^ 2 / (4 * s) := by
  have hne : s ≠ 0 := hs.ne'
  have e1 : s / 4 + t / 2 + t ^ 2 / (4 * s) = (t + s) ^ 2 / (4 * s) := by
    field_simp; ring
  have e2 : s / 4 + t / 2 + t ^ 2 / (4 * s) - t = (t - s) ^ 2 / (4 * s) := by
    field_simp; ring
  refine ⟨e1, e2, max_zero_le_of_pair _ _ ?_ ?_⟩
  · rw [e1]; positivity
  · rw [e2]; positivity

/-- Bernstein identities, normalisations and `P(0)` for `P_13^SOS`, `P_15^quartic`, `P_19^record`. -/
theorem p13_p15_p19_bernstein_and_norm (t : ℝ) :
    (1/999 : ℝ) * (5230 + (-16850) * t + 30960 * t ^ 2 + (-32080) * t ^ 3 + 17445 * t ^ 4
        + (-3872) * t ^ 5)
      = 5230/999 * (1 - t) ^ 5 + 1860/999 * (5 * t * (1 - t) ^ 4)
        + 1586/999 * (10 * t ^ 2 * (1 - t) ^ 3) + 1200/999 * (10 * t ^ 3 * (1 - t) ^ 2)
        + 983/999 * (5 * t ^ 4 * (1 - t)) + 833/999 * t ^ 5 ∧
    (1/1002 : ℝ) * (6588 + (-28188) * t + 70680 * t ^ 2 + (-105600) * t ^ 3 + 92640 * t ^ 4
        + (-44064) * t ^ 5 + 8774 * t ^ 6)
      = 6588/1002 * (1 - t) ^ 6 + 1890/1002 * (6 * t * (1 - t) ^ 5)
        + 1904/1002 * (15 * t ^ 2 * (1 - t) ^ 4) + 1350/1002 * (20 * t ^ 3 * (1 - t) ^ 3)
        + 1124/1002 * (15 * t ^ 4 * (1 - t) ^ 2) + 954/1002 * (6 * t ^ 5 * (1 - t))
        + 830/1002 * t ^ 6 ∧
    (1/1000 : ℝ) * (9664 + (-63640) * t + 257040 * t ^ 2 + (-657888) * t ^ 3 + 1089480 * t ^ 4
        + (-1164408) * t ^ 5 + 775628 * t ^ 6 + (-292952) * t ^ 7 + 47932 * t ^ 8)
      = 9664/1000 * (1 - t) ^ 8 + 1709/1000 * (8 * t * (1 - t) ^ 7)
        + 2934/1000 * (28 * t ^ 2 * (1 - t) ^ 6) + 1591/1000 * (56 * t ^ 3 * (1 - t) ^ 5)
        + 1496/1000 * (70 * t ^ 4 * (1 - t) ^ 4) + 1236/1000 * (56 * t ^ 5 * (1 - t) ^ 3)
        + 1077/1000 * (28 * t ^ 6 * (1 - t) ^ 2) + 954/1000 * (8 * t ^ 7 * (1 - t))
        + 856/1000 * t ^ 8 := by
  refine ⟨by ring, by ring, by ring⟩

/-- Normalisations `E_odd = 1`, values `P(0)` and the sign of the top coefficient for the three tiers. -/
theorem p13_p15_p19_norm_gates :
    (1/999 : ℚ) * (3 * 5230 + 5 * (-16850) + 7 * 30960 + 9 * (-32080) + 11 * 17445
      + 13 * (-3872)) = 1 ∧
    (1/999 : ℚ) * (5230 + (-16850) + 30960 + (-32080) + 17445 + (-3872)) = 833/999 ∧
    (-3872/999 : ℚ) < 0 ∧
    (1/1002 : ℚ) * (3 * 6588 + 5 * (-28188) + 7 * 70680 + 9 * (-105600) + 11 * 92640
      + 13 * (-44064) + 15 * 8774) = 1 ∧
    (1/1002 : ℚ) * (6588 + (-28188) + 70680 + (-105600) + 92640 + (-44064) + 8774) = 415/501 ∧
    (1/1000 : ℚ) * (3 * 9664 + 5 * (-63640) + 7 * 257040 + 9 * (-657888) + 11 * 1089480
      + 13 * (-1164408) + 15 * 775628 + 17 * (-292952) + 19 * 47932) = 1 ∧
    (1/1000 : ℚ) * (9664 + (-63640) + 257040 + (-657888) + 1089480 + (-1164408) + 775628
      + (-292952) + 47932) = 107/125 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Four-tier rollups: exact sums, `M_crit` floors and `M = 2` prime floors. -/
theorem r32_global_sos_four_tier_rollups :
    (32753253/100000000 + 4391793/50000000 + 7256529/100000000 + 616659/100000000
      + 263/400000 + 0 : ℚ) = 49475777/100000000 ∧
    (202/100 : ℚ) < 100000000/49475777 ∧
    (1 - 2 * (49475777/100000000)) / (833/999) = (74814111/5950000000 : ℚ) ∧
    (125/10000 : ℚ) < 74814111/5950000000 ∧
    (3743583/12500000 + 39846/390625 + 7462353/100000000 + 414949/50000000 + 6813/6250000
      + 4109/100000000 + 33/20000000 : ℚ) = 48554773/100000000 ∧
    (2059/1000 : ℚ) < 100000000/48554773 ∧
    (1 - 2 * (48554773/100000000)) / (415/501) = (724058727/20750000000 : ℚ) ∧
    (348/10000 : ℚ) < 724058727/20750000000 ∧
    (6826189/25000000 + 5681277/50000000 + 1589261/20000000 + 232451/25000000
      + 117231/100000000 + 1109/25000000 + 91/50000000 : ℚ) = 11916317/25000000 ∧
    (2097/1000 : ℚ) < 25000000/11916317 ∧
    (1 - 2 * (11916317/25000000)) / (104/125) = (583683/10400000 : ℚ) ∧
    (561/10000 : ℚ) < 583683/10400000 ∧
    (24436091/100000000 + 10960651/100000000 + 127399/1562500 + 120469/10000000
      + 178327/100000000 + 5649/50000000 + 267/50000000 + 3/25000000 + 1/100000000 : ℚ)
      = 2247257/5000000 ∧
    (2224/1000 : ℚ) < 5000000/2247257 ∧
    (1 - 2 * (2247257/5000000)) / (107/125) = (252743/2140000 : ℚ) ∧
    (118/1000 : ℚ) < 252743/2140000 ∧
    (21293/10000 : ℚ) < 5000000/2247257 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Gate batch A: the six exact `P_15` Cauchy-Schwarz square checks `2 CS - S ≥ 0`, `(2 CS - S)² ≥ L`. -/
theorem p15_cs_square_checks :
    (0 ≤ 2 * (11935343/100000000 : ℚ) - (-7132198/58471875) ∧
      (84850627910184368569/652232920401562500000 : ℚ)
        ≤ (2 * (11935343/100000000) - (-7132198/58471875)) ^ 2) ∧
    (0 ≤ 2 * (1589261/20000000 : ℚ) - 163601/5315625 ∧
      (4196601136489327/255546080507812500 : ℚ)
        ≤ (2 * (1589261/20000000) - 163601/5315625) ^ 2) ∧
    (0 ≤ 2 * (232451/25000000 : ℚ) - (-183409/49612500) ∧
      (112888478139811/227152071562500000 : ℚ)
        ≤ (2 * (232451/25000000) - (-183409/49612500)) ^ 2) ∧
    (0 ≤ 2 * (117231/100000000 : ℚ) - 1574/5315625 ∧
      (7525393151/1793305828125000 : ℚ) ≤ (2 * (117231/100000000) - 1574/5315625) ^ 2) ∧
    (0 ≤ 2 * (1109/25000000 : ℚ) - (-431/116943750) ∧
      (467031289/54703362656250000 : ℚ) ≤ (2 * (1109/25000000) - (-431/116943750)) ^ 2) ∧
    (0 ≤ 2 * (91/50000000 : ℚ) - 1073/591215625 ∧
      (1151329/349535915244140625 : ℚ) ≤ (2 * (91/50000000) - 1073/591215625) ^ 2) := by
  refine ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩⟩ <;> norm_num

/-- Gate batch B1: `C³` free-half glue for `P_9^*` (`y = 1 - 2x`): `F_L - F_R = y⁴ q(y)`. -/
theorem p9_star_glue (y : ℝ) :
    (1 - y) ^ 3 * (92/100 + 176/100 * y + 180/100 * y ^ 2 + 652/100 * y ^ 3 + (-506)/100 * y ^ 4
        + 548/100 * y ^ 5 + 1711/100 * y ^ 6)
      - (431/100 * ((1 + y) / 2) - 249/25 * ((1 + y) / 2) ^ 3 - 204/25 * ((1 + y) / 2) ^ 5
        + 848/25 * ((1 + y) / 2) ^ 7)
    = y ^ 4 * (-1711/100 * y ^ 5 + 917/20 * y ^ 4 - 6019/200 * y ^ 3 - 4577/200 * y ^ 2
        + 3311/100 * y - 1449/50) := by
  ring

/-- Gate batch B2: `C³` free-half glue for `P_13^*`. -/
theorem p13_star_glue (y : ℝ) :
    (1 - y) ^ 3 * (90/100 + 170/100 * y + 240/100 * y ^ 2 + 298/100 * y ^ 3 + 376/100 * y ^ 4
        + 324/100 * y ^ 5 + 436/100 * y ^ 6 + 551/100 * y ^ 7 + 349/100 * y ^ 8
        + 166/100 * y ^ 9 + 1486/100 * y ^ 10)
      - (2527/400 * ((1 + y) / 2) - 3331/100 * ((1 + y) / 2) ^ 3 + 2001/25 * ((1 + y) / 2) ^ 5
        - 1908/25 * ((1 + y) / 2) ^ 7)
    = y ^ 4 * (-743/50 * y ^ 9 + 1073/25 * y ^ 8 - 4309/100 * y ^ 7 + 371/25 * y ^ 6
        + 84/25 * y ^ 5 - 16/5 * y ^ 4 - 811/800 * y ^ 3 + 5691/800 * y ^ 2 + 213/25 * y
        + 3473/400) := by
  ring

/-- Gate batch B3: `C³` free-half glue for `P_15^{**}`. -/
theorem p15_star2_glue (y : ℝ) :
    (1 - y) ^ 3 * (92/100 + 176/100 * y + 248/100 * y ^ 2 + 322/100 * y ^ 3 + 409/100 * y ^ 4
        + 355/100 * y ^ 5 + 448/100 * y ^ 6 + 562/100 * y ^ 7 + 507/100 * y ^ 8
        + 487/100 * y ^ 9 + 806/100 * y ^ 10 + 836/100 * y ^ 11 + 968/100 * y ^ 12)
      - (253/40 * ((1 + y) / 2) - 1639/50 * ((1 + y) / 2) ^ 3 + 1942/25 * ((1 + y) / 2) ^ 5
        - 1832/25 * ((1 + y) / 2) ^ 7)
    = y ^ 4 * (-242/25 * y ^ 11 + 517/25 * y ^ 10 - 601/50 * y ^ 9 + 391/100 * y ^ 8
        - 157/25 * y ^ 7 + 76/25 * y ^ 6 + 51/25 * y ^ 5 - 19/10 * y ^ 4 - 11/16 * y ^ 3
        + 551/80 * y ^ 2 + 1611/200 * y + 801/100) := by
  ring

/-- Gate batch C1: normalisation `3·92 - 176 = 100` and termwise positivity of `P_15^{**}`:
`Σ c_j u^j / 100 ≥ 23/25` for `u ≥ 0`. -/
theorem p15_star2_norm_and_pos (u : ℝ) (hu : 0 ≤ u) :
    (3 * 92 - 176 : ℚ) = 100 ∧
    23/25 ≤ 92/100 + 176/100 * u + 248/100 * u ^ 2 + 322/100 * u ^ 3 + 409/100 * u ^ 4
        + 355/100 * u ^ 5 + 448/100 * u ^ 6 + 562/100 * u ^ 7 + 507/100 * u ^ 8
        + 487/100 * u ^ 9 + 806/100 * u ^ 10 + 836/100 * u ^ 11 + 968/100 * u ^ 12 := by
  refine ⟨by norm_num, ?_⟩
  have : 0 ≤ 176/100 * u + 248/100 * u ^ 2 + 322/100 * u ^ 3 + 409/100 * u ^ 4
        + 355/100 * u ^ 5 + 448/100 * u ^ 6 + 562/100 * u ^ 7 + 507/100 * u ^ 8
        + 487/100 * u ^ 9 + 806/100 * u ^ 10 + 836/100 * u ^ 11 + 968/100 * u ^ 12 := by
    positivity
  linarith

/-- Gate batch C2: dual-arm `w_h` rollup for `P_13^*`: `M_crit > 2.5622` and `P(M=2) > 0.2438`. -/
theorem arm1_p13_wh_rollup :
    (275101/1562500 + 5202331/100000000 + 259079/25000000 + 198737/100000000 + 5037/12500000 : ℚ)
      = 1505259/6250000 ∧
    (1505259/6250000 + 125991/50000000 + 8179/50000000 : ℚ) = 6088121/25000000 ∧
    (4096983/25000000 + 9674027/100000000 + (6088121/25000000 + 789681/50000000) / 2 : ℚ)
      = 19513941/50000000 ∧
    (256227/100000 : ℚ) < 1 / (19513941/50000000) ∧ (64/25 : ℚ) < 256227/100000 ∧
    (1 - 2 * (19513941/50000000)) / (9/10) = (5486059/22500000 : ℚ) ∧
    (243824/1000000 : ℚ) < 5486059/22500000 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Gate batch C3: dual-arm `w_h` rollup for `P_15^{**}`: `M_crit > 2.5729` and `P(M=2) > 0.2420`. -/
theorem arm2_p15_star2_wh_rollup :
    (1 - 23/25 - 13543783/100000000 - (-3410693/50000000) : ℚ) = 1277603/100000000 ∧
    (5006149/25000000 + 258407/4000000 + 58257/4000000 + 305613/100000000 + 64057/100000000 : ℚ)
      = 14155433/50000000 ∧
    (14155433/50000000 + 203087/50000000 + 1307/5000000 : ℚ) = 1437159/5000000 ∧
    (13763427/100000000 + 2523157/25000000 + (1437159/5000000 + 1277603/100000000) / 2 : ℚ)
      = 77732893/200000000 ∧
    (257291/100000 : ℚ) < 1 / (77732893/200000000) ∧ (257/100 : ℚ) < 257291/100000 ∧
    (1 - 2 * (77732893/200000000)) / (23/25) = (22267107/92000000 : ℚ) ∧
    (242033/1000000 : ℚ) < 22267107/92000000 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Core inequality for the `Δ₄` floor from `E₂ ≥ 0`, `E₄ ≤ E₂²`, `E₃² ≤ E₂ E₄`. -/
theorem delta4_core (E2 E3 E4 : ℝ) (h2 : 0 ≤ E2) (hE4 : 0 ≤ E4) (h4 : E4 ≤ E2 ^ 2) (h3 : E3 ^ 2 ≤ E2 * E4) :
    E2 + 8 * E2 ^ 2 ≤ 5 * E2 + 40 * E2 ^ 2 - 16 * E3 - 16 * E4 := by
  have hsq : (16 * E3) ^ 2 ≤ (4 * E2 + 16 * E2 ^ 2) ^ 2 := by
    nlinarith [mul_nonneg h2 (sq_nonneg (E2 - 1/4)), sq_nonneg (E2 * (1 - 4 * E2)),
      mul_le_mul_of_nonneg_left h4 h2]
  have hB : 0 ≤ 4 * E2 + 16 * E2 ^ 2 := by positivity
  have : 16 * E3 ≤ 4 * E2 + 16 * E2 ^ 2 := by
    by_contra hc; push_neg at hc; nlinarith
  nlinarith

/-- Core inequality for the `Δ₆` floor. -/
theorem delta6_core (E2 E3 E4 : ℝ) (h2 : 0 ≤ E2) (hE4 : 0 ≤ E4) (h4 : E4 ≤ E2 ^ 2) (h3 : E3 ^ 2 ≤ E2 * E4) :
    3 * E2 + 9 * E2 ^ 2 ≤ 5 * E2 + 45 * E2 ^ 2 - 12 * E3 - 18 * E4 := by
  have hsq : (12 * E3) ^ 2 ≤ (2 * E2 + 18 * E2 ^ 2) ^ 2 := by
    nlinarith [sq_nonneg (E2 * (1 - 9 * E2)), mul_le_mul_of_nonneg_left h4 h2]
  have hB : 0 ≤ 2 * E2 + 18 * E2 ^ 2 := by positivity
  have : 12 * E3 ≤ 2 * E2 + 18 * E2 ^ 2 := by
    by_contra hc; push_neg at hc; nlinarith
  nlinarith

/-- Delta-4 simplex floor: `40 S₂² - 16 S₄ - 9 S₂ ≥ E₂ + 8 E₂² ≥ 0` on `x₁+…+x₄ = 1`. -/
theorem delta4_simplex_floor (x1 x2 x3 x4 : ℝ) (hs : x1 + x2 + x3 + x4 = 1) :
    let e1 := x1 - 1/4; let e2 := x2 - 1/4; let e3 := x3 - 1/4; let e4 := x4 - 1/4
    let E2 := e1 ^ 2 + e2 ^ 2 + e3 ^ 2 + e4 ^ 2
    let E3 := e1 ^ 3 + e2 ^ 3 + e3 ^ 3 + e4 ^ 3
    let E4 := e1 ^ 4 + e2 ^ 4 + e3 ^ 4 + e4 ^ 4
    40 * (x1 ^ 2 + x2 ^ 2 + x3 ^ 2 + x4 ^ 2) ^ 2 - 16 * (x1 ^ 4 + x2 ^ 4 + x3 ^ 4 + x4 ^ 4)
        - 9 * (x1 ^ 2 + x2 ^ 2 + x3 ^ 2 + x4 ^ 2) = 5 * E2 + 40 * E2 ^ 2 - 16 * E3 - 16 * E4 ∧
    E2 + 8 * E2 ^ 2 ≤ 40 * (x1 ^ 2 + x2 ^ 2 + x3 ^ 2 + x4 ^ 2) ^ 2
        - 16 * (x1 ^ 4 + x2 ^ 4 + x3 ^ 4 + x4 ^ 4) - 9 * (x1 ^ 2 + x2 ^ 2 + x3 ^ 2 + x4 ^ 2) ∧
    0 ≤ 40 * (x1 ^ 2 + x2 ^ 2 + x3 ^ 2 + x4 ^ 2) ^ 2 - 16 * (x1 ^ 4 + x2 ^ 4 + x3 ^ 4 + x4 ^ 4)
        - 9 * (x1 ^ 2 + x2 ^ 2 + x3 ^ 2 + x4 ^ 2) := by
  intro e1 e2 e3 e4 E2 E3 E4
  have hx4 : x4 = 1 - x1 - x2 - x3 := by linarith
  have hid : 40 * (x1 ^ 2 + x2 ^ 2 + x3 ^ 2 + x4 ^ 2) ^ 2 - 16 * (x1 ^ 4 + x2 ^ 4 + x3 ^ 4 + x4 ^ 4)
        - 9 * (x1 ^ 2 + x2 ^ 2 + x3 ^ 2 + x4 ^ 2) = 5 * E2 + 40 * E2 ^ 2 - 16 * E3 - 16 * E4 := by
    simp only [E2, E3, E4, e1, e2, e3, e4]
    subst hx4; ring
  have hE2 : 0 ≤ E2 := by positivity
  have hE4n : 0 ≤ E4 := by simp only [E4]; positivity
  have hE4 : E4 ≤ E2 ^ 2 := by
    have : E2 ^ 2 - E4 = 2 * (e1 ^ 2 * e2 ^ 2 + e1 ^ 2 * e3 ^ 2 + e1 ^ 2 * e4 ^ 2
        + e2 ^ 2 * e3 ^ 2 + e2 ^ 2 * e4 ^ 2 + e3 ^ 2 * e4 ^ 2) := by
      simp only [E2, E4]; ring
    have h0 : 0 ≤ 2 * (e1 ^ 2 * e2 ^ 2 + e1 ^ 2 * e3 ^ 2 + e1 ^ 2 * e4 ^ 2
        + e2 ^ 2 * e3 ^ 2 + e2 ^ 2 * e4 ^ 2 + e3 ^ 2 * e4 ^ 2) := by positivity
    linarith
  have hE3 : E3 ^ 2 ≤ E2 * E4 := by
    have : E2 * E4 - E3 ^ 2 = (e1 * e2 ^ 2 - e2 * e1 ^ 2) ^ 2 + (e1 * e3 ^ 2 - e3 * e1 ^ 2) ^ 2
        + (e1 * e4 ^ 2 - e4 * e1 ^ 2) ^ 2 + (e2 * e3 ^ 2 - e3 * e2 ^ 2) ^ 2
        + (e2 * e4 ^ 2 - e4 * e2 ^ 2) ^ 2 + (e3 * e4 ^ 2 - e4 * e3 ^ 2) ^ 2 := by
      simp only [E2, E3, E4]; ring
    have h0 : 0 ≤ (e1 * e2 ^ 2 - e2 * e1 ^ 2) ^ 2 + (e1 * e3 ^ 2 - e3 * e1 ^ 2) ^ 2
        + (e1 * e4 ^ 2 - e4 * e1 ^ 2) ^ 2 + (e2 * e3 ^ 2 - e3 * e2 ^ 2) ^ 2
        + (e2 * e4 ^ 2 - e4 * e2 ^ 2) ^ 2 + (e3 * e4 ^ 2 - e4 * e3 ^ 2) ^ 2 := by positivity
    linarith
  have hc := delta4_core E2 E3 E4 hE2 hE4n hE4 hE3
  refine ⟨hid, by rw [hid]; exact hc, ?_⟩
  rw [hid]; nlinarith [sq_nonneg E2]

/-- Scalar algebra and rollup for `U^(8)_+` with `(a8, a6) = (71/100, 327/1000)`. -/
theorem u8_plus_algebra_and_rollup :
    (8 : ℚ) - 8 * (71/100) - 6 * (327/1000) = 179/500 ∧ (1/4 : ℚ) < (71/100) ^ 2 ∧
    6 * (80640 : ℚ) ^ 2 < (430080 * (71/100)) ^ 2 ∧
    16 * (14 * (71/100) + 9 * (327/1000) : ℚ) ^ 2 = 165971689/62500 ∧
    (2646 : ℚ) < 165971689/62500 ∧ (25 : ℚ) < 96 * (71/100) ^ 2 ∧
    (84 * (71/100) + 80 * (327/1000) : ℚ) ^ 2 = 184041/25 ∧ (7350 : ℚ) < 184041/25 ∧
    (1 - (71/100)) ^ 2 - 4 * (71/100) * (71/100 + 327/1000 - 1) = (-1049/50000 : ℚ) ∧
    (-1049/50000 : ℚ) < 0 ∧
    (179/500 : ℚ) / (2233/10^9) = 358000000/2233 ∧ (16032243/100 : ℚ) < 358000000/2233 ∧
    (357991/1000000 : ℚ) < 179/500 - 4 * (2233/10^9) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Scalar algebra and rollup for `U^(10)` with `(a10, a8) = (63/100, 43/100)`. -/
theorem u10_algebra_and_rollup :
    (10 : ℚ) - 10 * (63/100) - 8 * (43/100) = 13/50 ∧ (1/5 : ℚ) < (63/100) ^ 2 ∧
    (36 : ℚ) < 200 * (63/100) ^ 2 ∧ (15 * (63/100) + 8 * (43/100) : ℚ) ^ 2 = 1661521/10000 ∧
    (162 : ℚ) < 1661521/10000 ∧ (27 : ℚ) < 112 * (63/100) ^ 2 ∧
    4 * (7 * (63/100) + 6 * (43/100) : ℚ) ^ 2 = 488601/2500 ∧ (189 : ℚ) < 488601/2500 ∧
    (21/80 : ℚ) ≤ (63/100) * (43/100) ∧
    (1 - (63/100)) ^ 2 - 4 * (63/100) * (63/100 + 43/100 - 1) = (-143/10000 : ℚ) ∧
    (-143/10000 : ℚ) < 0 ∧
    (13/50 : ℚ) / (1583/50000000000) = 13000000000/1583 ∧
    (821225521/100 : ℚ) < 13000000000/1583 ∧
    (25999987/100000000 : ℚ) < 13/50 - 4 * (1583/50000000000) ∧
    4 * (1583/50000000000 : ℚ) / 18 < 71/10^10 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Self-dual hybrid `H^(8)_+` rollup at `θ = 1/10`. -/
theorem h8_plus_self_dual_rollup :
    (1/10 : ℚ) * (113/675) + (9/10) * (179/500) = 45757/135000 ∧
    (59/31250000 : ℚ) + 20097/10^10 = 38977/10^10 ∧
    (45757/135000 : ℚ) / (38977/10^10) = 457570000000/5261895 ∧
    (2173979/25 : ℚ) < 457570000000/5261895 ∧
    (179523 : ℚ) < (45757/135000) / (59/31250000) ∧
    (168652 : ℚ) < (45757/135000) / (20097/10^10) ∧
    (338925/1000000 : ℚ) < 45757/135000 - 4 * (38977/10^10) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Cubic profile `(1-2s)²(1+2s) = 2(1-2s)² - (1-2s)³`, with a nonpositive derivative factor on `[0,1/2]`. -/
theorem g_cubic_expand_and_derivative_sign (s : ℝ) (h0 : 0 ≤ s) (h1 : s ≤ 1/2) :
    (1 - 2 * s) ^ 2 * (1 + 2 * s) = 2 * (1 - 2 * s) ^ 2 - (1 - 2 * s) ^ 3 ∧
    -2 * (1 - 2 * s) * (1 + 6 * s) ≤ 0 := by
  refine ⟨by ring, ?_⟩
  have a : 0 ≤ 1 - 2 * s := by linarith
  have b : 0 ≤ 1 + 6 * s := by linarith
  nlinarith [mul_nonneg a b]

/-- Balanced and giant `Q_3` identities for the cubic profile on `x₁ + x₂ + x₃ = 1`. -/
theorem g_cubic_q3_identities (x1 x2 x3 : ℝ) (hs : x1 + x2 + x3 = 1) :
    4 - 8 * (x1 ^ 2 + x2 ^ 2 + x3 ^ 2) - 24 * x1 * x2 * x3
      = ((1 - 2 * x1) * (1 - 2 * x2) + (1 - 2 * x1) * (1 - 2 * x3) + (1 - 2 * x2) * (1 - 2 * x3))
        + 3 * ((1 - 2 * x1) * (1 - 2 * x2) * (1 - 2 * x3)) ∧
    2 * (8 * x1 * x2) - 24 * x1 * x2 * x3 = 8 * x1 * x2 * (2 - 3 * x3) := by
  constructor
  · have : x3 = 1 - x1 - x2 := by linarith
    subst this; ring
  · ring

/-- Nonnegativity of the balanced `Q_3` when all `x_i ≤ 1/2`. -/
theorem g_cubic_q3_balanced_nonneg (x1 x2 x3 : ℝ) (hs : x1 + x2 + x3 = 1)
    (h1 : x1 ≤ 1/2) (h2 : x2 ≤ 1/2) (h3 : x3 ≤ 1/2) :
    0 ≤ 4 - 8 * (x1 ^ 2 + x2 ^ 2 + x3 ^ 2) - 24 * x1 * x2 * x3 := by
  rw [(g_cubic_q3_identities x1 x2 x3 hs).1]
  have u1 : 0 ≤ 1 - 2 * x1 := by linarith
  have u2 : 0 ≤ 1 - 2 * x2 := by linarith
  have u3 : 0 ≤ 1 - 2 * x3 := by linarith
  positivity

/-- Sarnak-Ubis clearance scalar gate: `1/7 < 3/19 < 1616/10000`. -/
theorem sarnak_ubis_3_19_scalar_clearance :
    (1/7 : ℚ) < 3/19 ∧ (3/19 : ℚ) < 1616/10000 := by
  constructor <;> norm_num

end Conf2Round32Island3Quorum
