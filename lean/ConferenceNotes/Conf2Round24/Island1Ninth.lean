import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-!
# The middle ninth

The factor coordinates below sum to nine. We prove finite shape gates and
the final rational addition, without the distribution and volume estimates.
-/

namespace Conf2Round24Ninth

/-- A factor at most one cannot move a divisor from below four to above five. -/
theorem small_step {u x : ℝ} (hu : u < 4) (hx : x ≤ 1) : u+x < 5 := by linarith

/-- A split-free quintuple with two high pairs has all four pairs at its
largest vertex high. The other pairs are low. -/
theorem high_star {a b c d e : ℝ} (ha : 1 < a) (hab : a ≤ b)
    (hcd : c ≤ d) (hs : a+b+c+d+e = 9) (hh : 5 < e+c)
    (hgap : a+e < 4 ∨ 5 < a+e) : 5 < a+e ∧ c+d < 4 := by
  rcases hgap with h | h <;> constructor <;> linarith

/-- The unique high pair regime is distinct from the high star. -/
theorem isolated_pair {c d e : ℝ} (hc : e+c < 4) (hd : 5 < e+d) :
    c+1 < d := by linarith

/-- Complementation turns each high pair into one additional negative triple. -/
theorem odd_price (b : ℤ) : 1 - 5 + (10 - b) - b = 6 - 2*b := by linarith

/-- Keeping only the all-low price fails for one separated high pair. -/
theorem red_pair : (6 : ℤ) - 2 * 1 ≠ 6 := by norm_num

/-- The five rational costs leave more than nine twenty-fifths. -/
theorem price :
    (422205439 : ℚ)/739939200 + 72514270133/1446700500000 +
    351300863/32256000000 + 2099879/1900800000 +
    24330089831553824939/243418726412935299072000000 < 16/25 := by norm_num

/-- Allow a non-strict upper bound on the normalized signed term. -/
theorem paid {B loss : ℝ} (h : B ≤ 9/25) (hl : loss < 16/25) :
    0 < 1 - B - loss := by linarith

end Conf2Round24Ninth
