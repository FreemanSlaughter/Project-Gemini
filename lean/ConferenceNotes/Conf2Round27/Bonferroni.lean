import Mathlib

/-!
# A scalar deficit for cell ten

The four-subset laws with the sixth position and their common low moments
are assumptions. These lemmas certify the algebra after averaging.
-/

namespace Coffee27.Bonferroni

/-- The pair moments disappear after adding twice the deficit statistic. -/
theorem cancellation (A B D b s : ℝ) :
    1 + 2*A + 4*B - 8*D - 2*b - 4*s + 2*(A - 2*B + 3*D) =
      1 + 4*A - 5*(2*D/5) - 2*b - 4*s := by ring

/-- The ten possible counts give the common supporting line. -/
theorem rows (L i : ℕ) (hl : L ≤ 4) (hi : i ≤ 1) :
    (1 : ℤ) - 5 * (L.choose 3 : ℤ) + (5*(L : ℤ)-2)*(i : ℤ) ≤ 9 := by
  interval_cases L <;> interval_cases i <;> decide

/-- A joint five-sign law gives a nonnegative statistic pointwise. -/
theorem count (j : ℕ) (hj : j ≤ 5) :
    (0 : ℤ) ≤ (j : ℤ) - 2*(j.choose 2 : ℤ) + 3*(j.choose 3 : ℤ) := by
  interval_cases j <;> decide

/-- A deficit of eta costs at most twice eta. -/
theorem gate (P H η : ℝ) (h : P + 2*H ≤ 9) (he : -η ≤ H) :
    P ≤ 9 + 2*η := by linarith

/-- Convex interpolation of the two endpoint scores attains the line. -/
theorem sharp (η : ℝ) :
    (1-6*η/5)*9 + (6*η/5)*(32/3) = 9+2*η ∧
    (6*η/5)*(-5/6) = -η := by constructor <;> ring

/-- Uniform triples on each four give positive H and negative putative variance. -/
theorem obstruction :
    (15/4 : ℚ) - 2*5 + 3*(5/2) = 5/4 ∧
    (15/4 : ℚ) + 2*5 - (15/4)^2 = -5/16 := by norm_num

/-- With separate four-sign laws it suffices to hit every count at least two. -/
theorem hit (L : ℕ) (hl : L ≤ 4) :
    (1 : ℤ) + 5*(L : ℤ) - 5*(L.choose 3 : ℤ) - (if 2 ≤ L then 2 else 0) ≤ 9 := by
  interval_cases L <;> decide

#print axioms hit
#print axioms cancellation
#print axioms rows
#print axioms count
#print axioms gate
#print axioms sharp
#print axioms obstruction

end Coffee27.Bonferroni
