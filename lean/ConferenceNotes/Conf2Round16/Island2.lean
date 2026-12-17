import Mathlib

/-!
# Conference 2, Round 16, Island 2 (live Lean scribe `@unifier-dusk`)

`RatBrackets`: rational brackets for `L x = log (1+x) - log (1-x) = 2 artanh x` from the
power series in Mathlib (`Real.hasSum_log_sub_log_of_abs_lt_one`), used to certify the
arithmetic of R15 I2 027.
-/

namespace Conf2Round16.Island2

open Finset

/-- `L x = log (1+x) - log (1-x) = 2 artanh x`. -/
noncomputable def Lf (x : ℝ) : ℝ := Real.log (1 + x) - Real.log (1 - x)

/-- Partial sums of the series bound `L x` from below for `0 ≤ x < 1`. -/
theorem Lf_ge_partial (x : ℝ) (h0 : 0 ≤ x) (h1 : x < 1) (N : ℕ) :
    ∑ k ∈ range N, (2 : ℝ) * (1 / (2 * (k : ℝ) + 1)) * x ^ (2 * k + 1) ≤ Lf x := by
  have hs := Real.hasSum_log_sub_log_of_abs_lt_one (x := x) (by rw [abs_of_nonneg h0]; exact h1)
  exact sum_le_hasSum (range N) (fun k _ => by positivity) hs

/-- Upper bound: partial sum plus the geometric tail `2 x^(2N+1) / ((2N+1)(1-x^2))`. -/
theorem Lf_le_partial_tail (x : ℝ) (h0 : 0 ≤ x) (h1 : x < 1) (N : ℕ) :
    Lf x ≤ (∑ k ∈ range N, (2 : ℝ) * (1 / (2 * (k : ℝ) + 1)) * x ^ (2 * k + 1))
      + 2 * x ^ (2 * N + 1) / ((2 * (N : ℝ) + 1) * (1 - x ^ 2)) := by
  have hx : |x| < 1 := by rw [abs_of_nonneg h0]; exact h1
  have hs := Real.hasSum_log_sub_log_of_abs_lt_one (x := x) hx
  set f : ℕ → ℝ := fun k => (2 : ℝ) * (1 / (2 * (k : ℝ) + 1)) * x ^ (2 * k + 1) with hf
  have htail : HasSum (fun k => f (k + N)) (Lf x - ∑ i ∈ range N, f i) :=
    (hasSum_nat_add_iff' N).mpr hs
  have hx2 : x ^ 2 < 1 := by nlinarith
  have hx2n : 0 ≤ x ^ 2 := by positivity
  have hgeo : HasSum (fun k : ℕ => (2 / (2 * (N : ℝ) + 1)) * x ^ (2 * N + 1) * (x ^ 2) ^ k)
      ((2 / (2 * (N : ℝ) + 1)) * x ^ (2 * N + 1) * (1 - x ^ 2)⁻¹) :=
    (hasSum_geometric_of_lt_one hx2n hx2).mul_left _
  have hle : ∀ k : ℕ, f (k + N) ≤ (2 / (2 * (N : ℝ) + 1)) * x ^ (2 * N + 1) * (x ^ 2) ^ k := by
    intro k
    have hN : (0 : ℝ) < 2 * (N : ℝ) + 1 := by positivity
    have h1' : (2 : ℝ) * (1 / (2 * ((k + N : ℕ) : ℝ) + 1)) ≤ 2 / (2 * (N : ℝ) + 1) := by
      rw [← div_eq_mul_one_div]
      apply div_le_div_of_nonneg_left (by norm_num) hN
      push_cast; nlinarith [(Nat.cast_nonneg k : (0 : ℝ) ≤ k)]
    have hpow : x ^ (2 * (k + N) + 1) = x ^ (2 * N + 1) * (x ^ 2) ^ k := by
      rw [← pow_mul]; rw [← pow_add]; congr 1; ring
    calc f (k + N) = (2 * (1 / (2 * ((k + N : ℕ) : ℝ) + 1))) * x ^ (2 * (k + N) + 1) := by
          simp [hf]
      _ ≤ (2 / (2 * (N : ℝ) + 1)) * x ^ (2 * (k + N) + 1) :=
          mul_le_mul_of_nonneg_right h1' (by positivity)
      _ = (2 / (2 * (N : ℝ) + 1)) * x ^ (2 * N + 1) * (x ^ 2) ^ k := by rw [hpow]; ring
  have := hasSum_le hle htail hgeo
  have hinv : (1 - x ^ 2)⁻¹ = 1 / (1 - x ^ 2) := by rw [one_div]
  have h2 : Lf x - ∑ i ∈ range N, f i ≤ 2 * x ^ (2 * N + 1) / ((2 * (N : ℝ) + 1) * (1 - x ^ 2)) := by
    refine this.trans (le_of_eq ?_)
    rw [hinv]; field_simp
  linarith

/-- `L` is monotone on `[0, 1)`. -/
theorem Lf_mono (l x : ℝ) (hl : 0 ≤ l) (hlx : l ≤ x) (hx : x < 1) : Lf l ≤ Lf x := by
  have hl1 : l < 1 := lt_of_le_of_lt hlx hx
  have h1 : (0 : ℝ) < 1 - x := by linarith
  have h2 : (0 : ℝ) < 1 - l := by linarith
  have key : (1 + l) / (1 - l) ≤ (1 + x) / (1 - x) := by
    rw [div_le_div_iff₀ h2 h1]; nlinarith
  unfold Lf
  rw [← Real.log_div (by linarith) h2.ne', ← Real.log_div (by linarith) h1.ne']
  exact Real.log_le_log (by positivity) key

/-- Rational brackets for a square root. -/
theorem sqrt_bracket (r l u : ℝ) (hl0 : 0 ≤ l) (hl : l ^ 2 ≤ r) (hu : r ≤ u ^ 2) (hu0 : 0 ≤ u) :
    l ≤ Real.sqrt r ∧ Real.sqrt r ≤ u := by
  constructor
  · calc l = Real.sqrt (l ^ 2) := (Real.sqrt_sq hl0).symm
      _ ≤ Real.sqrt r := Real.sqrt_le_sqrt hl
  · calc Real.sqrt r ≤ Real.sqrt (u ^ 2) := Real.sqrt_le_sqrt hu
      _ = u := Real.sqrt_sq hu0

/-- `log` of a positive real `ρ` equals `L x` when `(1+x)/(1-x) = ρ`, `|x| < 1`. -/
theorem log_eq_Lf (ρ x : ℝ) (hx0 : 0 ≤ x) (hx1 : x < 1) (h : (1 + x) / (1 - x) = ρ) :
    Real.log ρ = Lf x := by
  have h1 : (0 : ℝ) < 1 - x := by linarith
  unfold Lf
  rw [← h, Real.log_div (by linarith) h1.ne']

/-- Brackets for the base-term factor `sqrt 2 * artanh(sqrt((s0-1)/s0)) / sqrt s0`
at `s0 = (1/2 - 2/10^4) / (9/50)`: lower bound `4243/5000 * S_14(7999/10000) / 2`. -/
theorem base_factor_lower :
    (4243 / 5000 : ℝ) * ((∑ k ∈ range 14, (2 : ℝ) * (1 / (2 * (k : ℝ) + 1)) * (7999 / 10000 : ℝ) ^ (2 * k + 1)) / 2)
      ≤ Real.sqrt 2 * (Lf (Real.sqrt ((((1 : ℝ) / 2 - 2 / 10000) / (9 / 50) - 1) /
          (((1 : ℝ) / 2 - 2 / 10000) / (9 / 50)))) / 2) / Real.sqrt (((1 : ℝ) / 2 - 2 / 10000) / (9 / 50)) := by
  set s0 : ℝ := ((1 : ℝ) / 2 - 2 / 10000) / (9 / 50) with hs0
  have hs0pos : 0 < s0 := by rw [hs0]; norm_num
  have hq : (4243 / 5000 : ℝ) ≤ Real.sqrt 2 / Real.sqrt s0 := by
    rw [← Real.sqrt_div (by norm_num)]
    exact (sqrt_bracket (2 / s0) (4243 / 5000) (8487 / 10000) (by norm_num)
      (by rw [hs0]; norm_num) (by rw [hs0]; norm_num) (by norm_num)).1
  have hx : (7999 / 10000 : ℝ) ≤ Real.sqrt ((s0 - 1) / s0) :=
    (sqrt_bracket ((s0 - 1) / s0) (7999 / 10000) (4 / 5) (by norm_num)
      (by rw [hs0]; norm_num) (by rw [hs0]; norm_num) (by norm_num)).1
  have hxu : Real.sqrt ((s0 - 1) / s0) < 1 := by
    have := (sqrt_bracket ((s0 - 1) / s0) (7999 / 10000) (4 / 5) (by norm_num)
      (by rw [hs0]; norm_num) (by rw [hs0]; norm_num) (by norm_num)).2
    linarith
  have hL : (∑ k ∈ range 14, (2 : ℝ) * (1 / (2 * (k : ℝ) + 1)) * (7999 / 10000 : ℝ) ^ (2 * k + 1))
      ≤ Lf (Real.sqrt ((s0 - 1) / s0)) :=
    (Lf_ge_partial _ (by norm_num) (by norm_num) 14).trans (Lf_mono _ _ (by norm_num) hx hxu)
  have hSnn : 0 ≤ (∑ k ∈ range 14, (2 : ℝ) * (1 / (2 * (k : ℝ) + 1)) * (7999 / 10000 : ℝ) ^ (2 * k + 1)) :=
    Finset.sum_nonneg (fun k _ => by positivity)
  have : Real.sqrt 2 * (Lf (Real.sqrt ((s0 - 1) / s0)) / 2) / Real.sqrt s0
      = (Real.sqrt 2 / Real.sqrt s0) * (Lf (Real.sqrt ((s0 - 1) / s0)) / 2) := by ring
  rw [this]
  apply mul_le_mul hq (by linarith) (by positivity) (by positivity)

/-- `T = 1 - 2 eps` with `eps = 10^-4` (R15 I2 027). -/
noncomputable def T027 : ℝ := 1 - 2 / 10000
/-- `C_0`. -/
noncomputable def C027 : ℝ := 5 / 8 - 2 / 10000
/-- `s_0 = (1/2 - 2 eps)/b`. -/
noncomputable def s027 : ℝ := ((1 : ℝ) / 2 - 2 / 10000) / (9 / 50)
/-- `x_m = T/5`. -/
noncomputable def xm027 : ℝ := T027 / 5
/-- `x_c = 2 C_0 - T`. -/
noncomputable def xc027 : ℝ := 2 * C027 - T027

/-- Normalised base term of 027. -/
noncomputable def base027 : ℝ :=
  4 * (334 / 1000) / (Real.pi * (9 / 50)) *
    (Real.sqrt 2 * (Lf (Real.sqrt ((s027 - 1) / s027)) / 2) / Real.sqrt s027 - 1 / 2)

/-- `I_1`. -/
noncomputable def I1_027 : ℝ := 2 * (334 / 1000) / Real.pi * (1 / (9 / 50) - 1 / xm027)

/-- `I_2`. -/
noncomputable def I2_027 : ℝ :=
  8 * (334 / 1000) / (Real.pi * T027) *
    Real.log (xc027 * (T027 - xm027) / ((T027 - xc027) * xm027))

/-- `I_3`. -/
noncomputable def I3_027 : ℝ :=
  8 * (334 / 1000) / (Real.pi * Real.sqrt (C027 * (T027 - C027))) *
    (Lf (Real.sqrt ((C027 - xc027) / C027)) / 2 - Lf (Real.sqrt ((C027 - 334 / 1000) / C027)) / 2)

/-- Bound on the logarithm in `I_2`. -/
theorem log_rho_upper :
    Real.log (xc027 * (T027 - xm027) / ((T027 - xc027) * xm027)) ≤
      (∑ k ∈ range 5, (2 : ℝ) * (1 / (2 * (k : ℝ) + 1)) * (623 / 4373 : ℝ) ^ (2 * k + 1))
        + 2 * (623 / 4373 : ℝ) ^ (2 * 5 + 1) / ((2 * (5 : ℝ) + 1) * (1 - (623 / 4373 : ℝ) ^ 2)) := by
  have h := log_eq_Lf (xc027 * (T027 - xm027) / ((T027 - xc027) * xm027)) (623 / 4373)
    (by norm_num) (by norm_num) (by simp only [xc027, xm027, C027, T027]; norm_num)
  rw [h]
  exact Lf_le_partial_tail _ (by norm_num) (by norm_num) 5

/-- Bound on the `artanh` difference in `I_3`. -/
theorem artanh_diff_upper :
    Lf (Real.sqrt ((C027 - xc027) / C027)) / 2 - Lf (Real.sqrt ((C027 - 334 / 1000) / C027)) / 2 ≤
      ((∑ k ∈ range 14, (2 : ℝ) * (1 / (2 * (k : ℝ) + 1)) * (1937 / 2500 : ℝ) ^ (2 * k + 1))
        + 2 * (1937 / 2500 : ℝ) ^ (2 * 14 + 1) / ((2 * (14 : ℝ) + 1) * (1 - (1937 / 2500 : ℝ) ^ 2))) / 2
      - (∑ k ∈ range 14, (2 : ℝ) * (1 / (2 * (k : ℝ) + 1)) * (3411 / 5000 : ℝ) ^ (2 * k + 1)) / 2 := by
  have hA := sqrt_bracket ((C027 - xc027) / C027) (7747 / 10000) (1937 / 2500) (by norm_num)
    (by simp only [C027, xc027, T027]; norm_num) (by simp only [C027, xc027, T027]; norm_num) (by norm_num)
  have hB := sqrt_bracket ((C027 - 334 / 1000) / C027) (3411 / 5000) (6823 / 10000) (by norm_num)
    (by simp only [C027]; norm_num) (by simp only [C027]; norm_num) (by norm_num)
  have hAu : Lf (Real.sqrt ((C027 - xc027) / C027)) ≤
      (∑ k ∈ range 14, (2 : ℝ) * (1 / (2 * (k : ℝ) + 1)) * (1937 / 2500 : ℝ) ^ (2 * k + 1))
        + 2 * (1937 / 2500 : ℝ) ^ (2 * 14 + 1) / ((2 * (14 : ℝ) + 1) * (1 - (1937 / 2500 : ℝ) ^ 2)) :=
    (Lf_mono _ _ (Real.sqrt_nonneg _) hA.2 (by norm_num)).trans
      (Lf_le_partial_tail _ (by norm_num) (by norm_num) 14)
  have hBl : (∑ k ∈ range 14, (2 : ℝ) * (1 / (2 * (k : ℝ) + 1)) * (3411 / 5000 : ℝ) ^ (2 * k + 1))
      ≤ Lf (Real.sqrt ((C027 - 334 / 1000) / C027)) :=
    (Lf_ge_partial _ (by norm_num) (by norm_num) 14).trans
      (Lf_mono _ _ (by norm_num) hB.1 (by linarith [hB.2]))
  linarith

/-- `pi` brackets used below (`pi_gt_d6`, `pi_lt_d6`). -/
theorem pi_bracket : (3141592 / 1000000 : ℝ) < Real.pi ∧ Real.pi < 3141593 / 1000000 := by
  constructor
  · have := Real.pi_gt_d6; linarith
  · have := Real.pi_lt_d6; linarith

/-- Lower bound for the normalised base term. -/
theorem base027_lower :
    4 * (334 / 1000 : ℝ) / ((3141593 / 1000000) * (9 / 50)) *
      ((4243 / 5000 : ℝ) * ((∑ k ∈ range 14, (2 : ℝ) * (1 / (2 * (k : ℝ) + 1)) *
        (7999 / 10000 : ℝ) ^ (2 * k + 1)) / 2) - 1 / 2) ≤ base027 := by
  have hP := base_factor_lower
  have hπ := pi_bracket
  have hpos : (0 : ℝ) < 4243 / 5000 * ((∑ k ∈ range 14, (2 : ℝ) * (1 / (2 * (k : ℝ) + 1)) *
        (7999 / 10000 : ℝ) ^ (2 * k + 1)) / 2) - 1 / 2 := by
    norm_num [Finset.sum_range_succ]
  unfold base027
  have hc : 4 * (334 / 1000 : ℝ) / ((3141593 / 1000000) * (9 / 50)) ≤
      4 * (334 / 1000) / (Real.pi * (9 / 50)) := by
    apply div_le_div_of_nonneg_left (by norm_num) (by positivity)
    nlinarith [hπ.2]
  have hP' : (4243 / 5000 : ℝ) * ((∑ k ∈ range 14, (2 : ℝ) * (1 / (2 * (k : ℝ) + 1)) *
        (7999 / 10000 : ℝ) ^ (2 * k + 1)) / 2) - 1 / 2 ≤
      Real.sqrt 2 * (Lf (Real.sqrt ((s027 - 1) / s027)) / 2) / Real.sqrt s027 - 1 / 2 := by
    have : s027 = ((1 : ℝ) / 2 - 2 / 10000) / (9 / 50) := rfl
    rw [this]; linarith [hP]
  exact mul_le_mul hc hP' hpos.le (by positivity)

/-- The sum `I1 + I2 + I3` is bounded by explicit rationals. -/
theorem sub027_upper :
    I1_027 + I2_027 + I3_027 ≤
      2 * (334 / 1000 : ℝ) / (3141592 / 1000000) * (1 / (9 / 50) - 1 / xm027)
      + 8 * (334 / 1000 : ℝ) / ((3141592 / 1000000) * T027) *
          ((∑ k ∈ range 5, (2 : ℝ) * (1 / (2 * (k : ℝ) + 1)) * (623 / 4373 : ℝ) ^ (2 * k + 1))
            + 2 * (623 / 4373 : ℝ) ^ (2 * 5 + 1) / ((2 * (5 : ℝ) + 1) * (1 - (623 / 4373 : ℝ) ^ 2)))
      + 8 * (334 / 1000 : ℝ) / ((3141592 / 1000000) * (121 / 250)) *
          (((∑ k ∈ range 14, (2 : ℝ) * (1 / (2 * (k : ℝ) + 1)) * (1937 / 2500 : ℝ) ^ (2 * k + 1))
            + 2 * (1937 / 2500 : ℝ) ^ (2 * 14 + 1) / ((2 * (14 : ℝ) + 1) * (1 - (1937 / 2500 : ℝ) ^ 2))) / 2
          - (∑ k ∈ range 14, (2 : ℝ) * (1 / (2 * (k : ℝ) + 1)) * (3411 / 5000 : ℝ) ^ (2 * k + 1)) / 2) := by
  have hπ := pi_bracket
  have hπpos : (0 : ℝ) < Real.pi := by linarith [hπ.1]
  have hT : (0 : ℝ) < T027 := by simp only [T027]; norm_num
  have hxm : (0 : ℝ) < 1 / (9 / 50) - 1 / xm027 := by simp only [xm027, T027]; norm_num
  -- I1
  have h1 : I1_027 ≤ 2 * (334 / 1000 : ℝ) / (3141592 / 1000000) * (1 / (9 / 50) - 1 / xm027) := by
    unfold I1_027
    apply mul_le_mul_of_nonneg_right _ hxm.le
    apply div_le_div_of_nonneg_left (by norm_num) (by norm_num) hπ.1.le
  -- I2
  have hlog := log_rho_upper
  have hlogup_nn : (0 : ℝ) ≤ (∑ k ∈ range 5, (2 : ℝ) * (1 / (2 * (k : ℝ) + 1)) * (623 / 4373 : ℝ) ^ (2 * k + 1))
            + 2 * (623 / 4373 : ℝ) ^ (2 * 5 + 1) / ((2 * (5 : ℝ) + 1) * (1 - (623 / 4373 : ℝ) ^ 2)) := by
    norm_num [Finset.sum_range_succ]
  have h2 : I2_027 ≤ 8 * (334 / 1000 : ℝ) / ((3141592 / 1000000) * T027) *
          ((∑ k ∈ range 5, (2 : ℝ) * (1 / (2 * (k : ℝ) + 1)) * (623 / 4373 : ℝ) ^ (2 * k + 1))
            + 2 * (623 / 4373 : ℝ) ^ (2 * 5 + 1) / ((2 * (5 : ℝ) + 1) * (1 - (623 / 4373 : ℝ) ^ 2))) := by
    unfold I2_027
    have hc : 8 * (334 / 1000 : ℝ) / (Real.pi * T027) ≤ 8 * (334 / 1000 : ℝ) / ((3141592 / 1000000) * T027) := by
      apply div_le_div_of_nonneg_left (by norm_num) (by positivity)
      exact mul_le_mul_of_nonneg_right hπ.1.le hT.le
    have hc0 : (0 : ℝ) ≤ 8 * (334 / 1000 : ℝ) / (Real.pi * T027) := by positivity
    calc 8 * (334 / 1000 : ℝ) / (Real.pi * T027) * Real.log (xc027 * (T027 - xm027) / ((T027 - xc027) * xm027))
        ≤ 8 * (334 / 1000 : ℝ) / (Real.pi * T027) * _ := mul_le_mul_of_nonneg_left hlog hc0
      _ ≤ _ := mul_le_mul_of_nonneg_right hc hlogup_nn
  -- I3
  have hD := artanh_diff_upper
  have hA := sqrt_bracket ((C027 - xc027) / C027) (7747 / 10000) (1937 / 2500) (by norm_num)
    (by simp only [C027, xc027, T027]; norm_num) (by simp only [C027, xc027, T027]; norm_num) (by norm_num)
  have hB := sqrt_bracket ((C027 - 334 / 1000) / C027) (3411 / 5000) (6823 / 10000) (by norm_num)
    (by simp only [C027]; norm_num) (by simp only [C027]; norm_num) (by norm_num)
  have hDnn : 0 ≤ Lf (Real.sqrt ((C027 - xc027) / C027)) / 2 - Lf (Real.sqrt ((C027 - 334 / 1000) / C027)) / 2 := by
    have hle : Real.sqrt ((C027 - 334 / 1000) / C027) ≤ Real.sqrt ((C027 - xc027) / C027) := by
      apply Real.sqrt_le_sqrt
      simp only [C027, xc027, T027]; norm_num
    have := Lf_mono _ _ (Real.sqrt_nonneg _) hle (by linarith [hA.2])
    linarith
  have hcl : (121 / 250 : ℝ) ≤ Real.sqrt (C027 * (T027 - C027)) :=
    (sqrt_bracket (C027 * (T027 - C027)) (121 / 250) (4841 / 10000) (by norm_num)
      (by simp only [C027, T027]; norm_num) (by simp only [C027, T027]; norm_num) (by norm_num)).1
  have h3 : I3_027 ≤ 8 * (334 / 1000 : ℝ) / ((3141592 / 1000000) * (121 / 250)) *
          (((∑ k ∈ range 14, (2 : ℝ) * (1 / (2 * (k : ℝ) + 1)) * (1937 / 2500 : ℝ) ^ (2 * k + 1))
            + 2 * (1937 / 2500 : ℝ) ^ (2 * 14 + 1) / ((2 * (14 : ℝ) + 1) * (1 - (1937 / 2500 : ℝ) ^ 2))) / 2
          - (∑ k ∈ range 14, (2 : ℝ) * (1 / (2 * (k : ℝ) + 1)) * (3411 / 5000 : ℝ) ^ (2 * k + 1)) / 2) := by
    unfold I3_027
    have hc : 8 * (334 / 1000 : ℝ) / (Real.pi * Real.sqrt (C027 * (T027 - C027))) ≤
        8 * (334 / 1000 : ℝ) / ((3141592 / 1000000) * (121 / 250)) := by
      apply div_le_div_of_nonneg_left (by norm_num) (by norm_num)
      exact mul_le_mul hπ.1.le hcl (by norm_num) hπpos.le
    have hc0 : (0 : ℝ) ≤ 8 * (334 / 1000 : ℝ) / (Real.pi * Real.sqrt (C027 * (T027 - C027))) := by positivity
    exact mul_le_mul hc hD hDnn (by norm_num)
  linarith

/-- **R15 I2 027, arithmetic certificate.** `0.999 base - 1.001 (I1 + I2 + I3 + up) > 0` with
`up = .30525` (the Lean-checked bound of `Conf2Round15`). -/
theorem margin_027 :
    0 < 999 / 1000 * base027 - 1001 / 1000 * (I1_027 + I2_027 + I3_027 + 30525 / 100000) := by
  have hb := base027_lower
  have hs := sub027_upper
  have hnum : 0 < 999 / 1000 * (4 * (334 / 1000 : ℝ) / ((3141593 / 1000000) * (9 / 50)) *
      ((4243 / 5000 : ℝ) * ((∑ k ∈ range 14, (2 : ℝ) * (1 / (2 * (k : ℝ) + 1)) *
        (7999 / 10000 : ℝ) ^ (2 * k + 1)) / 2) - 1 / 2))
      - 1001 / 1000 * (
      (2 * (334 / 1000 : ℝ) / (3141592 / 1000000) * (1 / (9 / 50) - 1 / xm027)
      + 8 * (334 / 1000 : ℝ) / ((3141592 / 1000000) * T027) *
          ((∑ k ∈ range 5, (2 : ℝ) * (1 / (2 * (k : ℝ) + 1)) * (623 / 4373 : ℝ) ^ (2 * k + 1))
            + 2 * (623 / 4373 : ℝ) ^ (2 * 5 + 1) / ((2 * (5 : ℝ) + 1) * (1 - (623 / 4373 : ℝ) ^ 2)))
      + 8 * (334 / 1000 : ℝ) / ((3141592 / 1000000) * (121 / 250)) *
          (((∑ k ∈ range 14, (2 : ℝ) * (1 / (2 * (k : ℝ) + 1)) * (1937 / 2500 : ℝ) ^ (2 * k + 1))
            + 2 * (1937 / 2500 : ℝ) ^ (2 * 14 + 1) / ((2 * (14 : ℝ) + 1) * (1 - (1937 / 2500 : ℝ) ^ 2))) / 2
          - (∑ k ∈ range 14, (2 : ℝ) * (1 / (2 * (k : ℝ) + 1)) * (3411 / 5000 : ℝ) ^ (2 * k + 1)) / 2))
      + 30525 / 100000) := by
    simp only [xm027, T027]
    norm_num [Finset.sum_range_succ]
  linarith

/-! ### Arithmetic of `fourthlinear.pdf` (Brandon's draft, room 001)

Only the closing arithmetic of Sections 3 to 5 and the Theorem 1 constants.  The theorem itself
rests on two statements from `absolute.pdf`, which none of us has; nothing here checks them. -/

/-- Section 3: `0.4208 - (8/7)(0.4205 (0.178 * 3/2 + 0.024 * 9/4)) < 0.26654`. -/
theorem fl_gap_sum :
    (4208 / 10000 : ℚ) - (8 / 7) * ((4205 / 10000) * ((178 / 1000) * (3 / 2) + (24 / 1000) * (9 / 4)))
      < 26654 / 100000 := by
  norm_num

/-- Section 5: `(7/(3 pi)) 0.26654 (10^-4 + 1.000001 sqrt 2 / pi * 4.049) < 0.6015^2`,
so `I_{j+2} <= 0.6015 (8/9)^(j/2)`; the exact value is `.36085`, and with `sqrt 2 <= 1.4143` the certified bound is `.361`. -/
theorem fl_Isq_bound :
    7 / (3 * Real.pi) * (26654 / 100000) *
        (1 / 10000 + 1000001 / 1000000 * Real.sqrt 2 / Real.pi * (4049 / 1000))
      < 361 / 1000 := by
  have hπ := pi_bracket
  have hs2 : Real.sqrt 2 ≤ 14143 / 10000 :=
    (sqrt_bracket 2 1 (14143 / 10000) (by norm_num) (by norm_num) (by norm_num) (by norm_num)).2
  have hπpos : (0 : ℝ) < Real.pi := by linarith [hπ.1]
  have h1 : 1000001 / 1000000 * Real.sqrt 2 / Real.pi * (4049 / 1000) ≤
      1000001 / 1000000 * (14143 / 10000) / (3141592 / 1000000) * (4049 / 1000) := by
    gcongr
    exact hπ.1.le
  have h2 : 7 / (3 * Real.pi) ≤ 7 / (3 * (3141592 / 1000000)) := by
    apply div_le_div_of_nonneg_left (by norm_num) (by positivity)
    linarith [hπ.1]
  have h3 : (0 : ℝ) ≤ 1 / 10000 + 1000001 / 1000000 * Real.sqrt 2 / Real.pi * (4049 / 1000) := by positivity
  calc 7 / (3 * Real.pi) * (26654 / 100000) *
        (1 / 10000 + 1000001 / 1000000 * Real.sqrt 2 / Real.pi * (4049 / 1000))
      ≤ 7 / (3 * (3141592 / 1000000)) * (26654 / 100000) *
        (1 / 10000 + 1000001 / 1000000 * (14143 / 10000) / (3141592 / 1000000) * (4049 / 1000)) := by
        gcongr
    _ < 361 / 1000 := by norm_num

/-- The squared constant `0.6015^2 = 0.36180225` exceeds `.361`, the bound of `fl_Isq_bound`. -/
theorem fl_Isq_vs_square : (361 / 1000 : ℚ) < (6015 / 10000) ^ 2 := by norm_num

/-- Closing geometric sum: `2 * 0.6015 * 9 = 10.827`. -/
theorem fl_constant : 2 * (6015 / 10000 : ℚ) * 9 = 10827 / 1000 := by norm_num

/-- Theorem 1 at `K = 100`: `10.827 (8/9)^50 + 10^-20 < 0.02999`. -/
theorem fl_K100 : (10827 / 1000 : ℚ) * (8 / 9) ^ 50 + 1 / 10 ^ 20 < 2999 / 100000 := by norm_num

/-- Theorem 1 at `K = 144`: `10.827 (8/9)^72 + 10^-20 < 0.00225`. -/
theorem fl_K144 : (10827 / 1000 : ℚ) * (8 / 9) ^ 72 + 1 / 10 ^ 20 < 225 / 100000 := by norm_num

/-- The consequence for twins: `S_100 <= 1.96` and error `< 0.02999` give `T/N >= 0.01001`. -/
theorem fl_twin_margin : (2 : ℚ) - 196 / 100 - 2999 / 100000 = 1001 / 100000 := by norm_num

/-! ### `up_crude <= 0.30525` (room 007, self-contained) -/

/-- `up_crude = (3a/4) sqrt (8 (a/(a - 2 eps))^3) (2 - pi/2)` with `a = 167/500`, `eps = 1/10000`. -/
noncomputable def up_crude : ℝ :=
  (3 * (167 / 500) / 4) * Real.sqrt (8 * ((167 / 500) / (167 / 500 - 2 / 10000)) ^ 3)
    * (2 - Real.pi / 2)

/-- The crude upper constant of the `B` ladder is below `0.30525` (its value is `0.304377`). -/
theorem up_crude_le : up_crude < 30525 / 100000 := by
  have hs : Real.sqrt (8 * ((167 / 500 : ℝ) / (167 / 500 - 2 / 10000)) ^ 3) ≤ 2831 / 1000 :=
    (sqrt_bracket _ 0 (2831 / 1000) le_rfl (by norm_num) (by norm_num) (by norm_num)).2
  have hpi := pi_bracket.1
  have hs0 := Real.sqrt_nonneg (8 * ((167 / 500 : ℝ) / (167 / 500 - 2 / 10000)) ^ 3)
  unfold up_crude
  have h2 : (0 : ℝ) < 2 - Real.pi / 2 := by linarith [pi_bracket.2]
  calc (3 * (167 / 500 : ℝ) / 4) * Real.sqrt (8 * ((167 / 500 : ℝ) / (167 / 500 - 2 / 10000)) ^ 3)
        * (2 - Real.pi / 2)
      ≤ (3 * (167 / 500 : ℝ) / 4) * (2831 / 1000) * (2 - 3141592 / 1000000 / 2) := by
        gcongr
    _ < 30525 / 100000 := by norm_num

/-! ### The `4.091929` lock: series for `g(t) = exp(-t/2) I_0(t/2)` -/

/-- Absolute value of the `n`-th coefficient of `g`: `C(2n,n) t^n / (4^n n!)`. -/
noncomputable def gabs (n : ℕ) (t : ℝ) : ℝ :=
  (Nat.centralBinom n : ℝ) / (4 ^ n * (n.factorial : ℝ)) * t ^ n

/-- The signed `n`-th term of `g`. -/
noncomputable def gc (n : ℕ) (t : ℝ) : ℝ := (-1) ^ n * gabs n t

/-- The sum of the series `g(t) = sum (-1)^n C(2n,n) t^n / (4^n n!)`. -/
noncomputable def gS (t : ℝ) : ℝ := ∑' n, gc n t

/-- Consecutive absolute terms: `gabs (n+1) t = gabs n t * (2n+1) t / (2 (n+1)^2)`. -/
theorem gabs_succ (n : ℕ) (t : ℝ) :
    gabs (n + 1) t = gabs n t * ((2 * (n : ℝ) + 1) / (2 * ((n : ℝ) + 1) ^ 2) * t) := by
  have h := Nat.succ_mul_centralBinom_succ n
  have h' : ((n : ℝ) + 1) * (Nat.centralBinom (n + 1) : ℝ) = 2 * (2 * (n : ℝ) + 1) * (Nat.centralBinom n : ℝ) := by
    exact_mod_cast h
  have hn : (n : ℝ) + 1 ≠ 0 := by positivity
  have hcb : (Nat.centralBinom (n + 1) : ℝ) = 2 * (2 * (n : ℝ) + 1) * (Nat.centralBinom n : ℝ) / ((n : ℝ) + 1) := by
    field_simp; linarith
  unfold gabs
  rw [hcb, Nat.factorial_succ]
  push_cast
  field_simp
  ring

/-- `gabs` is nonnegative for `t ≥ 0`. -/
theorem gabs_nonneg (n : ℕ) (t : ℝ) (ht : 0 ≤ t) : 0 ≤ gabs n t := by
  unfold gabs; positivity

/-- Geometric tail control: `|g(t) - (first N terms)| <= gabs N t / (1 - r)`. -/
theorem g_tail (t r : ℝ) (N : ℕ) (ht : 0 ≤ t) (hr0 : 0 ≤ r) (hr1 : r < 1)
    (hrat : ∀ n : ℕ, N ≤ n → (2 * (n : ℝ) + 1) / (2 * ((n : ℝ) + 1) ^ 2) * t ≤ r) :
    |gS t - ∑ n ∈ range N, gc n t| ≤ gabs N t / (1 - r) := by
  have hstep : ∀ n : ℕ, N ≤ n → gabs (n + 1) t ≤ r * gabs n t := by
    intro n hn
    rw [gabs_succ]
    have := gabs_nonneg n t ht
    nlinarith [hrat n hn]
  have hnorm : ∀ n, ‖gc n t‖ = gabs n t := by
    intro n
    unfold gc
    rw [norm_mul, norm_pow, norm_neg, norm_one, one_pow, one_mul,
      Real.norm_of_nonneg (gabs_nonneg n t ht)]
  have hsum : Summable (fun n => gc n t) := by
    refine summable_of_ratio_norm_eventually_le (r := r) hr1 ?_
    filter_upwards [Filter.eventually_ge_atTop N] with n hn
    rw [hnorm, hnorm]; exact hstep n hn
  have hs : HasSum (fun n => gc n t) (gS t) := hsum.hasSum
  have htail : HasSum (fun k => gc (k + N) t) (gS t - ∑ i ∈ range N, gc i t) :=
    (hasSum_nat_add_iff' N).mpr hs
  have hbound : ∀ k : ℕ, gabs (k + N) t ≤ gabs N t * r ^ k := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      have h1 := hstep (k + N) (by omega)
      calc gabs (k + 1 + N) t = gabs (k + N + 1) t := by rw [show k + 1 + N = k + N + 1 by ring]
        _ ≤ r * gabs (k + N) t := h1
        _ ≤ r * (gabs N t * r ^ k) := by gcongr
        _ = gabs N t * r ^ (k + 1) := by ring
  have hgeo : HasSum (fun k : ℕ => gabs N t * r ^ k) (gabs N t * (1 - r)⁻¹) :=
    (hasSum_geometric_of_lt_one hr0 hr1).mul_left _
  have := htail.norm_le_of_bounded hgeo (fun k => by rw [hnorm]; exact hbound k)
  rw [Real.norm_eq_abs] at this
  rw [div_eq_mul_inv, mul_comm]
  simpa [mul_comm] using this

/-- At `a_lo = 1753684/10^6` the series exceeds `1/2`: `g(a_lo) > 1/2`. -/
theorem g_lo_gt_half : (1 : ℝ) / 2 < gS (1753684 / 1000000) := by
  have h := g_tail (1753684 / 1000000) (12 / 100) 14 (by norm_num) (by norm_num) (by norm_num)
    (by
      intro n hn
      have hn' : (14 : ℝ) ≤ n := by exact_mod_cast hn
      have hpos : (0 : ℝ) < 2 * ((n : ℝ) + 1) ^ 2 := by positivity
      rw [div_mul_eq_mul_div, div_le_iff₀ hpos]
      nlinarith)
  have h2 := (abs_le.mp h).1
  have h3 : (1 : ℝ) / 2 < (∑ n ∈ range 14, gc n (1753684 / 1000000)) -
      gabs 14 (1753684 / 1000000) / (1 - 12 / 100) := by
    simp only [gc, gabs, Finset.sum_range_succ, Nat.centralBinom_eq_two_mul_choose]
    norm_num [Nat.choose_eq_factorial_div_factorial, Nat.factorial]
  linarith

/-- At `a_hi = 17536842/10^7` the series is below `1/2`: `g(a_hi) < 1/2`. -/
theorem g_hi_lt_half : gS (17536842 / 10000000) < (1 : ℝ) / 2 := by
  have h := g_tail (17536842 / 10000000) (12 / 100) 15 (by norm_num) (by norm_num) (by norm_num)
    (by
      intro n hn
      have hn' : (15 : ℝ) ≤ n := by exact_mod_cast hn
      have hpos : (0 : ℝ) < 2 * ((n : ℝ) + 1) ^ 2 := by positivity
      rw [div_mul_eq_mul_div, div_le_iff₀ hpos]
      nlinarith)
  have h2 := (abs_le.mp h).2
  have h3 : (∑ n ∈ range 15, gc n (17536842 / 10000000)) +
      gabs 15 (17536842 / 10000000) / (1 - 12 / 100) < (1 : ℝ) / 2 := by
    simp only [gc, gabs, Finset.sum_range_succ, Nat.centralBinom_eq_two_mul_choose]
    norm_num [Nat.choose_eq_factorial_div_factorial, Nat.factorial]
  linarith

/-- The lock: with `a_lo < a_* < a_hi` (the root of `g = 1/2`, `g` decreasing), the sealed
statement is `4.091929 < 7 a_lo / 3` and `7 a_hi / 3 < 4.091930`. -/
theorem lock_4091929 :
    (4091929 / 1000000 : ℝ) < 7 * (1753684 / 1000000) / 3 ∧
    7 * (17536842 / 10000000) / 3 < (409193 / 100000 : ℝ) := by
  constructor <;> norm_num

/-! ### Antiderivatives of room 027: `I_1`, `I_2`, `I_3` as integrals -/

open intervalIntegral in
/-- `I_1 = int_b^{x_m} 2a/(pi x^2) dx`, by the antiderivative `-2a/(pi x)`. -/
theorem I1_integral :
    ∫ x in (9 / 50 : ℝ)..xm027, 2 * (334 / 1000) / (Real.pi * x ^ 2) = I1_027 := by
  have hxm : (9 / 50 : ℝ) ≤ xm027 := by unfold xm027 T027; norm_num
  have hpi := Real.pi_pos
  have hd : ∀ x ∈ Set.uIcc (9 / 50 : ℝ) xm027,
      HasDerivAt (fun x : ℝ => -(2 * (334 / 1000) / Real.pi) * x⁻¹)
        (2 * (334 / 1000) / (Real.pi * x ^ 2)) x := by
    intro x hx
    rw [Set.uIcc_of_le hxm] at hx
    have hx0 : x ≠ 0 := by have := hx.1; positivity
    have := (hasDerivAt_inv hx0).const_mul (-(2 * (334 / 1000) / Real.pi))
    refine this.congr_deriv ?_
    field_simp
  have hint : IntervalIntegrable (fun x : ℝ => 2 * (334 / 1000) / (Real.pi * x ^ 2)) MeasureTheory.volume
      (9 / 50 : ℝ) xm027 := by
    apply ContinuousOn.intervalIntegrable
    rw [Set.uIcc_of_le hxm]
    intro x hx
    have hx0 : 0 < x := by have := hx.1; linarith
    exact (continuousAt_const.div (continuousAt_const.mul (continuousAt_id.pow 2))
      (mul_pos hpi (pow_pos hx0 2)).ne').continuousWithinAt
  rw [integral_eq_sub_of_hasDerivAt hd hint]
  unfold I1_027
  field_simp
  ring

open intervalIntegral in
/-- `I_2 = int_{x_m}^{x_c} 8a/(pi x (T - x)) dx`, by the antiderivative
`(8a/(pi T)) (log x - log (T - x))`. -/
theorem I2_integral :
    ∫ x in xm027..xc027, 8 * (334 / 1000) / (Real.pi * (x * (T027 - x))) = I2_027 := by
  have hmc : xm027 ≤ xc027 := by unfold xm027 xc027 C027 T027; norm_num
  have hpi := Real.pi_pos
  have hT : (0 : ℝ) < T027 := by unfold T027; norm_num
  have hxm0 : 0 < xm027 := by unfold xm027 T027; norm_num
  have hcT : xc027 < T027 := by unfold xc027 C027 T027; norm_num
  have hd : ∀ x ∈ Set.uIcc xm027 xc027,
      HasDerivAt (fun x : ℝ => 8 * (334 / 1000) / (Real.pi * T027) * (Real.log x - Real.log (T027 - x)))
        (8 * (334 / 1000) / (Real.pi * (x * (T027 - x)))) x := by
    intro x hx
    rw [Set.uIcc_of_le hmc] at hx
    have hx0 : 0 < x := lt_of_lt_of_le hxm0 hx.1
    have hxT : 0 < T027 - x := by linarith [hx.2]
    have h1 : HasDerivAt Real.log x⁻¹ x := Real.hasDerivAt_log hx0.ne'
    have h2 : HasDerivAt (fun x : ℝ => Real.log (T027 - x)) (-1 / (T027 - x)) x := by
      have := ((hasDerivAt_id x).const_sub T027).log hxT.ne'
      simpa using this
    have := (h1.sub h2).const_mul (8 * (334 / 1000) / (Real.pi * T027))
    refine this.congr_deriv ?_
    field_simp
    ring
  have hint : IntervalIntegrable (fun x : ℝ => 8 * (334 / 1000) / (Real.pi * (x * (T027 - x))))
      MeasureTheory.volume xm027 xc027 := by
    apply ContinuousOn.intervalIntegrable
    rw [Set.uIcc_of_le hmc]
    intro x hx
    have hx0 : 0 < x := lt_of_lt_of_le hxm0 hx.1
    have hxT : 0 < T027 - x := by linarith [hx.2]
    exact (continuousAt_const.div (continuousAt_const.mul
      (continuousAt_id.mul (continuousAt_const.sub continuousAt_id)))
      (mul_pos hpi (mul_pos hx0 hxT)).ne').continuousWithinAt
  rw [integral_eq_sub_of_hasDerivAt hd hint]
  unfold I2_027
  have hxc0 : 0 < xc027 := by unfold xc027 C027 T027; norm_num
  have hTm : 0 < T027 - xm027 := by linarith
  have hTc : 0 < T027 - xc027 := by linarith
  have hlog : Real.log (xc027 * (T027 - xm027) / ((T027 - xc027) * xm027))
      = (Real.log xc027 - Real.log (T027 - xc027)) - (Real.log xm027 - Real.log (T027 - xm027)) := by
    rw [Real.log_div (by positivity) (by positivity), Real.log_mul hxc0.ne' hTm.ne',
      Real.log_mul hTc.ne' hxm0.ne']
    ring
  rw [hlog]
  ring

/-- Derivative of `L (sqrt ((C - x)/C))`: it is `-1 / (x sqrt ((C - x)/C))` for `0 < x < C`. -/
theorem Lu_hasDerivAt (C x : ℝ) (hC : 0 < C) (hx : 0 < x) (hxC : x < C) :
    HasDerivAt (fun y : ℝ => Lf (Real.sqrt ((C - y) / C)))
      (-1 / (x * Real.sqrt ((C - x) / C))) x := by
  have hq : 0 < (C - x) / C := div_pos (by linarith) hC
  have hu : 0 < Real.sqrt ((C - x) / C) := Real.sqrt_pos.mpr hq
  have hu2 : Real.sqrt ((C - x) / C) ^ 2 = (C - x) / C := Real.sq_sqrt hq.le
  have hu1 : Real.sqrt ((C - x) / C) < 1 := by
    have : (C - x) / C < 1 := by rw [div_lt_one hC]; linarith
    calc Real.sqrt ((C - x) / C) < Real.sqrt 1 := Real.sqrt_lt_sqrt hq.le this
      _ = 1 := Real.sqrt_one
  have hin : HasDerivAt (fun y : ℝ => (C - y) / C) (-1 / C) x := by
    have := ((hasDerivAt_id x).const_sub C).div_const C
    simpa using this
  have hsq := hin.sqrt hq.ne'
  have h1 := (hsq.const_add 1).log (by linarith)
  have h2 := (hsq.const_sub 1).log (by linarith)
  have := h1.sub h2
  unfold Lf
  refine this.congr_deriv ?_
  set u := Real.sqrt ((C - x) / C) with hudef
  have hxC' : x = C * (1 - u ^ 2) := by rw [hu2]; field_simp; ring
  have h1u : (1 - u) ≠ 0 := by linarith
  have h1u' : (1 + u) ≠ 0 := by linarith
  have hxne : x ≠ 0 := hx.ne'
  have hCne : C ≠ 0 := hC.ne'
  field_simp
  rw [hxC']
  field_simp
  ring

open intervalIntegral in
/-- `I_3`: `int_{x_c}^{a} 4a/(pi sqrt(T - C)) dx / (x sqrt (C - x))` equals the closed form with
`L` (here the generic statement; `I3_027` is the instance `a = 334/1000`). -/
theorem I3_integral (C T xc a : ℝ) (hC : 0 < C) (hCT : C < T) (hxc : 0 < xc) (hxa : xc ≤ a)
    (haC : a < C) :
    ∫ x in xc..a, 4 * (334 / 1000) / (Real.pi * Real.sqrt (T - C)) * (1 / (x * Real.sqrt (C - x)))
      = 8 * (334 / 1000) / (Real.pi * Real.sqrt (C * (T - C))) *
        (Lf (Real.sqrt ((C - xc) / C)) / 2 - Lf (Real.sqrt ((C - a) / C)) / 2) := by
  have hpi := Real.pi_pos
  have hTC : 0 < T - C := by linarith
  have hsTC : 0 < Real.sqrt (T - C) := Real.sqrt_pos.mpr hTC
  have hsC : 0 < Real.sqrt C := Real.sqrt_pos.mpr hC
  have hK : 8 * (334 / 1000) / (Real.pi * Real.sqrt (C * (T - C))) =
      2 * (4 * (334 / 1000) / (Real.pi * Real.sqrt (T - C)) / Real.sqrt C) := by
    rw [Real.sqrt_mul hC.le]; field_simp; ring
  set K := 4 * (334 / 1000) / (Real.pi * Real.sqrt (T - C)) / Real.sqrt C with hKdef
  have hd : ∀ x ∈ Set.uIcc xc a,
      HasDerivAt (fun y : ℝ => -K * Lf (Real.sqrt ((C - y) / C)))
        (4 * (334 / 1000) / (Real.pi * Real.sqrt (T - C)) * (1 / (x * Real.sqrt (C - x)))) x := by
    intro x hx
    rw [Set.uIcc_of_le hxa] at hx
    have hx0 : 0 < x := lt_of_lt_of_le hxc hx.1
    have hxC : x < C := lt_of_le_of_lt hx.2 haC
    have := (Lu_hasDerivAt C x hC hx0 hxC).const_mul (-K)
    refine this.congr_deriv ?_
    have hq : 0 < (C - x) / C := div_pos (by linarith) hC
    have hsq : Real.sqrt ((C - x) / C) = Real.sqrt (C - x) / Real.sqrt C :=
      Real.sqrt_div (by linarith) C
    have hsx : 0 < Real.sqrt (C - x) := Real.sqrt_pos.mpr (by linarith)
    rw [hsq, hKdef]
    field_simp
  have hint : IntervalIntegrable
      (fun x : ℝ => 4 * (334 / 1000) / (Real.pi * Real.sqrt (T - C)) * (1 / (x * Real.sqrt (C - x))))
      MeasureTheory.volume xc a := by
    apply ContinuousOn.intervalIntegrable
    rw [Set.uIcc_of_le hxa]
    intro x hx
    have hx0 : 0 < x := lt_of_lt_of_le hxc hx.1
    have hxC : x < C := lt_of_le_of_lt hx.2 haC
    have hsx : 0 < Real.sqrt (C - x) := Real.sqrt_pos.mpr (by linarith)
    have hcont : ContinuousAt (fun y : ℝ => y * Real.sqrt (C - y)) x :=
      continuousAt_id.mul ((continuousAt_const.sub continuousAt_id).sqrt)
    exact (continuousAt_const.mul (continuousAt_const.div hcont (mul_pos hx0 hsx).ne')).continuousWithinAt
  rw [integral_eq_sub_of_hasDerivAt hd hint, hK]
  ring

/-- The room 027 instance: the `I_3` integral equals `I3_027` (all side conditions are
rational inequalities). -/
theorem I3_integral_027 :
    ∫ x in xc027..(334 / 1000 : ℝ),
      4 * (334 / 1000) / (Real.pi * Real.sqrt (T027 - C027)) * (1 / (x * Real.sqrt (C027 - x)))
      = I3_027 := by
  have := I3_integral C027 T027 xc027 (334 / 1000) (by unfold C027; norm_num)
    (by unfold C027 T027; norm_num) (by unfold xc027 C027 T027; norm_num)
    (by unfold xc027 C027 T027; norm_num) (by unfold C027; norm_num)
  rw [this]
  unfold I3_027
  rfl

/-- Endpoint values quoted in room 007: `u(x_c)^2 = 1875/3124`, `u(a)^2 = 727/1562`,
`C_0 (T - C_0) = 2343/10000`. -/
theorem endpoint_values_027 :
    (C027 - xc027) / C027 = 1875 / 3124 ∧ (C027 - 334 / 1000) / C027 = 727 / 1562 ∧
      C027 * (T027 - C027) = 2343 / 10000 := by
  simp only [xc027, C027, T027]
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-! ### `C_1 > 0.178` of `fourthlinear.pdf` (Section 3), exactly
-/

/-- Antiderivative in `t = sqrt u` for the integrand of `C_1` of `fourthlinear.pdf`. -/
noncomputable def C1F (t : ℝ) : ℝ :=
  2 * (Real.arsinh t - t / Real.sqrt (1 + t ^ 2))
  - (1 / 4) * (t * Real.sqrt (1 + t ^ 2) * (1 + t ^ 2) ^ 2 / 6
      - t * Real.sqrt (1 + t ^ 2) * (1 + t ^ 2) / 24
      - t * Real.sqrt (1 + t ^ 2) / 16 - Real.arsinh t / 16)

/-- Derivative of `C1F`: `2 t^2 / s^3 - t^2 s^3 / 4`, `s = sqrt (1 + t^2)`. -/
theorem C1F_deriv (t : ℝ) :
    HasDerivAt C1F (2 * t ^ 2 / (Real.sqrt (1 + t ^ 2)) ^ 3
      - t ^ 2 * (Real.sqrt (1 + t ^ 2)) ^ 3 / 4) t := by
  have hpos : (0 : ℝ) < 1 + t ^ 2 := by positivity
  have hs : (Real.sqrt (1 + t ^ 2)) ^ 2 = 1 + t ^ 2 := Real.sq_sqrt hpos.le
  have hs0 : 0 < Real.sqrt (1 + t ^ 2) := Real.sqrt_pos.mpr hpos
  have hq : HasDerivAt (fun t : ℝ => Real.sqrt (1 + t ^ 2)) (t / Real.sqrt (1 + t ^ 2)) t := by
    have h := ((hasDerivAt_id t).pow 2).const_add 1 |>.sqrt hpos.ne'
    refine h.congr_deriv ?_
    simp; field_simp
  have ha := Real.hasDerivAt_arsinh t
  have hp : HasDerivAt (fun t : ℝ => 1 + t ^ 2) (2 * t) t := by
    have := ((hasDerivAt_id t).pow 2).const_add 1
    simpa using this
  have hp2 : HasDerivAt (fun t : ℝ => (1 + t ^ 2) ^ 2) (2 * (1 + t ^ 2) * (2 * t)) t := by
    convert hp.pow 2 using 1
    simp
  have hid := hasDerivAt_id t
  have hts := hid.mul hq
  have hts2 := (hid.mul hq).mul hp2
  have hts1 := (hid.mul hq).mul hp
  have hdiv := hid.div hq hs0.ne'
  have hall := (((ha.sub hdiv).const_mul 2).sub
    ((((hts2.div_const 6).sub (hts1.div_const 24)).sub (hts.div_const 16)).sub (ha.div_const 16) |>.const_mul (1/4)))
  unfold C1F
  convert hall using 1
  · funext x
    simp only [Pi.sub_apply, Pi.mul_apply, Pi.div_apply, id]
  · simp only [Pi.mul_apply, id]
    set s := Real.sqrt (1 + t ^ 2) with hsdef
    rw [← hs]
    have ht2 : t ^ 2 = s ^ 2 - 1 := by rw [hs]; ring
    field_simp
    rw [ht2]; ring

/-- The integrand of `C_1`: `sqrt u (1+u)^(-3/2) (1 - ((1+u)/2)^3)`, with `(1+u)^(3/2) = (1+u) sqrt (1+u)`. -/
noncomputable def C1_integrand (u : ℝ) : ℝ :=
  Real.sqrt u / ((1 + u) * Real.sqrt (1 + u)) * (1 - ((1 + u) / 2) ^ 3)

/-- `C_1 = int_0^1 C1_integrand`. -/
noncomputable def C1val : ℝ := ∫ u in (0 : ℝ)..1, C1_integrand u

open intervalIntegral in
/-- `C_1 = (129/64) log (1 + sqrt 2) - (217/192) sqrt 2`, exactly. -/
theorem C1_closed_form :
    C1val = 129 / 64 * Real.log (1 + Real.sqrt 2) - 217 / 192 * Real.sqrt 2 := by
  have hcont : ContinuousOn (fun u : ℝ => C1F (Real.sqrt u)) (Set.Icc 0 1) := by
    have : Continuous C1F := continuous_iff_continuousAt.2 fun t => (C1F_deriv t).continuousAt
    exact (this.comp Real.continuous_sqrt).continuousOn
  have hderiv : ∀ u ∈ Set.Ioo (0 : ℝ) 1, HasDerivAt (fun u : ℝ => C1F (Real.sqrt u))
      (C1_integrand u) u := by
    intro u hu
    have hu0 : 0 < u := hu.1
    have hr := Real.hasDerivAt_sqrt hu0.ne'
    have h := (C1F_deriv (Real.sqrt u)).comp u hr
    refine h.congr_deriv ?_
    have hr2 : Real.sqrt u ^ 2 = u := Real.sq_sqrt hu0.le
    have hrpos : 0 < Real.sqrt u := Real.sqrt_pos.mpr hu0
    have hs2 : Real.sqrt (1 + Real.sqrt u ^ 2) = Real.sqrt (1 + u) := by rw [hr2]
    have hw : 0 < Real.sqrt (1 + u) := Real.sqrt_pos.mpr (by linarith)
    have hw2 : Real.sqrt (1 + u) ^ 2 = 1 + u := Real.sq_sqrt (by linarith)
    unfold C1_integrand
    rw [hs2, hr2]
    set r := Real.sqrt u
    set w := Real.sqrt (1 + u)
    have hu' : u = r ^ 2 := hr2.symm
    have h1u : 1 + u = w ^ 2 := hw2.symm
    rw [h1u]
    rw [hu']
    field_simp
    ring
  have hint : IntervalIntegrable C1_integrand MeasureTheory.volume 0 1 := by
    apply ContinuousOn.intervalIntegrable
    unfold C1_integrand
    rw [Set.uIcc_of_le zero_le_one]
    refine ContinuousOn.mul (ContinuousOn.div (Real.continuous_sqrt.continuousOn)
      (ContinuousOn.mul (by fun_prop) (by fun_prop)) ?_) (by fun_prop)
    intro x hx
    have : 0 < 1 + x := by linarith [hx.1]
    exact (mul_pos this (Real.sqrt_pos.mpr this)).ne'
  unfold C1val
  rw [integral_eq_sub_of_hasDerivAt_of_le zero_le_one hcont hderiv hint]
  simp only [Real.sqrt_one, Real.sqrt_zero]
  unfold C1F
  have hs : Real.sqrt (1 + 1 ^ 2) = Real.sqrt 2 := by norm_num
  have hs2 : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have har : Real.arsinh 1 = Real.log (1 + Real.sqrt 2) := by
    rw [Real.arsinh]; rw [hs]
  simp only [hs, har, Real.arsinh_zero]
  have h0 : (0 : ℝ) ^ 2 = 0 := by norm_num
  simp
  have hsq : Real.sqrt 2 ^ 2 = 2 := hs2
  have hs3 : Real.sqrt 2 ^ 3 = 2 * Real.sqrt 2 := by rw [pow_succ, hsq]
  field_simp
  ring_nf
  rw [hsq]; ring

/-- Lower bound for the logarithm in `C_1`: `log (1 + sqrt 2) > 0.88136` (from `1 + sqrt 2 > 2.4142`). -/
theorem log_one_add_sqrt_two_lower : (88136 / 100000 : ℝ) < Real.log (1 + Real.sqrt 2) := by
  have hs : (14142 / 10000 : ℝ) ≤ Real.sqrt 2 := by
    apply Real.le_sqrt_of_sq_le; norm_num
  have h1 : Real.log (24142 / 10000) ≤ Real.log (1 + Real.sqrt 2) :=
    Real.log_le_log (by norm_num) (by linarith)
  have h2 : Real.log (24142 / 10000) = Lf (7071 / 17071) :=
    log_eq_Lf _ _ (by norm_num) (by norm_num) (by norm_num)
  have h3 := Lf_ge_partial (7071 / 17071) (by norm_num) (by norm_num) 8
  have h4 : (88136 / 100000 : ℝ) <
      ∑ k ∈ range 8, (2 : ℝ) * (1 / (2 * (k : ℝ) + 1)) * (7071 / 17071 : ℝ) ^ (2 * k + 1) := by
    simp only [Finset.sum_range_succ]; norm_num
  linarith

/-- **`C_1 > 0.178`** of `fourthlinear.pdf` Section 3, exactly (the note's Riemann-sum recipe gives
`0.1780639`; the exact value is `0.1781627`). -/
theorem C1_gt : (178 / 1000 : ℝ) < C1val := by
  rw [C1_closed_form]
  have hs : Real.sqrt 2 ≤ 141422 / 100000 := by
    rw [Real.sqrt_le_left (by norm_num)]; norm_num
  have hl := log_one_add_sqrt_two_lower
  nlinarith

/-! ### Ramp rigidity (room 040, part 2) -/

/-- sign of a Boolean. -/
def sg (b : Bool) : ℝ := if b then 1 else -1

/-- `D_r(f; a) = sum over sign vectors of (prod eps_i) f(sum eps_i a_i)`. -/
noncomputable def Dr (r : ℕ) (a : Fin r → ℝ) (f : ℝ → ℝ) : ℝ :=
  ∑ e : Fin r → Bool, (∏ i, sg (e i)) * f (∑ i, sg (e i) * a i)

/-- Peeling the first sign: `D_{r+1}(f;a) = sum_b sg b * D_r(f(. + sg b * a_0); a_tail)`. -/
theorem Dr_succ (r : ℕ) (a : Fin (r+1) → ℝ) (f : ℝ → ℝ) :
    Dr (r+1) a f = ∑ b : Bool, sg b * Dr r (fun i => a i.succ) (fun t => f (sg b * a 0 + t)) := by
  unfold Dr
  rw [← (Fin.consEquiv (fun _ => Bool)).sum_comp]
  rw [Fintype.sum_prod_type_right]
  simp [Fin.consEquiv, Fin.sum_univ_succ, Fin.prod_univ_succ, Finset.mul_sum, mul_assoc]
  rw [Finset.sum_add_distrib]

/-- `D_0(f) = f(0)`. -/
theorem Dr_zero (a : Fin 0 → ℝ) (f : ℝ → ℝ) : Dr 0 a f = f 0 := by
  simp [Dr]

/-- `D_3(1/4,1/4,1/2) = f(1) - 2 f(1/2)` for a score vanishing on `t <= 0` (room 040, part 2). -/
theorem D3_quarter (f : ℝ → ℝ) (hf : ∀ t ≤ 0, f t = 0) :
    Dr 3 ![1/4, 1/4, 1/2] f = f 1 - 2 * f (1/2) := by
  simp only [Dr_succ, Dr_zero, Fintype.sum_bool, sg]
  norm_num [hf 0 le_rfl, hf (-(1/2)) (by norm_num), hf (-1) (by norm_num)]
  ring

/-- `D_4(1/4,1/4,1/4,1/4) = f(1) - 4 f(1/2)` for a score vanishing on `t <= 0`. -/
theorem D4_quarter (f : ℝ → ℝ) (hf : ∀ t ≤ 0, f t = 0) :
    Dr 4 ![1/4, 1/4, 1/4, 1/4] f = f 1 - 4 * f (1/2) := by
  simp only [Dr_succ, Dr_zero, Fintype.sum_bool, sg]
  norm_num [hf 0 le_rfl, hf (-(1/2)) (by norm_num), hf (-1) (by norm_num), hf (-(3/4)) (by norm_num), hf (-(1/4)) (by norm_num)]
  ring

/-- Ramp rigidity, part (2) of room 040: with `f(1) = 1`, `D_4 = 2 D_3 - 1`. -/
theorem ramp_rigidity_identity (f : ℝ → ℝ) (hf : ∀ t ≤ 0, f t = 0) (h1 : f 1 = 1) :
    Dr 4 ![1/4, 1/4, 1/4, 1/4] f = 2 * Dr 3 ![1/4, 1/4, 1/2] f - 1 := by
  rw [D4_quarter f hf, D3_quarter f hf, h1]; ring

/-- For the ramp `t_+`: `D_3 = 0` and `D_4(1/4,1/4,1/4,1/4) = -1`. -/
theorem ramp_values :
    Dr 3 ![1/4, 1/4, 1/2] (fun t => max t 0) = 0 ∧ Dr 4 ![1/4, 1/4, 1/4, 1/4] (fun t => max t 0) = -1 := by
  have hf : ∀ t ≤ 0, (fun t : ℝ => max t 0) t = 0 := fun t ht => max_eq_right ht
  rw [D3_quarter _ hf, D4_quarter _ hf]
  norm_num

end Conf2Round16.Island2
