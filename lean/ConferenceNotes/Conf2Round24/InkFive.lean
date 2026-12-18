import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-!
# Five-factor cutoff obstruction

These scalar checks use the 627 weights in Round 24, Island 2, note 018.
-/

namespace Conf2Round24.InkFive

/-- Above a sixth through a fifth, three small and two large factors fit
strictly between a sixth and a quarter. -/
theorem five_shape (t : ℝ) (ht : 1/6 < t) (hu : t ≤ 1/5) :
    ∃ x y : ℝ, 1/6 < x ∧ x < t ∧ t < y ∧ y < 1/4 ∧ 3*x + 2*y = 1 := by
  refine ⟨(t+1/6)/2, (1-3*((t+1/6)/2))/2, ?_⟩
  constructor
  · linarith
  constructor
  · linarith
  constructor
  · linarith
  constructor
  · linarith
  · ring

/-- Every vertex occurs in four visible pairs. The argument is the sum
of small-label probabilities. -/
def score (m : ℝ) : ℝ :=
  752 - 125*16 - 84*5 - 288*m - 84*10 + 288*4*m

/-- The five-part inequality requires a budget on the sum of probabilities. -/
theorem soft_gate (m : ℝ) : score m ≤ 0 ↔ m ≤ 209/72 := by
  unfold score
  constructor <;> intro h <;> linarith

/-- Repeated small labels give a pointwise upper bound. -/
theorem three_gate (p q : ℝ) (hq : 0 ≤ q) (h : score (3*p + 2*q) ≤ 0) :
    p ≤ 209/216 := by
  linarith [(soft_gate _).mp h]

/-- Original all-large score and the two violating hard scores. -/
theorem red_scores : score 0 = -2508 ∧ score 3 = 84 ∧ score 5 = 1812 := by
  norm_num [score]

#print axioms five_shape
#print axioms soft_gate
#print axioms three_gate
#print axioms red_scores

end Conf2Round24.InkFive
