import Mathlib

/-!
# Box repair with a nonconstant feasible reference

The reference can have zero slack on coordinates that already satisfy the box.
The scalar condition is necessary and sufficient on the full expanded interval.
No feasibility or objective bound for a particular grid is assumed proved here.
-/
namespace Conf2Round30.VariableRepair

/-- Sharp conditions on the mixing weight for errors in both directions at one coordinate. -/
theorem exact_weight (r d t : ℝ) (hd : 0 ≤ d) (ht : t ≤ 1) :
    (∀ a : ℝ, -d ≤ a → a ≤ 8+d →
      0 ≤ (1-t)*a+t*r ∧ (1-t)*a+t*r ≤ 8) ↔
      d ≤ t*(r+d) ∧ d ≤ t*(8-r+d) := by
  constructor
  · intro h
    have l := (h (-d) le_rfl (by linarith)).1
    have u := (h (8+d) (by linarith) le_rfl).2
    constructor <;> linarith
  · rintro ⟨l,u⟩ a ha hb
    constructor
    · linarith [mul_nonneg (sub_nonneg.mpr ht) (sub_nonneg.mpr ha)]
    · linarith [mul_nonneg (sub_nonneg.mpr ht) (sub_nonneg.mpr hb)]

/-- A reference at distance at least s from both faces permits weight d/(s+d). -/
theorem uniform (r d s a : ℝ) (hd : 0 ≤ d) (hs : 0 < s)
    (hr : s ≤ r) (hr' : r ≤ 8-s) (ha : -d ≤ a) (ha' : a ≤ 8+d) :
    let t := d/(s+d)
    0 ≤ (1-t)*a+t*r ∧ (1-t)*a+t*r ≤ 8 := by
  have hp : 0 < s+d := by linarith
  have ht : d/(s+d) ≤ 1 := (div_le_iff₀ hp).mpr (by linarith)
  have hn : 0 ≤ d/(s+d) := div_nonneg hd hp.le
  have eq : d/(s+d)*(s+d) = d := div_mul_cancel₀ d hp.ne'
  have h := (exact_weight r d (d/(s+d)) hd ht).mpr
  apply h _ a ha ha'
  constructor
  · linarith [mul_nonneg hn (sub_nonneg.mpr hr)]
  · linarith [mul_nonneg hn (sub_nonneg.mpr hr')]

/-- The objective identity for any reference and any finite support. -/
theorem objective {ι : Type*} (s : Finset ι) (c a r : ι → ℝ) (t : ℝ) :
    ∑ i ∈ s, c i * ((1-t)*a i + t*r i) =
      (1-t)*(∑ i ∈ s, c i*a i) + t*(∑ i ∈ s, c i*r i) := by
  rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun i _ => by ring

/-- Feasibility of the same linear row for both inputs suffices. -/
theorem row {ι : Type*} (s : Finset ι) (c a r : ι → ℝ) (t b : ℝ)
    (ha : ∑ i ∈ s, c i*a i = b) (hr : ∑ i ∈ s, c i*r i = b) :
    ∑ i ∈ s, c i*((1-t)*a i+t*r i) = b := by
  rw [objective, ha, hr]
  ring

/-- A reference on the lower face cannot repair negative overshoot at weight below one. -/
theorem boundary (d t : ℝ) (hd : 0 < d) (ht : t < 1) :
    (1-t)*(-d)+t*0 < 0 := by
  simpa using mul_neg_of_pos_of_neg (sub_pos.mpr ht) (neg_neg_of_pos hd)

#print axioms exact_weight
#print axioms uniform
#print axioms objective
#print axioms row
#print axioms boundary
end Conf2Round30.VariableRepair
