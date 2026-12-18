import Mathlib.Tactic

/-!
# Split interval reallocation

A piecewise affine function of the ordered list can change its slope across
rank ties. The primitive only uses its value. The polynomial integration on
one rank interval is expressed by its exact quadratic Simpson sum.
-/

namespace Conf2Round30.SplitFlux

/-- A primitive that vanishes at the two endpoints. -/
def potential (H m d A : ℝ) : ℝ := d*(d-H)*A + m*d*(d*d-H*H)

/-- The correction includes the slope s of the affine factor A. -/
def change (H m d A s : ℝ) : ℝ := (2*d-H)*A + d*(d-H)*s + m*(3*d*d-H*H)

/-- The endpoints depend on the width alone. -/
theorem endpoints (H m a b : ℝ) :
    potential H m 0 a = 0 ∧ potential H m H b = 0 := by
  simp [potential]

/-- The exact quadratic integral on a single rank interval. -/
theorem piece (H m l r a s : ℝ) :
    (r-l)/6 * (change H m l a s +
      4 * change H m ((l+r)/2) (a+s*(r-l)/2) s +
      change H m r (a+s*(r-l)) s) =
      potential H m r (a+s*(r-l)) - potential H m l a := by
  unfold change potential
  ring

/-- The endpoint terms telescope even with unrelated slopes. -/
theorem cancel (H m D : ℝ) (n : ℕ) (d A integral : ℕ → ℝ)
    (h0 : d 0 = 0) (hn : d n = H)
    (hi : ∀ i < n, integral i =
      potential H m (d (i+1)) (A (i+1)) - potential H m (d i) (A i)) :
    ∑ i ∈ Finset.range n, D * integral i = 0 := by
  rw [← Finset.mul_sum]
  have he : ∑ i ∈ Finset.range n, integral i =
      ∑ i ∈ Finset.range n, (potential H m (d (i+1)) (A (i+1)) -
        potential H m (d i) (A i)) :=
    Finset.sum_congr rfl (fun i h => hi i (Finset.mem_range.mp h))
  rw [he, Finset.sum_range_sub (fun i => potential H m (d i) (A i)), hn, h0]
  simp [potential]

/-- Both split shares meet the lower cutoff whenever the complementary
triple is low. The two remaining bounds come from the largest pair. -/
theorem admissible (s f d : ℝ) (h : 8/15 < s+f)
    (hd : 0 ≤ d) (hd' : d < 14/15-2*s-f) :
    1/15 < (f-d)/2 ∧ (f-d)/2 ≤ (f+d)/2 ∧ (f+d)/2+s < 7/15 := by
  constructor
  · linarith
  constructor <;> linarith

/-- In the product expansion the two affine slots are distinct. -/
theorem polarized (H m d A s : ℝ) :
    2 * change H m d A s =
      2 * ((2*d-H)*A + m*(3*d*d-H*H)) + (2*s)*d*(d-H) := by
  unfold change
  ring

/-- Comparison in trillionths from the integer replay totals. -/
theorem prices :
    let S := fun c : ℚ =>
      42 * 10^12 * ((435934504455775-11498639319086)*c-2085849716656338-5040*1716)
        / (871895390625 * 10000 * 1716 * 21)
    let C : ℚ := 1 + 1000/187
    let B : ℚ := 1 + 2500/483
    (C-2)*188093497 + 65186 - S C < 736505561 ∧
    (B-2)*188093497 + 65186 - S B*(B-2)/B < 737142525 ∧
    (736505561 : ℚ) < 737206463 ∧ (737142525 : ℚ) < 737206463 := by norm_num

end Conf2Round30.SplitFlux
