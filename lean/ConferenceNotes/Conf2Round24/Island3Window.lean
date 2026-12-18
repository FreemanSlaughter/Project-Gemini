import Mathlib

/-!
# The contribution of an initial pair window

The Gram hypothesis encodes the residual factorial moment identity.
This file proves the finite Bessel step and the aggregate window inequality.
-/

namespace Conf2Round24.PairWindow

open Finset

/-- At an atom where all orthonormal functions equal one, the mass times
the number of functions is at most one. -/
theorem atom_bound {α : Type*} [Fintype α] (p : α → ℝ) (hp : ∀ a, 0 ≤ p a)
    (x : α) (m : ℕ) (hm : 0 < m) (g : Fin m → α → ℝ)
    (hx : ∀ i, g i x = 1)
    (hGram : ∀ i j, ∑ a, p a * (g i a * g j a) = if i = j then 1 else 0) :
    p x * m ≤ 1 := by
  have he : ∑ a, p a * ((∑ i, g i a) * (∑ i, g i a)) = (m : ℝ) := by
    calc
      _ = ∑ a, ∑ i, ∑ j, p a * (g i a * g j a) := by
        simp only [Finset.sum_mul, Finset.mul_sum]
        exact Finset.sum_congr rfl fun _ _ => Finset.sum_comm
      _ = ∑ i, ∑ j, ∑ a, p a * (g i a * g j a) := by
        rw [Finset.sum_comm]
        exact Finset.sum_congr rfl fun _ _ => Finset.sum_comm
      _ = _ := by simp [hGram]
  have hs := Finset.single_le_sum (s := Finset.univ)
    (f := fun a => p a * ((∑ i, g i a) * (∑ i, g i a)))
    (fun a _ => mul_nonneg (hp a) (mul_self_nonneg _)) (Finset.mem_univ x)
  rw [he] at hs
  simp only [hx, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul,
    mul_one] at hs
  apply le_of_mul_le_mul_right _ (show 0 < (m : ℝ) by positivity)
  rw [mul_assoc, one_mul]
  exact hs

/-- An initial width d below h contributes at most 2d/(h-d) to the price
times log two, conditional on the individual atom bounds. -/
theorem width_bound (d h : ℕ) (_hd : d < h) (p : ℕ → ℝ)
    (hp : ∀ i < d, 0 ≤ p i)
    (hlocal : ∀ i < d, p i * (↑((h - 1 - (i+1))/2 + 1 : ℕ) : ℝ) ≤ 1) :
    (∑ i ∈ range d, p i) * ((h : ℝ) - d) ≤ 2 * d := by
  rw [Finset.sum_mul]
  calc
    _ ≤ ∑ _i ∈ range d, (2 : ℝ) := by
      apply Finset.sum_le_sum
      intro i hi
      have hlt := Finset.mem_range.mp hi
      have hnat : h ≤ d + 2 * ((h - 1 - (i+1))/2 + 1) := by omega
      have hr : (h : ℝ) ≤ d + 2 * (↑((h - 1 - (i+1))/2 + 1 : ℕ) : ℝ) := by
        exact_mod_cast hnat
      linarith [mul_le_mul_of_nonneg_left hr (hp i hlt), hlocal i hlt]
    _ = _ := by simp [mul_comm]

end Conf2Round24.PairWindow

