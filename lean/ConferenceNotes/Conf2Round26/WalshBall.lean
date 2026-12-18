import Mathlib

/-!
# Binomial padding on a Walsh ball

These are the discrete endpoint inequality and the scalar gates in r26_ball.md.
The character expansion, limiting binomial estimate and sieve transfer remain
separate mathematical inputs.
-/

namespace Conf2Round26WalshBall

/-- A weighted average with a known first moment controls the value at
zero even if the other values have a linearly growing negative error. -/
theorem endpoint_with_error (s : Finset ℕ) (p f : ℕ → ℝ) (a b : ℝ)
    (h0 : 0 ∈ s) (hp : ∀ i ∈ s, 0 ≤ p i)
    (h : ∀ i ∈ s, 0 ≤ f i + a * i)
    (havg : ∑ i ∈ s, p i * f i = b) :
    p 0 * f 0 ≤ b + a * ∑ i ∈ s, p i * i := by
  have ht : p 0 * (f 0 + a * (0 : ℕ)) ≤ ∑ i ∈ s, p i * (f i + a * i) :=
    Finset.single_le_sum (f := fun i : ℕ => p i * (f i + a * i))
      (fun i hi => mul_nonneg (hp i hi) (h i hi)) h0
  calc
    p 0 * f 0 ≤ ∑ i ∈ s, p i * (f i + a * i) := by simpa using ht
    _ = b + a * ∑ i ∈ s, p i * i := by
      simp only [mul_add, Finset.sum_add_distrib, havg, Finset.mul_sum]
      congr 1
      exact Finset.sum_congr rfl fun i _ => by ring

/-- The square of the normalized even central probability times
the index plus one third decreases in the index. -/
theorem peak_step (l b c : ℝ) (hl : 0 ≤ l)
    (heq : c * (2 * l + 2) = b * (2 * l + 1)) :
    (l + 1 + 1 / 3) * c ^ 2 ≤ (l + 1 / 3) * b ^ 2 := by
  apply le_of_mul_le_mul_right _ (show 0 < (2 * l + 2) ^ 2 by positivity)
  have hsq := congrArg (fun x : ℝ => x ^ 2) heq
  nlinarith [mul_nonneg hl (sq_nonneg b),
    congrArg (fun x : ℝ => (l + 1 + 1 / 3) * x) hsq]

/-- Squared integrated Taylor upper estimate for the binomial central mass. -/
def central (a : ℚ) : ℚ :=
  16 / 25 * a * (1 - a / 6 + a ^ 2 / 40 - a ^ 3 / 336 + a ^ 4 / 3456) ^ 2

/-- The base case and two binomial bounds. The control weakens 1/33 to 1/32. -/
theorem central_gates :
    (16 + 1 / 3 : ℚ) * (601080390 / 4 ^ 16) ^ 2 < 8 / 25 ∧
    central (10 / 11) < (1323 / 2000) ^ 2 ∧
    central (20 / 11) < (17 / 20) ^ 2 ∧
    central (30 / 32) > (1323 / 2000) ^ 2 := by
  norm_num [central]

/-- The endpoint cap, longer-direction estimate and sampling exponent. -/
theorem padding_gates :
    (1 - 1323 / 2000 : ℚ) * (591 / 100) > 2 ∧
    (1 - 17 / 20 : ℚ) * 14 > 2 ∧
    (86 / 100 : ℚ) ^ 4 < 6 ^ 4 / 1920 * (10 / 11) ^ 2 ∧
    (4955252 / 10 ^ 6 : ℚ) > 4919 / 1000 := by
  norm_num

/-- The exact remaining gap at the free-density cap 5.91. -/
theorem free_margin :
    (14 / 100 : ℚ) - 40020915 / 10 ^ 9 - 99053773573 / 10 ^ 12 -
      (491 / 100) * (188104964 / 10 ^ 12) = 171605376 / 10 ^ 14 := by
  norm_num

#print axioms endpoint_with_error
#print axioms peak_step
#print axioms central_gates
#print axioms padding_gates
#print axioms free_margin

end Conf2Round26WalshBall
