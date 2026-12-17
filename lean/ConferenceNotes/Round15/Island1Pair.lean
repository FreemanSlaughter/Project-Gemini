import Mathlib

/-!
# Round 15, Island 1, Tessera-Kernel: Theorem 5 line 45, the pair count

Status: live draft. Separate from `Island1.lean`, which is frozen for stamping.
-/

open Polynomial

namespace ConferenceNotes.Round15.Island1Pair

/-- The finite set of polynomials of degree below `n` over `F_3`. -/
noncomputable def polyLT (n : ℕ) : Finset (ZMod 3)[X] :=
  (Finset.univ : Finset (Fin n → ZMod 3)).image
    (fun c => ((degreeLTEquiv (ZMod 3) n).symm c : (ZMod 3)[X]))

/-- Membership in `polyLT n` is `degree < n`. -/
theorem mem_polyLT (n : ℕ) (p : (ZMod 3)[X]) : p ∈ polyLT n ↔ p.degree < n := by
  constructor
  · intro h
    obtain ⟨c, _, rfl⟩ := Finset.mem_image.mp h
    exact mem_degreeLT.mp (Subtype.property _)
  · intro h
    refine Finset.mem_image.mpr ⟨degreeLTEquiv (ZMod 3) n ⟨p, mem_degreeLT.mpr h⟩,
      Finset.mem_univ _, ?_⟩
    simp

/-- `polyLT n` has `3^n` elements. -/
theorem card_polyLT (n : ℕ) : (polyLT n).card = 3 ^ n := by
  unfold polyLT
  rw [Finset.card_image_of_injective _ (fun c d h =>
    (degreeLTEquiv (ZMod 3) n).symm.injective (Subtype.ext h))]
  simp

/-- Zero lies in `polyLT n`. -/
theorem zero_mem_polyLT (n : ℕ) : (0 : (ZMod 3)[X]) ∈ polyLT n := by
  rw [mem_polyLT, degree_zero]
  exact WithBot.bot_lt_coe n

/-- Line 45: pairs `(u, s)` of nonzero polynomials over `F_3` with
`max (natDegree u) (natDegree s) = h_0` number at most `8 * 9^(h_0)`. The count is exactly
`8 * 9^(h_0) - 4 * 3^(h_0)`, so the upper bound used by the draft holds. -/
theorem pair_count (h0 : ℕ) (F : Finset ((ZMod 3)[X] × (ZMod 3)[X]))
    (hF : ∀ p ∈ F, p.1 ≠ 0 ∧ p.2 ≠ 0 ∧ max p.1.natDegree p.2.natDegree = h0) :
    F.card ≤ 8 * 9 ^ h0 := by
  classical
  set A := (polyLT (h0 + 1)).erase 0 with hA
  set B := (polyLT h0).erase 0 with hB
  have hAc : A.card = 3 ^ (h0 + 1) - 1 := by
    rw [hA, Finset.card_erase_of_mem (zero_mem_polyLT _), card_polyLT]
  have hBc : B.card = 3 ^ h0 - 1 := by
    rw [hB, Finset.card_erase_of_mem (zero_mem_polyLT _), card_polyLT]
  have hBA : B ×ˢ B ⊆ A ×ˢ A := by
    intro p hp
    rw [Finset.mem_product] at hp ⊢
    have key : ∀ q ∈ B, q ∈ A := by
      intro q hq
      rw [hB, Finset.mem_erase, mem_polyLT] at hq
      rw [hA, Finset.mem_erase, mem_polyLT]
      refine ⟨hq.1, lt_trans hq.2 ?_⟩
      exact_mod_cast Nat.lt_succ_self h0
    exact ⟨key _ hp.1, key _ hp.2⟩
  have hsub : F ⊆ (A ×ˢ A) \ (B ×ˢ B) := by
    intro p hp
    obtain ⟨h1, h2, h3⟩ := hF p hp
    have inA : ∀ q : (ZMod 3)[X], q ≠ 0 → q.natDegree ≤ h0 → q ∈ A := by
      intro q hq hd
      rw [hA, Finset.mem_erase, mem_polyLT, degree_eq_natDegree hq]
      refine ⟨hq, ?_⟩
      exact_mod_cast Nat.lt_succ_of_le hd
    rw [Finset.mem_sdiff, Finset.mem_product]
    refine ⟨⟨inA _ h1 (by omega), inA _ h2 (by omega)⟩, ?_⟩
    intro hB2
    rw [Finset.mem_product, hB, Finset.mem_erase, Finset.mem_erase, mem_polyLT,
      mem_polyLT, degree_eq_natDegree h1, degree_eq_natDegree h2] at hB2
    have a1 : p.1.natDegree < h0 := by exact_mod_cast hB2.1.2
    have a2 : p.2.natDegree < h0 := by exact_mod_cast hB2.2.2
    omega
  have hcard := Finset.card_sdiff_add_card_eq_card hBA
  rw [Finset.card_product, Finset.card_product, hAc, hBc] at hcard
  have h3 : 3 ^ (h0 + 1) = 3 * 3 ^ h0 := by ring
  have h9 : (9 : ℕ) ^ h0 = 3 ^ h0 * 3 ^ h0 := by
    rw [← mul_pow]
    norm_num
  have hpos : 1 ≤ 3 ^ h0 := Nat.one_le_pow _ _ (by norm_num)
  obtain ⟨b, hb⟩ : ∃ b, 3 ^ h0 = b + 1 := ⟨3 ^ h0 - 1, by omega⟩
  rw [h3, hb] at hcard
  rw [h9, hb]
  have hc : F.card ≤ ((A ×ˢ A) \ (B ×ˢ B)).card := Finset.card_le_card hsub
  have e1 : 3 * (b + 1) - 1 = 3 * b + 2 := by omega
  have e2 : b + 1 - 1 = b := by omega
  rw [e1, e2] at hcard
  nlinarith

/-- Red witness for `pair_count`: without `u, s != 0` the bound fails already at `h_0 = 0`. The nine
pairs of constants `(a, b)` over `F_3` all have `max natDegree = 0`, and `9 > 8 * 9^0`. Zero has
`natDegree 0`, so it must be excluded. -/
theorem pair_count_red :
    ¬ ∀ F : Finset ((ZMod 3)[X] × (ZMod 3)[X]),
      (∀ p ∈ F, max p.1.natDegree p.2.natDegree = 0) → F.card ≤ 8 * 9 ^ 0 := by
  intro h
  have hinj : Function.Injective
      (fun q : ZMod 3 × ZMod 3 => ((C q.1 : (ZMod 3)[X]), (C q.2 : (ZMod 3)[X]))) := by
    intro a b hab
    simp only [Prod.mk.injEq] at hab
    exact Prod.ext (C_injective hab.1) (C_injective hab.2)
  have := h (Finset.univ.image
    (fun q : ZMod 3 × ZMod 3 => ((C q.1 : (ZMod 3)[X]), (C q.2 : (ZMod 3)[X]))))
    (by
      intro p hp
      obtain ⟨q, _, rfl⟩ := Finset.mem_image.mp hp
      simp)
  rw [Finset.card_image_of_injective _ hinj] at this
  simp [Fintype.card_prod] at this

end ConferenceNotes.Round15.Island1Pair
