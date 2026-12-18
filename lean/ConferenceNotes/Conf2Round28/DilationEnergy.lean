import Mathlib

/-!
# Scalar gates for the two full-simplex tests
See r28_tight.md for the integer enclosures and r28_energy.md for the
analytic assumptions. These lemmas do not formalize the integrations.
-/
namespace Conf2Round28.DilationEnergy

/-- Tail assembly with separate cutoffs at 180 and 244 harmonics. -/
theorem tail :
    (350748986 + 218901225 + 145853747 + 35389779 : ℚ) / 100000000 =
      750893737/100000000 := by norm_num

/-- Convert absolute and signed costs into the positive cost. -/
theorem charge :
    (687074156/100000000 + 2078156/1000000 +
      (750893737/100000000 + 674578/1000000)/2 : ℚ) = 2608131049/200000000 := by
  norm_num

/-- The ratio passes the announced target and misses the negative control. -/
theorem ratio :
    (13884009/500000 : ℚ)/(2608131049/200000000) = 5553603600/2608131049 ∧
    (21293422/10000000 : ℚ) < 5553603600/2608131049 ∧
    (5553603600/2608131049 : ℚ) < 212935/100000 := by norm_num

/-- Prime floor from the projection, cap two and the rounded prime coefficient. -/
theorem at_two (p q : ℝ) (hp : 0 ≤ p) (hq : q ≤ 17 * (1414213562374/1000000000000))
    (h : 13884009/500000 ≤ q*p + 2*(2608131049/200000000)) :
    701577/10000000 < p := by
  linarith [mul_le_mul_of_nonneg_right hq hp]

/-- A strictly subcritical energy exponent controls both the average
and the finite lift. -/
theorem energy (c a : ℝ) (hc : 0 < c) (ha : a < 3 - 2/c) :
    0 < (3 - 2/c - a)/2 ∧ 1/c + a/2 < 3/2 ∧
    (3 - 2/c - a)/2 + (1/c + a/2) = 3/2 := by
  have h : 2/c = 2*(1/c) := by field_simp
  constructor
  · linarith
  constructor <;> linarith

/-- At unit weight the energy can grow with every exponent below one. -/
theorem unit (a : ℝ) (ha : a < 1) :
    0 < (1-a)/2 ∧ 1+a/2 < 3/2 := by constructor <;> linarith

/-- The per-length growth envelope recovers the earlier exponent. -/
theorem recover (c b : ℝ) :
    (3 - 2/c - c*b^2)/2 = (3 - c*b^2 - 2/c)/2 := by ring

/-- One scalar implication with signed mode deviation and composite error. -/
theorem atom (p q d e L u : ℝ) (hq : 0 < q)
    (h : -(u*L)/2 ≤ q*(p-1)+d) (hd : d ≤ e) :
    1 - (u*L/2+e)/q ≤ p := by
  rw [sub_le_comm, le_div_iff₀ hq]
  nlinarith

/-- At a singularity of order 1/12 the width exponent is 1/420.
At 3/35 the same argument just breaks even. -/
theorem singular :
    (3 - 2/(7/5) - (7/5 + 2*(1/12)) : ℚ)/2 = 1/420 ∧
    (3 - 2/(7/5) - (7/5 + 2*(3/35)) : ℚ) = 0 := by norm_num

/-- Width exponent and the frequency exponent with cutoff of order delta^(-3). -/
theorem finite_rate :
    (3 - 2/(3/2) - 3/2 : ℚ)/2 = 1/12 ∧ (1/12 : ℚ)/3 = 1/36 ∧
    (3 - 2/1 - 9/10 : ℚ)/2 = 1/20 := by norm_num

/-- Optimality of the square root of two for the singular envelope. -/
theorem square (c : ℝ) (hc : 0 < c) :
    (3 - 2/c - c)/2 ≤ 3/2 - Real.sqrt 2 := by
  have h : 2 * Real.sqrt 2 - c ≤ 2/c := by
    rw [le_div_iff₀ hc]
    nlinarith [sq_nonneg (c - Real.sqrt 2), Real.sq_sqrt (show (0:ℝ) ≤ 2 by norm_num)]
  linarith

#print axioms singular
#print axioms finite_rate
#print axioms square
#print axioms tail
#print axioms charge
#print axioms ratio
#print axioms at_two
#print axioms energy
#print axioms unit
#print axioms recover
#print axioms atom
end Conf2Round28.DilationEnergy
