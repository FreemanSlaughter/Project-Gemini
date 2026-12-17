import Mathlib

open Finset Polynomial

namespace T4

/-! derivative facts -/

theorem derivative_cube_eq_zero {R : Type*} [CommRing R] [CharP R 3] (G : R[X]) :
    derivative (G ^ 3) = 0 := by
  rw [derivative_pow]
  have h : (3 : R) = 0 := by exact_mod_cast CharP.cast_eq_zero R 3
  simp [h]

theorem slice_derivative {R : Type*} [CommRing R] [CharP R 3] (F0 G : R[X]) :
    derivative (F0 + G ^ 3) = derivative F0 := by
  rw [derivative_add, derivative_cube_eq_zero, add_zero]

theorem slice_shift (F0 G : (ZMod 3)[X]) :
    (F0 + G ^ 3) + 1 = F0 + (G + 1) ^ 3 := by
  have h : (G + 1) ^ 3 = G ^ 3 + 1 ^ 3 := add_pow_char (R := (ZMod 3)[X]) (p := 3) (x := G) (y := 1)
  rw [h]; ring

theorem frobenius_family_derivative (H : (ZMod 3)[X]) (a b : ZMod 3) :
    derivative (H.comp (X ^ 3) + C a * X + C b) = C a := by
  have h : derivative (X ^ 3 : (ZMod 3)[X]) = 0 := by
    simpa using derivative_cube_eq_zero (X : (ZMod 3)[X])
  simp [derivative_comp, h]

/-! Moebius-based counts -/

def biasSum (n : ℕ) : ℤ :=
  ∑ e ∈ n.divisors.filter (fun e => 2 ∣ e),
    (ArithmeticFunction.moebius e : ℤ) * ((3 : ℤ) ^ (n / e) - 1)

def primeCountSum (n : ℕ) : ℤ :=
  ∑ e ∈ n.divisors, (ArithmeticFunction.moebius e : ℤ) * (3 : ℤ) ^ (n / e)

example : biasSum 6 = -24 := by decide +kernel
example : primeCountSum 6 = 6 * 116 := by decide +kernel

end T4
