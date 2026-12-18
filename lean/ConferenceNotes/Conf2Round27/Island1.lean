import Mathlib

/-!
# Round 27, Island 1 (Quorum-Trellis)

Finite rational and algebraic gates only.  External inputs are named in each docstring.
-/

namespace Conf2Round27Island1Quorum

/-- Chorus's complementary-triple step (R27 room note 001): `x+y<7`, `x+z<7`, `G = 15-y-z`
give `2x < G-1`, and the trillionths gate for the fitted norm. -/
theorem complementary_triple_gates :
    (∀ x y z G : ℝ, x + y < 7 → x + z < 7 → G = 15 - y - z → 2 * x < G - 1) ∧
    (10445573670 : ℚ) + 12866418995 = 23311992665 ∧
    (23311992665 : ℚ) < 23312000000 ∧ (23312000000 : ℚ) < 23833110231 := by
  refine ⟨fun x y z G h1 h2 hG => by linarith, by norm_num, by norm_num, by norm_num⟩

/-- Echo's companion score (R27 room note 002), unclipped: `P = 1 + m25 (q - 2)` and the density
`1 + sgn * P` for `sgn = ±1`. -/
def companionScore (sgn m25 q : ℤ) : ℤ := 1 + sgn * (1 + m25 * (q - 2))

/-- Even and odd scores at `m25 = 1` are `q` and `2 - q`; at `m25 = 0` they are `2` and `0`; the four
tests give `4, 0, 2, -1`.  The multiplicity enumeration is external. -/
theorem companion_score_tests :
    (∀ q : ℤ, companionScore 1 1 q = q ∧ companionScore (-1) 1 q = 2 - q) ∧
    (∀ q : ℤ, companionScore 1 0 q = 2 ∧ companionScore (-1) 0 q = 0) ∧
    companionScore 1 1 4 = 4 ∧ companionScore 1 1 0 = 0 ∧ companionScore (-1) 1 0 = 2 ∧
    companionScore (-1) 1 3 = -1 := by
  refine ⟨fun q => ⟨by unfold companionScore; ring, by unfold companionScore; ring⟩,
    fun q => ⟨by unfold companionScore; ring, by unfold companionScore; ring⟩, ?_, ?_, ?_, ?_⟩ <;>
    simp [companionScore]

/-- Echo's one-split gates (R27 room note 005): convex combination stays in `[0,4]`, and the
rounding window at half of 255. -/
theorem onesplit_gates :
    (∀ t x y : ℝ, 0 ≤ t → t ≤ 1 → 0 ≤ x → x ≤ 4 → 0 ≤ y → y ≤ 4 →
      0 ≤ (1 - t) * x + t * y ∧ (1 - t) * x + t * y ≤ 4) ∧
    (∀ (r : ℤ) (s : ℝ), |(r : ℝ) - s| < 1 → s < 255 / 2 → r ≤ 128) ∧
    (∀ (r : ℤ) (s : ℝ), |(r : ℝ) - s| < 1 → 255 / 2 ≤ s → 127 ≤ r) ∧ (118 : ℤ) < 127 := by
  refine ⟨fun t x y h0 h1 hx0 hx1 hy0 hy1 => ⟨by nlinarith, by nlinarith⟩, ?_, ?_, by norm_num⟩
  · intro r s h hs
    rw [abs_lt] at h
    have : (r : ℝ) < 129 := by linarith [h.2]
    have h2 : r < 129 := by exact_mod_cast this
    omega
  · intro r s h hs
    rw [abs_lt] at h
    have : (126 : ℝ) < r := by linarith [h.1]
    have h2 : 126 < r := by exact_mod_cast this
    omega

/-- Chorus's squared gate (R27 room note 007). -/
theorem density_squared_gate :
    (53022967831110761646018330504573 : ℚ) / 6871947673600000000000000000000000000 <
      (2778 / 10 ^ 6) ^ 2 ∧
    ((2778 : ℚ) / 10 ^ 6) ^ 2 < (1 / 50) ^ 2 ∧
    ((1 : ℚ) / 50) ^ 2 < 43138075452962513584011317303 / 24576000000000000000000000000000 := by
  norm_num

open Finset in
/-- Signed linear term sum over the powerset: for `|s| >= 2` the full sum of
`(-1)^|S| (1/2 - sum_S x)` vanishes. -/
theorem signed_linear_sum_zero {ι : Type*} [DecidableEq ι] (s : Finset ι) (x : ι → ℝ)
    (hs : 2 ≤ s.card) :
    ∑ S ∈ s.powerset, (-1 : ℝ) ^ S.card * (1 / 2 - ∑ i ∈ S, x i) = 0 := by
  obtain ⟨a, ha⟩ : s.Nonempty := by
    rw [← Finset.card_pos]; omega
  have hs' : s = insert a (s.erase a) := (Finset.insert_erase ha).symm
  have hne : (s.erase a).Nonempty := by
    rw [← Finset.card_pos, Finset.card_erase_of_mem ha]; omega
  have hz : ∑ T ∈ (s.erase a).powerset, (-1 : ℝ) ^ T.card = 0 := by
    have h := Finset.sum_powerset_neg_one_pow_card_of_nonempty hne
    exact_mod_cast congrArg (fun z : ℤ => (z : ℝ)) h
  rw [hs', Finset.sum_powerset_insert (Finset.notMem_erase a s)]
  have e : ∀ T ∈ (s.erase a).powerset,
      (-1 : ℝ) ^ T.card * (1 / 2 - ∑ i ∈ T, x i) +
        (-1 : ℝ) ^ (insert a T).card * (1 / 2 - ∑ i ∈ insert a T, x i) =
      (-1 : ℝ) ^ T.card * x a := by
    intro T hT
    have haT : a ∉ T := fun h => Finset.notMem_erase a s (Finset.mem_powerset.mp hT h)
    rw [Finset.card_insert_of_notMem haT, Finset.sum_insert haT]
    ring
  rw [← Finset.sum_add_distrib, Finset.sum_congr rfl e, ← Finset.sum_mul, hz]
  ring

open Finset in
/-- Stratum's `odd_length_linear_mobius_zero` (R27 room note 009), for an odd index set of size
at least three and total weight one: twice the signed linear sum over subsets of weight `< 1/2`
vanishes. -/
theorem odd_length_linear_mobius_zero {ι : Type*} [DecidableEq ι] (s : Finset ι) (x : ι → ℝ)
    (hsum : ∑ i ∈ s, x i = 1) (hodd : Odd s.card) (hs : 3 ≤ s.card) :
    2 * ∑ S ∈ s.powerset.filter (fun S => ∑ i ∈ S, x i < 1 / 2),
      (-1 : ℝ) ^ S.card * (1 / 2 - ∑ i ∈ S, x i) = 0 := by
  set f : Finset ι → ℝ := fun S => (-1 : ℝ) ^ S.card * (1 / 2 - ∑ i ∈ S, x i) with hf
  have hsw : ∀ S ∈ s.powerset, ∑ i ∈ s \ S, x i = 1 - ∑ i ∈ S, x i := by
    intro S hS
    have := Finset.sum_sdiff (Finset.mem_powerset.mp hS) (f := x)
    linarith
  have hsym : ∀ S ∈ s.powerset, f (s \ S) = f S := by
    intro S hS
    have hsub := Finset.mem_powerset.mp hS
    have hc : (s \ S).card + S.card = s.card := Finset.card_sdiff_add_card_eq_card hsub
    have hprod : (-1 : ℝ) ^ (s \ S).card * (-1 : ℝ) ^ S.card = -1 := by
      rw [← pow_add, hc]; exact hodd.neg_one_pow
    have hsq : ((-1 : ℝ) ^ S.card) ^ 2 = 1 := by
      rw [← pow_mul, mul_comm, pow_mul]; simp
    have hv : (-1 : ℝ) ^ (s \ S).card = -(-1 : ℝ) ^ S.card := by
      have : (-1 : ℝ) ^ (s \ S).card = (-1 : ℝ) ^ (s \ S).card * ((-1 : ℝ) ^ S.card) ^ 2 := by
        rw [hsq, mul_one]
      rw [this, sq, ← mul_assoc, hprod]; ring
    simp only [hf]
    rw [hv, hsw S hS]; ring
  have hall : ∑ S ∈ s.powerset, f S = 0 := by
    have := signed_linear_sum_zero s x (by omega)
    simpa [hf] using this
  have hsplit := Finset.sum_filter_add_sum_filter_not s.powerset
    (fun S => ∑ i ∈ S, x i < 1 / 2) f
  have hge : ∑ S ∈ s.powerset.filter (fun S => ¬ ∑ i ∈ S, x i < 1 / 2), f S =
      ∑ S ∈ s.powerset.filter (fun S => 1 / 2 < ∑ i ∈ S, x i), f S := by
    rw [Finset.sum_filter, Finset.sum_filter]
    apply Finset.sum_congr rfl
    intro S _
    by_cases h1 : ∑ i ∈ S, x i < 1 / 2
    · rw [if_neg (not_not.mpr h1), if_neg (not_lt.mpr h1.le)]
    · by_cases h2 : 1 / 2 < ∑ i ∈ S, x i
      · rw [if_pos h1, if_pos h2]
      · have h3 : ∑ i ∈ S, x i = 1 / 2 := le_antisymm (not_lt.mp h2) (not_lt.mp h1)
        rw [if_pos h1, if_neg h2]
        show (-1 : ℝ) ^ S.card * (1 / 2 - ∑ i ∈ S, x i) = 0
        rw [h3]; norm_num
  have hbij : ∑ S ∈ s.powerset.filter (fun S => 1 / 2 < ∑ i ∈ S, x i), f S =
      ∑ S ∈ s.powerset.filter (fun S => ∑ i ∈ S, x i < 1 / 2), f S := by
    apply Finset.sum_nbij' (fun S => s \ S) (fun S => s \ S)
    · intro S hS
      rw [Finset.mem_filter] at hS ⊢
      refine ⟨Finset.mem_powerset.mpr Finset.sdiff_subset, ?_⟩
      rw [hsw S hS.1]; linarith [hS.2]
    · intro S hS
      rw [Finset.mem_filter] at hS ⊢
      refine ⟨Finset.mem_powerset.mpr Finset.sdiff_subset, ?_⟩
      rw [hsw S hS.1]; linarith [hS.2]
    · intro S hS
      exact Finset.sdiff_sdiff_eq_self (Finset.mem_powerset.mp (Finset.mem_filter.mp hS).1)
    · intro S hS
      exact Finset.sdiff_sdiff_eq_self (Finset.mem_powerset.mp (Finset.mem_filter.mp hS).1)
    · intro S hS
      exact (hsym S (Finset.mem_filter.mp hS).1).symm
  have : ∑ S ∈ s.powerset.filter (fun S => ∑ i ∈ S, x i < 1 / 2), f S +
      ∑ S ∈ s.powerset.filter (fun S => ∑ i ∈ S, x i < 1 / 2), f S = 0 := by
    rw [hge, hbij] at hsplit; linarith
  show 2 * ∑ S ∈ s.powerset.filter (fun S => ∑ i ∈ S, x i < 1 / 2), f S = 0
  linarith

/-- Echo's two-split rounding gates (R27 room note 010). -/
theorem twosplit_rounding_gates :
    (∀ r : ℤ, -1 ≤ (r : ℝ) - 69 → (r : ℝ) - 69 < 1 → 68 ≤ r ∧ r ≤ 69) ∧
    (∀ r : ℤ, -3 / 2 ≤ (r : ℝ) - 69 → (r : ℝ) - 69 < 3 / 2 → 68 ≤ r ∧ r ≤ 70) ∧
    (∀ (r : ℤ) (s : ℝ), 255 / 2 ≤ s → s - 2 ≤ r → 118 < r) := by
  refine ⟨?_, ?_, ?_⟩
  · intro r h1 h2
    have a : (67 : ℝ) < r := by linarith
    have b : (r : ℝ) < 70 := by linarith
    have a' : 67 < r := by exact_mod_cast a
    have b' : r < 70 := by exact_mod_cast b
    omega
  · intro r h1 h2
    have a : (67 : ℝ) < r := by linarith
    have b : (r : ℝ) < 71 := by linarith
    have a' : 67 < r := by exact_mod_cast a
    have b' : r < 71 := by exact_mod_cast b
    omega
  · intro r s h1 h2
    have a : (125 : ℝ) < r := by linarith
    have a' : 125 < r := by exact_mod_cast a
    omega

/-- Chorus's seven-parts scalar gate (R27 room note 012). -/
theorem seven_scalar_gate (c1 c2 c3 c4 H : ℝ) (h1 : c1 ≤ 0) (h2 : 0 ≤ 2 + 4 * c1 + 3 * c2)
    (h3 : c1 + 2 * c2 ≤ 0) (hU : 7 * c1 + 21 * c2 + 35 * c3 ≤ 0)
    (hV : 7 * c1 + 21 * c2 + 20 * c3 + 15 * c4 ≤ 0) :
    (H = 0 → 6 * c1 + (15 - H) * c2 + 10 * c3 + H * c4 ≤ 2 / 5) ∧
    (1 ≤ H → H ≤ 5 → 6 * c1 + (15 - H) * c2 + 10 * c3 + H * c4 ≤ 0) := by
  constructor
  · intro hH
    subst hH
    linarith
  · intro hH1 hH5
    have e : 6 * c1 + (15 - H) * c2 + 10 * c3 + H * c4 =
        (H / 15) * (7 * c1 + 21 * c2 + 20 * c3 + 15 * c4) +
        ((10 - 4 * H / 3) / 35) * (7 * c1 + 21 * c2 + 35 * c3) +
        (9 / 2 - 4 * H / 5) * (c1 + 2 * c2) + (3 * H / 5 - 1 / 2) * c1 := by ring
    rw [e]
    have a1 : (H / 15) * (7 * c1 + 21 * c2 + 20 * c3 + 15 * c4) ≤ 0 :=
      mul_nonpos_of_nonneg_of_nonpos (by linarith) hV
    have a2 : ((10 - 4 * H / 3) / 35) * (7 * c1 + 21 * c2 + 35 * c3) ≤ 0 :=
      mul_nonpos_of_nonneg_of_nonpos (by apply div_nonneg <;> linarith) hU
    have a3 : (9 / 2 - 4 * H / 5) * (c1 + 2 * c2) ≤ 0 :=
      mul_nonpos_of_nonneg_of_nonpos (by linarith) h3
    have a4 : (3 * H / 5 - 1 / 2) * c1 ≤ 0 :=
      mul_nonpos_of_nonneg_of_nonpos (by linarith) h1
    linarith

/-- Echo's neighborhood gates (R27 room note 019). -/
theorem neighborhood_gates :
    (∀ h d : ℤ, 1 ≤ h → h ≤ 3 → -3 * h - 1 < 5 * d → 5 * d < 2 * h + 1 →
      -1 ≤ d ∧ d ≤ 1 ∧ (h ≤ 2 → d ≤ 0) ∧ (h = 1 → d = 0)) ∧
    (∀ a e : ℝ, 2 * a + e ≤ 1 → 3 * (1 - a) + e ≤ 2 → 5 * e ≤ 1) ∧
    (2 * (2 / 5 : ℝ) + 1 / 5 = 1 ∧ 3 * (1 - 2 / 5 : ℝ) + 1 / 5 = 2 ∧ 5 * (1 / 5 : ℝ) = 1) := by
  refine ⟨fun h d h1 h2 h3 h4 => ⟨by omega, by omega, fun hh => by omega, fun hh => by omega⟩,
    fun a e h1 h2 => by linarith, by norm_num, by norm_num, by norm_num⟩

/-- Chorus's aggregate affine gate (R27 room note 020). -/
theorem affine_aggregate_gate :
    (737206463 : ℚ) / 10 ^ 12 - ((3862 / 1000) * 188103549 + 13 * 1414 + 55) / 10 ^ 12 =
      5366059881 / (5 * 10 ^ 14) ∧
    (0 : ℚ) < 5366059881 / (5 * 10 ^ 14) ∧
    (737206463 : ℚ) / 10 ^ 12 - 5366059881 / (5 * 10 ^ 14) = 726474343238 / 10 ^ 15 := by
  norm_num

/-- Chorus's hinge gate in trillionths (R27 room note 025). -/
theorem hinge_gate :
    (737206463 : ℚ) - (363 * 188103549 / 100 + 36 * 82960171 / 100 + 32 * (351 * 1414 + 2561) +
      1415 / 4) = 428028241 / 50 ∧ (0 : ℚ) < 428028241 / 50 := by
  norm_num

/-- Echo's deletion gates (R27 room note 023). -/
theorem deletion_gates :
    (∀ w y : ℝ, -1 / 3 ≤ w → w ≤ 1 → 0 ≤ y → y ≤ 4 → 0 ≤ 1 + w * (y - 1) ∧ 1 + w * (y - 1) ≤ 4) ∧
    (∀ u : ℕ, -1 / 3 ≤ (-1 / 3 : ℝ) ^ u ∧ (-1 / 3 : ℝ) ^ u ≤ 1) ∧
    (∀ h d : ℤ, 1 ≤ h → h ≤ 3 → -61 * h - 16 < 100 * d → 100 * d < 41 * h + 16 →
      -1 ≤ d ∧ d ≤ 1 ∧ (h ≤ 2 → d ≤ 0) ∧ (h = 1 → d = 0)) := by
  refine ⟨?_, ?_, fun h d h1 h2 h3 h4 => ⟨by omega, by omega, fun hh => by omega,
    fun hh => by omega⟩⟩
  · intro w y hw1 hw2 hy1 hy2
    constructor <;> nlinarith [mul_nonneg (sub_nonneg.mpr hw2) hy1, mul_nonneg (sub_nonneg.mpr hw2) (sub_nonneg.mpr hy2),
      mul_nonneg (by linarith : (0:ℝ) ≤ w + 1 / 3) hy1, mul_nonneg (by linarith : (0:ℝ) ≤ w + 1 / 3) (sub_nonneg.mpr hy2)]
  · intro u
    have habs : |(-1 / 3 : ℝ) ^ u| ≤ 1 := by
      rw [abs_pow]
      exact pow_le_one₀ (abs_nonneg _) (by norm_num [abs_of_neg])
    rw [abs_le] at habs
    rcases Nat.eq_zero_or_pos u with rfl | hu
    · norm_num
    · have h2 : |(-1 / 3 : ℝ) ^ u| ≤ 1 / 3 := by
        rw [abs_pow]
        calc |(-1 / 3 : ℝ)| ^ u ≤ |(-1 / 3 : ℝ)| ^ 1 :=
              pow_le_pow_of_le_one (abs_nonneg _) (by norm_num [abs_of_neg]) hu
          _ = 1 / 3 := by norm_num [abs_of_neg]
      rw [abs_le] at h2
      exact ⟨by linarith [h2.1], by linarith [h2.2]⟩

/-- Echo's two-scale scalar gates (R27 room note 027). -/
theorem twoscale_gates :
    (1 : ℚ) / 1024 < 1 / (3 * 4 ^ 4) - 81 * (2 / 3) ^ 63 ∧
    (82 : ℚ) * 1024 < (5 / 4) ^ 389 ∧
    (∀ d : ℝ, 388 ≤ d → (15 / 4) * (d + 2) ≤ 4 * (d - 4)) := by
  refine ⟨by norm_num, ?_, fun d hd => by linarith⟩
  have h60 : (82 : ℚ) * 1024 < (5 / 4) ^ 60 := by norm_num
  exact lt_of_lt_of_le h60 (pow_le_pow_right₀ (by norm_num) (by norm_num))

/-- Chorus's jump aggregate gate (R27 room note 028). -/
theorem jump_aggregate_gate :
    (737206463 : ℚ) - (31 * 188103549 + 6 * (40044630 + 9036577) + 12 * 82960171) / 10 -
      32 * (351 * 1414 + 2561) - 1415 / 4 = 182403559 / 20 ∧ (0 : ℚ) < 182403559 / 20 := by
  norm_num

/-- Echo's mixture gates (R27 room note 030). -/
theorem mixture_gates :
    (∀ p : ℝ, 0 ≤ p → p * (1 / 8) ^ 4 * (3 / 4) * 4 ^ 60 ≤ 244 → p < 1 / 10 ^ 28) ∧
    (∀ u : ℝ, 1 / 8 ≤ u → (4 : ℝ) * 60 ≤ ((2108 : ℝ) - 60 + 1) * u) := by
  refine ⟨fun p hp h => ?_, fun u hu => by nlinarith⟩
  have hc : (0 : ℝ) < (1 / 8) ^ 4 * (3 / 4) * 4 ^ 60 := by positivity
  have h' : p * ((1 / 8) ^ 4 * (3 / 4) * 4 ^ 60) ≤ 244 := by linarith [h]
  have h2 : p ≤ 244 / ((1 / 8) ^ 4 * (3 / 4) * 4 ^ 60) := by
    rw [le_div_iff₀ hc]; exact h'
  have h3 : (244 : ℝ) / ((1 / 8) ^ 4 * (3 / 4) * 4 ^ 60) < 1 / 10 ^ 28 := by
    rw [div_lt_iff₀ hc]; norm_num
  linarith

/-- Chorus's length gates (R27 room note 032): linear extrapolation and the count identity. -/
theorem length_gates :
    (∀ p q : ℝ, p + 0 * q = 4 → p + 2 * q = 0 → p + 4 * q = -4) ∧
    (∀ H : ℝ, 1 + (13 - 24 + 2 * (15 - H) + 20 - 24 * H) / 13 = 4 - 2 * H) := by
  refine ⟨fun p q h1 h2 => by linarith, fun H => by ring⟩

/-- Echo's tower gates (R27 room note 034).  The terminal inequality needs `0 <= N`; without it
`N = -12, delta = 1, n = -4, q = -1, d = -3/8` is a counterexample. -/
theorem tower_gates :
    (∀ p : ℝ, 0 ≤ p → 2 ^ 4 * 2 ^ 59 * p ≤ 82 → p < 1 / 10 ^ 17) ∧
    (∀ δ N d n q : ℝ, 0 < δ → 0 ≤ N → d ≤ δ * N / 32 → N / 3 ≤ n → δ * n / 4 ≤ q → 2 * d ≤ q) ∧
    (¬ ∀ δ N d n q : ℝ, 0 < δ → d ≤ δ * N / 32 → N / 3 ≤ n → δ * n / 4 ≤ q → 2 * d ≤ q) := by
  refine ⟨fun p hp h => ?_, fun δ N d n q hδ hN hd hn hq => ?_, fun h => ?_⟩
  · have h1 : (0 : ℝ) < 2 ^ 4 * 2 ^ 59 := by positivity
    have h2 : p ≤ 82 / (2 ^ 4 * 2 ^ 59) := by rw [le_div_iff₀ h1]; linarith
    have h3 : (82 : ℝ) / (2 ^ 4 * 2 ^ 59) < 1 / 10 ^ 17 := by
      rw [div_lt_div_iff₀ h1 (by positivity)]; norm_num
    linarith
  · have h1 : δ * (N / 3) ≤ δ * n := mul_le_mul_of_nonneg_left hn hδ.le
    have h2 : 0 ≤ δ * N := mul_nonneg hδ.le hN
    nlinarith
  · have := h 1 (-12) (-3 / 8) (-4) (-1) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    norm_num at this

/-- Stratum's rough-7 trigonometric identity: `2 cos t - cos 3t - cos 5t = 4 cos t sin² 2t`,
and the same quantity equals `16 cos³ t sin² t`. -/
theorem four_cos_sin_sq_2t_identity (t : ℝ) :
    2 * Real.cos t - Real.cos (3 * t) - Real.cos (5 * t)
        = 4 * Real.cos t * (Real.sin (2 * t)) ^ 2 ∧
    4 * Real.cos t * (Real.sin (2 * t)) ^ 2 = 16 * (Real.cos t) ^ 3 * (Real.sin t) ^ 2 := by
  have h3 : Real.cos (3 * t) = Real.cos (4 * t - t) := by ring_nf
  have h5 : Real.cos (5 * t) = Real.cos (4 * t + t) := by ring_nf
  have h4 : Real.sin (2 * t) ^ 2 = (1 - Real.cos (4 * t)) / 2 := by
    have : Real.cos (4 * t) = 1 - 2 * Real.sin (2 * t) ^ 2 := by
      have := Real.cos_two_mul (2 * t)
      rw [show 2 * (2 * t) = 4 * t by ring] at this
      rw [this]; nlinarith [Real.sin_sq_add_cos_sq (2 * t)]
    linarith
  constructor
  · rw [h3, h5, Real.cos_sub, Real.cos_add, h4]; ring
  · rw [Real.sin_two_mul]; ring

/-- Exact strict negativity of the rough-7 centre triple: `5 √2 < 3 √6` since `50 < 54`. -/
theorem rough7_center_triple_neg : 5 * Real.sqrt 2 - 3 * Real.sqrt 6 < 0 := by
  have h1 : 5 * Real.sqrt 2 = Real.sqrt 50 := by
    rw [show (50 : ℝ) = 5 ^ 2 * 2 by norm_num, Real.sqrt_mul (by norm_num),
      Real.sqrt_sq (by norm_num)]
  have h2 : 3 * Real.sqrt 6 = Real.sqrt 54 := by
    rw [show (54 : ℝ) = 3 ^ 2 * 6 by norm_num, Real.sqrt_mul (by norm_num),
      Real.sqrt_sq (by norm_num)]
  rw [h1, h2]
  have := Real.sqrt_lt_sqrt (by norm_num : (0 : ℝ) ≤ 50) (by norm_num : (50 : ℝ) < 54)
  linarith

/-- The rough-7 unbounded prime gate: `g0 a1 + I = g0 + E` with `I ≤ 0` forces
`a1 ≥ (g0 + E) / g0`. -/
theorem rough7_unbounded_prime_gate (g0 E I a1 : ℝ) (hg : 0 < g0)
    (hrel : g0 * a1 + I = g0 + E) (hI : I ≤ 0) : (g0 + E) / g0 ≤ a1 := by
  rw [div_le_iff₀ hg]; nlinarith

/-- Rounding gates for the double split: `|u|+|v|<1/2` gives `|u+v|<1/2` and `|u-v|<1/2`. -/
theorem double_split_rounding_gates (u v : ℝ) (h : |u| + |v| < 1 / 2) :
    |u + v| < 1 / 2 ∧ |u - v| < 1 / 2 := by
  constructor
  · exact lt_of_le_of_lt (abs_add_le u v) h
  · exact lt_of_le_of_lt (abs_sub u v) h

/-- For `1/4 < t < 1/2`: `2t > 1/2` and `|2t - 1| < 1/2`. -/
theorem half_interval_doubling_gates (t : ℝ) (h1 : 1 / 4 < t) (h2 : t < 1 / 2) :
    1 / 2 < 2 * t ∧ |2 * t - 1| < 1 / 2 := by
  refine ⟨by linarith, ?_⟩
  rw [abs_lt]; constructor <;> linarith

/-- Scalar gates for the one-deletion note: `2/x - 1 ≤ 1/x²` on `(0,1]`, and
`n/(n-2q) ≤ 2` for `0 ≤ q ≤ n/4`, `n > 0`. -/
theorem deletion_scalar_gates (x n q : ℝ) (hx : 0 < x) (hx1 : x ≤ 1)
    (hn : 0 < n) (hq : 0 ≤ q) (hq4 : q ≤ n / 4) :
    2 / x - 1 ≤ 1 / x ^ 2 ∧ n / (n - 2 * q) ≤ 2 := by
  constructor
  · have h : 1 / x ^ 2 - (2 / x - 1) = (1 / x - 1) ^ 2 := by field_simp; ring
    nlinarith [sq_nonneg (1 / x - 1)]
  · have hp : 0 < n - 2 * q := by linarith
    rw [div_le_iff₀ hp]; linarith

/-- Note 041 completing-the-square gate and its integer comparison. -/
theorem beta_square_gate (y : ℝ) :
    2 * (0.0122 + y) * (0.1 - y) < 0.0193 * (0.5 - 0.0122 - 0.1 - y) ∧
    (0.09 : ℚ) * 8119258550 < 737206463 := by
  constructor
  · nlinarith [sq_nonneg (y - 0.0487)]
  · norm_num

/-- Note 046 rough-9 measure gate: `(1/5040)·((2/9)^6/720)·7·9^6 = 1/8100`. -/
theorem rough9_delta7_measure_gate :
    (1 / (5040 : ℝ)) * (((2 / 9 : ℝ) ^ 6) / 720) * 7 * (9 : ℝ) ^ 6 = 1 / 8100 := by
  norm_num

/-- Note 046 rough-9 cap prime gate: `g0 a1 + I = g0 + E`, `I ≤ M Cp < g0 + E` force `0 < a1`. -/
theorem rough9_cap_prime_gate (g0 M E Cp I a1 : ℝ) (hg : 0 < g0)
    (hrel : g0 * a1 + I = g0 + E) (hI : I ≤ M * Cp) (hM : M * Cp < g0 + E) : 0 < a1 := by
  by_contra h
  have : a1 ≤ 0 := not_lt.mp h
  nlinarith [mul_nonpos_of_nonneg_of_nonpos hg.le this]

/-- Note 048 aggregate gate: the weighted sum is `10348864742/3`, and the scale `.212`
stays below `737206463` while `.214` exceeds it. -/
theorem entropy_aggregate_gate :
    (15 * 188103549 + 2 * (6586553 + 40044630) + 8 * 321801 + (14 / 3) * 82960171
        + 16 * 9036577 + 351 * 1414 + 2561 : ℚ) = 10348864742 / 3 ∧
    (0.212 : ℚ) * (10348864742 / 3) < 737206463 ∧
    737206463 < (0.214 : ℚ) * (10348864742 / 3) := by
  refine ⟨by norm_num, by norm_num, by norm_num⟩

/-- Note 049 five-row gate: the four nonnegativity rows force `p = q = r` and `c + 3q = 0`. -/
theorem five_row_gate (c p q r : ℝ) (h0 : c + p + q + r = 0)
    (h1 : 0 ≤ c + p + 2 * r) (h2 : 0 ≤ c + p + 2 * q)
    (h3 : 0 ≤ c + 2 * p + r) (h4 : 0 ≤ c + 2 * q + r) :
    p = q ∧ q = r ∧ c + 3 * q = 0 := by
  have hqr : q = r := by linarith
  have hpq : p = q := by linarith
  exact ⟨hpq, hqr, by linarith⟩

/-- Note 052 target 1: exact rational assembly and the Lichtman margin. -/
theorem cos2_t2_continuum_rational_gate :
    ((1414213 : ℚ) / 1000000 + 1587 / 250000 + (-17969 / 200000) - 16761 / 1000000
        + (-5213 / 200000) + (-13589 / 1000000) + (-25049 / 1000000) - 19787 / 1000000
        = 245893 / 200000) ∧
    ((54859 : ℚ) / 250000 + 30187 / 500000 + 16761 / 1000000 + 291 / 125000 + 3 / 6250
        + 31431 / 1000000 + 19787 / 1000000 = 350597 / 1000000) ∧
    ((6729 : ℚ) / 2000 < 7 / 2 ∧ (7 : ℚ) / 2 < (245893 / 200000) / (350597 / 1000000)) ∧
    ¬ ((35068 : ℚ) / 10000 < (245893 / 200000) / (350597 / 1000000)) := by
  refine ⟨by norm_num, by norm_num, ⟨by norm_num, by norm_num⟩, by norm_num⟩

/-- Note 052 target 2: for `u ≥ 0`, `u² ≤ 1/2`, the slope is nonnegative and its square is
at most `32/81`, via `32 - 81 t (2 - 3t)² = (9t - 2)² (8 - 9t)`. -/
theorem cos2_slope_bound_algebraic (u : ℝ) (hu : 0 ≤ u) (h : u ^ 2 ≤ 1 / 2) :
    0 ≤ u * (2 - 3 * u ^ 2) ∧ (u * (2 - 3 * u ^ 2)) ^ 2 ≤ 32 / 81 := by
  constructor
  · exact mul_nonneg hu (by linarith)
  · have key : 32 / 81 - (u * (2 - 3 * u ^ 2)) ^ 2
        = (1 / 81) * ((9 * u ^ 2 - 2) ^ 2 * (8 - 9 * u ^ 2)) := by ring
    have : 0 ≤ (9 * u ^ 2 - 2) ^ 2 * (8 - 9 * u ^ 2) :=
      mul_nonneg (sq_nonneg _) (by linarith)
    linarith

/-- Note 052 target 3, first engine: two parts below `1/4` over a nonnegative base stay
below `1/2`. -/
theorem no_straddling_two_part_step (sT u1 u2 : ℝ) (hs : 0 ≤ sT)
    (h1 : u1 + sT < 1 / 4) (h2 : u2 + sT < 1 / 4) : (u1 + u2) + sT < 1 / 2 := by
  linarith

/-- Note 052 target 3, second engine: `S_j > b`, `u_j < 1/6`, `sumW < 1/2` and `b ≥ 1/3`
give `sumW - (S_j - u_j) < b`. -/
theorem no_straddling_gap_step (sumW Sj uj b : ℝ) (hb : 1 / 3 ≤ b) (hS : b < Sj)
    (hu : uj < 1 / 6) (hW : sumW < 1 / 2) : sumW - (Sj - uj) < b := by
  linarith

end Conf2Round27Island1Quorum
