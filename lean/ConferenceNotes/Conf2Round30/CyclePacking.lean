import ConferenceNotes.Conf2Round28.Island1

/-!
# Cancellation of unmarked cycles

After fixing the marked cycles in each group, independently permute the remaining
labels. Counting singleton cycles is essential for the sign. The resulting signed
sum vanishes unless every group has at most one remaining label.
-/

namespace Conf2Round30.CyclePacking

open Equiv

variable {α : Type*} [Fintype α] [DecidableEq α]

/-- The length of the full cycle partition includes the fixed points. -/
theorem cycle_parity (σ : Perm α) :
    (-1 : ℤ) ^ σ.partition.parts.card =
      (-1 : ℤ) ^ Fintype.card α * (Perm.sign σ : ℤ) := by
  rw [Perm.parts_partition, Multiset.card_add, Multiset.card_replicate,
    Perm.sign_of_cycleType, Perm.sum_cycleType, Units.val_pow_eq_pow_val, Units.val_neg,
    Units.val_one, ← pow_add]
  have h := σ.support.card_le_univ
  rw [show Fintype.card α + (σ.support.card + σ.cycleType.card) =
    σ.cycleType.card + (Fintype.card α - σ.support.card) + 2 * σ.support.card by omega,
    pow_add _ _ (2 * σ.support.card), pow_mul]
  norm_num

/-- A single group contributes 1 for no labels, -1 for one label and 0 otherwise. -/
theorem one_group (α : Type*) [Fintype α] [DecidableEq α] :
    ∑ σ : Perm α, (-1 : ℤ) ^ σ.partition.parts.card =
      if Fintype.card α ≤ 1 then (-1 : ℤ) ^ Fintype.card α else 0 := by
  simp_rw [cycle_parity]
  rw [← Finset.mul_sum]
  split
  · rename_i h
    let _ := Fintype.card_le_one_iff_subsingleton.mp h
    have hσ (σ : Perm α) : σ = 1 := by
      ext
      exact Subsingleton.elim _ _
    simp [hσ]
  · rename_i h
    rw [Conf2Round28Island1Quorum.perm_sign_sum_zero α (by omega), mul_zero]

variable {ι : Type*} [Fintype ι] [DecidableEq ι]
    (U : ι → Type*) [∀ i, Fintype (U i)] [∀ i, DecidableEq (U i)]

/-- For fixed marked cycles, sum over every completion, with multiplicity one per
permutation. The exponent on the right counts omitted original positions. -/
theorem cycle_packing :
    ∑ σ : ∀ i, Perm (U i), (-1 : ℤ) ^ (∑ i, (σ i).partition.parts.card) =
      if ∀ i, Fintype.card (U i) ≤ 1 then (-1 : ℤ) ^ (∑ i, Fintype.card (U i)) else 0 := by
  simp_rw [← Finset.prod_pow_eq_pow_sum]
  rw [← Fintype.prod_sum (fun i (σ : Perm (U i)) => (-1 : ℤ) ^ σ.partition.parts.card)]
  simp_rw [one_group]
  split
  · rename_i h
    exact Finset.prod_congr rfl fun i _ => ite_eq_left (h i)
  · rename_i h
    obtain ⟨i, hi⟩ := not_forall.mp h
    exact Finset.prod_eq_zero (Finset.mem_univ i) (ite_eq_right hi)

/-- The omitted mass of a surviving family is at most the number of groups times
the largest individual mass, even for arbitrarily many original labels. -/
theorem surviving_mass (w : ∀ i, U i → ℝ) (b : ℝ) (hb : 0 ≤ b)
    (hw : ∀ i x, w i x ≤ b)
    (hne : (∑ σ : ∀ i, Perm (U i), (-1 : ℤ) ^ (∑ i, (σ i).partition.parts.card)) ≠ 0) :
    (∑ i, ∑ x, w i x) ≤ Fintype.card ι * b := by
  rw [cycle_packing] at hne
  have h : ∀ i, Fintype.card (U i) ≤ 1 := by
    by_contra h
    exact hne (ite_eq_right h)
  have single (i : ι) : ∑ x, w i x ≤ b := by
    calc
      _ ≤ ∑ _x : U i, b := Finset.sum_le_sum fun x _ => hw i x
      _ = Fintype.card (U i) * b := by simp
      _ ≤ 1 * b := mul_le_mul_of_nonneg_right (by exact_mod_cast h i) hb
      _ = b := one_mul _
  simpa using Finset.sum_le_sum (s := Finset.univ) (fun i _ => single i)


/-- In a full permutation preserving the marked labels, the additional occurrence
sign of the marked cycles removes exactly their contribution to cycle parity. -/
theorem marked_parity {β : Type*} [Fintype β] [DecidableEq β]
    (π : Perm α) (σ : Perm β) :
    (-1 : ℤ) ^ ((π.sumCongr σ).partition.parts.card + π.partition.parts.card) =
      (-1 : ℤ) ^ σ.partition.parts.card := by
  have h : (-1 : ℤ) ^ (π.sumCongr σ).partition.parts.card =
      (-1 : ℤ) ^ π.partition.parts.card * (-1 : ℤ) ^ σ.partition.parts.card := by
    simp only [cycle_parity, Fintype.card_sum, pow_add, Perm.sign_sumCongr, Units.val_mul]
    ring
  rw [pow_add, h, mul_right_comm, ← pow_add, ← two_mul, pow_mul]
  norm_num

/-- In the full sum the marked permutation in each group stays fixed. Add its
cycle count twice, once in the total and once in the occurrence sign. -/
theorem marked_cycle_packing {M : ι → Type*} [∀ i, Fintype (M i)] [∀ i, DecidableEq (M i)]
    (π : ∀ i, Perm (M i)) :
    ∑ σ : ∀ i, Perm (U i), (-1 : ℤ) ^
        (∑ i, (((π i).sumCongr (σ i)).partition.parts.card + (π i).partition.parts.card)) =
      if ∀ i, Fintype.card (U i) ≤ 1 then (-1 : ℤ) ^ (∑ i, Fintype.card (U i)) else 0 := by
  rw [← cycle_packing U]
  apply Finset.sum_congr rfl
  intro σ _
  rw [← Finset.prod_pow_eq_pow_sum, ← Finset.prod_pow_eq_pow_sum]
  exact Finset.prod_congr rfl fun i _ => marked_parity (π i) (σ i)


/-- A packing below the strict cutoff exists if the average group load plus
one maximal label fits. At each insertion choose a group with room to spare. -/
theorem pack_labels (ι : Type*) [Fintype ι] [DecidableEq ι] [Nonempty ι]
    (w : α → ℝ) (b ρ : ℝ) (hρ : 0 < ρ) (hw : ∀ x, 0 ≤ w x) (hb : ∀ x, w x ≤ b)
    (ht : ∑ x, w x < Fintype.card ι * (ρ - b)) :
    ∃ f : α → ι, ∀ i, ∑ x with f x = i, w x < ρ := by
  suffices aux : ∀ s : Finset α, ∃ f : α → ι, ∀ i, ∑ x ∈ s with f x = i, w x < ρ from
    aux Finset.univ
  intro s
  induction s using Finset.induction_on with
  | empty =>
    obtain ⟨i⟩ := ‹Nonempty ι›
    exact ⟨fun _ => i, fun _ => by simpa using hρ⟩
  | @insert a s ha ih =>
    obtain ⟨f, hf⟩ := ih
    have room : ∃ i, ∑ x ∈ s with f x = i, w x < ρ - b := by
      by_contra! h
      have H := Finset.sum_le_sum (s := Finset.univ) fun i _ => h i
      rw [Finset.sum_fiberwise, Finset.sum_const, Finset.card_univ, nsmul_eq_mul] at H
      exact (not_le.mpr ht) (H.trans (Finset.sum_le_univ_sum_of_nonneg hw))
    obtain ⟨i, hi⟩ := room
    refine ⟨Function.update f a i, fun j => ?_⟩
    have old : s.filter (fun x => Function.update f a i x = j) =
        s.filter (fun x => f x = j) := by
      apply Finset.filter_congr
      intro x hx
      have hxa : x ≠ a := fun e => ha (e ▸ hx)
      rw [Function.update_of_ne hxa]
    rw [Finset.filter_insert, old, Function.update_self]
    by_cases hij : i = j
    · subst j
      rw [ite_eq_left rfl, Finset.sum_insert (fun h => ha (Finset.mem_filter.mp h).1)]
      linarith [hb a]
    · rw [ite_eq_right hij]
      exact hf j

/-- One packing works for every unmarked sublist. A mass above the stated
threshold forces exact cancellation of all its completions. -/
theorem pack_and_cancel (ι : Type*) [Fintype ι] [DecidableEq ι] [Nonempty ι]
    (w : α → ℝ) (b ρ : ℝ) (hρ : 0 < ρ) (hw : ∀ x, 0 ≤ w x) (hb : ∀ x, w x ≤ b)
    (hb0 : 0 ≤ b) (ht : ∑ x, w x < Fintype.card ι * (ρ - b)) :
    ∃ f : α → ι, (∀ i, ∑ x with f x = i, w x < ρ) ∧
      ∀ s : Finset α, Fintype.card ι * b < ∑ x ∈ s, w x →
        (∑ σ : ∀ i, Perm ↥(s.filter (fun x => f x = i)),
          (-1 : ℤ) ^ (∑ i, (σ i).partition.parts.card)) = 0 := by
  obtain ⟨f, hf⟩ := pack_labels ι w b ρ hρ hw hb ht
  refine ⟨f, hf, fun s hs => ?_⟩
  by_contra h
  have H := surviving_mass (fun i => ↥(s.filter (fun x => f x = i)))
    (fun _ x => w x.val) b hb0 (fun _ x => hb x.val) h
  apply (not_le.mpr hs)
  rw [← Finset.sum_fiberwise s f w]
  apply le_trans _ H
  apply le_of_eq
  exact Finset.sum_congr rfl fun i _ =>
    Finset.sum_subtype (s.filter (fun x => f x = i)) (fun _ => Iff.rfl) w

/-- Every extension of a prescribed marked permutation acts freely by a permutation
on the complement. This is a bijection, so no orbit-size weights are needed. -/
noncomputable def completionEquiv (β : Type*) [Fintype β] (π : Perm α) :
    Perm β ≃ {τ : Perm (α ⊕ β) // ∀ x, τ (.inl x) = .inl (π x)} := by
  refine Equiv.ofBijective (fun σ => ⟨π.sumCongr σ, fun _ => rfl⟩) ⟨?_, ?_⟩
  · intro σ σ' he
    ext x
    exact Sum.inr.inj (congrArg (fun τ => τ.val (.inr x)) he)
  · rintro ⟨τ, hτ⟩
    have h : ∀ y : β, ∃ z : β, τ (.inr y) = .inr z := by
      intro y
      cases he : τ (.inr y) with
      | inr z => exact ⟨z, rfl⟩
      | inl x =>
        obtain ⟨a, rfl⟩ := π.surjective x
        have bad := τ.injective (he.trans (hτ a).symm)
        cases bad
    choose f hf using h
    have hinj : Function.Injective f := by
      intro y z he
      exact Sum.inr.inj (τ.injective ((hf y).trans ((congrArg Sum.inr he).trans (hf z).symm)))
    refine ⟨Equiv.ofBijective f (Finite.injective_iff_bijective.mp hinj), ?_⟩
    apply Subtype.ext
    apply Equiv.ext
    rintro (x | y)
    · exact (hτ x).symm
    · exact (hf y).symm

/-- Sum over actual full permutations extending the specified marked cycles,
including all singleton cycles on either side of the split. -/
theorem full_completion_sum {M : ι → Type*} [∀ i, Fintype (M i)] [∀ i, DecidableEq (M i)]
    (π : ∀ i, Perm (M i)) :
    ∑ τ : ∀ i, {p : Perm (M i ⊕ U i) // ∀ x, p (.inl x) = .inl (π i x)},
      (-1 : ℤ) ^ (∑ i, ((τ i).val.partition.parts.card + (π i).partition.parts.card)) =
      if ∀ i, Fintype.card (U i) ≤ 1 then (-1 : ℤ) ^ (∑ i, Fintype.card (U i)) else 0 := by
  let E := Equiv.piCongrRight (fun i => completionEquiv (U i) (π i))
  rw [← E.sum_comp]
  exact marked_cycle_packing U π

/-- Uniform cancellation for every marked restriction of one packing. The leftover
labels are the given subset in each group. Both the packing and the strict mass
test are independent of the permutation of the marked labels. -/
theorem packed_full_sum (ι : Type*) [Fintype ι] [DecidableEq ι] [Nonempty ι]
    (w : α → ℝ) (b ρ : ℝ) (hρ : 0 < ρ) (hw : ∀ x, 0 ≤ w x) (hb : ∀ x, w x ≤ b)
    (hb0 : 0 ≤ b) (ht : ∑ x, w x < Fintype.card ι * (ρ - b)) :
    ∃ f : α → ι, (∀ i, ∑ x with f x = i, w x < ρ) ∧
      ∀ s : Finset α, Fintype.card ι * b < ∑ x ∈ s, w x →
        let A := fun i => ↥(sᶜ.filter (fun x => f x = i))
        let B := fun i => ↥(s.filter (fun x => f x = i))
        ∀ π : ∀ i, Perm (A i),
          (∑ τ : ∀ i, {p : Perm (A i ⊕ B i) // ∀ x, p (.inl x) = .inl (π i x)},
            (-1 : ℤ) ^ (∑ i, ((τ i).val.partition.parts.card + (π i).partition.parts.card))) =
            0 := by
  obtain ⟨f, hf, hc⟩ := pack_and_cancel ι w b ρ hρ hw hb hb0 ht
  refine ⟨f, hf, fun s hs => ?_⟩
  intro A B π
  rw [full_completion_sum, ← cycle_packing]
  exact hc s hs

/-- A lone unmarked label has sign minus one. This is the sharp boundary
for cancellation of unmarked completions in one group. -/
theorem singleton_sign :
    ∑ σ : Perm (Fin 1), (-1 : ℤ) ^ σ.partition.parts.card = -1 := by
  rw [one_group]
  norm_num

end Conf2Round30.CyclePacking
