import Mathlib

open Finset

namespace T2

variable {ι : Type*} [DecidableEq ι] [Fintype ι]

theorem sum_contains (i : ι) :
    ∑ S : Finset ι, (if i ∈ S then (-1 : ℚ) ^ S.card else 0)
      = if (univ.erase i) = ∅ then -1 else 0 := by
  have hu : (univ : Finset ι) = insert i (univ.erase i) := by simp
  have : ∑ S : Finset ι, (if i ∈ S then (-1 : ℚ) ^ S.card else 0)
      = ∑ S ∈ (univ : Finset ι).powerset, (if i ∈ S then (-1 : ℚ) ^ S.card else 0) := by
    rw [powerset_univ]
  rw [this, hu, sum_powerset_insert (by simp)]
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
  rw [h1, h2, sum_powerset_neg_one_pow_card]
  split_ifs <;> simp

end T2
