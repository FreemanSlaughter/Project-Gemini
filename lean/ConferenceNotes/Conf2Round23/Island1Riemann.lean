import Mathlib

namespace Conf2Round23Island1QuorumRiemann

open Finset MeasureTheory intervalIntegral

/-- Left-endpoint Riemann bound for an antitone function: on each bin `[a + j d, a + (j+1) d]`
the integral is at most `d * f (a + j d)`.  Summing over `n` bins bounds the integral over
`[a, a + n d]` by `sum_{j<n} d * f (a + j d)`. -/
theorem integral_le_left_riemann (f : ℝ → ℝ) (a d : ℝ) (hd : 0 < d) (n : ℕ)
    (hf : AntitoneOn f (Set.Icc a (a + n * d))) :
    ∫ y in a..(a + n * d), f y ≤ ∑ j ∈ range n, d * f (a + j * d) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have hsub : Set.Icc a (a + n * d) ⊆ Set.Icc a (a + ((n + 1 : ℕ) : ℝ) * d) := by
      apply Set.Icc_subset_Icc_right
      push_cast; nlinarith
    have ih' := ih (hf.mono hsub)
    have hint : ∀ x y, a ≤ x → x ≤ y → y ≤ a + ((n + 1 : ℕ) : ℝ) * d →
        IntervalIntegrable f volume x y := by
      intro x y hx hxy hy
      apply AntitoneOn.intervalIntegrable
      rw [Set.uIcc_of_le hxy]
      exact hf.mono (Set.Icc_subset_Icc hx hy)
    have hmid : a ≤ a + n * d := by
      have : (0 : ℝ) ≤ n * d := by positivity
      linarith
    have hend : a + n * d ≤ a + ((n + 1 : ℕ) : ℝ) * d := by push_cast; nlinarith
    rw [← integral_add_adjacent_intervals (b := a + n * d)
      (hint a _ le_rfl hmid hend) (hint _ _ hmid hend le_rfl)]
    rw [sum_range_succ]
    have hlast : ∫ y in (a + n * d)..(a + ((n + 1 : ℕ) : ℝ) * d), f y ≤ d * f (a + n * d) := by
      have hconst : ∫ y in (a + n * d)..(a + ((n + 1 : ℕ) : ℝ) * d), (f (a + n * d)) =
          d * f (a + n * d) := by
        rw [intervalIntegral.integral_const]; simp only [smul_eq_mul]; push_cast; ring
      rw [← hconst]
      apply integral_mono_on hend (hint _ _ hmid hend le_rfl) (by simp)
      intro x hx
      apply hf
      · constructor <;> linarith [hx.1, hx.2, hmid]
      · constructor <;> linarith [hx.1, hx.2, hmid, hend]
      · exact hx.1
    linarith

/-- The integrand of `Z_part3` is antitone on `[mu, infinity)` whenever `0 < beta < mu`:
`y -> 1 / (y^2 * log (y / beta))`. -/
theorem zpart3_integrand_antitone (beta mu : ℝ) (hb : 0 < beta) (hbm : beta < mu) :
    AntitoneOn (fun y : ℝ => 1 / (y ^ 2 * Real.log (y / beta))) (Set.Ici mu) := by
  intro x hx y hy hxy
  have hx0 : 0 < x := lt_of_lt_of_le (lt_trans hb hbm) hx
  have hxb : 1 < x / beta := by rw [lt_div_iff₀ hb]; have := hx.out; linarith
  have hlogx : 0 < Real.log (x / beta) := Real.log_pos hxb
  have hlog : Real.log (x / beta) ≤ Real.log (y / beta) :=
    Real.log_le_log (by positivity) (div_le_div_of_nonneg_right hxy hb.le)
  have hsq : x ^ 2 ≤ y ^ 2 := by nlinarith
  show 1 / (y ^ 2 * Real.log (y / beta)) ≤ 1 / (x ^ 2 * Real.log (x / beta))
  apply one_div_le_one_div_of_le (by positivity)
  exact mul_le_mul hsq hlog hlogx.le (by positivity)

end Conf2Round23Island1QuorumRiemann
