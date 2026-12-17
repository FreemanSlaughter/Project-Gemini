import Mathlib

open Finset

namespace T5

variable {ι : Type*} [DecidableEq ι] [Fintype ι]

theorem sum_neg_one_pow_card_Q (x : Finset ι) :
    ∑ m ∈ x.powerset, (-1 : ℚ) ^ m.card = if x = ∅ then 1 else 0 := by
  have h := congrArg (Int.cast (R := ℚ)) (Finset.sum_powerset_neg_one_pow_card (x := x))
  push_cast at h
  split_ifs at h ⊢ <;> simpa using h

theorem sum_contains (i : ι) :
    ∑ S : Finset ι, (if i ∈ S then (-1 : ℚ) ^ S.card else 0)
      = if (univ.erase i) = ∅ then -1 else 0 := by
  have hu : (univ : Finset ι) = insert i (univ.erase i) := by simp
  have : ∑ S : Finset ι, (if i ∈ S then (-1 : ℚ) ^ S.card else 0)
      = ∑ S ∈ (univ : Finset ι).powerset, (if i ∈ S then (-1 : ℚ) ^ S.card else 0) := by
    rw [powerset_univ]
  rw [this, show (univ : Finset ι).powerset = (insert i (univ.erase i)).powerset by rw [← hu],
    sum_powerset_insert (by simp)]
  have h1 : ∑ t ∈ (univ.erase i).powerset, (if i ∈ t then (-1 : ℚ) ^ t.card else 0) = 0 := by
    apply sum_eq_zero
    intro t ht
    have : i ∉ t := fun h => by
      have := mem_powerset.mp ht h
      simp at this
    simp [this]
  have h2 : ∑ t ∈ (univ.erase i).powerset,
      (if i ∈ insert i t then (-1 : ℚ) ^ (insert i t).card else 0)
      = - ∑ t ∈ (univ.erase i).powerset, (-1 : ℚ) ^ t.card := by
    rw [← sum_neg_distrib]
    apply sum_congr rfl
    intro t ht
    have : i ∉ t := fun h => by
      have := mem_powerset.mp ht h
      simp at this
    simp [card_insert_of_notMem this, pow_succ]
  rw [h1, h2, sum_neg_one_pow_card_Q]
  split_ifs <;> simp

/-- Type I term of the subset `S` of prime factors, weighted by degrees `w`. -/
def typeITerm (w : ι → ℕ) (n : ℕ) (S : Finset ι) : ℚ :=
  (-1) ^ S.card * (1 - 2 * (∑ i ∈ S, (w i : ℚ)) / n)

theorem sum_signed_weight (w : ι → ℕ) :
    ∑ S : Finset ι, (-1 : ℚ) ^ S.card * (∑ i ∈ S, (w i : ℚ))
      = ∑ i, (w i : ℚ) * (if univ.erase i = ∅ then -1 else 0) := by
  have key : ∀ S : Finset ι, (-1 : ℚ) ^ S.card * (∑ i ∈ S, (w i : ℚ))
      = ∑ i, (w i : ℚ) * (if i ∈ S then (-1 : ℚ) ^ S.card else 0) := by
    intro S
    have e1 : ∑ i ∈ S, (w i : ℚ) = ∑ i, if i ∈ S then (w i : ℚ) else 0 := by
      rw [sum_ite_mem, univ_inter]
    rw [e1, mul_sum]
    apply sum_congr rfl
    intro i _
    by_cases h : i ∈ S <;> simp [h, mul_comm]
  simp_rw [key]
  rw [sum_comm]
  apply sum_congr rfl
  intro i _
  rw [← mul_sum, sum_contains]

theorem erase_eq_empty_iff (i : ι) : (univ.erase i = ∅) ↔ Fintype.card ι = 1 := by
  rw [← card_eq_zero, card_erase_of_mem (mem_univ i), card_univ]
  have : 0 < Fintype.card ι := Fintype.card_pos_iff.mpr ⟨i⟩
  omega

theorem typeI_identity (w : ι → ℕ) (n : ℕ) (hn : ∑ i, w i = n) (hn0 : 0 < n)
    (hodd : Odd (Fintype.card ι)) :
    ∑ S ∈ univ.filter (fun S : Finset ι => 2 * ∑ i ∈ S, w i < n), typeITerm w n S
      = if Fintype.card ι = 1 then 1 else 0 := by
  have hnq : (n : ℚ) ≠ 0 := by positivity
  have hne : (univ : Finset ι).Nonempty := by
    rw [univ_nonempty_iff]; exact Fintype.card_pos_iff.mp hodd.pos
  have hsum1 : ∑ S : Finset ι, (-1 : ℚ) ^ S.card = 0 := by
    have := sum_neg_one_pow_card_Q (univ : Finset ι)
    rw [powerset_univ] at this
    rw [this, if_neg hne.ne_empty]
  have hsum2 : ∑ S : Finset ι, (-1 : ℚ) ^ S.card * (∑ i ∈ S, (w i : ℚ))
      = if Fintype.card ι = 1 then - (n : ℚ) else 0 := by
    rw [sum_signed_weight]
    by_cases hc : Fintype.card ι = 1
    · simp only [erase_eq_empty_iff, hc, ite_true]
      rw [← hn]; push_cast
      rw [← sum_neg_distrib]
      exact sum_congr rfl (fun i _ => by ring)
    · simp [erase_eq_empty_iff, hc]
  have htot : ∑ S : Finset ι, typeITerm w n S
      = 2 * (if Fintype.card ι = 1 then 1 else 0) := by
    have : ∀ S : Finset ι, typeITerm w n S
        = (-1 : ℚ) ^ S.card - (2 / n) * ((-1 : ℚ) ^ S.card * (∑ i ∈ S, (w i : ℚ))) := by
      intro S; unfold typeITerm; ring
    simp_rw [this]
    rw [sum_sub_distrib, ← mul_sum, hsum1, hsum2]
    by_cases hc : Fintype.card ι = 1
    · simp only [hc, ite_true]; field_simp; ring
    · simp [hc]
  -- symmetry under complement
  have hW : ∀ S : Finset ι, (∑ i ∈ S, (w i : ℚ)) = ((∑ i ∈ S, w i : ℕ) : ℚ) := by
    intro S; push_cast; rfl
  have hcompl : ∀ S : Finset ι, (∑ i ∈ Sᶜ, w i) + ∑ i ∈ S, w i = n := by
    intro S; rw [sum_compl_add_sum]; exact hn
  have hsymm : ∀ S : Finset ι, typeITerm w n Sᶜ = typeITerm w n S := by
    intro S
    have hk : S.card ≤ Fintype.card ι := card_le_univ S
    have hab : (-1 : ℚ) ^ (Fintype.card ι - S.card) * (-1) ^ S.card = -1 := by
      rw [← pow_add, Nat.sub_add_cancel hk, hodd.neg_one_pow]
    have hbb : (-1 : ℚ) ^ S.card * (-1) ^ S.card = 1 := by
      rw [← pow_add, ← two_mul, pow_mul]; simp
    have hneg : (-1 : ℚ) ^ (Fintype.card ι - S.card) = - (-1) ^ S.card := by
      linear_combination ((-1 : ℚ) ^ S.card) * hab - ((-1 : ℚ) ^ (Fintype.card ι - S.card)) * hbb
    have hsum : (∑ i ∈ Sᶜ, (w i : ℚ)) = n - ∑ i ∈ S, (w i : ℚ) := by
      have := hcompl S
      rw [hW, hW]
      have h' : ((∑ i ∈ Sᶜ, w i : ℕ) : ℚ) + ((∑ i ∈ S, w i : ℕ) : ℚ) = n := by exact_mod_cast this
      linarith
    unfold typeITerm
    rw [card_compl, hneg, hsum]
    field_simp
    ring
  have hlt_gt : ∑ S ∈ univ.filter (fun S : Finset ι => 2 * ∑ i ∈ S, w i < n), typeITerm w n S
      = ∑ S ∈ univ.filter (fun S : Finset ι => n < 2 * ∑ i ∈ S, w i), typeITerm w n S := by
    refine sum_nbij' (fun S => Sᶜ) (fun S => Sᶜ) ?_ ?_ ?_ ?_ ?_
    · intro S hS
      simp only [mem_filter, mem_univ, true_and] at hS ⊢
      have := hcompl S
      omega
    · intro S hS
      simp only [mem_filter, mem_univ, true_and] at hS ⊢
      have := hcompl Sᶜ
      rw [compl_compl] at this
      omega
    · intro S _; exact compl_compl S
    · intro S _; exact compl_compl S
    · intro S _; exact (hsymm S).symm
  have hsplit : ∑ S : Finset ι, typeITerm w n S
      = ∑ S ∈ univ.filter (fun S : Finset ι => 2 * ∑ i ∈ S, w i < n), typeITerm w n S
        + ∑ S ∈ univ.filter (fun S : Finset ι => n < 2 * ∑ i ∈ S, w i), typeITerm w n S := by
    rw [sum_filter, sum_filter, ← sum_add_distrib]
    apply sum_congr rfl
    intro S _
    rcases lt_trichotomy (2 * ∑ i ∈ S, w i) n with h | h | h
    · simp [h, not_lt_of_gt h]
    · have h0 : typeITerm w n S = 0 := by
        unfold typeITerm
        have h' : ((2 * ∑ i ∈ S, w i : ℕ) : ℚ) = n := by exact_mod_cast h
        push_cast at h'
        have h2 : 2 * (∑ i ∈ S, (w i : ℚ)) / n = 1 := by
          rw [h']; exact div_self hnq
        rw [h2]; simp
      simp [h, h0]
    · simp [h, not_lt_of_gt h]
  rw [hlt_gt] at hsplit
  rw [hlt_gt]
  have := htot
  rw [hsplit] at this
  linarith

end T5
