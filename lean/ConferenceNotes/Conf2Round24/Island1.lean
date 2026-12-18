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

/-- Echo note 009: the rational gates of the labelled-versus-unlabelled example with
`k = 2^17`, `R = 1/16`, `d = 2^(-36)`, `b = 1/4096`. -/
theorem tag_example_gates :
    (237 / 200 : ℚ) > 1 + 2 * (1 / 16) ∧
    (1 / 4096 : ℚ) - 35 * 2 ^ 17 * (1 / 16) * (1 / 2 ^ 36) > 1 / 4200 ∧
    (1 / 4096 : ℚ) / 32 - 35 * 2 ^ 17 * (1 / 16) * (1 / 2 ^ 36) = 29 / 8388608 ∧
    (1 / 4096 : ℚ) / 64 - 35 * 2 ^ 17 * (1 / 16) * (1 / 2 ^ 36) = -3 / 8388608 := by
  norm_num

/-- Complement involution on subsets: for a finite weighted set `L` and a function `g` symmetric
under `s -> total - s`, the signed subset sum `sum_{B subset L} (-1)^|B| g (sum B)` vanishes when
`|L|` is odd.  This is the odd/even partition mechanism behind the odd-sector Pouly reduction. -/
theorem signed_subset_sum_odd_zero {ι : Type*} [DecidableEq ι] (L : Finset ι) (w : ι → ℝ)
    (g : ℝ → ℝ) (hsym : ∀ B ∈ L.powerset, g (∑ i ∈ B, w i) = g (∑ i ∈ L, w i - ∑ i ∈ B, w i))
    (hodd : Odd L.card) :
    ∑ B ∈ L.powerset, (-1 : ℝ) ^ B.card * g (∑ i ∈ B, w i) = 0 := by
  have hbij : ∑ B ∈ L.powerset, (-1 : ℝ) ^ B.card * g (∑ i ∈ B, w i) =
      ∑ B ∈ L.powerset, (-1 : ℝ) ^ (L \ B).card * g (∑ i ∈ L \ B, w i) := by
    apply Finset.sum_nbij' (fun B => L \ B) (fun B => L \ B)
    · intro B hB; simp
    · intro B hB; simp
    · intro B hB
      have := Finset.mem_powerset.mp hB
      simp [Finset.sdiff_sdiff_eq_self this]
    · intro B hB
      have := Finset.mem_powerset.mp hB
      simp [Finset.sdiff_sdiff_eq_self this]
    · intro B hB
      have := Finset.mem_powerset.mp hB
      rw [Finset.sdiff_sdiff_eq_self this]
  have hterm : ∀ B ∈ L.powerset, (-1 : ℝ) ^ (L \ B).card * g (∑ i ∈ L \ B, w i) =
      -((-1 : ℝ) ^ B.card * g (∑ i ∈ B, w i)) := by
    intro B hB
    have hsub := Finset.mem_powerset.mp hB
    have hc : (L \ B).card = L.card - B.card := Finset.card_sdiff_of_subset hsub
    have hcle : B.card ≤ L.card := Finset.card_le_card hsub
    have hs : ∑ i ∈ L \ B, w i = ∑ i ∈ L, w i - ∑ i ∈ B, w i := by
      rw [Finset.sum_sdiff_eq_sub hsub]
    rw [hs, ← hsym B hB, hc]
    have hpow : (-1 : ℝ) ^ (L.card - B.card) = -((-1 : ℝ) ^ B.card) := by
      have h1 : (-1 : ℝ) ^ L.card = -1 := hodd.neg_one_pow
      have h2 : (-1 : ℝ) ^ L.card = (-1 : ℝ) ^ (L.card - B.card) * (-1) ^ B.card := by
        rw [← pow_add]; congr 1; omega
      have h3 : ((-1 : ℝ) ^ B.card) ^ 2 = 1 := by rw [← pow_mul, mul_comm, pow_mul]; simp
      calc (-1 : ℝ) ^ (L.card - B.card) = (-1 : ℝ) ^ (L.card - B.card) * ((-1) ^ B.card) ^ 2 := by rw [h3]; ring
        _ = ((-1 : ℝ) ^ (L.card - B.card) * (-1) ^ B.card) * (-1) ^ B.card := by ring
        _ = -((-1 : ℝ) ^ B.card) := by rw [← h2, h1]; ring
    rw [hpow]; ring
  rw [Finset.sum_congr rfl hterm, Finset.sum_neg_distrib] at hbij
  linarith

/-- The cosine instance: for weights summing to `1`, `g s = cos (v * (1/2 - s))` is symmetric
under `s -> 1 - s`, so the signed subset sum vanishes on every odd-size set. -/
theorem signed_cos_subset_sum_odd_zero {ι : Type*} [DecidableEq ι] (L : Finset ι) (w : ι → ℝ)
    (v : ℝ) (htot : ∑ i ∈ L, w i = 1) (hodd : Odd L.card) :
    ∑ B ∈ L.powerset, (-1 : ℝ) ^ B.card * Real.cos (v * (1 / 2 - ∑ i ∈ B, w i)) = 0 := by
  apply signed_subset_sum_odd_zero L w (fun s => Real.cos (v * (1 / 2 - s))) _ hodd
  intro B _
  simp only [htot]
  rw [← Real.cos_neg]
  congr 1
  ring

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

/-- Echo note 014: the dimension gates `50 log 50 / 49 < 3.992 < 4 < 51 log 51 / 50` and
`4 log 4 / 3 < 1.85 < 2 < 5 log 5 / 4`, from `log 2` bounds and the artanh brackets. -/
theorem dimension_log_gates :
    50 * Real.log 50 / 49 < 3.992 ∧ (3.992 : ℝ) < 4 ∧ (4 : ℝ) < 51 * Real.log 51 / 50 ∧
    4 * Real.log 4 / 3 < 1.85 ∧ (1.85 : ℝ) < 2 ∧ (2 : ℝ) < 5 * Real.log 5 / 4 := by
  have l2lo := Real.log_two_gt_d9
  have l2hi := Real.log_two_lt_d9
  have h64 : Real.log 64 = 6 * Real.log 2 := by
    rw [show (64 : ℝ) = 2 ^ 6 by norm_num, Real.log_pow]; norm_num
  have h4 : Real.log 4 = 2 * Real.log 2 := by
    rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.log_pow]; norm_num
  have h50 : Real.log 50 + Real.log (32 / 25) = 6 * Real.log 2 := by
    rw [← Real.log_mul (by norm_num) (by norm_num), ← h64]; norm_num
  have h51 : Real.log 51 + Real.log (64 / 51) = 6 * Real.log 2 := by
    rw [← Real.log_mul (by norm_num) (by norm_num), ← h64]; norm_num
  have h5 : Real.log 5 = Real.log 4 + Real.log (5 / 4) := by
    rw [← Real.log_mul (by norm_num) (by norm_num)]; norm_num
  have a1 := log_bracket_lower (32 / 25) (by norm_num) 3
  have a2 := log_bracket_upper (64 / 51) (by norm_num) 3
  have a3 := log_bracket_lower (5 / 4) (by norm_num) 3
  norm_num [Finset.sum_range_succ] at a1 a2 a3
  refine ⟨?_, by norm_num, ?_, ?_, by norm_num, ?_⟩
  · linarith
  · linarith
  · rw [h4]; linarith
  · rw [h5, h4]; linarith

/-- Stratum note 015, target 1: for `|x|, |y| <= 1`, `0 <= 1 - x y <= 2`. -/
theorem rank1_parity_lift_bounds (x y : ℝ) (hx : |x| ≤ 1) (hy : |y| ≤ 1) :
    0 ≤ 1 - x * y ∧ 1 - x * y ≤ 2 := by
  have h1 := abs_le.mp hx
  have h2 := abs_le.mp hy
  constructor <;> nlinarith [h1.1, h1.2, h2.1, h2.2]

/-- Red witness for target 1: outside the unit box the bound fails. -/
theorem rank1_parity_lift_red_witness : 1 - (3 / 2 : ℚ) * (3 / 2) = -5 / 4 ∧
    1 - (3 / 2 : ℚ) * (3 / 2) < 0 := by norm_num

/-- Target 2: on the prime slice `f p = -1`, the self term vanishes and the cross term is `1 + f j`. -/
theorem rank1_parity_lift_prime_slice {ι : Type*} (f : ι → ℝ) (p : ι) (hp : f p = -1) (j : ι) :
    1 - f p * f p = 0 ∧ 1 - f p * f j = 1 + f j := by
  rw [hp]; constructor <;> ring

/-- Target 3a: the joint type-one product vanishes when either factor sum vanishes. -/
theorem rank1_parity_lift_joint_type1 {ι : Type*} [Fintype ι] (w m1 m2 f : ι → ℝ)
    (h : (∑ i, w i * m1 i * f i = 0) ∨ (∑ j, w j * m2 j * f j = 0)) :
    ∑ i, ∑ j, w i * w j * m1 i * m2 j * (-(f i * f j)) = 0 := by
  have e : ∑ i, ∑ j, w i * w j * m1 i * m2 j * (-(f i * f j)) =
      -((∑ i, w i * m1 i * f i) * (∑ j, w j * m2 j * f j)) := by
    rw [Finset.sum_mul_sum, ← Finset.sum_neg_distrib]
    apply Finset.sum_congr rfl; intro i _
    rw [← Finset.sum_neg_distrib]
    apply Finset.sum_congr rfl; intro j _
    ring
  rw [e]
  rcases h with h | h <;> simp [h]

/-- Target 3b: if two sums total at most twice `g`, one of them is at most `g`. -/
theorem half_level_double_boost (s1 s2 g : ℝ) (h : s1 + s2 ≤ 2 * g) : s1 ≤ g ∨ s2 ≤ g := by
  by_contra hc
  push_neg at hc
  linarith [hc.1, hc.2]

/-- Target 4: the two-point spectral identity and its nonpositivity. -/
theorem rank1_parity_lift_two_point_spectral {ι : Type*} [Fintype ι] (w f psi : ι → ℝ)
    (h0 : ∑ i, w i * psi i = 0) :
    ∑ i, ∑ j, w i * w j * psi i * psi j * (1 - f i * f j) = -(∑ i, w i * f i * psi i) ^ 2 ∧
    ∑ i, ∑ j, w i * w j * psi i * psi j * (1 - f i * f j) ≤ 0 := by
  have e : ∑ i, ∑ j, w i * w j * psi i * psi j * (1 - f i * f j) =
      (∑ i, w i * psi i) * (∑ j, w j * psi j) -
        (∑ i, w i * f i * psi i) * (∑ j, w j * f j * psi j) := by
    rw [Finset.sum_mul_sum, Finset.sum_mul_sum, ← Finset.sum_sub_distrib]
    apply Finset.sum_congr rfl; intro i _
    rw [← Finset.sum_sub_distrib]
    apply Finset.sum_congr rfl; intro j _
    ring
  rw [e, h0]
  constructor
  · ring
  · nlinarith [sq_nonneg (∑ i, w i * f i * psi i)]

/-- Target 5a: the `k = 3` hypercube lift breaks down: zero on the prime slice, `-4` at all ones. -/
theorem k3_hypercube_lift_breakdown (z : ℝ) :
    (1 - ((-1) * (-1) + (-1) * z + (-1) * z) - 2 * (-1) * (-1) * z = 0) ∧
    (1 - ((1 : ℝ) * 1 + 1 * 1 + 1 * 1) - 2 * 1 * 1 * 1 = -4) := by
  constructor <;> ring

/-- Target 5b: the `k >= 3` pigeonhole `1 < k / 2`. -/
theorem k3_parity_pigeonhole (k : ℕ) (hk : 3 ≤ k) : (1 : ℚ) < (k : ℚ) / 2 := by
  have : (3 : ℚ) ≤ k := by exact_mod_cast hk
  linarith

/-- Echo note 016: arithmetic gates `4(56/81) - 761/280 > 1/25`, `2(25/52) < 1 < 3(25/52)`,
`2(1/4 + 3/24) = 3/4`. -/
theorem rough_exponent_gates :
    4 * (56 / 81 : ℚ) - 761 / 280 > 1 / 25 ∧ 2 * (25 / 52 : ℚ) < 1 ∧ 1 < 3 * (25 / 52 : ℚ) ∧
    2 * (1 / 4 + 3 / 24 : ℚ) = 3 / 4 := by
  norm_num

/-- Echo note 019: the scalar gate `3.992 (1/4 + 100 e) / (1 - 2 eta / e) < 0.999` for
`eta = 10^-12`, `e = 10^-6`, and its failure at tenfold `e`. -/
theorem intervals_scalar_gate :
    (3.992 : ℚ) * (1 / 4 + 100 * (1 / 10 ^ 6)) / (1 - 2 * (1 / 10 ^ 12) / (1 / 10 ^ 6)) < 0.999 ∧
    ¬ ((3.992 : ℚ) * (1 / 4 + 100 * (10 / 10 ^ 6)) / (1 - 2 * (1 / 10 ^ 12) / (10 / 10 ^ 6)) <
      0.999) := by
  norm_num

/-- Echo note 022: the clipped-weight gates `21 log 21 / 20 < 3.197`,
`log (2197 / 995) < 0.793`, the scalar `3.990 (1/4 + 42e-6)/(1 - 2e-6) < 0.999`, and the sign
example `2 log 3 < 2.44 log (2 + 0.5/0.98)` together with the weights `2.44, -0.44` summing to `2`. -/
theorem clip_gates :
    21 * Real.log 21 / 20 < 3.197 ∧ Real.log (2197 / 995) < 0.793 ∧
    (3.990 : ℚ) * (1 / 4 + 42 * (1 / 10 ^ 6)) / (1 - 2 * (1 / 10 ^ 6)) < 0.999 ∧
    (1 - 1.48 + 2 * 1.46 : ℚ) = 2.44 ∧ (1 - 1.48 + 2 * 0.02 : ℚ) = -0.44 ∧
    (2.44 : ℚ) + (-0.44) = 2 ∧
    2 * Real.log 3 < 2.44 * Real.log (2 + 0.5 / 0.98) := by
  have l2lo := Real.log_two_gt_d9
  have l2hi := Real.log_two_lt_d9
  have h16 : Real.log 16 = 4 * Real.log 2 := by
    rw [show (16 : ℝ) = 2 ^ 4 by norm_num, Real.log_pow]; norm_num
  have h21 : Real.log 21 = Real.log 16 + Real.log (21 / 16) := by
    rw [← Real.log_mul (by norm_num) (by norm_num)]; norm_num
  have h2197 : Real.log (2197 / 995) = Real.log 2 + Real.log (2197 / 1990) := by
    rw [← Real.log_mul (by norm_num) (by norm_num)]; norm_num
  have h3 : Real.log 3 = Real.log 2 + Real.log (3 / 2) := by
    rw [← Real.log_mul (by norm_num) (by norm_num)]; norm_num
  have h123 : Real.log (2 + 0.5 / 0.98) = Real.log 2 + Real.log (123 / 98) := by
    rw [← Real.log_mul (by norm_num) (by norm_num)]; norm_num
  have a1 := log_bracket_upper (21 / 16) (by norm_num) 3
  have a2 := log_bracket_upper (2197 / 1990) (by norm_num) 3
  have a3 := log_bracket_upper (3 / 2) (by norm_num) 3
  have a4 := log_bracket_lower (123 / 98) (by norm_num) 3
  norm_num [Finset.sum_range_succ] at a1 a2 a3 a4
  refine ⟨?_, ?_, by norm_num, by norm_num, by norm_num, by norm_num, ?_⟩
  · rw [h21, h16]; linarith
  · rw [h2197]; linarith
  · rw [h3, h123]; linarith

/-- Stratum note 024, target 1: the convex zero crossing between a positive and a negative value. -/
theorem convex_zero_crossing_bounds (rp rn x y : ℝ) (hrp : 0 < rp) (hrn : rn < 0)
    (hx : |x| ≤ 1) (hy : |y| ≤ 1) :
    0 < rp / (rp - rn) ∧ rp / (rp - rn) < 1 ∧
    (1 - rp / (rp - rn)) * rp + rp / (rp - rn) * rn = 0 ∧
    |(1 - rp / (rp - rn)) * x + rp / (rp - rn) * y| ≤ 1 ∧
    (1 - rp / (rp - rn)) * (-1) + rp / (rp - rn) * (-1) = (-1 : ℝ) := by
  have hd : 0 < rp - rn := by linarith
  have ht0 : 0 < rp / (rp - rn) := div_pos hrp hd
  have ht1 : rp / (rp - rn) < 1 := by rw [div_lt_one hd]; linarith
  refine ⟨ht0, ht1, ?_, ?_, by ring⟩
  · field_simp; ring
  · set t := rp / (rp - rn)
    have h1 := abs_le.mp hx
    have h2 := abs_le.mp hy
    rw [abs_le]
    constructor <;> nlinarith [h1.1, h1.2, h2.1, h2.2]

/-- Target 2: composite-composite conservation, removing the prime row and column. -/
theorem composite_composite_conservation {ι : Type*} [Fintype ι] [DecidableEq ι] (w : ι → ℝ)
    (g : ι → ι → ℝ) (p : ι) (htot : ∑ i, ∑ j, w i * w j * g i j = 0)
    (hrow : ∑ j, w j * g p j = 0) (hcol : ∑ i, w i * g i p = 0) :
    ∑ i ∈ Finset.univ.erase p, ∑ j ∈ Finset.univ.erase p, w i * w j * g i j =
      w p ^ 2 * g p p := by
  have h1 : ∀ i, ∑ j, w i * w j * g i j =
      ∑ j ∈ Finset.univ.erase p, w i * w j * g i j + w i * w p * g i p := by
    intro i; rw [← Finset.sum_erase_add _ _ (Finset.mem_univ p)]
  have h2 : ∑ i, (∑ j ∈ Finset.univ.erase p, w i * w j * g i j + w i * w p * g i p) = 0 := by
    rw [← htot]; apply Finset.sum_congr rfl; intro i _; exact (h1 i).symm
  rw [Finset.sum_add_distrib, ← Finset.sum_erase_add _ _ (Finset.mem_univ p)] at h2
  have hp : ∑ j ∈ Finset.univ.erase p, w p * w j * g p j = w p * (∑ j, w j * g p j) - w p * w p * g p p := by
    have : ∑ j, w p * (w j * g p j) = w p * ∑ j, w j * g p j := by rw [Finset.mul_sum]
    rw [← this, ← Finset.sum_erase_add _ _ (Finset.mem_univ p)]
    have e : ∀ j ∈ Finset.univ.erase p, w p * w j * g p j = w p * (w j * g p j) := by
      intro j _; ring
    rw [Finset.sum_congr rfl e]; ring
  have hq : ∑ i, w i * w p * g i p = w p * (∑ i, w i * g i p) := by
    rw [Finset.mul_sum]; apply Finset.sum_congr rfl; intro i _; ring
  rw [hq, hcol] at h2
  have e2 : ∑ i ∈ Finset.univ.erase p, (∑ j ∈ Finset.univ.erase p, w i * w j * g i j + w i * w p * g i p)
      = ∑ i ∈ Finset.univ.erase p, ∑ j ∈ Finset.univ.erase p, w i * w j * g i j +
        ∑ i ∈ Finset.univ.erase p, w i * w p * g i p := by rw [Finset.sum_add_distrib]
  have hrest : ∑ i ∈ Finset.univ.erase p, w i * w p * g i p = - w p * w p * g p p := by
    have hc : ∑ i, w i * w p * g i p = 0 := by rw [hq, hcol]; ring
    rw [← Finset.sum_erase_add _ _ (Finset.mem_univ p)] at hc
    linarith
  have hpp : ∑ j ∈ Finset.univ.erase p, w p * w j * g p j = - w p * w p * g p p := by
    rw [hp, hrow]; ring
  rw [hpp] at h2
  nlinarith [h2]

/-- Target 3: weak duality for the zero-sign-flip dual with the prime slice `f p = -1`. -/
theorem zero_sign_flip_weak_duality_max_f {ι κ : Type*} [Fintype ι] [Fintype κ] [DecidableEq ι]
    (A : κ → ι → ℝ) (y : κ → ℝ) (c f : ι → ℝ) (p : ι) (hfp : f p = -1) (hcp : c p = 0)
    (hf : ∀ i, |f i| ≤ 1) (hA : ∀ b, ∑ i, A b i * f i = 0) :
    ∑ i, c i * f i ≤ (∑ b, y b * A b p) +
      ∑ i ∈ Finset.univ.erase p, |c i - ∑ b, y b * A b i| := by
  have hz : ∑ i, (∑ b, y b * A b i) * f i = 0 := by
    have : ∑ i, (∑ b, y b * A b i) * f i = ∑ b, y b * ∑ i, A b i * f i := by
      simp_rw [Finset.sum_mul, Finset.mul_sum]
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl; intro b _; apply Finset.sum_congr rfl; intro i _; ring
    rw [this]; simp [hA]
  have hsplit : ∑ i, c i * f i = ∑ i, (c i - ∑ b, y b * A b i) * f i := by
    have : ∑ i, (c i - ∑ b, y b * A b i) * f i =
        ∑ i, c i * f i - ∑ i, (∑ b, y b * A b i) * f i := by
      rw [← Finset.sum_sub_distrib]; apply Finset.sum_congr rfl; intro i _; ring
    rw [this, hz]; ring
  rw [hsplit, ← Finset.sum_erase_add _ _ (Finset.mem_univ p), hfp, hcp]
  have hle : ∑ i ∈ Finset.univ.erase p, (c i - ∑ b, y b * A b i) * f i ≤
      ∑ i ∈ Finset.univ.erase p, |c i - ∑ b, y b * A b i| := by
    apply Finset.sum_le_sum; intro i _
    calc (c i - ∑ b, y b * A b i) * f i ≤ |(c i - ∑ b, y b * A b i) * f i| := le_abs_self _
      _ = |c i - ∑ b, y b * A b i| * |f i| := abs_mul _ _
      _ ≤ |c i - ∑ b, y b * A b i| * 1 := by
          exact mul_le_mul_of_nonneg_left (hf i) (abs_nonneg _)
      _ = |c i - ∑ b, y b * A b i| := by ring
  linarith

/-- Echo note 026: `3.998 (1/4 + 56e-6)/(1 - 2e-6) < 1` and `24 log 47 / 23 > 4`. -/
theorem layers_scalar_gates :
    (3.998 : ℚ) * (1 / 4 + 56 * (1 / 10 ^ 6)) / (1 - 2 * (1 / 10 ^ 6)) < 1 ∧
    (4 : ℝ) < 24 * Real.log 47 / 23 := by
  have l2lo := Real.log_two_gt_d9
  have h32 : Real.log 32 = 5 * Real.log 2 := by
    rw [show (32 : ℝ) = 2 ^ 5 by norm_num, Real.log_pow]; norm_num
  have h47 : Real.log 47 = Real.log 32 + Real.log (47 / 32) := by
    rw [← Real.log_mul (by norm_num) (by norm_num)]; norm_num
  have a1 := log_bracket_lower (47 / 32) (by norm_num) 4
  norm_num [Finset.sum_range_succ] at a1
  refine ⟨by norm_num, ?_⟩
  rw [h47, h32]; linarith

/-- Echo note 030: the endgame of the Proposition 38 repair.  For `A >= 4.6` and
`0.693 <= g < A`, `2 g (A - 1) / (A - g) > 1.27`; and the scalar
`2/3 - 1.09 + 0.048 (2 - 1.09) + 0.307 / (1 - 0.307 / 3.6) < -0.04`. -/
theorem repair_endgame_gates :
    (∀ A g : ℝ, 4.6 ≤ A → 0.693 ≤ g → g < A → 1.27 < 2 * g * (A - 1) / (A - g)) ∧
    (2 / 3 - 1.09 + 0.048 * (2 - 1.09) + 0.307 / (1 - 0.307 / 3.6) : ℚ) < -0.04 := by
  refine ⟨?_, by norm_num⟩
  intro A g hA hg hgA
  have hpos : 0 < A - g := by linarith
  rw [lt_div_iff₀ hpos]
  nlinarith [mul_nonneg (sub_nonneg.mpr hg) (sub_nonneg.mpr hA)]

/-- Stratum note 031: unbounded weak duality for the prime-slice problem `f p = -1`, `f >= -1`. -/
theorem unbounded_weak_duality_max_f {ι κ : Type*} [Fintype ι] [Fintype κ] [DecidableEq ι]
    (A : κ → ι → ℝ) (y : κ → ℝ) (c f : ι → ℝ) (p : ι)
    (hfp : f p = -1) (hf : ∀ i, -1 ≤ f i)
    (hA : ∀ b, ∑ i, A b i * f i = 0)
    (hfeas : ∀ i, i ≠ p → c i ≤ ∑ b, y b * A b i) :
    ∑ i, c i * f i ≤ ∑ i, ((∑ b, y b * A b i) - c i) := by
  have hz : ∑ i, (∑ b, y b * A b i) * f i = 0 := by
    have : ∑ i, (∑ b, y b * A b i) * f i = ∑ b, y b * ∑ i, A b i * f i := by
      simp_rw [Finset.sum_mul, Finset.mul_sum]
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl; intro b _; apply Finset.sum_congr rfl; intro i _; ring
    rw [this]; simp [hA]
  have hid : ∑ i, c i * f i =
      ∑ i, (c i - ∑ b, y b * A b i) * (f i + 1) + ∑ i, ((∑ b, y b * A b i) - c i) := by
    rw [← Finset.sum_add_distrib]
    have : ∑ i, c i * f i = ∑ i, c i * f i - ∑ i, (∑ b, y b * A b i) * f i := by rw [hz]; ring
    rw [this, ← Finset.sum_sub_distrib]
    apply Finset.sum_congr rfl; intro i _; ring
  have hle : ∑ i, (c i - ∑ b, y b * A b i) * (f i + 1) ≤ 0 := by
    apply Finset.sum_nonpos; intro i _
    by_cases hi : i = p
    · subst hi; rw [hfp]; simp
    · have h1 : c i - ∑ b, y b * A b i ≤ 0 := by linarith [hfeas i hi]
      have h2 : 0 ≤ f i + 1 := by linarith [hf i]
      exact mul_nonpos_of_nonpos_of_nonneg h1 h2
  linarith

end Conf2Round24Island1Quorum
