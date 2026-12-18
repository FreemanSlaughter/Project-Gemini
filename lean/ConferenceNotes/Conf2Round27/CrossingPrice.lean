import Mathlib

/-!
# Substituting the moving crossing bound in the Beta (0,2) sum

The odd balanced sign, integrals and moment evaluation are inputs.
-/

namespace Conf2Round27CrossingPrice

/-- The crossing bound improves the right endpoint of Radau within its enclosure. -/
theorem inside :
    (1831009 : ℚ)/10^9 < 18317086/10^10 ∧
    (18317086 : ℚ)/10^10 < 18317088/10^10 ∧
    (18317088 : ℚ)/10^10 < 1833709/10^9 := by
  norm_num

/-- Keep C3, C6 and all three tail terms fixed and replace C5. -/
theorem assemble :
    (89941 : ℚ)/400000 + 18317088/10^10 + 1/120 + 8041/120000 +
    1/400000 + 4211/600000 = 193154193/625000000 := by
  norm_num

/-- The reciprocal resolves seven decimal places in the model. -/
theorem bracket :
    (32357568 : ℚ)/10^7 < 625000000/193154193 ∧
    (625000000 : ℚ)/193154193 < 32357569/10^7 := by
  norm_num

#print axioms inside
#print axioms assemble
#print axioms bracket
end Conf2Round27CrossingPrice
