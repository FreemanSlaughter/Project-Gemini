import Mathlib.NumberTheory.ArithmeticFunction.VonMangoldt
import Mathlib.Tactic.Ring

/-!
# A signed bilinear remainder for shifted tests

This is the finite Dirichlet convolution identity only. Bounds for its pairing with
the shifted primes require additional distribution estimates.
-/

namespace Conf2Round24Vaughan

open ArithmeticFunction
open scoped ArithmeticFunction ArithmeticFunction.zeta ArithmeticFunction.Moebius

noncomputable section

/-- Cut an arithmetic function off above u. -/
def low (u : ℕ) (f : ArithmeticFunction ℝ) : ArithmeticFunction ℝ :=
  ⟨fun n => if n ≤ u then f n else 0, by simp⟩

/-- The first bilinear factor is a truncated divisor sum with the unit removed. -/
def leftFactor (u : ℕ) : ArithmeticFunction ℝ :=
  low u μ * ζ - 1

/-- The second bilinear factor consists of the large prime powers. -/
def rightFactor (v : ℕ) : ArithmeticFunction ℝ :=
  Λ - low v Λ

/-- Every divisor lies below the cutoff on these inputs, giving exact cancellation. -/
theorem left_vanishes {u n : ℕ} (hn : n ≤ u) : leftFactor u n = 0 := by
  have h : (low u μ * ζ : ArithmeticFunction ℝ) n = (μ * ζ : ArithmeticFunction ℝ) n := by
    rw [coe_mul_zeta_apply, coe_mul_zeta_apply]
    apply Finset.sum_congr rfl
    intro d hd
    exact ite_eq_left (le_trans (Nat.le_of_dvd (Nat.pos_of_ne_zero (Nat.mem_divisors.mp hd).2)
      (Nat.mem_divisors.mp hd).1) hn)
  rw [coe_moebius_mul_coe_zeta] at h
  change (low u μ * ζ : ArithmeticFunction ℝ) n - (1 : ArithmeticFunction ℝ) n = 0
  exact sub_eq_zero.mpr h

/-- Every small input is removed from the prime-power factor. -/
theorem right_vanishes {v n : ℕ} (hn : n ≤ v) : rightFactor v n = 0 := by
  change Λ n - (if n ≤ v then Λ n else 0) = 0
  simp [hn]

/-- Vaughan's identity with the bilinear term subtracted. -/
theorem vaughan_split (u v : ℕ) :
    Λ = low u μ * ArithmeticFunction.log - (low u μ * low v Λ) * ζ +
      low v Λ - leftFactor u * rightFactor v := by
  unfold leftFactor rightFactor
  rw [← vonMangoldt_mul_zeta]
  ring

end

end Conf2Round24Vaughan
