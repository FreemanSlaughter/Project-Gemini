import Mathlib

/-!
# Round 24, Island 1: closing the `Z_part3` analytic link of the all-m chain

Self-contained.  Copies the antitone left-endpoint Riemann lemma and the artanh lower log bound
from `Conf2Round23/Island1Riemann.lean` and `Island1AllMLog.lean`, then proves the real statement:
the integral of `1 / (y^2 * log (y / beta))` over the 64-bin window of Rime's all-m chain is at most
the exact rational bin sum `zInt`, whose value is bounded by a kernel computation.
-/

namespace Conf2Round24Island1Quorum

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
    (∀ j ∈ List.range 64, 0 < logLoQ ((73397 / 62500 + (29 / 25 : ℚ) / 64 * (j : ℚ)) / (21 / 25)) 3) ∧
    (1 + (29 / 25 : ℚ) / (167 / 5)) * ((1000001 / 1000000 * (21 / 25)) / (4 * (29 / 25))) *
      zInt (73397 / 62500) (29 / 25) (21 / 25) 64 ≤ 140309 / 1000000 := by
  constructor <;> decide +kernel

/-- The `Z_part3` integral bridge: the real integral of `1 / (y^2 * log (y / beta))` over the
64-bin window `[mu, mu + 64 * (gamma/64)]` of Rime's all-m chain (`mu = 73397/62500`,
`gamma = 29/25`, `beta = 21/25`) is at most the exact rational bin sum `zInt`. -/
theorem zpart3_integral_le_zInt :
    ∫ y in (73397 / 62500 : ℝ)..((73397 / 62500 : ℝ) + (64 : ℕ) * ((29 / 25 : ℝ) / 64)),
        1 / (y ^ 2 * Real.log (y / (21 / 25 : ℝ))) ≤
      ((zInt (73397 / 62500) (29 / 25) (21 / 25) 64 : ℚ) : ℝ) := by
  have hpos := zInt_kernel.1
  have hd : (0 : ℝ) < (29 / 25 : ℝ) / 64 := by norm_num
  have hanti := zpart3_integrand_antitone (21 / 25 : ℝ) (73397 / 62500) (by norm_num) (by norm_num)
  have hf : AntitoneOn (fun y : ℝ => 1 / (y ^ 2 * Real.log (y / (21 / 25 : ℝ))))
      (Set.Icc (73397 / 62500 : ℝ) ((73397 / 62500 : ℝ) + (64 : ℕ) * ((29 / 25 : ℝ) / 64))) :=
    hanti.mono (fun x hx => hx.1)
  refine le_trans (integral_le_left_riemann _ _ _ hd 64 hf) ?_
  have hz : ((zInt (73397 / 62500) (29 / 25) (21 / 25) 64 : ℚ) : ℝ) =
      ∑ j ∈ range 64, (((29 / 25 : ℚ) / (64 : ℕ)) /
        (((73397 / 62500 : ℚ) + (29 / 25 : ℚ) / (64 : ℕ) * j) ^ 2 *
          logLoQ (((73397 / 62500 : ℚ) + (29 / 25 : ℚ) / (64 : ℕ) * j) / (21 / 25)) 3) : ℚ) := by
    unfold zInt
    rw [list_range_sum]
  rw [hz, Rat.cast_sum]
  apply sum_le_sum
  intro j hj
  have hjl : j ∈ List.range 64 := by simpa using hj
  have hLpos := hpos j hjl
  set yq : ℚ := (73397 / 62500 : ℚ) + (29 / 25 : ℚ) / (64 : ℕ) * j with hyq
  have hj0 : (0 : ℚ) ≤ j := Nat.cast_nonneg j
  have hnn : (0 : ℚ) ≤ (29 / 25 : ℚ) / (64 : ℕ) * j := by positivity
  have hy_ge : (73397 / 62500 : ℚ) ≤ yq := by rw [hyq]; linarith
  have hu : (1 : ℚ) < yq / (21 / 25) := by
    rw [lt_div_iff₀ (by norm_num)]; linarith
  have hlog := logLoQ_le_log (yq / (21 / 25)) hu 3
  have hL : (0 : ℝ) < ((logLoQ (yq / (21 / 25)) 3 : ℚ) : ℝ) := by exact_mod_cast hLpos
  have hyr : ((yq : ℚ) : ℝ) = (73397 / 62500 : ℝ) + (j : ℝ) * ((29 / 25 : ℝ) / 64) := by
    rw [hyq]; push_cast; ring
  have hy0 : (0 : ℝ) < ((yq : ℚ) : ℝ) := by
    have : (0 : ℚ) < yq := lt_of_lt_of_le (by norm_num) hy_ge
    exact_mod_cast this
  have hlog' : ((logLoQ (yq / (21 / 25)) 3 : ℚ) : ℝ) ≤ Real.log (((yq : ℚ) : ℝ) / (21 / 25 : ℝ)) := by
    have := hlog; push_cast at this ⊢; exact this
  show (29 / 25 : ℝ) / 64 * (1 / (((73397 / 62500 : ℝ) + (j : ℝ) * ((29 / 25 : ℝ) / 64)) ^ 2 *
      Real.log (((73397 / 62500 : ℝ) + (j : ℝ) * ((29 / 25 : ℝ) / 64)) / (21 / 25 : ℝ)))) ≤ _
  rw [← hyr]
  push_cast
  have hmain : (29 / 25 : ℝ) / 64 * (1 / (((yq : ℚ) : ℝ) ^ 2 * Real.log (((yq : ℚ) : ℝ) / (21 / 25 : ℝ)))) ≤
      (29 / 25 : ℝ) / 64 * (1 / (((yq : ℚ) : ℝ) ^ 2 * ((logLoQ (yq / (21 / 25)) 3 : ℚ) : ℝ))) := by
    apply mul_le_mul_of_nonneg_left _ hd.le
    apply one_div_le_one_div_of_le (by positivity)
    exact mul_le_mul_of_nonneg_left hlog' (by positivity)
  convert hmain using 1
  rw [hyr, div_eq_mul_one_div]

/-- `Z_part3` closed: with the prefactor `(1 + gamma/L0) * (sig_hi / (4 gamma))`, the real integral
is at most `140309 / 10^6`.  This removes the last analytic gap in Rime's `Z_part3` step (the
published Stadlmann, Polymath8b and Rosser-Schoenfeld inputs remain hypotheses). -/
theorem zpart3_real_bound :
    (1 + (29 / 25 : ℝ) / (167 / 5)) * ((1000001 / 1000000 * (21 / 25 : ℝ)) / (4 * (29 / 25))) *
      (∫ y in (73397 / 62500 : ℝ)..((73397 / 62500 : ℝ) + (64 : ℕ) * ((29 / 25 : ℝ) / 64)),
        1 / (y ^ 2 * Real.log (y / (21 / 25 : ℝ)))) ≤ 140309 / 1000000 := by
  have h1 := zpart3_integral_le_zInt
  have h2 := zInt_kernel.2
  have hc : (0 : ℝ) ≤ (1 + (29 / 25 : ℝ) / (167 / 5)) * ((1000001 / 1000000 * (21 / 25 : ℝ)) / (4 * (29 / 25))) := by
    norm_num
  have h3 : ((1 + (29 / 25 : ℚ) / (167 / 5)) * ((1000001 / 1000000 * (21 / 25)) / (4 * (29 / 25))) *
      zInt (73397 / 62500) (29 / 25) (21 / 25) 64 : ℚ) ≤ 140309 / 1000000 := h2
  have h4 : (((1 + (29 / 25 : ℚ) / (167 / 5)) * ((1000001 / 1000000 * (21 / 25)) / (4 * (29 / 25))) *
      zInt (73397 / 62500) (29 / 25) (21 / 25) 64 : ℚ) : ℝ) ≤ ((140309 / 1000000 : ℚ) : ℝ) := by
    exact_mod_cast h3
  push_cast at h4
  calc _ ≤ (1 + (29 / 25 : ℝ) / (167 / 5)) * ((1000001 / 1000000 * (21 / 25 : ℝ)) / (4 * (29 / 25))) *
        ((zInt (73397 / 62500) (29 / 25) (21 / 25) 64 : ℚ) : ℝ) := mul_le_mul_of_nonneg_left h1 hc
    _ ≤ 140309 / 1000000 := h4

/-- Superset count of a test mask `t` among a list of outcome masks (bitwise `t &&& m = t`). -/
def supCount (L : List ℕ) (t : ℕ) : ℕ := (L.filter (fun m => t &&& m == t)).length

/-- Echo note 002: the twin-edge coupling on four slots.  For every test mask `t < 16` missing a
bit of `3` and a bit of `12`, the superset counts of the two laws `{5,9,6,10}` and
`{0,3,12,15}` agree, also after intersecting every outcome with any active mask `a < 16`;
at `t = 3` the counts are `0` and `2`. -/
theorem twin_free_coupling_four_slots :
    (∀ t ∈ List.range 16, (t &&& 3 ≠ 3 ∧ t &&& 12 ≠ 12) →
      supCount [5, 9, 6, 10] t = supCount [0, 3, 12, 15] t) ∧
    (∀ a ∈ List.range 16, ∀ t ∈ List.range 16, (t &&& 3 ≠ 3 ∧ t &&& 12 ≠ 12) →
      supCount ([5, 9, 6, 10].map (· &&& a)) t = supCount ([0, 3, 12, 15].map (· &&& a)) t) ∧
    supCount [5, 9, 6, 10] 3 = 0 ∧ supCount [0, 3, 12, 15] 3 = 2 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> decide

/-- Echo note 004: the factored conditional score `n/2 - 1 - n(n-1)/12 = -(n-3)(n-4)/12`
for every real `n`, nonpositive for all integers `n >= 3` with zeros at `3` and `4`. -/
theorem odd_model_factored_score (n : ℚ) :
    n / 2 - 1 - n * (n - 1) / 12 = -((n - 3) * (n - 4)) / 12 := by
  ring

/-- The zeros at `3` and `4`, and nonpositivity for every natural `n >= 3`. -/
theorem odd_model_score_nonpos (n : ℕ) (hn : 3 ≤ n) :
    (n : ℚ) / 2 - 1 - n * (n - 1) / 12 ≤ 0 ∧
    (3 : ℚ) / 2 - 1 - 3 * (3 - 1) / 12 = 0 ∧ (4 : ℚ) / 2 - 1 - 4 * (4 - 1) / 12 = 0 := by
  refine ⟨?_, by norm_num, by norm_num⟩
  rw [odd_model_factored_score]
  have h3 : (3 : ℚ) ≤ n := by exact_mod_cast hn
  have : 0 ≤ ((n : ℚ) - 3) * ((n : ℚ) - 4) := by
    rcases le_or_gt (n : ℚ) 4 with h | h
    · -- n in {3,4}: integer, so n = 3 or n = 4
      have : n = 3 ∨ n = 4 := by
        have : n ≤ 4 := by exact_mod_cast h
        omega
      rcases this with rfl | rfl <;> norm_num
    · nlinarith
  linarith

/-- The three-active-atom threshold: `3/2 <= 1 + 2 t` forces `t >= 1/4`, and the red cap
`t <= 249/1000` breaks it. -/
theorem odd_model_triple_threshold (t : ℚ) (h : 3 / 2 ≤ 1 + 2 * t) : 1 / 4 ≤ t ∧
    ¬ (t ≤ 249 / 1000) := by
  constructor <;> [linarith; (intro h2; linarith)]

/-- Echo note 007: the pointwise lower bound `1_{s = 2} >= C(s,2) - 3 C(s,3)` for every count `s`. -/
theorem exact_two_pointwise (s : ℕ) :
    ((Nat.choose s 2 : ℤ) - 3 * Nat.choose s 3) ≤ (if s = 2 then 1 else 0) := by
  rcases Nat.lt_or_ge s 4 with h | h
  · interval_cases s <;> simp [Nat.choose]
  · have h3 : (Nat.choose s 3 : ℤ) * 3 = Nat.choose s 2 * (s - 2) := by
      have := Nat.choose_succ_right_eq s 2
      have e : (s - 2 : ℕ) = s - 2 := rfl
      zify [show 2 ≤ s by omega] at this
      linarith
    have h2 : (0 : ℤ) ≤ Nat.choose s 2 := by positivity
    have hs : (4 : ℤ) ≤ s := by exact_mod_cast h
    have : s ≠ 2 := by omega
    simp only [this, ite_false]
    nlinarith

/-- The four masses at `0,1,2,3` sum to one, have mean `u`, and have second binomial moment `v`. -/
theorem exact_two_masses (u v b : ℚ) :
    (1 - u + v - b) + (u - 2 * v + 3 * b) + (v - 3 * b) + b = 1 ∧
    0 * (1 - u + v - b) + 1 * (u - 2 * v + 3 * b) + 2 * (v - 3 * b) + 3 * b = u ∧
    0 * (1 - u + v - b) + 0 * (u - 2 * v + 3 * b) + 1 * (v - 3 * b) + 3 * b = v := by
  refine ⟨by ring, by ring, by ring⟩

/-- Positivity of the four masses when `v <= u`, with `b = min B (v/3)` and
`0 <= v`, `1 - u + 2v/3 >= 0`, `u - 2v + 3w >= 0`, `0 <= w <= B`. -/
theorem exact_two_masses_nonneg (u v w B : ℚ) (hv0 : 0 ≤ v) (hv : v ≤ u) (hw0 : 0 ≤ w) (hwB : w ≤ B)
    (h0 : 0 ≤ 1 - u + 2 * v / 3) (h1 : 0 ≤ u - 2 * v + 3 * w) :
    0 ≤ 1 - u + v - min B (v / 3) ∧ 0 ≤ u - 2 * v + 3 * min B (v / 3) ∧
    0 ≤ v - 3 * min B (v / 3) ∧ 0 ≤ min B (v / 3) := by
  have hb0 : 0 ≤ min B (v / 3) := by
    exact le_min (le_trans hw0 hwB) (by linarith)
  have hb1 : min B (v / 3) ≤ v / 3 := min_le_right _ _
  refine ⟨by linarith, ?_, by linarith, hb0⟩
  rcases min_choice B (v / 3) with h | h
  · rw [h]; linarith
  · rw [h]; linarith

/-- The box example `N = 4`, `R = 1/4`: `(u, v, w) = (1, 3/8, 1/16)`, minimum `0` at `B = 2w`,
`3/1600` at the red cap `B = 1.99 w`, and the threshold `3w >= v (u - 2R)` with equality. -/
theorem exact_two_box_example :
    (4 : ℚ) * (1 / 4) = 1 ∧ (Nat.choose 4 2 : ℚ) * (1 / 4) ^ 2 = 3 / 8 ∧
    (Nat.choose 4 3 : ℚ) * (1 / 4) ^ 3 = 1 / 16 ∧
    3 / 8 - 3 * (2 * (1 / 16) : ℚ) = 0 ∧ 3 / 8 - 3 * (199 / 100 * (1 / 16) : ℚ) = 3 / 1600 ∧
    3 * (1 / 16 : ℚ) = 3 / 8 * (1 - 2 * (1 / 4)) := by
  norm_num [Nat.choose]

end Conf2Round24Island1Quorum
