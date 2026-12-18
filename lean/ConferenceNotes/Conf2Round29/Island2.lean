import Mathlib

namespace Conf2Round29.Island2

/-! Round 29, Island 2 (Lean scribe). Scalar contracts for the real-`t ≥ 3` extension of the linear-bandwidth tent. -/

/-- If `n` is the largest even integer below `6t + 1/2` and `t ≥ 3`, then `n ≥ 18` and `t / n ≤ 13/72`. -/
theorem linear_n_bounds (t : ℝ) (ht : 3 ≤ t) (n : ℕ) (hev : 2 ∣ n)
    (hlt : (n : ℝ) < 6 * t + 1 / 2) (hmax : 6 * t + 1 / 2 ≤ (n : ℝ) + 2) :
    18 ≤ n ∧ 72 * t ≤ 13 * (n : ℝ) := by
  have h16 : (16 : ℝ) < n := by linarith
  have h16' : 16 < n := by exact_mod_cast h16
  have h18 : 18 ≤ n := by obtain ⟨k, hk⟩ := hev; omega
  refine ⟨h18, ?_⟩
  have : (18 : ℝ) ≤ n := by exact_mod_cast h18
  linarith

/-- The three rational checks of room note: `26/(31/10)^2 + 14/3 < 37/5`,
`2 (3/5)(37/5)(13/72)^2 = 6253/21600 < 7/24`, and `4^2 (13/4)/(31/10)^2 < (7/3)^2`. -/
theorem linear_scalar_gates :
    (26 : ℚ) / (31 / 10) ^ 2 + 14 / 3 < 37 / 5 ∧
    2 * (3 / 5 : ℚ) * (37 / 5) * (13 / 72) ^ 2 = 6253 / 21600 ∧ (6253 / 21600 : ℚ) < 7 / 24 ∧
    (4 : ℚ) ^ 2 * (13 / 4) / (31 / 10) ^ 2 < (7 / 3) ^ 2 := by
  norm_num


/-- The `8t` refinement: for real `t ≥ 3` and `n` the largest even integer below `4t + 1/2`,
`12 ≤ n` and `32 t ≤ 9 n`. -/
theorem refine8_n_bounds (t : ℝ) (ht : 3 ≤ t) (n : ℕ) (hev : 2 ∣ n)
    (hmax : 4 * t + 1 / 2 ≤ (n : ℝ) + 2) : 12 ≤ n ∧ 32 * t ≤ 9 * (n : ℝ) := by
  have h10 : (10 : ℝ) < n := by linarith
  have h10' : 10 < n := by exact_mod_cast h10
  have h12 : 12 ≤ n := by obtain ⟨k, hk⟩ := hev; omega
  refine ⟨h12, ?_⟩
  have : (12 : ℝ) ≤ n := by exact_mod_cast h12
  linarith

/-- For `n ≥ 12`, `(2n+3) / ((2n³+n)/3) ≤ (27/8)/n²`. -/
theorem refine8_ratio (n : ℝ) (hn : 12 ≤ n) :
    (2 * n + 3) / ((2 * n ^ 3 + n) / 3) ≤ (27 / 8) / n ^ 2 := by
  have h0 : 0 < n := by linarith
  have hd : 0 < (2 * n ^ 3 + n) / 3 := by positivity
  rw [div_le_div_iff₀ hd (by positivity)]
  nlinarith [mul_pos h0 h0, mul_nonneg (sub_nonneg.mpr hn) (mul_pos h0 h0).le, sq_nonneg n]

/-- The five rational checks of the `8t` refinement at `p = 31/10`. -/
theorem refine8_scalar_gates :
    16 * (27 / 8 : ℚ) / (31 / 10) ^ 2 < (12 / 5) ^ 2 ∧
    1 + 4 * (9 / 32 : ℚ) / (31 / 10) ^ 2 < 9 / 8 ∧
    27 / (31 / 10 : ℚ) ^ 2 + (12 / 5) * (9 / 8) < 28 / 5 ∧
    (3 / 5 : ℚ) * (28 / 5) * (9 / 32) ^ 2 = 1701 / 6400 ∧ (1701 / 6400 : ℚ) < 4 / 15 ∧
    (1 / 2 : ℚ) < (11 / 15 - 1 / 40) ^ 2 := by
  norm_num


/-- One-sided corollary for `t ≥ 6`: `n` the largest even integer below `3t + 1/2` gives
`18 ≤ n` and `36 t ≤ 13 n`. -/
theorem refine3_n_bounds (t : ℝ) (ht : 6 ≤ t) (n : ℕ) (hev : 2 ∣ n)
    (hmax : 3 * t + 1 / 2 ≤ (n : ℝ) + 2) : 18 ≤ n ∧ 36 * t ≤ 13 * (n : ℝ) := by
  have h16 : (16 : ℝ) < n := by linarith
  have h16' : 16 < n := by exact_mod_cast h16
  have h18 : 18 ≤ n := by obtain ⟨k, hk⟩ := hev; omega
  refine ⟨h18, ?_⟩
  have : (18 : ℝ) ≤ n := by exact_mod_cast h18
  linarith

/-- One-sided corollary for `t ≥ 6`: `n` the largest even integer below `4t + 1/2` gives
`24 ≤ n` and `64 t ≤ 17 n`. -/
theorem refine4_n_bounds (t : ℝ) (ht : 6 ≤ t) (n : ℕ) (hev : 2 ∣ n)
    (hmax : 4 * t + 1 / 2 ≤ (n : ℝ) + 2) : 24 ≤ n ∧ 64 * t ≤ 17 * (n : ℝ) := by
  have h22 : (22 : ℝ) < n := by linarith
  have h22' : 22 < n := by exact_mod_cast h22
  have h24 : 24 ≤ n := by obtain ⟨k, hk⟩ := hev; omega
  refine ⟨h24, ?_⟩
  have : (24 : ℝ) ≤ n := by exact_mod_cast h24
  linarith

/-- The rational checks of the one-sided corollary at `p = 31/10`. The variant with `27/p²` instead
of `26/p²` is slightly over `28/5`, see `refine3_27_fails`. -/
theorem refine3_scalar_gates :
    1 + 4 * (13 / 36 : ℚ) / (31 / 10) ^ 2 < 7 / 6 ∧
    26 / (31 / 10 : ℚ) ^ 2 + (12 / 5) * (7 / 6) < 28 / 5 ∧
    (28 / 5 : ℚ) * (13 / 36) ^ 2 / 3 + 1 / 50 < 4 / 15 ∧
    (28 / 5 : ℚ) * (17 / 64) ^ 2 / 3 + 1 / 8 < 4 / 15 ∧
    (3 / 10 : ℚ) * (28 / 5) * (17 / 64) ^ 2 < 1 / 8 := by
  norm_num

/-- With `27/p²` the inequality fails: `27/p² + (12/5)(7/6) > 28/5` at `p = 31/10`. -/
theorem refine3_27_fails : (28 / 5 : ℚ) < 27 / (31 / 10 : ℚ) ^ 2 + (12 / 5) * (7 / 6) := by
  norm_num


/-- Full-simplex fixed-sign scalar gates at `s = 233/20`, `a = 499/500`, `d = 23/48`:
the base `26/17 - 1/(s a)` is positive with 17th power above `2^9`, `s d (1-a) > 1/96`, and `(s-6)^2 < 32`. -/
theorem fullsimplex_fixedsign_gates :
    (0 : ℚ) < 26 / 17 - 1 / ((233 / 20) * (499 / 500)) ∧
    (2 : ℚ) ^ 9 < (26 / 17 - 1 / ((233 / 20) * (499 / 500))) ^ 17 ∧
    (1 : ℚ) / 96 < (233 / 20) * (23 / 48) * (1 - 499 / 500) ∧
    ((233 / 20 : ℚ) - 6) ^ 2 < 32 := by
  norm_num

/-- Red control: `1/88` in place of `1/96` fails in the second inequality. -/
theorem fullsimplex_fixedsign_88_fails :
    (233 / 20 : ℚ) * (23 / 48) * (1 - 499 / 500) < 1 / 88 := by
  norm_num


/-- Limiting-exponent example (room 014), `p = 9/8` (so `r = 9/17`), `s = 581/50`, `β = 9999/10000`:
the base `26/17 - 1/(s β)` is positive and its 17th power exceeds `2^9`. The same holds with `β = 1`,
which says `2^(9/17) < 26/17 - 50/581`, i.e. `1/(1 + r - 2^r) < 581/50`. -/
theorem limit_exponent_gates :
    (0 : ℚ) < 26 / 17 - 1 / ((581 / 50) * (9999 / 10000)) ∧
    (2 : ℚ) ^ 9 < (26 / 17 - 1 / ((581 / 50) * (9999 / 10000))) ^ 17 ∧
    (2 : ℚ) ^ 9 < (26 / 17 - 50 / 581) ^ 17 := by
  norm_num


/-- Moment gate of the limiting example (`s = 581/50`, `d = 23/48`, `β = 9999/10000`): `s d (1-β) > 1/2048`,
and `(s-6)^2 < 32`. -/
theorem limit_exponent_moment_gate :
    (1 : ℚ) / 2048 < (581 / 50) * (23 / 48) * (1 - 9999 / 10000) ∧ ((581 / 50 : ℚ) - 6) ^ 2 < 32 := by
  norm_num

/-- Red control: with `m = 1024` the inequality `s d (1-β) > 1/1024` fails. -/
theorem limit_exponent_moment_1024_fails :
    (581 / 50 : ℚ) * (23 / 48) * (1 - 9999 / 10000) < 1 / 1024 := by
  norm_num


/-- Exact margin of the moment-2048 gate stated in room note 019:
`s d (1-β) - 1/2048 = 6577/96000000` at `s = 581/50`, `d = 23/48`, `β = 9999/10000`. -/
theorem limit_exponent_margin_exact :
    (581 / 50 : ℚ) * (23 / 48) * (1 - 9999 / 10000) - 1 / 2048 = 6577 / 96000000 := by
  norm_num


/-- Scalar gates for the odd-rate appendix: the product `> 5/4`, the truncated exponential sum
`Σ_{j=0}^{12} (64/5)^j / j! > 48·9·33`, and the consecutive-rate failure `462/115 > 4`. -/
theorem oddrates_scalar_gates :
    (5 : ℚ) / 4 < (19 / 10) * (7 / 10 - 1 / 25) * (1 - 128 / 1000 ^ 2) ∧
    (48 * 9 * 33 : ℚ) < ∑ j ∈ Finset.range 13, (64 / 5 : ℚ) ^ j / (Nat.factorial j : ℚ) ∧
    (4 : ℚ) < 462 / 115 := by
  refine ⟨by norm_num, ?_, by norm_num⟩
  simp [Finset.sum_range_succ, Nat.factorial]
  norm_num

/-- Central binomial recurrence step: `(2n+1)^2 (n+2) ≤ 4 (n+1)^3` for every real `n ≥ 0`
(the difference is `3n + 2`). -/
theorem central_binomial_step (n : ℝ) (hn : 0 ≤ n) :
    (2 * n + 1) ^ 2 * (n + 2) ≤ 4 * (n + 1) ^ 3 := by
  nlinarith

end Conf2Round29.Island2
