import Mathlib

/-!
# Round 25, Island 1: real gates for Polymath8b Theorem 31.1 and Remark 39

Self-contained.  Copies the artanh upper bracket from `Conf2Round24/Island1.lean`.
-/

namespace Conf2Round25Island1QuorumGates

open Finset

/-- Artanh upper bound for the logarithm (L1, upper side): the partial sum plus the geometric tail bounds `log u`
from above. -/
theorem log_bracket_upper (u : ℝ) (hu : 1 < u) (n : ℕ) :
    Real.log u ≤ 2 * ∑ j ∈ range n, ((u - 1) / (u + 1)) ^ (2 * j + 1) / ((2 * j + 1 : ℕ) : ℝ) +
      2 * ((u - 1) / (u + 1)) ^ (2 * n + 1) /
        (((2 * n + 1 : ℕ) : ℝ) * (1 - ((u - 1) / (u + 1)) ^ 2)) := by
  set w : ℝ := (u - 1) / (u + 1) with hw
  have hw0 : 0 < w := div_pos (by linarith) (by linarith)
  have hw1 : w < 1 := by rw [hw, div_lt_one (by linarith)]; linarith
  have habs : |w| < 1 := by rw [abs_of_pos hw0]; exact hw1
  have hs := Real.hasSum_log_sub_log_of_abs_lt_one habs
  have hlog : Real.log (1 + w) - Real.log (1 - w) = Real.log u := by
    rw [← Real.log_div (by linarith) (by linarith)]
    congr 1
    rw [hw]; field_simp; ring
  rw [hlog] at hs
  set f : ℕ → ℝ := fun k => (2 : ℝ) * (1 / (2 * k + 1)) * w ^ (2 * k + 1) with hf
  have htail := (hasSum_nat_add_iff' n).mpr hs
  have hw2 : w ^ 2 < 1 := by nlinarith
  have hgeo : HasSum (fun k : ℕ => 2 / (2 * (n : ℝ) + 1) * w ^ (2 * n + 1) * (w ^ 2) ^ k)
      (2 / (2 * (n : ℝ) + 1) * w ^ (2 * n + 1) * (1 - w ^ 2)⁻¹) :=
    (hasSum_geometric_of_lt_one (by positivity) hw2).mul_left _
  have hle : ∀ k : ℕ, f (k + n) ≤ 2 / (2 * (n : ℝ) + 1) * w ^ (2 * n + 1) * (w ^ 2) ^ k := by
    intro k
    simp only [hf]
    have h1 : (1 : ℝ) / (2 * ((k + n : ℕ) : ℝ) + 1) ≤ 1 / (2 * (n : ℝ) + 1) := by
      apply one_div_le_one_div_of_le (by positivity)
      push_cast; linarith [(Nat.cast_nonneg k : (0 : ℝ) ≤ k)]
    have h2 : w ^ (2 * (k + n) + 1) = w ^ (2 * n + 1) * (w ^ 2) ^ k := by
      rw [← pow_mul, ← pow_add]; congr 1; ring
    rw [h2]
    have h3 : (0 : ℝ) ≤ w ^ (2 * n + 1) * (w ^ 2) ^ k := by positivity
    calc (2 : ℝ) * (1 / (2 * ((k + n : ℕ) : ℝ) + 1)) * (w ^ (2 * n + 1) * (w ^ 2) ^ k)
        ≤ 2 * (1 / (2 * (n : ℝ) + 1)) * (w ^ (2 * n + 1) * (w ^ 2) ^ k) := by
          gcongr
      _ = 2 / (2 * (n : ℝ) + 1) * w ^ (2 * n + 1) * (w ^ 2) ^ k := by ring
  have hcmp := hasSum_le hle htail hgeo
  have hsum : 2 * ∑ j ∈ range n, w ^ (2 * j + 1) / ((2 * j + 1 : ℕ) : ℝ) =
      ∑ k ∈ range n, f k := by
    rw [mul_sum]; apply sum_congr rfl; intro k _; simp only [hf]; push_cast; ring
  have hfin : 2 * w ^ (2 * n + 1) / (((2 * n + 1 : ℕ) : ℝ) * (1 - w ^ 2)) =
      2 / (2 * (n : ℝ) + 1) * w ^ (2 * n + 1) * (1 - w ^ 2)⁻¹ := by
    push_cast; field_simp
  rw [hsum, hfin]
  linarith


/-- Remark 39 counterexample score: `2 (169/512) / (13/32) = 13/8 > 3/2 > (1/2) log 15`. -/
theorem remark39_gate :
    2 * ((169 : ℝ) / 512) / (13 / 32) = 13 / 8 ∧ (3 : ℝ) / 2 < 13 / 8 ∧
    (1 / 2 : ℝ) * Real.log 15 < 3 / 2 := by
  refine ⟨by norm_num, by norm_num, ?_⟩
  have h1 : Real.log 15 < 3 := by
    rw [Real.log_lt_iff_lt_exp (by norm_num)]
    have he := Real.exp_one_gt_d9
    have : Real.exp 3 = Real.exp 1 ^ 3 := by rw [← Real.exp_nat_mul]; norm_num
    rw [this]
    have h2 : (2.7182818283 : ℝ) < Real.exp 1 := he
    nlinarith [sq_nonneg (Real.exp 1), mul_pos (by norm_num : (0:ℝ) < 2.7) (by norm_num : (0:ℝ) < 2.7)]
  linarith

/-- Upper bound `log 16 < 2.77259`. -/
theorem log16_lt : Real.log 16 < 2.77259 := by
  have : Real.log 16 = 4 * Real.log 2 := by
    rw [show (16 : ℝ) = 2 ^ 4 by norm_num, Real.log_pow]; norm_num
  rw [this]
  have := Real.log_two_lt_d9
  linarith

/-- Upper bound `log 17 < 2.833217`. -/
theorem log17_lt : Real.log 17 < 2.833217 := by
  have h := log_bracket_upper (17 / 16 : ℝ) (by norm_num) 2
  have e : Real.log 17 = Real.log 16 + Real.log (17 / 16) := by
    rw [← Real.log_mul (by norm_num) (by norm_num)]; norm_num
  have h16 := log16_lt
  have hnum : (2 * ∑ j ∈ range 2, (((17 / 16 : ℝ) - 1) / ((17 / 16 : ℝ) + 1)) ^ (2 * j + 1) /
      ((2 * j + 1 : ℕ) : ℝ) +
      2 * (((17 / 16 : ℝ) - 1) / ((17 / 16 : ℝ) + 1)) ^ (2 * 2 + 1) /
        (((2 * 2 + 1 : ℕ) : ℝ) * (1 - (((17 / 16 : ℝ) - 1) / ((17 / 16 : ℝ) + 1)) ^ 2))) < 0.060627 := by
    norm_num [Finset.sum_range_succ]
  linarith

/-- The two real gates of Polymath8b Theorem 31.1 and Proposition 31.2. -/
theorem thm31_gates :
    16 * Real.log 16 / 15 < 2.96 ∧ 17 * Real.log 17 / 16 < 3.0103 ∧ (0.693 : ℝ) < Real.log 2 ∧
    (1.01 : ℝ) * (1 + 2.96) < 4 ∧ (3.0103 : ℝ) - 0.01 * (2 - 2.96 * 0.307) < 3 := by
  have h2 := Real.log_two_gt_d9
  have h16 := log16_lt
  have h17 := log17_lt
  refine ⟨by linarith, by linarith, by linarith, by norm_num, by norm_num⟩

end Conf2Round25Island1QuorumGates
