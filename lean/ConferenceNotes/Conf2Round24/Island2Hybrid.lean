import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith
import Mathlib.Data.Nat.Choose.Basic

/-!
# Small and large factors at the rough tenth

The finite branches bound the numerator using the visibility constraints.
The numerical endgames use the rational input in r24_hybrid.json. Analytic
enclosures and the visibility of pairs are external to the Lean statements.
-/

namespace Conf2Round24.Hybrid

/-- Three times the aggregate score of the all-small subsets. -/
def small (m : ℕ) : ℤ :=
  7 * (m : ℤ) - 5 * (m.choose 2 : ℤ) + 3 * (m.choose 3 : ℤ)

/-- Lower bound after charging at most m mixed pairs to each visible
large singleton and retaining large-large pairs when forced. -/
def lower (m j : ℕ) : ℤ :=
  small m + min 0 (3 - (m : ℤ)) * j +
    (if 4 ≤ m ∧ 3 ≤ j then 3 * (j.choose 2 : ℤ) else 0)

/-- The finite shape bound uses the odd/even distinction at (4,2). -/
theorem shapes : ∀ m : Fin 10, ∀ j : Fin 6,
    2 ≤ m.val → 3 * m.val + 5 * j.val < 30 →
    3 + 6 * (((m.val + j.val) % 2 : ℕ) : ℤ) ≤ lower m.val j.val := by
  decide +kernel

/-- The count variables are doubled for ties. A visible mixed pair has a
visible large endpoint. Under the forcing condition every LL pair counts. -/
theorem incidence (m j a b z : ℕ) (ha : a ≤ 2*j) (hz : z ≤ m*a)
    (hb : 4 ≤ m ∧ 3 ≤ j → 2 * j.choose 2 ≤ b) :
    2 * lower m j ≤ 2 * small m + 3*(a : ℤ) + 3*(b : ℤ) - z := by
  have hz' : (z : ℤ) ≤ (m : ℤ) * a := by exact_mod_cast hz
  have ha' : (a : ℤ) ≤ 2*(j : ℤ) := by exact_mod_cast ha
  have h : 2 * (min 0 (3 - (m : ℤ)) * j) ≤ 3*(a : ℤ) - z := by
    rcases le_total 0 (3 - (m : ℤ)) with h | h
    · rw [min_eq_left h]
      linarith [mul_nonneg h (Int.natCast_nonneg a)]
    · rw [min_eq_right h]
      linarith [mul_le_mul_of_nonpos_left ha' h]
  unfold lower
  split
  · rename_i hh
    have hb' : 2 * (j.choose 2 : ℤ) ≤ b := by exact_mod_cast hb hh
    linarith
  · linarith [Int.natCast_nonneg b]

/-- With one small part in a list of length at least three, there is at
least one fully visible large part, and at most one mixed edge per endpoint. -/
theorem one_small (a b z : ℕ) (ha : 2 ≤ a) (hz : z ≤ a) :
    18 ≤ 2 * small 1 + 3*(a : ℤ) + 3*(b : ℤ) - z := by
  have hs : small 1 = 7 := by decide
  omega

/-- A larger refund fails for the shape (3,3,3,5,6)/20. -/
theorem red_five : (15 - 9 * (134/100) : ℚ) = 147/50 ∧ (147/50 : ℚ) < 3 := by
  norm_num

/-- Directed rectangle endgame at t = 9/1. -/
theorem nine_margin :
    (204 / 3125 : ℚ) <
    (9 / 1 : ℚ) / 3 * ((202122794410079 / 180000000000000 : ℚ) +
      (28072255434903 / 50000000000000 : ℚ) * (1598632136863 / 2500000000000 : ℚ) -
      (28074944973793 / 50000000000000 : ℚ) * ((776807055325751 / 300000000000000 : ℚ) +
        (8332749517670128630011571007309745836149 / 750000000000000000000000000000000000000000 : ℚ))) := by
  norm_num

/-- Directed rectangle endgame at t = 46/5. -/
theorem nine_two_margin :
    (153 / 12500 : ℚ) <
    (46 / 5 : ℚ) / 3 * ((1033071975435481 / 920000000000000 : ℚ) +
      (28072255434903 / 50000000000000 : ℚ) * (3228664463593 / 4687500000000 : ℚ) -
      (14037133107057 / 25000000000000 : ℚ) * ((800545830045509 / 300000000000000 : ℚ) +
        (78100783627475295158511362788325557630907 / 6000000000000000000000000000000000000000000 : ℚ))) := by
  norm_num

/-- Directed rectangle endgame at t = 231/25. -/
theorem nine_two_four_margin :
    (81 / 50000 : ℚ) <
    (231 / 25 : ℚ) / 3 * ((1037563576221961 / 924000000000000 : ℚ) +
      (28072255434903 / 50000000000000 : ℚ) * (1637560046237 / 2343750000000 : ℚ) -
      (56148295317913 / 100000000000000 : ℚ) * ((134208921685209 / 50000000000000 : ℚ) +
        (26834359732911489296076119389344508821 / 2000000000000000000000000000000000000000 : ℚ))) := by
  norm_num

end Conf2Round24.Hybrid
