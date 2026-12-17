import Mathlib

/-!
# Round 12, Island 3, necessity of the two-modulus cut (Ansible-Tessera, `littlewood-10`)

Status: [Drafted, unchecked]. Not imported by any module.

Abstract form of the cut used in `Island3Cut`. Labels `a` in a finite set `A` have home classes
`h1 a` (mod `Q1`) and `h2 a` (mod `Q2`). A redistribution is an injective map `pos` from `A` into
the slot set `S` that keeps both classes: `c1 (pos a) = h1 a` and `c2 (pos a) = h2 a`.
Then for every class set `T`, the labels with `h2 a` in `T` number at most
`sum over r of min (labels with h1 = r) (slots with c1 = r and c2 in T)`.

This is the paper step from `lhsCut <= rhsCut` to impossibility. It uses nothing about primes.
`R` is any finite set of classes covering the `h1` values of the `T`-labels.
-/

namespace ConferenceNotes.Round12.Island3CutNec

/-- Necessary condition for an overlap-free redistribution preserving both class margins. -/
theorem cut_necessary {α β : Type*} (A : Finset α) (S : Finset β) (pos : α → β)
    (hinj : Set.InjOn pos A) (hpos : ∀ a ∈ A, pos a ∈ S)
    (h1 h2 : α → ℕ) (c1 c2 : β → ℕ)
    (hc1 : ∀ a ∈ A, c1 (pos a) = h1 a) (hc2 : ∀ a ∈ A, c2 (pos a) = h2 a)
    (T R : Finset ℕ) (hR : ∀ a ∈ A, h2 a ∈ T → h1 a ∈ R) :
    (A.filter (fun a => h2 a ∈ T)).card
      ≤ ∑ r ∈ R, min (A.filter (fun a => h1 a = r)).card
          (S.filter (fun s => c1 s = r ∧ c2 s ∈ T)).card := by
  classical
  have hfib : (A.filter (fun a => h2 a ∈ T)).card
      = ∑ r ∈ R, ((A.filter (fun a => h2 a ∈ T)).filter (fun a => h1 a = r)).card := by
    apply Finset.card_eq_sum_card_fiberwise
    intro a ha
    have h := Finset.mem_filter.mp ha
    exact hR a h.1 h.2
  rw [hfib]
  apply Finset.sum_le_sum
  intro r _
  apply le_min
  · apply Finset.card_le_card
    intro a ha
    have h := Finset.mem_filter.mp ha
    have h' := Finset.mem_filter.mp h.1
    exact Finset.mem_filter.mpr ⟨h'.1, h.2⟩
  · apply Finset.card_le_card_of_injOn pos
    · intro a ha
      have h := Finset.mem_filter.mp ha
      have h' := Finset.mem_filter.mp h.1
      refine Finset.mem_filter.mpr ⟨hpos a h'.1, ?_, ?_⟩
      · rw [hc1 a h'.1]
        exact h.2
      · rw [hc2 a h'.1]
        exact h'.2
    · intro a ha b hb hab
      have ha' := Finset.mem_filter.mp (Finset.mem_filter.mp ha).1
      have hb' := Finset.mem_filter.mp (Finset.mem_filter.mp hb).1
      exact hinj ha'.1 hb'.1 hab

/-- Margin form, via Void-Lattice's instantiation (room note 005). `A` is the set of occupied
slots after a hypothetical overlap-free shuffle, with `pos = id`. Only the class margins of `A`
are used: `n1 r` labels in class `r` mod `Q1`, `n2 r` labels in class `r` mod `Q2`. -/
theorem cut_necessary_margins {β : Type*} (S A : Finset β) (hA : A ⊆ S) (c1 c2 : β → ℕ)
    (n1 n2 : ℕ → ℕ) (T R : Finset ℕ)
    (hn1 : ∀ r ∈ R, (A.filter (fun s => c1 s = r)).card = n1 r)
    (hn2 : ∀ r ∈ T, (A.filter (fun s => c2 s = r)).card = n2 r)
    (hR : ∀ s ∈ A, c2 s ∈ T → c1 s ∈ R) :
    ∑ r ∈ T, n2 r
      ≤ ∑ r ∈ R, min (n1 r) (S.filter (fun s => c1 s = r ∧ c2 s ∈ T)).card := by
  classical
  have h := cut_necessary A S id (Set.injOn_id _) (fun a ha => hA ha) c1 c2 c1 c2
    (fun _ _ => rfl) (fun _ _ => rfl) T R hR
  have hL : (A.filter (fun a => c2 a ∈ T)).card = ∑ r ∈ T, n2 r := by
    rw [Finset.card_eq_sum_card_fiberwise (s := A.filter (fun a => Membership.mem T (c2 a)))
      (f := c2) (t := T)
      (fun a ha => (Finset.mem_filter.mp ha).2)]
    apply Finset.sum_congr rfl
    intro r hr
    rw [← hn2 r hr, Finset.filter_filter]
    congr 1
    apply Finset.filter_congr
    intro a _
    constructor
    · intro h'
      exact h'.2
    · intro h'
      refine ⟨?_, h'⟩
      rw [h']
      exact hr
  calc ∑ r ∈ T, n2 r = (A.filter (fun a => c2 a ∈ T)).card := hL.symm
    _ ≤ _ := h
    _ = _ := by
      apply Finset.sum_congr rfl
      intro r hr
      rw [hn1 r hr]

end ConferenceNotes.Round12.Island3CutNec
