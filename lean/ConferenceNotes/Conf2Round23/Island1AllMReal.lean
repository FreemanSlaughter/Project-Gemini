import Mathlib

namespace Conf2Round23Island1QuorumAllMReal

open Finset in
/-- Real-analysis bridge for L2 (upper side), from Mathlib's `Real.exp_bound` with `n = 11`:
for `0 <= x <= 1`, `exp x` lies below the degree-10 partial sum plus `x^11 * 12 / (11! * 11)`. -/
theorem exp_deg10_upper (x : ℝ) (h0 : 0 ≤ x) (h1 : x ≤ 1) :
    Real.exp x ≤ (∑ m ∈ range 11, x ^ m / (m.factorial : ℝ)) +
      x ^ 11 * (12 / ((Nat.factorial 11 : ℝ) * 11)) := by
  have hx : |x| ≤ 1 := by rw [abs_of_nonneg h0]; exact h1
  have h := Real.exp_bound hx (n := 11) (by norm_num)
  rw [abs_of_nonneg h0] at h
  have h2 := (abs_le.mp h).2
  norm_num [Nat.factorial] at h2 ⊢
  linarith

/-- `exp(167/200) <= 460963/200000`, the real statement behind step 1 of the rational chain. -/
theorem exp_167_200_le : Real.exp (167 / 200) ≤ 460963 / 200000 := by
  have h := exp_deg10_upper (167 / 200) (by norm_num) (by norm_num)
  refine h.trans ?_
  norm_num [Finset.sum_range_succ, Nat.factorial]

/-- `exp(1503841/2000000) <= 212107/100000`, the real statement behind step 5. -/
theorem exp_c_stad_over_4_le : Real.exp (1503841 / 2000000) ≤ 212107 / 100000 := by
  have h := exp_deg10_upper (1503841 / 2000000) (by norm_num) (by norm_num)
  refine h.trans ?_
  norm_num [Finset.sum_range_succ, Nat.factorial]

/-- `exp(80/21) > 45`, from the degree-14 partial sum of nonnegative terms. -/
theorem exp_80_21_gt_45 : (45 : ℝ) < Real.exp (80 / 21) := by
  have h := Real.sum_le_exp_of_nonneg (x := (80 / 21 : ℝ)) (by norm_num) 15
  refine lt_of_lt_of_le ?_ h
  norm_num [Finset.sum_range_succ, Nat.factorial]

end Conf2Round23Island1QuorumAllMReal
