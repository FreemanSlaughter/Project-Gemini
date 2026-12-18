import Mathlib

/-!
# Two disjoint cells suffice for the first three projected modes

The entries in r30_narrow.json are scaled by 10^8. Integration and enclosure
of the signed subset moments take place outside this module.
-/
namespace Conf2Round30.NarrowCells

/-- Every matrix in the entry intervals has a solution strictly inside the cap. -/
theorem solution (a b c d e f : ℝ)
    (ha : 47433120 ≤ a ∧ a ≤ 47433124)
    (hb : 22950 ≤ b ∧ b ≤ 22951)
    (hc : 140334103 ≤ c ∧ c ≤ 140334107)
    (hd : 2293510 ≤ d ∧ d ≤ 2293511)
    (he : 111072073 ≤ e ∧ e ≤ 111072074)
    (hf : 333216220 ≤ f ∧ f ≤ 333216221) :
    ∃ x y : ℝ, 0 < x ∧ x < 234067/100000 ∧ 0 < y ∧ y < 234067/100000 ∧
      a*x + b*y = e ∧ c*x + d*y = f := by
  have lo : 1055675 * 10^8 < a*d-b*c := by
    nlinarith only [ha.1, hd.1, hb.1, hb.2, hc.2]
  have hp : 0 < a*d-b*c := by linarith only [lo]
  have h1 : 0 < e*d-b*f := by
    nlinarith only [he.1, hd.1, hb.1, hb.2, hf.2]
  have h2 : e*d-b*f < 234067/100000 * (a*d-b*c) := by
    nlinarith only [lo, he.1, he.2, hd.2, hb.1, hf.1]
  have h3 : 0 < a*f-e*c := by
    nlinarith only [ha.1, hf.1, he.1, he.2, hc.2]
  have h4 : a*f-e*c < 234067/100000 * (a*d-b*c) := by
    nlinarith only [lo, ha.1, ha.2, hf.2, he.1, hc.1]
  refine ⟨(e*d-b*f)/(a*d-b*c), (a*f-e*c)/(a*d-b*c), div_pos h1 hp,
    (div_lt_iff₀ hp).mpr h2, div_pos h3 hp, (div_lt_iff₀ hp).mpr h4, ?_, ?_⟩
  all_goals
    rw [← mul_div_assoc, ← mul_div_assoc, ← add_div, div_eq_iff hp.ne']
    ring


/-- The PB-half six-mode lower threshold lies above both comparison caps. -/
theorem compare :
    (234067 : ℚ)/100000 < 2341/1000 ∧
    (2341 : ℚ)/1000 < 2346337/1000000 ∧
    (2346337 : ℚ)/1000000 < 12884360520/5491264481 ∧
    (1754631238 : ℚ)/100000000 +
      (402332393/100000000 + 69925548/100000000 + 1509744064/100000000)/2 =
      5491264481/200000000 ∧
    (6442180260 : ℚ)/100000000 - (2341/1000)*(5491264481/200000000) =
      29310369979/200000000000 := by
  norm_num

/-- A one-sided bound on the three added differences suffices when the first
three frequencies agree. The input includes the analytic composite charge. -/
theorem six {p a b c v : ℝ}
    (h : 6442180260/100000000 ≤ 5939696962/100000000*p +
        (2341/1000)*(5491264481/200000000) - 13*a + 4*b - 2*c)
    (ha : -a ≤ v) (hb : b ≤ v) (hc : -c ≤ v) :
    29310369979/200000000000 ≤ 5939696962/100000000*p + 19*v := by
  linarith

/-- At exact agreement the atom is positive. At zero mass an added difference fails. -/
theorem separate {p v : ℝ}
    (h : 29310369979/200000000000 ≤ 5939696962/100000000*p + 19*v) :
    (v = 0 → 246/100000 < p ∧ 29310369979/11879393924000 ≤ p) ∧
    (p = 0 → 771/100000 < v ∧ 29310369979/3800000000000 ≤ v) := by
  constructor <;> intro hzero <;> constructor <;> linarith

#print axioms solution
#print axioms compare
#print axioms six
#print axioms separate
end Conf2Round30.NarrowCells
