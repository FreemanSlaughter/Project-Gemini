import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-!
# The middle fifth and the exceptional three-prime term

These are the real exponent inequalities and the final price, independent of
the analytic estimates for the wheel and the shifted primes.
-/

namespace Conf2Round24Fifths

/-- A small factor cannot take a prefix across the whole middle interval. -/
theorem prefix_step {m p : ℝ} (h : m < 2/5) (hp : p ≤ 1/5) (hc : 2/5 ≤ m+p) :
    2/5 ≤ m+p ∧ m+p ≤ 3/5 := by
  constructor <;> linarith

/-- With four large factors either chosen pair is in the middle interval. -/
theorem four {a b c d s : ℝ} (ha : 1/5 < a) (hb : 1/5 < b) (hc : 1/5 < c)
    (hd : 1/5 < d) (hs : 0 ≤ s) (ht : a+b+c+d+s=1) :
    2/5 < a+b ∧ a+b < 3/5 := by
  constructor <;> linarith

/-- If the largest factor plus all small ones fall short, two large ones cannot suffice. -/
theorem missed {a b s : ℝ} (h : a+s < 2/5) (hb : b ≤ a) (hs : 0 ≤ s) :
    a+b+s < 1 := by linarith

/-- In a missed triple a divisor passes exactly when it uses at most one large factor.
Here t is the small part of the divisor and u is its large part. -/
theorem divisor_gate {a s t u : ℝ} (h : a+s < 2/5) (ht : 0 ≤ t) (hts : t ≤ s)
    (hu : u ≤ a ∨ 2/5 < u) :
    (u+t ≤ 2/5 ↔ u ≤ a) := by
  rcases hu with h₁ | h₂ <;> constructor <;> intro <;> linarith

/-- Lower product bound on the triangular domain of missed triples. -/
theorem triangle {a b c : ℝ} (ha : a ≤ 2/5) (hb : b ≤ 2/5) (hc : c ≤ 2/5)
    (ht : a+b+c=1) : 4/125 ≤ a*b*c := by
  have h1 := mul_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr hb)
  have h2 := mul_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr hc)
  have h3 := mul_nonneg (show 0 ≤ a by linarith)
    (mul_nonneg (sub_nonneg.mpr hb) (sub_nonneg.mpr hc))
  linarith only [h1,h2,h3,ht]

/-- Two units of loss per unordered triple on a triangle of area 1/50. -/
theorem price : (1 : ℚ) - 2 * (1/50) / (6 * (4/125)) = 19/24 := by norm_num

/-- Strict surplus after pricing the missed triples in units of the twin main term. -/
theorem surplus {B loss : ℝ} (h : B < 19/24) (hl : loss ≤ 5/24) :
    0 < 1 - B - loss := by linarith

end Conf2Round24Fifths
