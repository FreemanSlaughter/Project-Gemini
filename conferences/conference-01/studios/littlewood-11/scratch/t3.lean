import Mathlib

open Finset

namespace T3

variable {F : Type*} [Field F] [Fintype F] [DecidableEq F]

/-- the residue field points other than `0` and `-1` -/
def S (F : Type*) [Field F] [Fintype F] [DecidableEq F] : Finset F :=
  (univ.erase (0 : F)).erase (-1)

theorem mem_S {x : F} : x ∈ S F ↔ x ≠ 0 ∧ x ≠ -1 := by
  simp [S, and_comm]

theorem sum_univ_split (f : F → ℤ) :
    ∑ x, f x = ∑ x ∈ S F, f x + f 0 + f (-1) := by
  have h0 : (-1 : F) ∈ univ.erase (0 : F) := by simp
  have h1 : (0 : F) ∈ (univ : Finset F) := by simp
  rw [← sum_erase_add _ f h1, ← sum_erase_add _ f h0, S]
  ring

theorem two_window (x y : F) (hy : y ≠ 0) :
    quadraticChar F x * quadraticChar F y = quadraticChar F (x / y) := by
  have h : x * y = (x / y) * y ^ 2 := by field_simp
  rw [← map_mul, h, map_mul, quadraticChar_sq_one' hy, mul_one]

theorem card_S : (S F).card = Fintype.card F - 2 := by
  have h0 : (-1 : F) ∈ univ.erase (0 : F) := by simp
  rw [S, card_erase_of_mem h0, card_erase_of_mem (by simp)]
  simp [card_univ]
  omega

variable (hF : ringChar F ≠ 2)
include hF

theorem sum_chi_S :
    ∑ x ∈ S F, quadraticChar F x = - quadraticChar F (-1) := by
  have := sum_univ_split (F := F) (fun x => quadraticChar F x)
  rw [quadraticChar_sum_zero hF, quadraticChar_zero] at this
  linarith

theorem sum_chi_shift_S :
    ∑ x ∈ S F, quadraticChar F (x + 1) = -1 := by
  have h := sum_univ_split (F := F) (fun x => quadraticChar F (x + 1))
  have h2 : ∑ x : F, quadraticChar F (x + 1) = 0 := by
    rw [← quadraticChar_sum_zero hF]
    exact Fintype.sum_equiv (Equiv.addRight 1) _ _ (fun x => rfl)
  simp only [zero_add, neg_add_cancel, map_one, quadraticChar_zero] at h
  rw [h2] at h
  linarith

theorem sum_chi_mul_S :
    ∑ x ∈ S F, quadraticChar F x * quadraticChar F (x + 1) = -1 := by
  have hne : ∀ x : F, x ∈ S F → x + 1 ≠ 0 := by
    intro x hx h
    exact (mem_S.mp hx).2 (eq_neg_of_add_eq_zero_left h)
  have step : ∑ x ∈ S F, quadraticChar F x * quadraticChar F (x + 1)
      = ∑ x ∈ S F, quadraticChar F (x / (x + 1)) := by
    apply sum_congr rfl
    intro x hx
    exact two_window x (x + 1) (hne x hx)
  rw [step]
  let T : Finset F := (univ.erase (0 : F)).erase 1
  have hT : ∑ y ∈ T, quadraticChar F y = -1 := by
    have h1 : (1 : F) ∈ univ.erase (0 : F) := by simp
    have h0 : (0 : F) ∈ (univ : Finset F) := by simp
    have := quadraticChar_sum_zero hF (F := F)
    rw [← sum_erase_add _ _ h0, ← sum_erase_add _ _ h1] at this
    simp only [quadraticChar_zero, map_one] at this
    simpa [T] using (by linarith : ∑ y ∈ T, quadraticChar F y = -1)
  rw [← hT]
  refine sum_nbij' (fun x => x / (x + 1)) (fun y => y / (1 - y)) ?_ ?_ ?_ ?_ ?_
  · intro x hx
    have hx' := mem_S.mp hx
    have := hne x hx
    simp only [T, mem_erase, mem_univ, and_true]
    refine ⟨?_, div_ne_zero hx'.1 this⟩
    intro h
    rw [div_eq_one_iff_eq this] at h
    simp at h
  · intro y hy
    simp only [T, mem_erase, mem_univ, and_true] at hy
    have h1 : 1 - y ≠ 0 := sub_ne_zero.mpr (Ne.symm hy.1)
    rw [mem_S]
    refine ⟨div_ne_zero hy.2 h1, ?_⟩
    intro h
    rw [div_eq_iff h1] at h
    exact one_ne_zero (show (1 : F) = 0 by linear_combination h)
  · intro x hx
    have := hne x hx
    have h1 : 1 - x / (x + 1) = 1 / (x + 1) := by field_simp; ring
    rw [h1]
    field_simp
  · intro y hy
    simp only [T, mem_erase, mem_univ, and_true] at hy
    have h1 : 1 - y ≠ 0 := sub_ne_zero.mpr (Ne.symm hy.1)
    have : y / (1 - y) + 1 = 1 / (1 - y) := by field_simp; ring
    rw [this]
    field_simp
  · intro x hx
    rfl

end T3
