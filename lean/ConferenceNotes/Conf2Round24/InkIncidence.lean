import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-!
# Incidence refinement of the rough ninth test

The hypotheses encode the six-part counting bounds. Integration endpoints
come from r24_nine.json. The red threshold tests this lower endpoint only.
-/

namespace Conf2Round24.InkIncidence

/-- A leader of degree at least seven leaves at most fourteen minus its degree
for each other vertex. The other case needs only the total deficit. -/
theorem incidence_bound (k d D G S : ℚ)
    (hd : 6*d ≤ G) (hD : 3*D ≤ G) (hk : k ≤ 10)
    (lo : k ≤ 7 → S ≤ 7*D)
    (hi : 7 ≤ k → S ≤ k*d + (14-k)*(D-d)) : 3*S ≤ 7*G := by
  rcases le_total k 7 with h | h
  · linarith [lo h]
  · nlinarith only [hi h, mul_nonneg (show 0 ≤ 14-k by linarith) (sub_nonneg.mpr hD),
      mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr hd)]

/-- The six-part correction fits inside the gap budget. -/
theorem gap_budget (G S D C : ℚ) (hG : 0 ≤ G) (hD : 3*D ≤ G)
    (hS : 3*S ≤ 7*G) (hC : C ≤ S/18 + D/27) : 486/5*C ≤ 18*G := by
  linarith

/-- The five-part two-deficit bound is tight at the new coefficient. -/
theorem five_gate : (486:ℚ)/5*2*(1/18)*(5/54) = 1 ∧ (486:ℚ)/5/6 < 18 := by
  norm_num

/-- The certified lower endpoint clears 0.00264 and misses 0.00265. -/
theorem ninth_endpoint :
    let z : ℚ := (-1209918319953/50000000000000 + 27/25*2974914859009/100000000000000)/3
    264/100000 < z ∧ z < 265/100000 := by
  norm_num

#print axioms incidence_bound
#print axioms gap_budget
#print axioms five_gate
#print axioms ninth_endpoint

end Conf2Round24.InkIncidence
