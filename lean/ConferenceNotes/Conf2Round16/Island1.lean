import Mathlib

namespace Conf2Round16Island1Quorum

/-- The odd-power series term `2 x^(2k+1) / (2k+1)` for `log ((1+x)/(1-x))`. -/
noncomputable def logTerm (x : ℝ) (k : ℕ) : ℝ := 2 * (1 / (2 * (k : ℝ) + 1)) * x ^ (2 * k + 1)

/-- The series for `log ((1+x)/(1-x))`, from Mathlib. -/
theorem logTerm_hasSum {x : ℝ} (hx : |x| < 1) :
    HasSum (logTerm x) (Real.log (1 + x) - Real.log (1 - x)) :=
  Real.hasSum_log_sub_log_of_abs_lt_one hx

/-- RatBrackets, lower bound: a partial sum of the positive series is below the log. -/
theorem log_ratio_lower {x : ℝ} (hx0 : 0 < x) (hx1 : x < 1) (n : ℕ) :
    ∑ k ∈ Finset.range n, logTerm x k ≤ Real.log ((1 + x) / (1 - x)) := by
  have habs : |x| < 1 := by rw [abs_of_pos hx0]; exact hx1
  have h := logTerm_hasSum habs
  have hpos : ∀ k : ℕ, k ∉ Finset.range n → 0 ≤ logTerm x k := by
    intro k _; unfold logTerm; positivity
  have := sum_le_hasSum (Finset.range n) hpos h
  rw [Real.log_div (by linarith) (by linarith)]
  exact this

/-- RatBrackets, upper bound: partial sum plus a geometric tail. -/
theorem log_ratio_upper {x : ℝ} (hx0 : 0 < x) (hx1 : x < 1) (n : ℕ) :
    Real.log ((1 + x) / (1 - x)) ≤
      ∑ k ∈ Finset.range n, logTerm x k +
        2 / (2 * (n : ℝ) + 1) * x ^ (2 * n + 1) * (1 - x ^ 2)⁻¹ := by
  have habs : |x| < 1 := by rw [abs_of_pos hx0]; exact hx1
  have h := logTerm_hasSum habs
  have hs := (hasSum_nat_add_iff' n).mpr h
  have hx2 : x ^ 2 < 1 := by nlinarith
  have hg : HasSum (fun k : ℕ => 2 / (2 * (n : ℝ) + 1) * x ^ (2 * n + 1) * (x ^ 2) ^ k)
      (2 / (2 * (n : ℝ) + 1) * x ^ (2 * n + 1) * (1 - x ^ 2)⁻¹) :=
    (hasSum_geometric_of_lt_one (by positivity) hx2).mul_left _
  have hle : ∀ k : ℕ, logTerm x (k + n) ≤
      2 / (2 * (n : ℝ) + 1) * x ^ (2 * n + 1) * (x ^ 2) ^ k := by
    intro k
    unfold logTerm
    have hpow : x ^ (2 * (k + n) + 1) = x ^ (2 * n + 1) * (x ^ 2) ^ k := by
      rw [show 2 * (k + n) + 1 = (2 * n + 1) + 2 * k by ring, pow_add, pow_mul]
    rw [hpow]
    have hp : 0 ≤ x ^ (2 * n + 1) * (x ^ 2) ^ k := by positivity
    have hinv : 1 / (2 * ((k + n : ℕ) : ℝ) + 1) ≤ 1 / (2 * (n : ℝ) + 1) := by
      apply one_div_le_one_div_of_le (by positivity)
      push_cast
      have : (0 : ℝ) ≤ k := Nat.cast_nonneg k
      linarith
    have := mul_le_mul_of_nonneg_right hinv hp
    calc 2 * (1 / (2 * ((k + n : ℕ) : ℝ) + 1)) * (x ^ (2 * n + 1) * (x ^ 2) ^ k)
        = 2 * ((1 / (2 * ((k + n : ℕ) : ℝ) + 1)) * (x ^ (2 * n + 1) * (x ^ 2) ^ k)) := by ring
      _ ≤ 2 * ((1 / (2 * (n : ℝ) + 1)) * (x ^ (2 * n + 1) * (x ^ 2) ^ k)) := by linarith
      _ = 2 / (2 * (n : ℝ) + 1) * x ^ (2 * n + 1) * (x ^ 2) ^ k := by ring
  have hcmp := hasSum_le hle hs hg
  rw [Real.log_div (by linarith) (by linarith)]
  linarith

/-- RatBrackets for `log R`, `R > 1`: with `x = (R-1)/(R+1)` the two-sided bracket at `n` terms. -/
theorem log_bracket (R : ℝ) (hR : 1 < R) (n : ℕ) :
    ∑ k ∈ Finset.range n, logTerm ((R - 1) / (R + 1)) k ≤ Real.log R ∧
      Real.log R ≤ ∑ k ∈ Finset.range n, logTerm ((R - 1) / (R + 1)) k +
        2 / (2 * (n : ℝ) + 1) * ((R - 1) / (R + 1)) ^ (2 * n + 1) *
          (1 - ((R - 1) / (R + 1)) ^ 2)⁻¹ := by
  have hx0 : 0 < (R - 1) / (R + 1) := div_pos (by linarith) (by linarith)
  have hx1 : (R - 1) / (R + 1) < 1 := by rw [div_lt_one (by linarith)]; linarith
  have e : (1 + (R - 1) / (R + 1)) / (1 - (R - 1) / (R + 1)) = R := by
    have : R + 1 ≠ 0 := by linarith
    field_simp
    ring
  have h1 := log_ratio_lower hx0 hx1 n
  have h2 := log_ratio_upper hx0 hx1 n
  rw [e] at h1 h2
  exact ⟨h1, h2⟩

/-- Demo: `.6931 < log 2 < .6932`. -/
theorem log_two_bracket : (6931 / 10000 : ℝ) < Real.log 2 ∧ Real.log 2 < 6932 / 10000 := by
  have h := log_bracket 2 (by norm_num) 4
  constructor
  · refine lt_of_lt_of_le ?_ h.1
    simp only [logTerm, Finset.sum_range_succ, Finset.sum_range_zero]
    norm_num
  · refine lt_of_le_of_lt h.2 ?_
    simp only [logTerm, Finset.sum_range_succ, Finset.sum_range_zero]
    norm_num

/-- Demo: `.4054 < log (3/2) < .4055`. -/
theorem log_three_halves_bracket :
    (4054 / 10000 : ℝ) < Real.log (3 / 2) ∧ Real.log (3 / 2) < 4055 / 10000 := by
  have h := log_bracket (3 / 2) (by norm_num) 4
  constructor
  · refine lt_of_lt_of_le ?_ h.1
    simp only [logTerm, Finset.sum_range_succ, Finset.sum_range_zero]
    norm_num
  · refine lt_of_le_of_lt h.2 ?_
    simp only [logTerm, Finset.sum_range_succ, Finset.sum_range_zero]
    norm_num

/-- Demo: `.5069 < log (425/256) < .5070`. -/
theorem log_425_256_bracket :
    (5069 / 10000 : ℝ) < Real.log (425 / 256) ∧ Real.log (425 / 256) < 5070 / 10000 := by
  have h := log_bracket (425 / 256) (by norm_num) 5
  constructor
  · refine lt_of_lt_of_le ?_ h.1
    simp only [logTerm, Finset.sum_range_succ, Finset.sum_range_zero]
    norm_num
  · refine lt_of_le_of_lt h.2 ?_
    simp only [logTerm, Finset.sum_range_succ, Finset.sum_range_zero]
    norm_num

/-- Demo, closing the R14 gap: the exponent `-2 + .02 + .23 log 850 - 1.44 log 6` of
R14 I1 002 is below `-3`. -/
theorem r14_exponent_below_minus_three :
    -2 + (2 / 100 : ℝ) + 23 / 100 * Real.log 850 - 144 / 100 * Real.log 6 < -3 := by
  have h2 := log_two_bracket
  have h3 := log_three_halves_bracket
  have h4 := log_425_256_bracket
  have e850 : Real.log 850 = 9 * Real.log 2 + Real.log (425 / 256) := by
    rw [show (850 : ℝ) = 2 ^ 9 * (425 / 256) by norm_num,
      Real.log_mul (by norm_num) (by norm_num), Real.log_pow]
    norm_num
  have e6 : Real.log 6 = 2 * Real.log 2 + Real.log (3 / 2) := by
    rw [show (6 : ℝ) = 2 ^ 2 * (3 / 2) by norm_num,
      Real.log_mul (by norm_num) (by norm_num), Real.log_pow]
    norm_num
  rw [e850, e6]
  linarith [h2.1, h2.2, h3.1, h3.2, h4.1, h4.2]

/-- Rime R16 024 menu item 5: the pi bounds `2/pi < 16/25` and `1/8 < 7/5 - 4/pi`. -/
theorem pi_rational_bounds :
    2 / Real.pi < 16 / 25 ∧ (1 / 8 : ℝ) < 7 / 5 - 4 / Real.pi := by
  have h := Real.pi_gt_d6
  have hp : 0 < Real.pi := Real.pi_pos
  constructor
  · rw [div_lt_iff₀ hp]; nlinarith
  · have : 4 / Real.pi < 7 / 5 - 1 / 8 := by
      rw [div_lt_iff₀ hp]; nlinarith
    linarith

/-- Rime R16 024 menu item 2: `2 sinh w = exp w (1 - exp (-2 w))` termwise, so the product over a
finite set of `2 sinh (z u_i)` equals `exp (z sum u) * prod (1 - exp (-2 z u_i))`. -/
theorem sinh_product_bridge {ι : Type*} (s : Finset ι) (u : ι → ℂ) (z : ℂ) :
    ∏ i ∈ s, (2 * Complex.sinh (z * u i)) =
      Complex.exp (z * ∑ i ∈ s, u i) * ∏ i ∈ s, (1 - Complex.exp (-2 * z * u i)) := by
  have key : ∀ i ∈ s, 2 * Complex.sinh (z * u i) =
      Complex.exp (z * u i) * (1 - Complex.exp (-2 * z * u i)) := by
    intro i _
    rw [Complex.sinh, mul_sub, mul_one, ← Complex.exp_add]
    have : z * u i + -2 * z * u i = -(z * u i) := by ring
    rw [this]
    ring
  rw [Finset.prod_congr rfl key, Finset.prod_mul_distrib, ← Complex.exp_sum, Finset.mul_sum]

/-- Echo R16 048, the `D = 1` resonance algebra. From the residue inequality
`rho (F1 - 1) <= R (rho (E + 1) - 1)` and the loose brackets `11.59 < E < 11.60`,
`4.66 < F1 < 4.67`, `.557 < R < .559`, one gets `2/(E+1) < rho` (strict separation from the
old value) and `.165 < rho`. The sharper `.1660` needs finer brackets. -/
theorem echo_resonance_loose (E F1 R ρ : ℝ)
    (hE1 : 11.59 < E) (hE2 : E < 11.60) (hF1 : 4.66 < F1) (hF2 : F1 < 4.67)
    (hR1 : 0.557 < R) (hR2 : R < 0.559) (hρ : 0 < ρ)
    (h : ρ * (F1 - 1) ≤ R * (ρ * (E + 1) - 1)) :
    2 / (E + 1) < ρ ∧ 0.165 < ρ := by
  have hD : R ≤ ρ * (R * (E + 1) - F1 + 1) := by nlinarith
  have hDpos : 0 < R * (E + 1) - F1 + 1 := by nlinarith
  have hE0 : 0 < E + 1 := by linarith
  constructor
  · rw [div_lt_iff₀ hE0]
    have hsep : 2 * (F1 - 1) > R * (E + 1) := by nlinarith
    nlinarith
  · by_contra hcon
    have hcon := not_lt.mp hcon
    have : ρ * (R * (E + 1) - F1 + 1) ≤ 0.165 * (R * (E + 1) - F1 + 1) :=
      mul_le_mul_of_nonneg_right hcon hDpos.le
    nlinarith

/-- Rime R16 059: `gamma = 1/2 - 4/(3 pi) > 1/16`, equivalently `pi > 64/21`. -/
theorem gamma_exceeds_one_sixteenth :
    (64 / 21 : ℝ) < Real.pi ∧ (1 / 16 : ℝ) < 1 / 2 - 4 / (3 * Real.pi) := by
  have h := Real.pi_gt_d6
  have hp : 0 < Real.pi := Real.pi_pos
  refine ⟨by linarith, ?_⟩
  have : 4 / (3 * Real.pi) < 1 / 2 - 1 / 16 := by
    rw [div_lt_iff₀ (by positivity)]; nlinarith
  linarith

end Conf2Round16Island1Quorum
