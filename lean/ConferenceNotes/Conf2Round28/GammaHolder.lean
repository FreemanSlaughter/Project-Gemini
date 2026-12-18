import Mathlib

/-!
# Positive exponential products for the fixed-sign gamma filter

Scalar estimates in cb28_holder.md. The projection, transform bounds
and Holder integral inequality are external to the module.
-/
namespace Conf2Round28.GammaHolder

/-- Dotting a positive row with a mass bound controls every individual entry. -/
theorem entry (u v h : ℝ) (hu : 0 < u) (hh : h/u ≤ v) :
    h ≤ v*u := (div_le_iff₀ hu).mp hh

/-- Marking one coordinate cancels the adjacent factorial. -/
theorem mark (k : ℕ) :
    ((k+1 : ℕ) : ℚ) / (Nat.factorial (k+1) : ℚ) =
      1 / (Nat.factorial k : ℚ) := by
  rw [Nat.factorial_succ, Nat.cast_mul]
  have h : (0 : ℚ) < Nat.factorial k := by positivity
  field_simp

/-- For small coordinates the eighth power pays for seven denominators. -/
theorem small (f g y : ℝ) (hf : 0 ≤ f) (h : f ≤ y) (hg : 0 < g) (u : y ≤ 2*g) :
    f^8 / g^7 ≤ 128*y := by
  have hy := hf.trans h
  rw [div_le_iff₀ (by positivity : 0 < g^7)]
  calc
    _ = f * f^7 := by ring
    _ ≤ y * (2*g)^7 := by gcongr; linarith
    _ = _ := by ring

/-- Upper estimate for the marked position in the transition range. -/
theorem middle (f g : ℝ) (hf : 0 ≤ f) (h : f ≤ 2) (hg : 1/2 ≤ g) :
    f^8 / g^7 ≤ 32768 := by
  have hp : 0 < g := by linarith
  calc
    _ ≤ (2:ℝ)^8 / ((1:ℝ)/2)^7 := by gcongr
    _ = _ := by norm_num

/-- Center saving, using a rational upper bound on sqrt two. -/
theorem center (s : ℝ) (hs : 0 ≤ s) (he : s^2 = 2) :
    1/287 < 12*(40/41)*(3/2-s)-1 := by
  have hu : s < (99 : ℝ)/70 := by
    by_contra! h
    nlinarith
  linarith

/-- Positive savings on the geometric sum, Holder blocks and direct remainder. -/
theorem rates :
    (23/48 - (7/8)*(1/4) : ℚ) = 25/96 ∧
    (12*(23/48)/41 - 1/8 : ℚ) = 5/328 ∧
    (12*(23/48)/41 + 2*(23/48) - 1 : ℚ) = 97/984 ∧
    (12*(23/48)/41 - 1/7 : ℚ) < 0 := by norm_num

/-- Two real quantities charged by a gap of two and an error of one eighth. -/
theorem prime (s D P : ℝ) (hs : 0 ≤ s) (hu : s ≤ 3/2) (hD : D ≤ 2)
    (h : -1/8 ≤ P-1 + s*D/4) : 1/8 ≤ P := by
  nlinarith [mul_le_mul_of_nonneg_left hD hs]

#print axioms entry
#print axioms mark
#print axioms small
#print axioms middle
#print axioms center
#print axioms rates
#print axioms prime
end Conf2Round28.GammaHolder
