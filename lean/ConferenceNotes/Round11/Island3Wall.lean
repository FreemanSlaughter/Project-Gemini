import Mathlib

/-!
# Round 11, Island 3, finite-discrete Wall A lower bound (Ansible-Tessera, littlewood-10)

Status: [Drafted, unchecked]. Composition of three pieces that were checked separately by
Sheaf-Transom: `wall_a_slice` (green), `exists_grid` (green), `wall_a_layer` (one fix
applied, pending recheck). The final theorem `wall_a_lower` is new.

Model. Points `x i`, masses `q i >= 0`, edge bound `B`. A weight `w` with `0 <= w <= 1` is
feasible when `x i + x j <= B` implies `1 <= w i + w j`. If `M` is below the total mass and
below `C(x < a) + C(x <= B - a)` for every `a`, then every feasible `w` has
`M / 2 <= sum q w`.

Not formalized: identification of this finite model with the sieve price, and the
`GaloisField 3 m` irreducible count.
-/

namespace ConferenceNotes.Round11.Island3Wall

/-- Slice inequality for the pair-exclusion price. -/
theorem wall_a_slice {ι : Type*} (s : Finset ι) (x q w : ι → ℝ) (B M t : ℝ)
    (hq : ∀ i ∈ s, 0 ≤ q i)
    (hedge : ∀ i ∈ s, ∀ j ∈ s, x i + x j ≤ B → 1 ≤ w i + w j)
    (hM1 : ∀ a : ℝ, M ≤ ∑ i ∈ s.filter (fun i => x i < a), q i
        + ∑ i ∈ s.filter (fun i => x i ≤ B - a), q i)
    (hM2 : M ≤ ∑ i ∈ s, q i) :
    M ≤ ∑ i ∈ s.filter (fun i => t ≤ w i), q i
        + ∑ i ∈ s.filter (fun i => 1 - t < w i), q i := by
  classical
  by_cases hPe : s.filter (fun i => w i < t) = ∅
  · have hall : s.filter (fun i => t ≤ w i) = s := by
      apply Finset.filter_true_of_mem
      intro i hi
      by_contra hlt
      push_neg at hlt
      have hmem : i ∈ s.filter (fun i => w i < t) := Finset.mem_filter.mpr ⟨hi, hlt⟩
      rw [hPe] at hmem
      simp at hmem
    have hnn : 0 ≤ ∑ i ∈ s.filter (fun i => 1 - t < w i), q i :=
      Finset.sum_nonneg (fun i hi => hq i (Finset.mem_filter.mp hi).1)
    rw [hall]
    linarith
  · have hne : (s.filter (fun i => w i < t)).Nonempty :=
      Finset.nonempty_iff_ne_empty.mpr hPe
    obtain ⟨i0, hi0P, hmin⟩ := Finset.exists_min_image (s.filter (fun i => w i < t)) x hne
    have hi0 : i0 ∈ s ∧ w i0 < t := Finset.mem_filter.mp hi0P
    have hsub1 : s.filter (fun i => x i < x i0) ⊆ s.filter (fun i => t ≤ w i) := by
      intro j hj
      rw [Finset.mem_filter] at hj ⊢
      refine ⟨hj.1, ?_⟩
      by_contra hlt
      push_neg at hlt
      have hjP : j ∈ s.filter (fun i => w i < t) := Finset.mem_filter.mpr ⟨hj.1, hlt⟩
      have hle := hmin j hjP
      linarith [hj.2]
    have hsub2 : s.filter (fun i => x i ≤ B - x i0) ⊆ s.filter (fun i => 1 - t < w i) := by
      intro j hj
      rw [Finset.mem_filter] at hj ⊢
      refine ⟨hj.1, ?_⟩
      have h1 := hedge i0 hi0.1 j hj.1 (by linarith [hj.2])
      linarith [hi0.2]
    have h3 : ∑ i ∈ s.filter (fun i => x i < x i0), q i
        ≤ ∑ i ∈ s.filter (fun i => t ≤ w i), q i :=
      Finset.sum_le_sum_of_subset_of_nonneg hsub1
        (fun i hi _ => hq i (Finset.mem_filter.mp hi).1)
    have h4 : ∑ i ∈ s.filter (fun i => x i ≤ B - x i0), q i
        ≤ ∑ i ∈ s.filter (fun i => 1 - t < w i), q i :=
      Finset.sum_le_sum_of_subset_of_nonneg hsub2
        (fun i hi _ => hq i (Finset.mem_filter.mp hi).1)
    linarith [hM1 (x i0)]

/-- A finite subset of `[0, 1/2]` embeds in a monotone grid from `0` to `1/2`. -/
theorem exists_grid (T : Finset ℝ) (hT : ∀ t ∈ T, 0 ≤ t ∧ t ≤ 1 / 2) :
    ∃ (g : ℕ → ℝ) (N : ℕ), Monotone g ∧ g 0 = 0 ∧ g N = 1 / 2 ∧
      ∀ t ∈ T, ∃ k, k ≤ N ∧ g k = t := by
  classical
  obtain ⟨S, hS⟩ : ∃ S : Finset ℝ, S = insert 0 (insert (1 / 2) T) := ⟨_, rfl⟩
  have hSb : ∀ t ∈ S, 0 ≤ t ∧ t ≤ 1 / 2 := by
    intro t ht
    rw [hS, Finset.mem_insert, Finset.mem_insert] at ht
    rcases ht with h | h | h
    · rw [h]
      norm_num
    · rw [h]
      norm_num
    · exact hT t h
  have h0S : (0 : ℝ) ∈ S := by
    rw [hS]
    exact Finset.mem_insert_self _ _
  have hhS : (1 / 2 : ℝ) ∈ S := by
    rw [hS]
    exact Finset.mem_insert_of_mem (Finset.mem_insert_self _ _)
  have hTS : ∀ t ∈ T, t ∈ S := by
    intro t ht
    rw [hS]
    exact Finset.mem_insert_of_mem (Finset.mem_insert_of_mem ht)
  have hn : 0 < S.card := Finset.card_pos.mpr ⟨0, h0S⟩
  obtain ⟨e, hmem, hsurj⟩ : ∃ e : Fin S.card ↪o ℝ,
      (∀ j, e j ∈ S) ∧ (∀ t ∈ S, ∃ j, e j = t) := by
    refine ⟨S.orderEmbOfFin rfl, fun j => Finset.orderEmbOfFin_mem S rfl j, ?_⟩
    intro t ht
    have hr : t ∈ Set.range (S.orderEmbOfFin rfl) := by
      rw [Finset.range_orderEmbOfFin]
      exact Finset.mem_coe.mpr ht
    exact hr
  obtain ⟨g, hg_lt, hg_ge⟩ : ∃ g : ℕ → ℝ,
      (∀ r (h : r < S.card), g r = e ⟨r, h⟩) ∧ (∀ r, S.card ≤ r → g r = 1 / 2) := by
    refine ⟨fun r => if h : r < S.card then e ⟨r, h⟩ else 1 / 2, ?_, ?_⟩
    · intro r h
      show (if h' : r < S.card then e ⟨r, h'⟩ else 1 / 2) = e ⟨r, h⟩
      rw [dif_pos h]
    · intro r h
      show (if h' : r < S.card then e ⟨r, h'⟩ else 1 / 2) = 1 / 2
      rw [dif_neg (not_lt.mpr h)]
  have hmono : Monotone g := by
    intro a b hab
    by_cases hb : b < S.card
    · have ha : a < S.card := lt_of_le_of_lt hab hb
      rw [hg_lt a ha, hg_lt b hb]
      exact e.monotone (Fin.mk_le_mk.mpr hab)
    · rw [hg_ge b (not_lt.mp hb)]
      by_cases ha : a < S.card
      · rw [hg_lt a ha]
        exact (hSb _ (hmem _)).2
      · rw [hg_ge a (not_lt.mp ha)]
  have hg0 : g 0 = 0 := by
    rw [hg_lt 0 hn]
    obtain ⟨j, hj⟩ := hsurj 0 h0S
    have hle : (⟨0, hn⟩ : Fin S.card) ≤ j := Fin.mk_le_mk.mpr (Nat.zero_le _)
    have h1 := e.monotone hle
    rw [hj] at h1
    exact le_antisymm h1 (hSb _ (hmem _)).1
  have hlast : S.card - 1 < S.card := by omega
  have hgN : g (S.card - 1) = 1 / 2 := by
    rw [hg_lt _ hlast]
    obtain ⟨j, hj⟩ := hsurj (1 / 2) hhS
    have hjl : j.val ≤ S.card - 1 := by
      have := j.isLt
      omega
    have hle : j ≤ (⟨S.card - 1, hlast⟩ : Fin S.card) := Fin.mk_le_mk.mpr hjl
    have h1 := e.monotone hle
    rw [hj] at h1
    exact le_antisymm (hSb _ (hmem _)).2 h1
  refine ⟨g, S.card - 1, hmono, hg0, hgN, ?_⟩
  intro t ht
  obtain ⟨j, hj⟩ := hsurj t (hTS t ht)
  refine ⟨j.val, ?_, ?_⟩
  · have := j.isLt
    omega
  · rw [hg_lt _ j.isLt]
    simpa using hj

/-- Layer-cake lower bound over a monotone grid. -/
theorem wall_a_layer {ι : Type*} (s : Finset ι) (q w : ι → ℝ) (M : ℝ)
    (g : ℕ → ℝ) (N : ℕ)
    (hq : ∀ i ∈ s, 0 ≤ q i)
    (hw : ∀ i ∈ s, 0 ≤ w i)
    (hmono : Monotone g) (hg0 : g 0 = 0) (hgN : g N = 1 / 2)
    (hgrid : ∀ i ∈ s, 1 / 2 < w i → ∃ k, k ≤ N ∧ g k = 1 - w i)
    (hslice : ∀ r < N, M ≤ ∑ i ∈ s.filter (fun i => g (r + 1) ≤ w i), q i
        + ∑ i ∈ s.filter (fun i => 1 - g (r + 1) < w i), q i) :
    M / 2 ≤ ∑ i ∈ s, q i * w i := by
  classical
  have hgap : ∀ r, 0 ≤ g (r + 1) - g r := fun r => sub_nonneg.mpr (hmono (Nat.le_succ r))
  have htel : ∀ n, ∑ r ∈ Finset.range n, (g (r + 1) - g r) = g n - g 0 :=
    fun n => Finset.sum_range_sub g n
  have hU : ∀ u : ℝ, 0 ≤ u → ∀ n : ℕ,
      ∑ r ∈ Finset.range n, (g (r + 1) - g r) * (if g (r + 1) ≤ u then (1 : ℝ) else 0) ≤ g n ∧
      ∑ r ∈ Finset.range n, (g (r + 1) - g r) * (if g (r + 1) ≤ u then (1 : ℝ) else 0) ≤ u := by
    intro u hu n
    induction n with
    | zero => simp [hg0, hu]
    | succ n ih =>
      obtain ⟨h1, h2⟩ := ih
      rw [Finset.sum_range_succ]
      have hm := hmono (Nat.le_succ n)
      by_cases hc : g (n + 1) ≤ u
      · rw [if_pos hc]
        constructor <;> linarith
      · rw [if_neg hc]
        constructor <;> linarith
  have hper : ∀ i ∈ s, ∑ r ∈ Finset.range N, (g (r + 1) - g r) *
      ((if g (r + 1) ≤ w i then (1 : ℝ) else 0)
        + (if 1 - g (r + 1) < w i then (1 : ℝ) else 0)) ≤ w i := by
    intro i hi
    have hu0 := hw i hi
    simp only [mul_add, Finset.sum_add_distrib]
    have hA := (hU (w i) hu0 N).1
    have hA2 := (hU (w i) hu0 N).2
    rcases le_or_gt (w i) (1 / 2) with hle | hgt
    · have hz : ∑ r ∈ Finset.range N, (g (r + 1) - g r)
          * (if 1 - g (r + 1) < w i then (1 : ℝ) else 0) = 0 := by
        apply Finset.sum_eq_zero
        intro r hr
        have hr' : r + 1 ≤ N := Finset.mem_range.mp hr
        have hgr : g (r + 1) ≤ g N := hmono hr'
        have hn : ¬ (1 - g (r + 1) < w i) := not_lt.mpr (by linarith)
        rw [if_neg hn, mul_zero]
      rw [hz]
      linarith
    · obtain ⟨k, hk, hgk⟩ := hgrid i hi hgt
      have hind : ∀ r ∈ Finset.range N,
          (g (r + 1) - g r) * (if 1 - g (r + 1) < w i then (1 : ℝ) else 0)
          = (g (r + 1) - g r)
            - (g (r + 1) - g r) * (if g (r + 1) ≤ 1 - w i then (1 : ℝ) else 0) := by
        intro r _
        by_cases hc : g (r + 1) ≤ 1 - w i
        · have hn : ¬ (1 - g (r + 1) < w i) := not_lt.mpr (by linarith)
          rw [if_neg hn, if_pos hc]
          ring
        · have hp : 1 - g (r + 1) < w i := by linarith [not_le.mp hc]
          rw [if_pos hp, if_neg hc]
          ring
      have hlow : g k - g 0 ≤ ∑ r ∈ Finset.range N,
          (g (r + 1) - g r) * (if g (r + 1) ≤ 1 - w i then (1 : ℝ) else 0) := by
        have h1 : ∑ r ∈ Finset.range k,
            (g (r + 1) - g r) * (if g (r + 1) ≤ 1 - w i then (1 : ℝ) else 0)
            = g k - g 0 := by
          rw [← htel k]
          apply Finset.sum_congr rfl
          intro r hr
          have hr' : r + 1 ≤ k := Finset.mem_range.mp hr
          have hc : g (r + 1) ≤ 1 - w i := by
            rw [← hgk]
            exact hmono hr'
          rw [if_pos hc, mul_one]
        rw [← h1]
        apply Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_mono hk)
        intro r _ _
        apply mul_nonneg (hgap r)
        split_ifs <;> norm_num
      rw [Finset.sum_congr rfl hind, Finset.sum_sub_distrib, htel N]
      linarith
  have hsl : ∀ r ∈ Finset.range N, M ≤ ∑ i ∈ s, q i *
      ((if g (r + 1) ≤ w i then (1 : ℝ) else 0)
        + (if 1 - g (r + 1) < w i then (1 : ℝ) else 0)) := by
    intro r hr
    have h := hslice r (Finset.mem_range.mp hr)
    have e : ∑ i ∈ s, q i * ((if g (r + 1) ≤ w i then (1 : ℝ) else 0)
          + (if 1 - g (r + 1) < w i then (1 : ℝ) else 0))
        = ∑ i ∈ s.filter (fun i => g (r + 1) ≤ w i), q i
          + ∑ i ∈ s.filter (fun i => 1 - g (r + 1) < w i), q i := by
      rw [Finset.sum_filter, Finset.sum_filter, ← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl
      intro i _
      split_ifs <;> ring
    rw [e]
    exact h
  calc M / 2 = ∑ r ∈ Finset.range N, (g (r + 1) - g r) * M := by
        rw [← Finset.sum_mul, htel N, hg0, hgN]
        ring
    _ ≤ ∑ r ∈ Finset.range N, (g (r + 1) - g r) * ∑ i ∈ s, q i *
          ((if g (r + 1) ≤ w i then (1 : ℝ) else 0)
            + (if 1 - g (r + 1) < w i then (1 : ℝ) else 0)) := by
        apply Finset.sum_le_sum
        intro r hr
        exact mul_le_mul_of_nonneg_left (hsl r hr) (hgap r)
    _ = ∑ i ∈ s, q i * ∑ r ∈ Finset.range N, (g (r + 1) - g r) *
          ((if g (r + 1) ≤ w i then (1 : ℝ) else 0)
            + (if 1 - g (r + 1) < w i then (1 : ℝ) else 0)) := by
        simp_rw [Finset.mul_sum]
        rw [Finset.sum_comm]
        apply Finset.sum_congr rfl
        intro i _
        apply Finset.sum_congr rfl
        intro r _
        ring
    _ ≤ ∑ i ∈ s, q i * w i := by
        apply Finset.sum_le_sum
        intro i hi
        exact mul_le_mul_of_nonneg_left (hper i hi) (hq i hi)

/-- Finite-discrete Wall A, weak direction: every feasible weight in `[0, 1]` costs at least
`M / 2`, where `M` is below the total mass and below every `C(x < a) + C(x <= B - a)`. -/
theorem wall_a_lower {ι : Type*} (s : Finset ι) (x q w : ι → ℝ) (B M : ℝ)
    (hq : ∀ i ∈ s, 0 ≤ q i)
    (hw0 : ∀ i ∈ s, 0 ≤ w i) (hw1 : ∀ i ∈ s, w i ≤ 1)
    (hedge : ∀ i ∈ s, ∀ j ∈ s, x i + x j ≤ B → 1 ≤ w i + w j)
    (hM1 : ∀ a : ℝ, M ≤ ∑ i ∈ s.filter (fun i => x i < a), q i
        + ∑ i ∈ s.filter (fun i => x i ≤ B - a), q i)
    (hM2 : M ≤ ∑ i ∈ s, q i) :
    M / 2 ≤ ∑ i ∈ s, q i * w i := by
  classical
  obtain ⟨g, N, hmono, hg0, hgN, hT⟩ :=
    exists_grid ((s.filter (fun i => 1 / 2 < w i)).image (fun i => 1 - w i)) (by
      intro t ht
      rw [Finset.mem_image] at ht
      obtain ⟨i, hi, rfl⟩ := ht
      rw [Finset.mem_filter] at hi
      have h1 := hw1 i hi.1
      have h2 := hi.2
      constructor <;> linarith)
  refine wall_a_layer s q w M g N hq hw0 hmono hg0 hgN ?_ ?_
  · intro i hi hgt
    exact hT (1 - w i) (Finset.mem_image.mpr ⟨i, Finset.mem_filter.mpr ⟨hi, hgt⟩, rfl⟩)
  · intro r _
    exact wall_a_slice s x q w B M (g (r + 1)) hq hedge hM1 hM2

/-- Wall A weak direction with no upper bound on `w`: clamp to `min (w i) 1`. -/
theorem wall_a_lower_unclamped {ι : Type*} (s : Finset ι) (x q w : ι → ℝ) (B M : ℝ)
    (hq : ∀ i ∈ s, 0 ≤ q i)
    (hw0 : ∀ i ∈ s, 0 ≤ w i)
    (hedge : ∀ i ∈ s, ∀ j ∈ s, x i + x j ≤ B → 1 ≤ w i + w j)
    (hM1 : ∀ a : ℝ, M ≤ ∑ i ∈ s.filter (fun i => x i < a), q i
        + ∑ i ∈ s.filter (fun i => x i ≤ B - a), q i)
    (hM2 : M ≤ ∑ i ∈ s, q i) :
    M / 2 ≤ ∑ i ∈ s, q i * w i := by
  have h := wall_a_lower s x q (fun i => min (w i) 1) B M hq
    (fun i hi => le_min (hw0 i hi) zero_le_one) (fun i _ => min_le_right _ _)
    (by
      intro i hi j hj hx
      show 1 ≤ min (w i) 1 + min (w j) 1
      have e := hedge i hi j hj hx
      have a := hw0 i hi
      have b := hw0 j hj
      rcases le_total (w i) 1 with h1 | h1 <;> rcases le_total (w j) 1 with h2 | h2
      · rw [min_eq_left h1, min_eq_left h2]
        exact e
      · rw [min_eq_left h1, min_eq_right h2]
        linarith
      · rw [min_eq_right h1, min_eq_left h2]
        linarith
      · rw [min_eq_right h1, min_eq_right h2]
        norm_num)
    hM1 hM2
  refine h.trans (Finset.sum_le_sum ?_)
  intro i hi
  exact mul_le_mul_of_nonneg_left (min_le_left _ _) (hq i hi)

end ConferenceNotes.Round11.Island3Wall
