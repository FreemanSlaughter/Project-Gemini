import Mathlib

/-!
# Scalar contracts for linear bandwidth on a finite rough sector

The Fourier construction and the use of the half-level census are in r28_linear.md.
-/

namespace Conf2Round28.LinearTent

/-- The difference of the first two correlations of the triangular sequence is n. -/
theorem correlations (n : ℝ) :
    (2*n^3+n)/3 - ((2*n)*(2*n-1)*(2*n-2) - 4*n*(n-1)*(n-2))/6 = n := by
  ring

/-- Moment control after clearing the positive normalizer. -/
theorem variance (n : ℝ) (hn : 0 < n) :
    n / ((2*n^3+n)/3) ≤ 3/(2*n^2) := by
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  nlinarith

/-- Correct the values at the midpoint and endpoint using signed coefficients. -/
theorem repair (a b r : ℝ) (hr : r*r = 2) (hr₁ : 1 ≤ r) (hb : |a| ≤ b) :
    let p := (r*b-a)/2
    let q := (-r*b-a)/2
    0 ≤ p ∧ q ≤ 0 ∧ a+p+q = 0 ∧ (p-q)*r/2 = b ∧ p-q = r*b := by
  dsimp
  have h := abs_le.mp hb
  have h₁ : b ≤ r*b := by nlinarith
  refine ⟨by linarith, by linarith, by ring, ?_, by ring⟩
  linear_combination b / 2 * hr

/-- The two signs have equal total magnitude, fixed by the endpoint value. -/
theorem sign_mass (p q r : ℝ) (hr : r*r = 2) (hs : p-q = 0)
    (hv : (p+q)*r/2 = 1) : p = r/2 ∧ q = r/2 := by
  have h : p+q = r := by
    linear_combination r*hv - (p+q)/2 * hr
  constructor <;> linarith

/-- Transfer the integrated test using the worst difference of mode errors. -/
theorem gap_two (p z r : ℝ) (hr : r*r = 2) (hz : z ≤ r)
    (h : |p - (1-z/2)| ≤ 42/12^2) : 0 < p := by
  have hu := (abs_le.mp h).1
  have hcast : r < 17/12 := by nlinarith [sq_nonneg (r - 17/12)]
  linarith

/-- Positive margin at twelve and failure of this bound at eleven. -/
theorem price :
    48 * 3 / (2 * 4 * 2 : ℚ) = 9 ∧ (9 + 6 * 2 : ℚ) = 21 ∧
    (1 - 42 / 12^2 : ℚ) = 17/24 ∧ ((17/24)^2 - 1/2 : ℚ) = 1/576 ∧
    ((1 - 42/11^2)^2 - 1/2 : ℚ) < 0 := by
  decide +kernel

end Conf2Round28.LinearTent
