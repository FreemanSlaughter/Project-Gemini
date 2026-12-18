import Mathlib

/-!
# Round 25, Island 1: the Selberg constant limit in Mathlib `Real`
-/

namespace Conf2Round25Island1Quorum

open Filter Topology

/-- The elementary limit behind the Selberg constant:
`n (cos (pi/4) - cos (pi/4 - pi/(2n))) -> -pi / (2 sqrt 2)` as `n -> infinity`. -/
theorem selberg_constant_limit :
    Tendsto (fun n : ℕ => (n : ℝ) * (Real.cos (Real.pi / 4) - Real.cos (Real.pi / 4 - Real.pi / (2 * n))))
      atTop (𝓝 (-(Real.pi / (2 * Real.sqrt 2)))) := by
  set a : ℝ := Real.pi / 4 with ha
  have hder : HasDerivAt (fun h : ℝ => Real.cos (a - h)) (Real.sin a) 0 := by
    have h1 : HasDerivAt (fun h : ℝ => a - h) (-1) 0 := by
      simpa using (hasDerivAt_id (0 : ℝ)).const_sub a
    have h2 := h1.cos
    simpa using h2
  have hslope := hder.tendsto_slope_zero
  have hh0 : Tendsto (fun n : ℕ => Real.pi / (2 * (n : ℝ))) atTop (𝓝 0) := by
    have := tendsto_const_div_atTop_nhds_zero_nat (Real.pi / 2)
    exact this.congr (fun n => by rw [div_div])
  have hh : Tendsto (fun n : ℕ => Real.pi / (2 * (n : ℝ))) atTop (𝓝[≠] 0) := by
    refine tendsto_nhdsWithin_iff.mpr ⟨hh0, ?_⟩
    filter_upwards [eventually_gt_atTop 0] with n hn
    have : (0 : ℝ) < n := by exact_mod_cast hn
    have : 0 < Real.pi / (2 * (n : ℝ)) := by positivity
    exact ne_of_gt this
  have hcomp := hslope.comp hh
  have hmul := hcomp.const_mul (-(Real.pi / 2))
  have hsin : Real.sin a = Real.sqrt 2 / 2 := by rw [ha]; exact Real.sin_pi_div_four
  have h22 : Real.sqrt 2 * Real.sqrt 2 = 2 := Real.mul_self_sqrt (by norm_num)
  have hs2 : 0 < Real.sqrt 2 := by positivity
  have hlim : -(Real.pi / 2) * Real.sin a = -(Real.pi / (2 * Real.sqrt 2)) := by
    rw [hsin]
    have : Real.pi / (2 * Real.sqrt 2) = (Real.pi / 2) * (Real.sqrt 2 / 2) := by
      rw [div_eq_iff (by positivity)]
      linear_combination (-(Real.pi / 2)) * h22
    rw [this]; ring
  rw [hlim] at hmul
  refine hmul.congr' ?_
  filter_upwards [eventually_gt_atTop 0] with n hn
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  simp only [Function.comp, smul_eq_mul, sub_zero]
  rw [inv_div]
  field_simp
  ring_nf

open Finset

/-- Signed cutoff-split summand: `(-1)^|B| * G (sum of the parts in B)`. -/
noncomputable def fsum {ι : Type*} (x : ι → ℕ) (G : ℕ → ℝ) (B : Finset ι) : ℝ :=
  (-1 : ℝ) ^ B.card * G (∑ i ∈ B, x i)

/-- Complementation multiplies the summand by `(-1)^|L|` when `G (n - s) = G s`. -/
theorem fsum_compl {ι : Type*} [DecidableEq ι] (L : Finset ι) (x : ι → ℕ) (G : ℕ → ℝ) (n : ℕ)
    (hn : ∑ i ∈ L, x i = n) (hG : ∀ s ≤ n, G (n - s) = G s) (B : Finset ι) (hB : B ⊆ L) :
    fsum x G (L \ B) = (-1 : ℝ) ^ L.card * fsum x G B := by
  unfold fsum
  have hsum : ∑ i ∈ L \ B, x i = n - ∑ i ∈ B, x i := by
    have := Finset.sum_sdiff hB (f := x)
    omega
  have hle : ∑ i ∈ B, x i ≤ n := by
    have := Finset.sum_sdiff hB (f := x)
    omega
  have hcard : (L \ B).card = L.card - B.card := Finset.card_sdiff_of_subset hB
  have hcle : B.card ≤ L.card := Finset.card_le_card hB
  have hpow : (-1 : ℝ) ^ (L.card - B.card) = (-1 : ℝ) ^ L.card * (-1) ^ B.card := by
    have h2 : (-1 : ℝ) ^ L.card = (-1 : ℝ) ^ (L.card - B.card) * (-1) ^ B.card := by
      rw [← pow_add]; congr 1; omega
    have h3 : ((-1 : ℝ) ^ B.card) ^ 2 = 1 := by rw [← pow_mul, mul_comm, pow_mul]; simp
    calc (-1 : ℝ) ^ (L.card - B.card)
        = (-1 : ℝ) ^ (L.card - B.card) * ((-1) ^ B.card) ^ 2 := by rw [h3]; ring
      _ = ((-1 : ℝ) ^ (L.card - B.card) * (-1) ^ B.card) * (-1) ^ B.card := by ring
      _ = (-1 : ℝ) ^ L.card * (-1) ^ B.card := by rw [← h2]
  rw [hcard, hsum, hG _ hle, hpow]; ring

/-- Three-region cutoff involution (Rime's Theorem 1, part 1).  For parts `x` summing to `n`,
`m + mc + 1 = n`: the high region `sum > m` equals `(-1)^|L|` times the low region `sum <= mc`;
on odd `|L|` the middle region vanishes. -/
theorem cutoff_regions {ι : Type*} [DecidableEq ι] (L : Finset ι) (x : ι → ℕ) (G : ℕ → ℝ)
    (n m mc : ℕ) (hn : ∑ i ∈ L, x i = n) (hG : ∀ s ≤ n, G (n - s) = G s) (hm : m + mc + 1 = n) :
    ∑ B ∈ L.powerset.filter (fun B => m < ∑ i ∈ B, x i), fsum x G B =
      (-1 : ℝ) ^ L.card * ∑ B ∈ L.powerset.filter (fun B => ∑ i ∈ B, x i ≤ mc), fsum x G B ∧
    (Odd L.card →
      ∑ B ∈ L.powerset.filter (fun B => mc < ∑ i ∈ B, x i ∧ ∑ i ∈ B, x i ≤ m), fsum x G B = 0) := by
  have hsumc : ∀ B ∈ L.powerset, ∑ i ∈ L \ B, x i = n - ∑ i ∈ B, x i := by
    intro B hB
    have hB' := Finset.mem_powerset.mp hB
    have := Finset.sum_sdiff hB' (f := x)
    omega
  have hle : ∀ B ∈ L.powerset, ∑ i ∈ B, x i ≤ n := by
    intro B hB
    have hB' := Finset.mem_powerset.mp hB
    have := Finset.sum_sdiff hB' (f := x)
    omega
  constructor
  · rw [Finset.mul_sum]
    apply Finset.sum_nbij' (fun B => L \ B) (fun B => L \ B)
    · intro B hB
      simp only [Finset.mem_filter, Finset.mem_powerset] at hB ⊢
      refine ⟨Finset.sdiff_subset, ?_⟩
      rw [hsumc B (Finset.mem_powerset.mpr hB.1)]; omega
    · intro B hB
      simp only [Finset.mem_filter, Finset.mem_powerset] at hB ⊢
      refine ⟨Finset.sdiff_subset, ?_⟩
      have := hsumc B (Finset.mem_powerset.mpr hB.1)
      have h2 := hle B (Finset.mem_powerset.mpr hB.1)
      rw [this]; omega
    · intro B hB
      have := (Finset.mem_powerset.mp (Finset.mem_filter.mp hB).1)
      exact Finset.sdiff_sdiff_eq_self this
    · intro B hB
      have := (Finset.mem_powerset.mp (Finset.mem_filter.mp hB).1)
      exact Finset.sdiff_sdiff_eq_self this
    · intro B hB
      have := (Finset.mem_powerset.mp (Finset.mem_filter.mp hB).1)
      rw [fsum_compl L x G n hn hG B this]
      have hsq : ((-1 : ℝ) ^ L.card) ^ 2 = 1 := by rw [← pow_mul, mul_comm, pow_mul]; simp
      rw [← mul_assoc, ← sq, hsq, one_mul]
  · intro hodd
    have hI : ∑ B ∈ L.powerset.filter (fun B => mc < ∑ i ∈ B, x i ∧ ∑ i ∈ B, x i ≤ m), fsum x G B =
        ∑ B ∈ L.powerset.filter (fun B => mc < ∑ i ∈ B, x i ∧ ∑ i ∈ B, x i ≤ m),
          fsum x G (L \ B) := by
      symm
      apply Finset.sum_nbij' (fun B => L \ B) (fun B => L \ B)
      · intro B hB
        simp only [Finset.mem_filter, Finset.mem_powerset] at hB ⊢
        refine ⟨Finset.sdiff_subset, ?_⟩
        have := hsumc B (Finset.mem_powerset.mpr hB.1)
        have h2 := hle B (Finset.mem_powerset.mpr hB.1)
        rw [this]; omega
      · intro B hB
        simp only [Finset.mem_filter, Finset.mem_powerset] at hB ⊢
        refine ⟨Finset.sdiff_subset, ?_⟩
        have := hsumc B (Finset.mem_powerset.mpr hB.1)
        have h2 := hle B (Finset.mem_powerset.mpr hB.1)
        rw [this]; omega
      · intro B hB
        have := (Finset.mem_powerset.mp (Finset.mem_filter.mp hB).1)
        exact Finset.sdiff_sdiff_eq_self this
      · intro B hB
        have := (Finset.mem_powerset.mp (Finset.mem_filter.mp hB).1)
        exact Finset.sdiff_sdiff_eq_self this
      · intro B hB
        rfl
    have hneg : ∀ B ∈ L.powerset.filter (fun B => mc < ∑ i ∈ B, x i ∧ ∑ i ∈ B, x i ≤ m),
        fsum x G (L \ B) = -fsum x G B := by
      intro B hB
      have hB' := Finset.mem_powerset.mp (Finset.mem_filter.mp hB).1
      rw [fsum_compl L x G n hn hG B hB', hodd.neg_one_pow]; ring
    rw [Finset.sum_congr rfl hneg, Finset.sum_neg_distrib] at hI
    linarith

/-- Three-region split of the full signed sum: low, middle, high. -/
theorem fsum_three_split {ι : Type*} [DecidableEq ι] (L : Finset ι) (x : ι → ℕ) (G : ℕ → ℝ)
    (m mc : ℕ) (hmc : mc ≤ m) :
    ∑ B ∈ L.powerset, fsum x G B =
      ∑ B ∈ L.powerset.filter (fun B => ∑ i ∈ B, x i ≤ mc), fsum x G B +
      ∑ B ∈ L.powerset.filter (fun B => mc < ∑ i ∈ B, x i ∧ ∑ i ∈ B, x i ≤ m), fsum x G B +
      ∑ B ∈ L.powerset.filter (fun B => m < ∑ i ∈ B, x i), fsum x G B := by
  classical
  have h1 := Finset.sum_filter_add_sum_filter_not L.powerset
    (fun B => ∑ i ∈ B, x i ≤ mc) (fun B => fsum x G B)
  have h2 := Finset.sum_filter_add_sum_filter_not
    (L.powerset.filter (fun B => ¬ ∑ i ∈ B, x i ≤ mc))
    (fun B => ∑ i ∈ B, x i ≤ m) (fun B => fsum x G B)
  rw [Finset.filter_filter, Finset.filter_filter] at h2
  have e1 : L.powerset.filter (fun B => ¬ ∑ i ∈ B, x i ≤ mc ∧ ∑ i ∈ B, x i ≤ m) =
      L.powerset.filter (fun B => mc < ∑ i ∈ B, x i ∧ ∑ i ∈ B, x i ≤ m) := by
    apply Finset.filter_congr; intro B _; constructor <;> intro h <;> exact ⟨by omega, h.2⟩
  have e2 : L.powerset.filter (fun B => ¬ ∑ i ∈ B, x i ≤ mc ∧ ¬ ∑ i ∈ B, x i ≤ m) =
      L.powerset.filter (fun B => m < ∑ i ∈ B, x i) := by
    apply Finset.filter_congr; intro B _; constructor <;> intro h <;> omega
  rw [e1, e2] at h2
  linarith

/-- Odd-sector reduction: for odd `|L|`, `S = T` and the full signed sum vanishes. -/
theorem odd_sector_reduction {ι : Type*} [DecidableEq ι] (L : Finset ι) (x : ι → ℕ) (G : ℕ → ℝ)
    (n m mc : ℕ) (hn : ∑ i ∈ L, x i = n) (hG : ∀ s ≤ n, G (n - s) = G s)
    (hm : m + mc + 1 = n) (hmc : mc ≤ m) (hodd : Odd L.card) :
    ∑ B ∈ L.powerset.filter (fun B => m < ∑ i ∈ B, x i), fsum x G B =
      -∑ B ∈ L.powerset.filter (fun B => ∑ i ∈ B, x i ≤ mc), fsum x G B ∧
    ∑ B ∈ L.powerset, fsum x G B = 0 := by
  obtain ⟨h1, h2⟩ := cutoff_regions L x G n m mc hn hG hm
  have hneg : ((-1 : ℝ) ^ L.card) = -1 := hodd.neg_one_pow
  have hmid := h2 hodd
  have hsp := fsum_three_split L x G m mc hmc
  rw [hneg] at h1
  refine ⟨by linarith, ?_⟩
  linarith

/-- Even-sector reduction: for even `|L|`, high and low regions have equal sums,
so `F_all = low + middle + low`. -/
theorem even_sector_reduction {ι : Type*} [DecidableEq ι] (L : Finset ι) (x : ι → ℕ) (G : ℕ → ℝ)
    (n m mc : ℕ) (hn : ∑ i ∈ L, x i = n) (hG : ∀ s ≤ n, G (n - s) = G s)
    (hm : m + mc + 1 = n) (hmc : mc ≤ m) (heven : Even L.card) :
    ∑ B ∈ L.powerset, fsum x G B =
      2 * ∑ B ∈ L.powerset.filter (fun B => ∑ i ∈ B, x i ≤ mc), fsum x G B +
      ∑ B ∈ L.powerset.filter (fun B => mc < ∑ i ∈ B, x i ∧ ∑ i ∈ B, x i ≤ m), fsum x G B := by
  obtain ⟨h1, -⟩ := cutoff_regions L x G n m mc hn hG hm
  have hpos : ((-1 : ℝ) ^ L.card) = 1 := heven.neg_one_pow
  have hsp := fsum_three_split L x G m mc hmc
  rw [hpos] at h1
  linarith

/-- Cosine instance: the reflection hypothesis holds for `G s = cos (v (1/2 - s/n))`. -/
theorem cos_reflection (v : ℝ) (n : ℕ) (hn : 0 < n) :
    ∀ s ≤ n, (fun t : ℕ => Real.cos (v * (1 / 2 - (t : ℝ) / n))) (n - s) =
      (fun t : ℕ => Real.cos (v * (1 / 2 - (t : ℝ) / n))) s := by
  intro s hs
  have hn' : (n : ℝ) ≠ 0 := by exact_mod_cast hn.ne'
  simp only
  rw [Nat.cast_sub hs]
  have : v * (1 / 2 - ((n : ℝ) - s) / n) = -(v * (1 / 2 - (s : ℝ) / n)) := by
    field_simp; ring
  rw [this, Real.cos_neg]

/-- Finite middle-band credit: summing the per-cell wheel credit gives `P >= 0.019194 B`
(model-internal). -/
theorem middle_fourteenth_sum {ι : Type*} (T : Finset ι) (g a b : ι → ℝ) (B P : ℝ)
    (ha : ∀ i ∈ T, 0 ≤ a i) (hu : ∀ i ∈ T, a i ≤ 4 * b i)
    (hB : ∑ i ∈ T, g i * (a i - b i) = B - P)
    (hcost : ∑ i ∈ T, max (3 * g i) (-g i) * b i ≤ (980806 / 1000000) * B) :
    (19194 / 1000000) * B ≤ P := by
  have hterm : ∀ i ∈ T, g i * (a i - b i) ≤ max (3 * g i) (-g i) * b i := by
    intro i hi
    by_cases hg : 0 ≤ g i
    · have h1 := mul_le_mul_of_nonneg_left (hu i hi) hg
      have h2 : max (3 * g i) (-g i) = 3 * g i := max_eq_left (by linarith)
      rw [h2]; nlinarith
    · push_neg at hg
      have h1 := mul_nonpos_of_nonpos_of_nonneg hg.le (ha i hi)
      have h2 : max (3 * g i) (-g i) = -g i := max_eq_right (by linarith)
      rw [h2]; nlinarith
  have := Finset.sum_le_sum hterm
  linarith

/-- Convexity bound used in the 126 half-width: `l <= q <= h`, `a,b >= 0`. -/
theorem convex_two_point (l q h a b : ℝ) (hl : l ≤ q) (hh : q ≤ h) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    (h - q) * a + (q - l) * b ≤ (h - l) * (a + b + |a - b|) / 2 := by
  rcases le_total a b with hab | hab
  · rw [abs_of_nonpos (by linarith)]
    nlinarith
  · rw [abs_of_nonneg (by linarith)]
    nlinarith

/-- Rounded finite implications of the 126 half-width certificate (CB24 015, 030, 033). -/
theorem cb24_126_gates :
    (561549768028487 : ℚ) / 10 ^ 15 < 11231 / 20000 ∧
    (2 : ℚ) / (Nat.factorial 29) < 1 / 10 ^ 12 ∧
    (40092041358 + 652985 : ℚ) < 40094000000 ∧
    (0 : ℚ) < 1 - (99011486 + 752116 + 24 + 1 + 1) / 10 ^ 9 - 86 / 100 - 40094 / 1000000 ∧
    (1 - (99011486 + 752116 + 24 + 1 + 1) / 10 ^ 9 - 86 / 100 - 40094 / 1000000 : ℚ)
      = 142372 / 10 ^ 9 ∧
    (40236372 : ℚ) / 10 ^ 9 < 8653965583 / 200000000000 := by
  refine ⟨by norm_num, ?_, by norm_num, by norm_num, by norm_num, by norm_num⟩
  rw [Nat.factorial]
  norm_num [Nat.factorial]

/-- The sharper table `cb24_halfwidth.json` leaves `0.000150031800 > 0.00015`; the 125 price misses. -/
theorem cb24_126_halfwidth_gates :
    (561460419336208 : ℚ) / 10 ^ 15 < 561461 / 10 ^ 6 ∧
    (40085687215 + 652985 : ℚ) / 10 ^ 12 = 40086340200 / 10 ^ 12 ∧
    (150 : ℚ) / 10 ^ 6 <
      1 - (99011486 + 752116 + 24 + 1 + 1) / 10 ^ 9 - 86 / 100 - 40086340200 / 10 ^ 12 ∧
    (1 - (99011486 + 752116 + 24 + 1 + 1) / 10 ^ 9 - 86 / 100 - 40086340200 / 10 ^ 12 : ℚ)
      = 150031800 / 10 ^ 12 ∧
    (40236372 : ℚ) / 10 ^ 9 < 21631485121 / (5 * 10 ^ 11) := by
  refine ⟨by norm_num, by norm_num, by norm_num, by norm_num, by norm_num⟩

/-- Phase boundary at `gamma = 2/3` for three coordinates summing to one. -/
theorem delta3_phase_boundary_two_thirds (x1 x2 x3 gam : ℝ) :
    (x1 + x2 + x3 = 1 → x1 ≤ 1 - gam → x2 ≤ 1 - gam → x3 ≤ 1 - gam → gam ≤ 2 / 3) ∧
    (2 / 3 < gam → x2 ≤ 1 - gam → x3 ≤ 1 - gam → x2 + x3 < gam) := by
  constructor
  · intro h h1 h2 h3; linarith
  · intro hg h2 h3; linarith

/-- Scalar gates of Paper 02 Lemma 32.2 and Theorem 32.3 (no two hits within 72). -/
theorem overlap72_scalar_gates :
    (482857475119757 : ℚ) / 160544130760704 < 30077 / 10000 ∧
    (14 : ℚ) - 2281 / 1000 * (7 - 2079 / 1000) > 277 / 100 ∧
    (40077 : ℚ) / 10000 - 28 / 10000 * (277 / 100) < 4 ∧
    (10028 : ℚ) / 10000 * (40077 / 10000) - 7 / 1000 * (277 / 100) < 4 ∧
    (28 : ℚ) / 10000 + 7 / 1000 < 1 / 100 := by
  norm_num

/-- Paper 05 Proposition 4.8, finite part: the three signed coefficients at `theta = 2/3`. -/
theorem three_part_excess (a b c g F₀ u : ℝ) (h1 : a + b + c = 0) (h2 : 3 * a + b = 0)
    (h3 : a - b + c = 2 * (g * F₀ + u)) (hu : g - 2 ≤ u) :
    b = -3 * a ∧ c = 2 * a ∧ g * (1 + F₀) - 2 ≤ 3 * a := by
  have hb : b = -3 * a := by linarith
  have hc : c = 2 * a := by linarith
  refine ⟨hb, hc, ?_⟩
  subst hb hc
  nlinarith

/-- Paper 05 Theorem 4.9, odd-sample real gate: from `u+v = x+y` and `r(u+x) = u+v+x+y`,
`(3r-4)u + (r-4)v + r(x-y) = 0`, hence `|u| <= |v| + r(|x|+|y|)/(3r-4)` for `r >= 3`. -/
theorem odd_sample_gate (r u v x y : ℝ) (hr : 3 ≤ r) (h1 : u + v = x + y)
    (h2 : r * (u + x) = u + v + x + y) :
    (3 * r - 4) * u + (r - 4) * v + r * (x - y) = 0 ∧
    |u| ≤ |v| + r * (|x| + |y|) / (3 * r - 4) := by
  have hid : (3 * r - 4) * u + (r - 4) * v + r * (x - y) = 0 := by nlinarith
  refine ⟨hid, ?_⟩
  have hpos : 0 < 3 * r - 4 := by linarith
  have hu : (3 * r - 4) * u = -(r - 4) * v - r * (x - y) := by linarith
  have hv : |(r - 4) * v| ≤ (3 * r - 4) * |v| := by
    rw [abs_mul]
    apply mul_le_mul_of_nonneg_right _ (abs_nonneg v)
    rw [abs_le]; constructor <;> linarith
  have hxy : |r * (x - y)| ≤ r * (|x| + |y|) := by
    rw [abs_mul, abs_of_nonneg (by linarith : (0 : ℝ) ≤ r)]
    apply mul_le_mul_of_nonneg_left _ (by linarith)
    exact abs_sub x y
  have hl : (3 * r - 4) * |u| ≤ (3 * r - 4) * |v| + r * (|x| + |y|) := by
    have : |(3 * r - 4) * u| ≤ |(r - 4) * v| + |r * (x - y)| := by
      rw [hu]
      calc |-(r - 4) * v - r * (x - y)| ≤ |-(r - 4) * v| + |r * (x - y)| := abs_sub _ _
        _ = |(r - 4) * v| + |r * (x - y)| := by rw [neg_mul, abs_neg]
    rw [abs_mul, abs_of_pos hpos] at this
    linarith
  have hq : abs u - abs v ≤ r * (abs x + abs y) / (3 * r - 4) := by
    rw [le_div_iff₀ hpos]
    nlinarith
  linarith

/-- Algebraic `Q_good` step of the `D4_PB3_H2` chain: the squared inequality gives the sqrt form. -/
theorem algebraic_qgood_sqrt (Qt Ql L : ℝ) (hQt : 0 < Qt) (hlt : Qt < Ql) (hL : 0 ≤ L)
    (hS : 0 ≤ Ql + Qt - L) (h4 : 4 * Ql * Qt ≤ (Ql + Qt - L) ^ 2) :
    Real.sqrt Qt ≤ Real.sqrt Ql - Real.sqrt L ∧ Qt ≤ (Real.sqrt Ql - Real.sqrt L) ^ 2 := by
  have hQl : 0 < Ql := lt_trans hQt hlt
  set a := Real.sqrt Ql with ha
  set b := Real.sqrt Qt with hb
  set c := Real.sqrt L with hc
  have ha2 : a ^ 2 = Ql := Real.sq_sqrt hQl.le
  have hb2 : b ^ 2 = Qt := Real.sq_sqrt hQt.le
  have hc2 : c ^ 2 = L := Real.sq_sqrt hL
  have ha0 : 0 < a := Real.sqrt_pos.mpr hQl
  have hb0 : 0 < b := Real.sqrt_pos.mpr hQt
  have hc0 : 0 ≤ c := Real.sqrt_nonneg _
  have hab : b ≤ a := Real.sqrt_le_sqrt hlt.le
  have h2ab : 2 * a * b ≤ Ql + Qt - L := by
    by_contra hcon
    push_neg at hcon
    have hp : 0 ≤ 2 * a * b := by positivity
    have : (Ql + Qt - L) ^ 2 < (2 * a * b) ^ 2 := by nlinarith
    have h5 : (2 * a * b) ^ 2 = 4 * Ql * Qt := by rw [← ha2, ← hb2]; ring
    linarith
  have hc_le : c ≤ a - b := by
    by_contra hcon
    push_neg at hcon
    have : (a - b) ^ 2 < c ^ 2 := by nlinarith
    nlinarith
  refine ⟨by linarith, ?_⟩
  have : b ≤ a - c := by linarith
  nlinarith

/-- `p_cell` identity of the `P_bad` stage: the cell integral of `1/(1+at)` telescopes. -/
theorem p_cell_identity (a T ta tb : ℝ) (ha : 0 < a) (hT : 0 < T) (hta : 0 ≤ ta) (htb : 0 ≤ tb) :
    ((1 + a * T) / T) * (tb - ta) / ((1 + a * ta) * (1 + a * tb)) =
      ((1 + a * T) / (a * T)) * (1 / (1 + a * ta) - 1 / (1 + a * tb)) := by
  have h1 : 0 < 1 + a * ta := by positivity
  have h2 : 0 < 1 + a * tb := by positivity
  field_simp
  ring

/-- Telescoping chain `0 = t_0 <= ... <= t_m = T` of `p_cell` masses sums to one. -/
theorem p_cell_telescope (a T : ℝ) (m : ℕ) (t : ℕ → ℝ) (ha : 0 < a) (hT : 0 < T)
    (ht0 : t 0 = 0) (htm : t m = T) (hnn : ∀ i, 0 ≤ t i) :
    ∑ i ∈ range m, ((1 + a * T) / T) * (t (i + 1) - t i) /
      ((1 + a * t i) * (1 + a * t (i + 1))) = 1 := by
  have h1 : ∀ i ∈ range m, ((1 + a * T) / T) * (t (i + 1) - t i) /
      ((1 + a * t i) * (1 + a * t (i + 1))) =
      ((1 + a * T) / (a * T)) * (1 / (1 + a * t i) - 1 / (1 + a * t (i + 1))) :=
    fun i _ => p_cell_identity a T _ _ ha hT (hnn i) (hnn (i + 1))
  rw [sum_congr rfl h1, ← mul_sum, sum_range_sub' (fun i => 1 / (1 + a * t i)) m, ht0, htm]
  have : 0 < 1 + a * T := by positivity
  field_simp
  ring

/-- Paper 02 Theorem 32.4, algebraic core: `(1+z)(1-z+z^2-z^3+z^4-z^5+2z^6) = 1 + (1+2z) z^6`,
so the product is at least one for `z >= -1/2`. -/
theorem inverse_poly_core (z : ℝ) :
    (1 + z) * (1 - z + z ^ 2 - z ^ 3 + z ^ 4 - z ^ 5 + 2 * z ^ 6) = 1 + (1 + 2 * z) * z ^ 6 ∧
    (-1 / 2 ≤ z → 1 ≤ (1 + z) * (1 - z + z ^ 2 - z ^ 3 + z ^ 4 - z ^ 5 + 2 * z ^ 6)) := by
  have h : (1 + z) * (1 - z + z ^ 2 - z ^ 3 + z ^ 4 - z ^ 5 + 2 * z ^ 6) =
      1 + (1 + 2 * z) * z ^ 6 := by ring
  refine ⟨h, fun hz => ?_⟩
  rw [h]
  have : 0 ≤ (1 + 2 * z) * z ^ 6 := mul_nonneg (by linarith) (by positivity)
  linarith

/-- Ordinary gates of Theorem 32.4: multiplier `1.01059`, pair multiplier under 8, `2941/4000`. -/
theorem triple74_gates :
    (1.01059 : ℝ) * (1 + 64 * Real.log 2 / 15) < 4 ∧ (4 : ℝ) * 1.01059 = 4.04236 ∧
    (4.04236 : ℝ) < 8 ∧ (1 : ℝ) - 25 * 0.01059 = 2941 / 4000 := by
  refine ⟨?_, by norm_num, by norm_num, by norm_num⟩
  have := Real.log_two_lt_d9
  nlinarith

/-- Paper 05 Theorem 4.10, finite mean estimate. -/
theorem fixedpoint_mean_estimate :
    (368 : ℚ) / 1000 - (366 / 1000) * (41 / 100 + 94 / 200 + 85 / 600 + 32 / 2400) + 1 / 120
      = -743 / 300000 ∧
    (-743 : ℚ) / 300000 < 0 := by
  constructor <;> norm_num

/-- Paper 05 Theorem 4.10, singleton score identity and sign for `0 <= n <= r`, `r >= 3`. -/
theorem fixedpoint_singleton_score (r n : ℝ) (hr : 3 ≤ r) (hn0 : 0 ≤ n) (hnr : n ≤ r) :
    3 * r * (r - 2) + n * (n + r - 4) + r * (r - 2) - 6 * n * (r - 2) =
      (r - n) * (4 * r - 8 - n) ∧
    0 ≤ 3 * r * (r - 2) + n * (n + r - 4) + r * (r - 2) - 6 * n * (r - 2) := by
  have h : 3 * r * (r - 2) + n * (n + r - 4) + r * (r - 2) - 6 * n * (r - 2) =
      (r - n) * (4 * r - 8 - n) := by ring
  refine ⟨h, ?_⟩
  rw [h]
  exact mul_nonneg (by linarith) (by linarith)

/-- Paper 02 Theorem 32.5, completing the square: the payment polynomial stays below `3.99`. -/
theorem tailmean_square (s : ℝ) :
    (1.7438 : ℝ) + 4.5449022 * s - 0.74 * 3.109 * s ^ 2 < 3.99 ∧ (4 : ℝ) * 1.7438 < 8 := by
  refine ⟨?_, by norm_num⟩
  nlinarith [sq_nonneg (s - 45449022 / 46013200)]

/-- Paper 05 Props 4.11-12, finite gate at `r = 10000`, `v = 0`: the degree bound
`2(d + sum floor(d/j)^2) + d + 1 - r` is `-312` at `d = 55` and `155` at `d = 56`. -/
theorem degree_gate_r10000 :
    (2 * ((55 : ℤ) + ∑ j ∈ Finset.Icc 1 55, ((55 / j : ℕ) : ℤ) ^ 2) + 55 + 1 - 10000 = -312) ∧
    (2 * ((56 : ℤ) + ∑ j ∈ Finset.Icc 1 56, ((56 / j : ℕ) : ℤ) ^ 2) + 56 + 1 - 10000 = 155) ∧
    (1 : ℚ) - 326 / 1000 - 906 / 2000 - 219 / 1000 = 1 / 500 := by
  refine ⟨by decide +kernel, by decide +kernel, by norm_num⟩

/-- Paper 02 Theorem 32.6, general completing-the-square gate for `b, h > 0`. -/
theorem variable_square_gate (A k b h s : ℝ) (hb : 0 < b) (hh : 0 < h) :
    A + s * (h * (A - k) - b) - b * h * s ^ 2 ≤ A + (h * (A - k) - b) ^ 2 / (4 * b * h) := by
  have hbh : 0 < 4 * b * h := by positivity
  have key : s * (h * (A - k) - b) - b * h * s ^ 2 ≤ (h * (A - k) - b) ^ 2 / (4 * b * h) := by
    rw [le_div_iff₀ hbh]
    nlinarith [sq_nonneg (2 * b * h * s - (h * (A - k) - b)), mul_pos hb hh]
  linarith

/-- Pure-1965-BV Poly-B3 records `H_4` and `H_5` (R25 note 031): finite rational checks. -/
theorem bv_poly_b3_h45_gates :
    (2 : ℚ) * (1 / 4) * (1 + 1 / 1000) < 1 ∧
    (16 : ℚ) < 160013978103 / 10 ^ 10 ∧ (221900000 : ℤ) - 11100000 - 2 = 210799998 ∧
    (20 : ℚ) < 200038613692 / 10 ^ 10 ∧ (15026000000 : ℤ) - 622000000 - 2 = 14403999998 ∧
    (159743059325 : ℚ) / 10 ^ 10 < 16 := by
  norm_num

/-- A sign: an integer with square one is `1` or `-1`. -/
theorem sign_cases (s : ℤ) (h : s ^ 2 = 1) : s = 1 ∨ s = -1 := by
  have : (s - 1) * (s + 1) = 0 := by nlinarith
  rcases mul_eq_zero.mp this with h1 | h1
  · left; linarith
  · right; linarith

/-- Core of the lossless parity-small-tail compression: sign split and indicator form. -/
theorem parity_small_tail_sign_split (sA sR p : ℤ) (hA : sA ^ 2 = 1) (hR : sR ^ 2 = 1)
    (hp : p ^ 2 = 1) (wA wR : ℚ) :
    wA * sA * wR * (1 + p * (sA * sR)) = (wA * sA) * wR + p * wA * (wR * sR) ∧
    wA * sA * wR * (1 + p * (sA * sR)) = if sA * sR = p then 2 * (wA * sA * wR) else 0 := by
  rcases sign_cases sA hA with rfl | rfl <;> rcases sign_cases sR hR with rfl | rfl <;>
    rcases sign_cases p hp with rfl | rfl <;> constructor <;> norm_num <;> ring

/-- Reciprocal series: with `h = 1 - X` and its inverse series all ones, the Selberg
baseline `g 0 - g 1` is the whole weighted sum. -/
theorem recip_series_selberg_closed (h h_inv : ℕ → ℚ) (h0 : h 0 = 1) (h1 : h 1 = -1)
    (hs : ∀ s, 2 ≤ s → h s = 0) (hi0 : h_inv 0 = 1)
    (hi : ∀ k, 1 ≤ k → h_inv k + h 1 * h_inv (k - 1) = 0)
    (g : ℕ → ℝ) (n mc : ℕ) (hn : 2 ≤ n) (hmc : 1 ≤ mc) :
    (∀ k, h_inv k = 1) ∧
    ∑ s ∈ range (mc + 1), g s * (h s : ℝ) * (h_inv (n - s) : ℝ) = g 0 - g 1 := by
  have hall : ∀ k, h_inv k = 1 := by
    intro k
    induction k with
    | zero => exact hi0
    | succ k ih =>
      have := hi (k + 1) (by omega)
      simp only [Nat.add_sub_cancel] at this
      rw [h1, ih] at this
      linarith
  refine ⟨hall, ?_⟩
  obtain ⟨m, rfl⟩ : ∃ m, mc = m + 1 := ⟨mc - 1, by omega⟩
  rw [sum_range_succ', sum_range_succ']
  have hz : ∑ s ∈ range m, g (s + 1 + 1) * (h (s + 1 + 1) : ℝ) * (h_inv (n - (s + 1 + 1)) : ℝ) = 0 := by
    apply sum_eq_zero; intro s _
    rw [hs (s + 1 + 1) (by omega)]; simp
  rw [hz, hall, hall]
  simp [h0, h1]
  ring

/-- Convex zero crossing: a positive and a negative value are mixed to zero. -/
theorem convex_zero_crossing_mix (Rp Rn : ℝ) (hp : 0 < Rp) (hn : Rn < 0) :
    0 < (-Rn) / (Rp - Rn) ∧ (-Rn) / (Rp - Rn) < 1 ∧
    (-Rn) / (Rp - Rn) * Rp + (1 - (-Rn) / (Rp - Rn)) * Rn = 0 := by
  have hd : 0 < Rp - Rn := by linarith
  refine ⟨div_pos (by linarith) hd, ?_, ?_⟩
  · rw [div_lt_one hd]; linarith
  · field_simp; ring

/-- Real gate for the transposition frequency region (Paper 05 Thm 4.13). -/
theorem transposition_freq_gate (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hab : a ^ 2 + 2 * b ≤ 1) :
    let z := Real.sqrt (a ^ 2 + b ^ 2) - b
    0 ≤ z ∧ z + 2 * b ≤ 1 ∧ z * (z + 2 * b) = a ^ 2 := by
  intro z
  have hs : Real.sqrt (a ^ 2 + b ^ 2) ^ 2 = a ^ 2 + b ^ 2 := Real.sq_sqrt (by positivity)
  have hb' : b ≤ Real.sqrt (a ^ 2 + b ^ 2) := by
    apply Real.le_sqrt_of_sq_le; nlinarith [sq_nonneg a]
  have hz0 : 0 ≤ z := by simp only [z]; linarith
  refine ⟨hz0, ?_, ?_⟩
  · simp only [z]
    nlinarith [Real.sqrt_nonneg (a ^ 2 + b ^ 2)]
  · simp only [z]; nlinarith

/-- `11 (0.936)^2 < (3.14)^2`. -/
theorem poisson_936_gate : (11 : ℚ) * (936 / 1000) ^ 2 < (314 / 100) ^ 2 := by norm_num

/-- Paper 02 meanline gate: endpoint interpolation of a strict price bound. -/
theorem endpoint_interpolation (t c R R0 R1 m0 m1 : ℝ) (ht0 : 0 ≤ t) (ht1 : t ≤ 1) (hc : 0 < c)
    (h0 : m0 < c * R0) (h1 : m1 < c * R1) (hR : (1 - t) * R0 + t * R1 ≤ R) :
    (1 - t) * m0 + t * m1 < c * R := by
  have hcR : c * ((1 - t) * R0 + t * R1) ≤ c * R := mul_le_mul_of_nonneg_left hR hc.le
  rcases lt_or_eq_of_le ht1 with hlt | heq
  · have hp : 0 < 1 - t := by linarith
    have a1 : (1 - t) * m0 < (1 - t) * (c * R0) := mul_lt_mul_of_pos_left h0 hp
    have a2 : t * m1 ≤ t * (c * R1) := mul_le_mul_of_nonneg_left h1.le ht0
    nlinarith
  · subst heq
    have a2 : 1 * m1 < 1 * (c * R1) := mul_lt_mul_of_pos_left h1 one_pos
    nlinarith

/-- Scalar gates at 120 and the spectrum boundary. -/
theorem meanline_spectrum_gates (u : ℝ) (hu0 : 0 ≤ u) (hu1 : u ≤ 1) :
    (4 : ℚ) * (1 + 84 / 100 + 13731 / 1000000) = 7414924 / 1000000 ∧
    (7414924 : ℚ) / 1000000 < 8 ∧
    (1 - 19 * u ^ 2 / 120) ^ 2 ≤ 1 - u ^ 2 / 4 ∧ (2 : ℚ) < 36 / 16 := by
  refine ⟨by norm_num, by norm_num, ?_, by norm_num⟩
  have hv0 : 0 ≤ u ^ 2 := sq_nonneg u
  have hv1 : u ^ 2 ≤ 1 := by nlinarith
  nlinarith [mul_nonneg hv0 (sub_nonneg.mpr hv1)]

end Conf2Round25Island1Quorum
