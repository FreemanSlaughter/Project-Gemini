import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith

/-!
# A three-length refund in the rough exponent census

The integer sign calculation works for arbitrary counts. The rational margins
below use the directed rectangle bounds in r24_refund.json as input. The
integrals, visibility arguments and arithmetic application are outside this file.
-/

namespace Conf2Round24.Refund

/-- Twenty times the contribution of the small parts, including all their
pairs and triples, with the triple coefficient 3/10. -/
def smallScore (m : ℤ) : ℤ :=
  40*m - 10*m*(m-1) + m*(m-1)*(m-2)

/-- Small parts alone pay at least three as soon as there are two of them. -/
theorem small_floor (m : ℤ) (hm : 2 ≤ m) : 60 ≤ smallScore m := by
  have hid : smallScore m - 60 = (m-2)*(m-5)*(m-6) := by
    unfold smallScore
    ring
  have h : 0 ≤ (m-5)*(m-6) := by
    by_cases hm5 : m ≤ 5
    · exact mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
    · exact mul_nonneg (by omega) (by omega)
  rw [mul_assoc] at hid
  exact sub_nonneg.mp (hid.symm ▸ mul_nonneg (sub_nonneg.mpr hm) h : 0 ≤ smallScore m - 60)

/-- The score is the small-part polynomial plus the singleton and pair counts
on the other parts. Those two counts are doubled to include half ties.
The inputs encode the elementary visibility facts for the other parts.
For a triple without small parts each singleton complements a pair. For
length at least four, at most one singleton is at or above half. -/
theorem census_floor (k m a b : ℕ) (hk : 1 ≤ k)
    (hpair : k = 2 → m = 0 → 2 ≤ a)
    (htriple : k = 3 → m = 0 → 6 ≤ a + b)
    (hlarge : 4 ≤ k → m = 0 → 6 ≤ a)
    (hone : 3 ≤ k → m = 1 → 2 ≤ a) :
    20 + 40 * ((k % 2 : ℕ) : ℤ) ≤
      (if k = 1 then 60 else 0) + smallScore m + 10 * ((a : ℤ) + b) := by
  by_cases hm : 2 ≤ m
  · have h := small_floor m (by omega)
    split <;> omega
  rcases (show m = 0 ∨ m = 1 by omega) with h | h
  · subst m
    have hs : smallScore 0 = 0 := by decide
    rw [Nat.cast_zero, hs]
    have hpaira := fun h => hpair h rfl
    have htriplea := fun h => htriple h rfl
    have hlargea := fun h => hlarge h rfl
    split <;> omega
  · subst m
    have hs : smallScore 1 = 40 := by decide
    rw [Nat.cast_one, hs]
    have honea := fun h => hone h rfl
    split <;> omega

/-- Seven equal parts defeat a triple charge of 7/25. -/
theorem seven_control : (14 - 21 + 35 * (7/25) : ℚ) < 3 := by norm_num

/-- A one-sided upper error on charges and shortfall in total plus twice
odd mass can be paid from the same surplus. -/
theorem prime_budget (P M O W D C e : ℚ)
    (hscore : M + 2*O - W ≤ 3*P) (hmass : D - e ≤ M + 2*O)
    (hcharge : W ≤ C) : (D - C - e) / 3 ≤ P := by
  linarith

/-- Directed rectangle endgame at t = 9/1. -/
theorem nine_margin :
    (3679 / 100000 : ℚ) <
    (9 / 1 : ℚ) / 3 * ((202122794410079 / 180000000000000 : ℚ) +
      (28072255434903 / 50000000000000 : ℚ) * (4795896410589 / 10000000000000 : ℚ) -
      (28074944973793 / 50000000000000 : ℚ) * ((245419996315551 / 100000000000000 : ℚ) +
        (8332749517670128630011571007309745836149 / 2500000000000000000000000000000000000000000 : ℚ))) := by
  norm_num

/-- Directed rectangle endgame at t = 91/10. -/
theorem decimal_margin :
    (687 / 100000 : ℚ) <
    (91 / 10 : ℚ) / 3 * ((1021842973610657 / 910000000000000 : ℚ) +
      (28072255434903 / 50000000000000 : ℚ) * (3112824030537 / 6250000000000 : ℚ) -
      (3509323725019 / 6250000000000 : ℚ) * ((249022126926741 / 100000000000000 : ℚ) +
        (72261924732803014703565147007496609039029 / 20000000000000000000000000000000000000000000 : ℚ))) := by
  norm_num

end Conf2Round24.Refund
