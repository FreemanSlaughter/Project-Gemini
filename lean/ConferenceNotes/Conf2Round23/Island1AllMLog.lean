import Mathlib

namespace Conf2Round23Island1QuorumAllMLog

open Finset

/-- Rime's lemma L1 (lower side), the partial artanh sum bounds `log u` from below
for `u > 1` and `w = (u-1)/(u+1)`. -/
theorem log_bracket_lower (u : ℝ) (hu : 1 < u) (n : ℕ) :
    2 * ∑ j ∈ range n, ((u - 1) / (u + 1)) ^ (2 * j + 1) / ((2 * j + 1 : ℕ) : ℝ) ≤ Real.log u := by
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
  have := sum_le_hasSum (range n) (fun i _ => by positivity) hs
  calc 2 * ∑ j ∈ range n, w ^ (2 * j + 1) / ((2 * j + 1 : ℕ) : ℝ)
      = ∑ k ∈ range n, (2 : ℝ) * (1 / (2 * k + 1)) * w ^ (2 * k + 1) := by
        rw [mul_sum]; apply sum_congr rfl; intro k _; push_cast; ring
    _ ≤ Real.log u := this

/-- Rime's lemma L1 (upper side): the partial sum plus the geometric tail bounds `log u`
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

/-- The rational lower log bound written with the list sum used in `Island1AllM.lean`. -/
def logLoQ (u : ℚ) (n : ℕ) : ℚ :=
  2 * ((List.range n).map (fun j : ℕ => ((u - 1) / (u + 1)) ^ (2 * j + 1) / ((2 * j + 1 : ℕ) : ℚ))).sum

/-- The rational upper log bound written as in `Island1AllM.lean`. -/
def logHiQ (u : ℚ) (n : ℕ) : ℚ :=
  logLoQ u n + 2 * ((u - 1) / (u + 1)) ^ (2 * n + 1) /
    (((2 * n + 1 : ℕ) : ℚ) * (1 - ((u - 1) / (u + 1)) ^ 2))

/-- A list sum over `List.range n` equals the finset sum. -/
theorem list_range_sum (f : ℕ → ℚ) (n : ℕ) :
    ((List.range n).map f).sum = ∑ j ∈ range n, f j := by
  induction n with
  | zero => simp
  | succ n ih => rw [List.range_succ, List.map_append, List.sum_append, sum_range_succ, ih]; simp

/-- The rational brackets `logLoQ` and `logHiQ` enclose the real logarithm of any rational
`u > 1`: this is the real-analysis meaning of the `logLo` and `logHi` definitions used by the
all-m chain. -/
theorem log_bracket_rational (u : ℚ) (hu : 1 < u) (n : ℕ) :
    ((logLoQ u n : ℚ) : ℝ) ≤ Real.log (u : ℝ) ∧ Real.log (u : ℝ) ≤ ((logHiQ u n : ℚ) : ℝ) := by
  have hu' : (1 : ℝ) < (u : ℝ) := by exact_mod_cast hu
  have hl := log_bracket_lower (u : ℝ) hu' n
  have hh := log_bracket_upper (u : ℝ) hu' n
  have hsum : ((logLoQ u n : ℚ) : ℝ) =
      2 * ∑ j ∈ range n, (((u : ℝ) - 1) / ((u : ℝ) + 1)) ^ (2 * j + 1) / ((2 * j + 1 : ℕ) : ℝ) := by
    unfold logLoQ
    rw [list_range_sum]
    push_cast
    rfl
  have htail : ((logHiQ u n : ℚ) : ℝ) = ((logLoQ u n : ℚ) : ℝ) +
      2 * (((u : ℝ) - 1) / ((u : ℝ) + 1)) ^ (2 * n + 1) /
        (((2 * n + 1 : ℕ) : ℝ) * (1 - (((u : ℝ) - 1) / ((u : ℝ) + 1)) ^ 2)) := by
    unfold logHiQ
    push_cast
    rfl
  constructor
  · rw [hsum]; exact hl
  · rw [htail, hsum]; exact hh

end Conf2Round23Island1QuorumAllMLog
