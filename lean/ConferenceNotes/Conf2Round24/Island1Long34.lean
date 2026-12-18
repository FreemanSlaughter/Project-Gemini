import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-!
# From span 156 to 154

These are pointwise and arithmetic gates only. The numerical inputs from
Liu v6, the sieve, and the exhaustive tuple search are separate.
-/

namespace Conf2Round24Long34

/-- With no short pair, only a simultaneous hit at both endpoints can pay. -/
theorem endpoint {r H D E : ℝ} (hD : 0 ≤ D) (hH : H ≤ D) (hr : 0 ≤ r)
    (hE : 0 ≤ E) (h : r ≤ 1 ∨ (r = 2 ∧ E = 1)) :
    r * H - D ≤ E * max (2 * H - D) 0 := by
  rcases h with h | ⟨h,h'⟩
  · have h₁ := mul_le_mul_of_nonneg_left hH hr
    have h₂ := mul_le_mul_of_nonneg_right h hD
    have h₃ := mul_nonneg hE (le_max_right (2 * H - D) 0)
    linarith
  · rw [h,h',one_mul]
    exact le_max_left _ _

/-- Rational subtraction of the five entries in section 16 of Liu v6. -/
theorem reported_margin :
    ((955507995706169844 : ℚ) - 19679649802718 - 135521313791279 -
     954978513403983774 - 302887000899400) / 10^18 =
    71394337692673 / 10^18 := by norm_num

/-- For widths at least 198, 18 endpoint edges and 10 interior edges suffice. -/
theorem tail {c inside : ℕ} (hc : c ≤ 15) (hi : 10 ≤ inside) :
    28 ≤ 33 - c + inside := by omega

/-- Equal single-hit marginals are compatible with a lone long pair.
Here u is the common marginal and e is surplus relative to total mass one. -/
theorem singleton_model {e u : ℝ} (hu : 34*u = 1+e) (hb : 33*e ≤ 1) :
    0 ≤ u-e ∧ 32*u + 2*(u-e) + e = 1 ∧ 32*u + 2*(u-e) + 2*e = 1+e := by
  constructor
  · linarith
  · constructor <;> linarith

end Conf2Round24Long34
