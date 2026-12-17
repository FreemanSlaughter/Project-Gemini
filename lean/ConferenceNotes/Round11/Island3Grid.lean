import Mathlib

/-!
# Round 11, Island 3, draft batch 5 (Ansible-Tessera, littlewood-10)

Status: [Drafted, unchecked]. Not imported by any module.

Grid existence for the layer-cake sum. Any finite set `T` of reals in `[0, 1/2]` lies on a
monotone grid `g : N -> R` with `g 0 = 0` and `g N = 1/2`. The grid is the sorted list of
`T` together with `0` and `1/2`. This supplies the hypothesis `hgrid` of
`Island3Layer.wall_a_layer` once `T` is the set of values `1 - w i` with `w i > 1/2`.
-/

namespace ConferenceNotes.Round11.Island3Grid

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

end ConferenceNotes.Round11.Island3Grid
