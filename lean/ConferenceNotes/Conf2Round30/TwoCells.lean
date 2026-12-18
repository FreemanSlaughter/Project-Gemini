import Mathlib

/-!
# Two disjoint cells suffice for the first three projected modes

The entries in r30_two.json are scaled by 10^8. Integration and enclosure
of the signed subset moments take place outside this module.
-/
namespace Conf2Round30.TwoCells

/-- Every matrix in the entry intervals has a solution strictly inside the cap. -/
theorem solution (a b c d e f : ℝ)
    (ha : 46895945 ≤ a ∧ a ≤ 46895949)
    (hb : 562955 ≤ b ∧ b ≤ 562956)
    (hc : 116691061 ≤ c ∧ c ≤ 116691065)
    (hd : 36572439 ≤ d ∧ d ≤ 36572440)
    (he : 111072073 ≤ e ∧ e ≤ 111072074)
    (hf : 333216220 ≤ f ∧ f ≤ 333216221) :
    ∃ x y : ℝ, 0 < x ∧ x < 2350/1000 ∧ 0 < y ∧ y < 2350/1000 ∧
      a*x + b*y = e ∧ c*x + d*y = f := by
  have lo : 16494071 * 10^8 < a*d-b*c := by
    nlinarith only [ha.1, hd.1, hb.1, hb.2, hc.2]
  have hp : 0 < a*d-b*c := by linarith only [lo]
  have h1 : 0 < e*d-b*f := by
    nlinarith only [he.1, hd.1, hb.1, hb.2, hf.2]
  have h2 : e*d-b*f < 2350/1000 * (a*d-b*c) := by
    nlinarith only [lo, he.1, he.2, hd.2, hb.1, hf.1]
  have h3 : 0 < a*f-e*c := by
    nlinarith only [ha.1, hf.1, he.1, he.2, hc.2]
  have h4 : a*f-e*c < 2350/1000 * (a*d-b*c) := by
    nlinarith only [lo, ha.1, ha.2, hf.2, he.1, hc.1]
  refine ⟨(e*d-b*f)/(a*d-b*c), (a*f-e*c)/(a*d-b*c), div_pos h1 hp,
    (div_lt_iff₀ hp).mpr h2, div_pos h3 hp, (div_lt_iff₀ hp).mpr h4, ?_, ?_⟩
  all_goals
    rw [← mul_div_assoc, ← mul_div_assoc, ← add_div, div_eq_iff hp.ne']
    ring

#print axioms solution
end Conf2Round30.TwoCells
