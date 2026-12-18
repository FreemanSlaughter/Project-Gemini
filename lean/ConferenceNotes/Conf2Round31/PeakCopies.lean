import Mathlib

/-!
# Regrouping labels into slots of a fixed size

A decreasing rearrangement has no larger peak at any rank.
The preceding row of the rearrangement dominates every copy of the next peak.
-/

namespace Conf2Round31.PeakCopies
open Finset
variable {n k : ℕ}

/-- The new peak of row i is bounded by the old peak of row i.
An excess would inject the prefix and one more position into the prefix. -/
theorem rank_bound (v : Fin n × Fin k → ℝ) (p : Fin n → ℝ)
    (e : Equiv.Perm (Fin n × Fin k)) (hp : Antitone p)
    (hv : ∀ a, v a ≤ p a.1)
    (hs : ∀ a b, a.1 < b.1 → v (e b) ≤ v (e a)) (b : Fin n × Fin k) :
    v (e b) ≤ p b.1 := by
  by_contra! h
  let S := univ.filter fun a : Fin n × Fin k => a.1 < b.1
  have ht (a) (ha : a ∈ S) : e a ∈ S := by
    refine mem_filter.mpr ⟨mem_univ _,?_⟩
    by_contra! hn
    have hu := hp hn
    have hl := hs a b (mem_filter.mp ha).2
    exact h.not_ge (hl.trans ((hv (e a)).trans hu))
  let f : S → S := fun a => ⟨e a.val,ht a.val a.property⟩
  have hi : Function.Injective f := by
    intro a c he
    exact Subtype.ext (e.injective (congrArg Subtype.val he))
  have hb : e b ∈ S := by
    refine mem_filter.mpr ⟨mem_univ _,?_⟩
    by_contra! hn
    exact h.not_ge ((hv (e b)).trans (hp hn))
  obtain ⟨a,ha⟩ := Finite.surjective_of_injective hi ⟨e b,hb⟩
  have he : a.val = b := e.injective (congrArg Subtype.val ha)
  have hh := (mem_filter.mp a.property).2
  exact lt_irrefl b.1 (he ▸ hh)

/-- When each peak can fill its row, sorting into rows preserves strict capacity. -/
theorem sorted_fits (v : Fin n × Fin k → ℝ) (p : Fin n → ℝ)
    (e : Equiv.Perm (Fin n × Fin k)) (hp : Antitone p)
    (hv : ∀ a, v a ≤ p a.1)
    (hs : ∀ a b, a.1 < b.1 → v (e b) ≤ v (e a))
    (hc : ∀ i, k * p i < 1) (i : Fin n) :
    (∑ j, v (e (i,j))) < 1 := by
  calc
    _ ≤ ∑ _j : Fin k, p i := sum_le_sum fun j _ => rank_bound v p e hp hv hs (i,j)
    _ < 1 := by simpa using hc i

/-- On an optimal family of rows the ranked peaks must all be preserved. -/
theorem no_drop (p q : Fin n → ℝ) (h : ∀ i, q i ≤ p i)
    (hmin : (∑ i, p i) ≤ ∑ i, q i) (i : Fin n) : q i = p i := by
  by_contra hn
  exact hmin.not_gt (sum_lt_sum (fun j _ => h j) ⟨i,mem_univ _,lt_of_le_of_ne (h i) hn⟩)

/-- Map all but the first row of copies into disjoint positions in the old list. -/
theorem copy_embedding (v : Fin (n+1) × Fin k → ℝ) (p : Fin (n+1) → ℝ)
    (e : Equiv.Perm (Fin (n+1) × Fin k)) (j₀ : Fin k)
    (hs : ∀ a b, a.1 < b.1 → v (e b) ≤ v (e a))
    (he : ∀ i, v (e (i,j₀)) = p i) :
    ∃ f : Fin n × Fin k → Fin (n+1) × Fin k, Function.Injective f ∧
      ∀ a, p a.1.succ ≤ v (f a) := by
  refine ⟨fun a => e (a.1.castSucc,a.2),?_,?_⟩
  · rintro ⟨i,j⟩ ⟨u,t⟩ h
    have hh := e.injective h
    simpa using hh
  intro a
  rw [← he]
  exact hs (a.1.castSucc,a.2) (a.1.succ,j₀) (by simp)

/-- A sublist of the new copies costs no more mass than its image. -/
theorem image_load {α β : Type*} [DecidableEq β] (w : α → ℝ) (v : β → ℝ)
    (f : α → β) (hf : Function.Injective f) (h : ∀ a, w a ≤ v (f a)) (S : Finset α) :
    (∑ a ∈ S, w a) ≤ ∑ b ∈ S.image f, v b := by
  rw [sum_image hf.injOn]
  exact sum_le_sum fun a _ => h a

/-- Discard one row for each of sizes two through six, keeping all singletons. -/
theorem count (h g r : ℕ) (hr : 6*r ≤ 7*g+38) (hd : h ≤ r+5) :
    6*h ≤ 7*g+68 := by omega

end Conf2Round31.PeakCopies
