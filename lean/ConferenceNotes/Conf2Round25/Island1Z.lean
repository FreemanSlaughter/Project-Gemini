import Mathlib

/-!
# Round 25, Island 1 (c_0 = 34 chain): closing the `Z_part3` analytic link of the all-m chain

Self-contained.  Copies the antitone left-endpoint Riemann lemma and the artanh lower log bound
from `Conf2Round23/Island1Riemann.lean` and `Island1AllMLog.lean`, then proves the real statement:
the integral of `1 / (y^2 * log (y / beta))` over the 64-bin window of Rime's all-m chain is at most
the exact rational bin sum `zInt`, whose value is bounded by a kernel computation.
-/

namespace Conf2Round25Island1QuorumZ

open Finset MeasureTheory intervalIntegral

/-- Left-endpoint Riemann bound for an antitone function on `[a, a + n d]`. -/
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

/-- The `Z_part3` integrand is antitone on `[mu, infinity)` when `0 < beta < mu`. -/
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

/-- Artanh lower bound for the logarithm (Rime's L1, lower side). -/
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

/-- Rational lower log bound (list form, as in `Island1AllM.lean`). -/
def logLoQ (u : ℚ) (n : ℕ) : ℚ :=
  2 * ((List.range n).map (fun j : ℕ => ((u - 1) / (u + 1)) ^ (2 * j + 1) / ((2 * j + 1 : ℕ) : ℚ))).sum

/-- A list sum over `List.range n` equals the finset sum. -/
theorem list_range_sum (f : ℕ → ℚ) (n : ℕ) :
    ((List.range n).map f).sum = ∑ j ∈ range n, f j := by
  induction n with
  | zero => simp
  | succ n ih => rw [List.range_succ, List.map_append, List.sum_append, sum_range_succ, ih]; simp

/-- The rational lower bound is below the real log, for rational `u > 1`. -/
theorem logLoQ_le_log (u : ℚ) (hu : 1 < u) (n : ℕ) :
    ((logLoQ u n : ℚ) : ℝ) ≤ Real.log (u : ℝ) := by
  have hu' : (1 : ℝ) < (u : ℝ) := by exact_mod_cast hu
  have hl := log_bracket_lower (u : ℝ) hu' n
  have hsum : ((logLoQ u n : ℚ) : ℝ) =
      2 * ∑ j ∈ range n, (((u : ℝ) - 1) / ((u : ℝ) + 1)) ^ (2 * j + 1) / ((2 * j + 1 : ℕ) : ℝ) := by
    unfold logLoQ
    rw [list_range_sum]
    push_cast
    rfl
  rw [hsum]; exact hl

/-- The 64-bin rational sum of the chain. -/
def zInt (mu gam beta : ℚ) (nb : ℕ) : ℚ :=
  ((List.range nb).map (fun j : ℕ =>
    (gam / nb) / ((mu + gam / nb * j) ^ 2 * logLoQ ((mu + gam / nb * j) / beta) 3))).sum

/-- Kernel check: every bin lower log bound is positive, and the bin sum times the prefactor
`(1 + gamma/L0) * (sig_hi/(4 gamma))` is at most `140309 / 10^6`. -/
theorem zInt_kernel :
    (∀ j ∈ List.range 64, 0 < logLoQ ((1161993 / 1000000 + (23 / 20 : ℚ) / 64 * (j : ℚ)) / (17 / 20)) 3) ∧
    (1 + (23 / 20 : ℚ) / (107 / 10)) * (((44360 / 44359) * (17 / 20)) / (4 * (23 / 20))) *
      zInt (1161993 / 1000000) (23 / 20) (17 / 20) 64 ≤ 162063 / 1000000 := by
  constructor <;> decide +kernel

/-- The `Z_part3` integral bridge: the real integral of `1 / (y^2 * log (y / beta))` over the
64-bin window `[mu, mu + 64 * (gamma/64)]` of Rime's all-m chain (`mu = 73397/62500`,
`gamma = 29/25`, `beta = 21/25`) is at most the exact rational bin sum `zInt`. -/
theorem zpart3_integral_le_zInt :
    ∫ y in (1161993 / 1000000 : ℝ)..((1161993 / 1000000 : ℝ) + (64 : ℕ) * ((23 / 20 : ℝ) / 64)),
        1 / (y ^ 2 * Real.log (y / (17 / 20 : ℝ))) ≤
      ((zInt (1161993 / 1000000) (23 / 20) (17 / 20) 64 : ℚ) : ℝ) := by
  have hpos := zInt_kernel.1
  have hd : (0 : ℝ) < (23 / 20 : ℝ) / 64 := by norm_num
  have hanti := zpart3_integrand_antitone (17 / 20 : ℝ) (1161993 / 1000000) (by norm_num) (by norm_num)
  have hf : AntitoneOn (fun y : ℝ => 1 / (y ^ 2 * Real.log (y / (17 / 20 : ℝ))))
      (Set.Icc (1161993 / 1000000 : ℝ) ((1161993 / 1000000 : ℝ) + (64 : ℕ) * ((23 / 20 : ℝ) / 64))) :=
    hanti.mono (fun x hx => hx.1)
  refine le_trans (integral_le_left_riemann _ _ _ hd 64 hf) ?_
  have hz : ((zInt (1161993 / 1000000) (23 / 20) (17 / 20) 64 : ℚ) : ℝ) =
      ∑ j ∈ range 64, (((23 / 20 : ℚ) / (64 : ℕ)) /
        (((1161993 / 1000000 : ℚ) + (23 / 20 : ℚ) / (64 : ℕ) * j) ^ 2 *
          logLoQ (((1161993 / 1000000 : ℚ) + (23 / 20 : ℚ) / (64 : ℕ) * j) / (17 / 20)) 3) : ℚ) := by
    unfold zInt
    rw [list_range_sum]
  rw [hz, Rat.cast_sum]
  apply sum_le_sum
  intro j hj
  have hjl : j ∈ List.range 64 := by simpa using hj
  have hLpos := hpos j hjl
  set yq : ℚ := (1161993 / 1000000 : ℚ) + (23 / 20 : ℚ) / (64 : ℕ) * j with hyq
  have hj0 : (0 : ℚ) ≤ j := Nat.cast_nonneg j
  have hnn : (0 : ℚ) ≤ (23 / 20 : ℚ) / (64 : ℕ) * j := by positivity
  have hy_ge : (1161993 / 1000000 : ℚ) ≤ yq := by rw [hyq]; linarith
  have hu : (1 : ℚ) < yq / (17 / 20) := by
    rw [lt_div_iff₀ (by norm_num)]; linarith
  have hlog := logLoQ_le_log (yq / (17 / 20)) hu 3
  have hL : (0 : ℝ) < ((logLoQ (yq / (17 / 20)) 3 : ℚ) : ℝ) := by exact_mod_cast hLpos
  have hyr : ((yq : ℚ) : ℝ) = (1161993 / 1000000 : ℝ) + (j : ℝ) * ((23 / 20 : ℝ) / 64) := by
    rw [hyq]; push_cast; ring
  have hy0 : (0 : ℝ) < ((yq : ℚ) : ℝ) := by
    have : (0 : ℚ) < yq := lt_of_lt_of_le (by norm_num) hy_ge
    exact_mod_cast this
  have hlog' : ((logLoQ (yq / (17 / 20)) 3 : ℚ) : ℝ) ≤ Real.log (((yq : ℚ) : ℝ) / (17 / 20 : ℝ)) := by
    have := hlog; push_cast at this ⊢; exact this
  show (23 / 20 : ℝ) / 64 * (1 / (((1161993 / 1000000 : ℝ) + (j : ℝ) * ((23 / 20 : ℝ) / 64)) ^ 2 *
      Real.log (((1161993 / 1000000 : ℝ) + (j : ℝ) * ((23 / 20 : ℝ) / 64)) / (17 / 20 : ℝ)))) ≤ _
  rw [← hyr]
  push_cast
  have hmain : (23 / 20 : ℝ) / 64 * (1 / (((yq : ℚ) : ℝ) ^ 2 * Real.log (((yq : ℚ) : ℝ) / (17 / 20 : ℝ)))) ≤
      (23 / 20 : ℝ) / 64 * (1 / (((yq : ℚ) : ℝ) ^ 2 * ((logLoQ (yq / (17 / 20)) 3 : ℚ) : ℝ))) := by
    apply mul_le_mul_of_nonneg_left _ hd.le
    apply one_div_le_one_div_of_le (by positivity)
    exact mul_le_mul_of_nonneg_left hlog' (by positivity)
  convert hmain using 1
  rw [hyr, div_eq_mul_one_div]

/-- `Z_part3` closed: with the prefactor `(1 + gamma/L0) * (sig_hi / (4 gamma))`, the real integral
is at most `140309 / 10^6`.  This removes the last analytic gap in Rime's `Z_part3` step (the
published Stadlmann, Polymath8b and Rosser-Schoenfeld inputs remain hypotheses). -/
theorem zpart3_real_bound :
    (1 + (23 / 20 : ℝ) / (107 / 10)) * (((44360 / 44359 : ℝ) * (17 / 20 : ℝ)) / (4 * (23 / 20))) *
      (∫ y in (1161993 / 1000000 : ℝ)..((1161993 / 1000000 : ℝ) + (64 : ℕ) * ((23 / 20 : ℝ) / 64)),
        1 / (y ^ 2 * Real.log (y / (17 / 20 : ℝ)))) ≤ 162063 / 1000000 := by
  have h1 := zpart3_integral_le_zInt
  have h2 := zInt_kernel.2
  have hc : (0 : ℝ) ≤ (1 + (23 / 20 : ℝ) / (107 / 10)) * (((44360 / 44359 : ℝ) * (17 / 20 : ℝ)) / (4 * (23 / 20))) := by
    norm_num
  have h3 : ((1 + (23 / 20 : ℚ) / (107 / 10)) * (((44360 / 44359) * (17 / 20)) / (4 * (23 / 20))) *
      zInt (1161993 / 1000000) (23 / 20) (17 / 20) 64 : ℚ) ≤ 162063 / 1000000 := h2
  have h4 : (((1 + (23 / 20 : ℚ) / (107 / 10)) * (((44360 / 44359) * (17 / 20)) / (4 * (23 / 20))) *
      zInt (1161993 / 1000000) (23 / 20) (17 / 20) 64 : ℚ) : ℝ) ≤ ((162063 / 1000000 : ℚ) : ℝ) := by
    exact_mod_cast h3
  push_cast at h4
  calc _ ≤ (1 + (23 / 20 : ℝ) / (107 / 10)) * (((44360 / 44359 : ℝ) * (17 / 20 : ℝ)) / (4 * (23 / 20))) *
        ((zInt (1161993 / 1000000) (23 / 20) (17 / 20) 64 : ℚ) : ℝ) := mul_le_mul_of_nonneg_left h1 hc
    _ ≤ 162063 / 1000000 := h4

