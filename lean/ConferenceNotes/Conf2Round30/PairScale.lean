import Mathlib.Tactic

/-!
# Position-dependent scaling in a joint merger bound

The split width and the six remaining factors are estimated separately.
The numerical totals come from an external integer replay of the duals.
-/

namespace Conf2Round30.PairScale

/-- Cubic obtained by making the reciprocal estimate exact at two widths. -/
def cubic (a b H : ℝ) : ℝ :=
  2*(a+b) - ((a+b)^2 + 2*a*b)*H + 2*a*b*(a+b)*H^2 - (a*b)^2*H^3

/-- The error after multiplication by the width is a square. -/
theorem width (a b H : ℝ) (h : 0 < H) : cubic a b H ≤ 1/H := by
  apply (le_div_iff₀ h).2
  have e : 1 - cubic a b H * H = ((1-a*H)*(1-b*H))^2 := by
    unfold cubic
    ring
  linarith [sq_nonneg ((1-a*H)*(1-b*H))]

/-- The extra seventh argument in AM-GM is the reciprocal scaled product.
Here S is the sum of six scaled shares, P their unscaled product,
and V the product of the six positive scale factors. -/
theorem tangent (S P V : ℝ) (hp : 0 < P) (hv : 0 < V)
    (ham : 7 ≤ S + 1/(V*P)) : V*(7-S) ≤ 1/P := by
  have h : 7-S ≤ 1/(V*P) := by linarith
  have h' := mul_le_mul_of_nonneg_left h hv.le
  rw [show V*(1/(V*P)) = 1/P by field_simp] at h'
  exact h'

/-- The width polynomial need not be nonnegative when the tangent is. -/
theorem combine (k a b H P T : ℝ) (hk : 0 ≤ k) (hh : 0 < H)
    (ht : 0 ≤ T) (hub : T ≤ 1/P) :
    k*T*cubic a b H ≤ k/(P*H) := by
  calc
    _ ≤ k*T*(1/H) := mul_le_mul_of_nonneg_left (width a b H hh) (by positivity)
    _ ≤ k*(1/P)*(1/H) :=
      mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hub hk) (by positivity)
    _ = k/(P*H) := by simp [div_eq_mul_inv, mul_comm, mul_left_comm]

/-- Orbit averaging: nonnegative densities added to the singleton row
give a constant, so the latter row is bounded by the same constant. -/
theorem orbit {ι : Type*} [Fintype ι] (w r : ι → ℝ) (value cap : ℝ)
    (hw : ∀ i, 0 ≤ w i) (hr : ∀ i, 0 ≤ r i)
    (he : value + ∑ i, w i*r i = cap) : value ≤ cap := by
  have h : 0 ≤ ∑ i, w i*r i :=
    Finset.sum_nonneg fun i _ => mul_nonneg (hw i) (hr i)
  linarith

/-- Bounds from the five exact orbit certificates, and the grouped tail. -/
theorem tail :
    (420/11 : ℚ) ≤ 48 ∧ (2434551/83935 : ℚ) ≤ 48 ∧
    (38999631/1286746 : ℚ) ≤ 48 ∧ (5784/209 : ℚ) ≤ 48 ∧
    (48-2 : ℚ)*1414 + (144-2) = 65186 := by norm_num

/-- Replace the old upper quadrature before rounding, allowing one
trillionth for the ceiling of the cell being replaced. -/
theorem replace_cell (other old fresh : ℝ)
    (h : other + old ≤ 188103549) (ho : 82960170 ≤ old)
    (hf : fresh ≤ 82950118) : other + fresh ≤ 188093497 := by
  linarith

/-- Comparison in trillionths from the integer replay totals. -/
theorem prices :
    let S := fun c : ℚ =>
      42 * 10^12 * ((435934504455795-10739875268067)*c-2168672787159714-5040*1716)
        / (871895390625 * 10000 * 1716 * 21)
    let C : ℚ := 1 + 1000/190
    let B : ℚ := 1 + 1000/195
    (C-2)*188093497 + 65186 - S C < 735850390 ∧
    (B-2)*188093497 + 65186 - S B*(B-2)/B < 737201907 ∧
    (735850390 : ℚ) < 737206463 ∧ (737201907 : ℚ) < 737206463 := by norm_num

end Conf2Round30.PairScale
