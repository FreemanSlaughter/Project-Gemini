import Mathlib.Tactic

/-!
# Real modes at indices one and 106

The scalar gates for the balanced-triple comparison and the residual
in r31_balancedexp. The analytic inequalities are external.
-/

namespace Conf2Round31.BalancedExp

/-- The normalized product on a balanced triple. -/
def triple (x : ℚ) : ℚ := (1-x)^2 / (1+x+x^2)

/-- The two rates give a ratio below the chosen weight, with a failed lower weight. -/
theorem ratio :
    (76314/10^5 : ℚ)^3 < 4/9 ∧ (76315/10^5 : ℚ)^3 > 4/9 ∧
    (77/100 : ℚ)^106 < 1/10^8 ∧
    triple (76314/10^5) / triple (1/10^8) < 2451/102451 ∧
    2450/102450 < triple (76315/10^5) := by norm_num [triple]

/-- The mixed odd contribution has no positive part after the comparison. -/
theorem mix (X Y : ℝ) (h : X ≤ (2451/102451)*Y) :
    (1+2451/100000)*X - (2451/100000)*Y ≤ 0 := by linarith

/-- Bound the common logarithm and the large rate. -/
theorem rates :
    let L : ℚ := 2*(1/5 + 1/(3*5^3) + 1/(5*5^5) + 1/(7*5^7))
    405/1000 < L ∧ 106*(L+2/(9*5^9)*(25/24)) < 43 := by norm_num

/-- Bound the signed main term and the two residual factors. -/
theorem main_term :
    let p : ℚ := (2/3)^106
    106*(1+p*p)/(1-p*p) < 10600001/100000 ∧
    (405/1000 : ℚ)*((1+2451/100000)*(13/5) - (2451/100000)*(10600001/100000)) > 26/1000 ∧
    2/(1-p)^2 < 201/100 ∧ 43/(1-p*p) < 44 := by norm_num

/-- The first sine integral and the exponential in the product estimate. -/
theorem sine_budget :
    (3:ℚ)-3^3/(3*6)+3^5/(5*120)-3^7/(7*5040)+3^9/(9*362880)+1/294 < 186/100 ∧
    (13700/5040+9/(8*40320):ℚ) < 2719/1000 ∧
    (2719/1000:ℚ)^4 < 42*(1+7/25+(7/25)^2/2) := by norm_num

/-- The tangent line to the cube root at eight. -/
theorem tangent (z : ℝ) (hz : 0 ≤ z) : z ≤ z^3 / 12 + 4/3 := by
  nlinarith [mul_nonneg (sq_nonneg (z - 2)) (show 0 ≤ z + 4 by linarith)]

/-- The two blocks and integrated tail cost less than forty. -/
theorem sum_gate :
    (1:ℚ)/(1+(27/43)^2) < 3/4 ∧ (6:ℚ)^3 < 15^2 ∧
    (20/3:ℚ) + (3/4)*(28/3) + (43/3)^2*(3/4)/6 < 40 ∧
    (201/100:ℚ)*42*40/3 + 44 < 1170 := by norm_num

/-- The final strict margin at cap ten to the fourteenth. -/
theorem cap : (10:ℚ)^14 * 1170 * (2/3)^106 < 26/1000 := by norm_num

end Conf2Round31.BalancedExp
