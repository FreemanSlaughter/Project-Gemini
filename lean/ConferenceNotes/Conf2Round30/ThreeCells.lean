import Mathlib

/-!
# A three-cell converse to four projected equations with zero coefficient sum

Inputs are the absolute values of the twelve integrals of r30_converse,
scaled by 100000000. Their signs are fixed in the linear system below.
The integral enclosures and the construction of the cells are external.
-/

namespace Conf2Round30.ThreeCells

/-- A monotone product of three nonnegative factors preserves endpoint bounds. -/
theorem product_box {x y z a b c A B C : ℝ}
    (hx : a ≤ x ∧ x ≤ A) (hy : b ≤ y ∧ y ≤ B) (hz : c ≤ z ∧ z ≤ C)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) :
    a*b*c ≤ x*y*z ∧ x*y*z ≤ A*B*C := by
  have hx' := ha.trans hx.1
  have hy' := hb.trans hy.1
  have hz' := hc.trans hz.1
  have hA := hx'.trans hx.2
  have hB := hy'.trans hy.2
  constructor
  · exact mul_le_mul (mul_le_mul hx.1 hy.1 hb hx') hz.1 hc (mul_nonneg hx' hy')
  · exact mul_le_mul (mul_le_mul hx.2 hy.2 hy' hA) hz.2 hz' (mul_nonneg hA hB)

/-- The den determinant of the scaled system. -/
def den (a b c d e f g h i : ℝ) : ℝ :=
  a*e*i - a*f*h + b*d*i + b*f*g + c*d*h + c*e*g

/-- Interval propagation through the den determinant. -/
theorem den_box (a b c d e f g h i : ℝ)
    (ha : 12199451 ≤ a ∧ a ≤ 12199452)
    (hb : 39165997 ≤ b ∧ b ≤ 39165999)
    (hc : 3895068 ≤ c ∧ c ≤ 3895073)
    (hd : 58804767 ≤ d ∧ d ≤ 58804768)
    (he : 117797606 ≤ e ∧ e ≤ 117797608)
    (hf : 59093105 ≤ f ∧ f ≤ 59093110)
    (hg : 8411108 ≤ g ∧ g ≤ 8411109)
    (hh : 336955574 ≤ h ∧ h ≤ 336955576)
    (hi : 194766930 ≤ i ∧ i ≤ 194766934)
    : 586062 * 10^18 ≤ den a b c d e f g h i ∧
      den a b c d e f g h i ≤ 586064 * 10^18 := by
  unfold den
  have v0 := product_box ha he hi (by norm_num) (by norm_num) (by norm_num)
  have v1 := product_box ha hf hh (by norm_num) (by norm_num) (by norm_num)
  have v2 := product_box hb hd hi (by norm_num) (by norm_num) (by norm_num)
  have v3 := product_box hb hf hg (by norm_num) (by norm_num) (by norm_num)
  have v4 := product_box hc hd hh (by norm_num) (by norm_num) (by norm_num)
  have v5 := product_box hc he hg (by norm_num) (by norm_num) (by norm_num)
  constructor <;> linarith only [v0, v1, v2, v3, v4, v5]

/-- The first determinant of the scaled system. -/
def first (b c e f h i j k l : ℝ) : ℝ :=
  - j*e*i + j*f*h + b*k*i - b*f*l + c*k*h - c*e*l

/-- Interval propagation through the first determinant. -/
theorem first_box (b c e f h i j k l : ℝ)
    (hb : 39165997 ≤ b ∧ b ≤ 39165999)
    (hc : 3895068 ≤ c ∧ c ≤ 3895073)
    (he : 117797606 ≤ e ∧ e ≤ 117797608)
    (hf : 59093105 ≤ f ∧ f ≤ 59093110)
    (hh : 336955574 ≤ h ∧ h ≤ 336955576)
    (hi : 194766930 ≤ i ∧ i ≤ 194766934)
    (hj : 111072073 ≤ j ∧ j ≤ 111072074)
    (hk : 333216220 ≤ k ∧ k ≤ 333216221)
    (hl : 444288293 ≤ l ∧ l ≤ 444288294)
    : 1410360 * 10^18 ≤ first b c e f h i j k l ∧
      first b c e f h i j k l ≤ 1410362 * 10^18 := by
  unfold first
  have v0 := product_box hj he hi (by norm_num) (by norm_num) (by norm_num)
  have v1 := product_box hj hf hh (by norm_num) (by norm_num) (by norm_num)
  have v2 := product_box hb hk hi (by norm_num) (by norm_num) (by norm_num)
  have v3 := product_box hb hf hl (by norm_num) (by norm_num) (by norm_num)
  have v4 := product_box hc hk hh (by norm_num) (by norm_num) (by norm_num)
  have v5 := product_box hc he hl (by norm_num) (by norm_num) (by norm_num)
  constructor <;> linarith only [v0, v1, v2, v3, v4, v5]

/-- The second determinant of the scaled system. -/
def second (a c d f g i j k l : ℝ) : ℝ :=
  a*k*i - a*f*l + j*d*i + j*f*g + c*d*l + c*k*g

/-- Interval propagation through the second determinant. -/
theorem second_box (a c d f g i j k l : ℝ)
    (ha : 12199451 ≤ a ∧ a ≤ 12199452)
    (hc : 3895068 ≤ c ∧ c ≤ 3895073)
    (hd : 58804767 ≤ d ∧ d ≤ 58804768)
    (hf : 59093105 ≤ f ∧ f ≤ 59093110)
    (hg : 8411108 ≤ g ∧ g ≤ 8411109)
    (hi : 194766930 ≤ i ∧ i ≤ 194766934)
    (hj : 111072073 ≤ j ∧ j ≤ 111072074)
    (hk : 333216220 ≤ k ∧ k ≤ 333216221)
    (hl : 444288293 ≤ l ∧ l ≤ 444288294)
    : 1911470 * 10^18 ≤ second a c d f g i j k l ∧
      second a c d f g i j k l ≤ 1911471 * 10^18 := by
  unfold second
  have v0 := product_box ha hk hi (by norm_num) (by norm_num) (by norm_num)
  have v1 := product_box ha hf hl (by norm_num) (by norm_num) (by norm_num)
  have v2 := product_box hj hd hi (by norm_num) (by norm_num) (by norm_num)
  have v3 := product_box hj hf hg (by norm_num) (by norm_num) (by norm_num)
  have v4 := product_box hc hd hl (by norm_num) (by norm_num) (by norm_num)
  have v5 := product_box hc hk hg (by norm_num) (by norm_num) (by norm_num)
  constructor <;> linarith only [v0, v1, v2, v3, v4, v5]

/-- The third determinant of the scaled system. -/
def third (a b d e g h j k l : ℝ) : ℝ :=
  - a*e*l + a*k*h - b*d*l - b*k*g + j*d*h + j*e*g

/-- Interval propagation through the third determinant. -/
theorem third_box (a b d e g h j k l : ℝ)
    (ha : 12199451 ≤ a ∧ a ≤ 12199452)
    (hb : 39165997 ≤ b ∧ b ≤ 39165999)
    (hd : 58804767 ≤ d ∧ d ≤ 58804768)
    (he : 117797606 ≤ e ∧ e ≤ 117797608)
    (hg : 8411108 ≤ g ∧ g ≤ 8411109)
    (hh : 336955574 ≤ h ∧ h ≤ 336955576)
    (hj : 111072073 ≤ j ∧ j ≤ 111072074)
    (hk : 333216220 ≤ k ∧ k ≤ 333216221)
    (hl : 444288293 ≤ l ∧ l ≤ 444288294)
    : 1909137 * 10^18 ≤ third a b d e g h j k l ∧
      third a b d e g h j k l ≤ 1909139 * 10^18 := by
  unfold third
  have v0 := product_box ha he hl (by norm_num) (by norm_num) (by norm_num)
  have v1 := product_box ha hk hh (by norm_num) (by norm_num) (by norm_num)
  have v2 := product_box hb hd hl (by norm_num) (by norm_num) (by norm_num)
  have v3 := product_box hb hk hg (by norm_num) (by norm_num) (by norm_num)
  have v4 := product_box hj hd hh (by norm_num) (by norm_num) (by norm_num)
  have v5 := product_box hj he hg (by norm_num) (by norm_num) (by norm_num)
  constructor <;> linarith only [v0, v1, v2, v3, v4, v5]

/-- Each compatible real moment matrix admits a zero-prime solution below 3.262. -/
theorem solution (a b c d e f g h i j k l : ℝ)
    (ha : 12199451 ≤ a ∧ a ≤ 12199452)
    (hb : 39165997 ≤ b ∧ b ≤ 39165999)
    (hc : 3895068 ≤ c ∧ c ≤ 3895073)
    (hd : 58804767 ≤ d ∧ d ≤ 58804768)
    (he : 117797606 ≤ e ∧ e ≤ 117797608)
    (hf : 59093105 ≤ f ∧ f ≤ 59093110)
    (hg : 8411108 ≤ g ∧ g ≤ 8411109)
    (hh : 336955574 ≤ h ∧ h ≤ 336955576)
    (hi : 194766930 ≤ i ∧ i ≤ 194766934)
    (hj : 111072073 ≤ j ∧ j ≤ 111072074)
    (hk : 333216220 ≤ k ∧ k ≤ 333216221)
    (hl : 444288293 ≤ l ∧ l ≤ 444288294)
    : ∃ x y z : ℝ, 0 < x ∧ x < 3262/1000 ∧ 0 < y ∧ y < 3262/1000 ∧
      0 < z ∧ z < 3262/1000 ∧
      -a*x + b*y + c*z = j ∧ d*x + e*y - f*z = k ∧ -g*x + h*y - i*z = l := by
  have hden := den_box a b c d e f g h i ha hb hc hd he hf hg hh hi
  have hfirst := first_box b c e f h i j k l hb hc he hf hh hi hj hk hl
  have hsecond := second_box a c d f g i j k l ha hc hd hf hg hi hj hk hl
  have hthird := third_box a b d e g h j k l ha hb hd he hg hh hj hk hl
  have hp : 0 < den a b c d e f g h i := by linarith only [hden]
  refine ⟨first b c e f h i j k l / den a b c d e f g h i,
    second a c d f g i j k l / den a b c d e f g h i,
    third a b d e g h j k l / den a b c d e f g h i, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · exact div_pos (by linarith only [hfirst]) hp
  · apply (div_lt_iff₀ hp).mpr
    linarith only [hfirst, hden]
  · exact div_pos (by linarith only [hsecond]) hp
  · apply (div_lt_iff₀ hp).mpr
    linarith only [hsecond, hden]
  · exact div_pos (by linarith only [hthird]) hp
  · apply (div_lt_iff₀ hp).mpr
    linarith only [hthird, hden]
  all_goals
    field_simp
    unfold den first second third
    ring

#print axioms product_box
#print axioms den_box
#print axioms first_box
#print axioms second_box
#print axioms third_box
#print axioms solution

end Conf2Round30.ThreeCells
