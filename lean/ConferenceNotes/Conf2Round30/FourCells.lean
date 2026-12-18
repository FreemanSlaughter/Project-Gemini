import Mathlib

/-!
# A four-cell converse to five projected equations with zero coefficient sum

Inputs are the absolute values of the twenty integrals of r30_five,
scaled by 100000000. Their signs are fixed in the linear system below.
The integral enclosures and the construction of the cells are external.
-/

namespace Conf2Round30.FourCells

/-- Propagate nonnegative bounds through a determinant term. -/
theorem product_box {x y z w a b c d A B C D : ℝ}
    (hx : a ≤ x ∧ x ≤ A) (hy : b ≤ y ∧ y ≤ B)
    (hz : c ≤ z ∧ z ≤ C) (hw : d ≤ w ∧ w ≤ D)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d) :
    a*b*c*d ≤ x*y*z*w ∧ x*y*z*w ≤ A*B*C*D := by
  have hx' := ha.trans hx.1
  have hy' := hb.trans hy.1
  have hz' := hc.trans hz.1
  have hw' := hd.trans hw.1
  have hA := hx'.trans hx.2
  have hB := hy'.trans hy.2
  have hC := hz'.trans hz.2
  constructor
  · exact mul_le_mul (mul_le_mul (mul_le_mul hx.1 hy.1 hb hx') hz.1 hc
      (mul_nonneg hx' hy')) hw.1 hd (mul_nonneg (mul_nonneg hx' hy') hz')
  · exact mul_le_mul (mul_le_mul (mul_le_mul hx.2 hy.2 hy' hA) hz.2 hz'
      (mul_nonneg hA hB)) hw.2 hw' (mul_nonneg (mul_nonneg hA hB) hC)

/-- The den determinant of the scaled system. -/
def den (a b c d e f g h i j k l m n o p : ℝ) : ℝ :=
  - a*f*k*p + a*f*l*o + a*g*j*p + a*g*l*n - a*h*j*o - a*h*k*n - b*e*k*p + b*e*l*o + b*g*i*p + b*g*l*m - b*h*i*o - b*h*k*m - c*e*j*p - c*e*l*n + c*f*i*p + c*f*l*m + c*h*i*n - c*h*j*m + d*e*j*o + d*e*k*n - d*f*i*o - d*f*k*m - d*g*i*n + d*g*j*m

/-- Interval propagation through the den determinant. -/
theorem den_box (a b c d e f g h i j k l m n o p : ℝ)
    (ha : 28082970 ≤ a ∧ a ≤ 28088972)
    (hb : 3389875 ≤ b ∧ b ≤ 3389876)
    (hc : 4188097 ≤ c ∧ c ≤ 4188098)
    (hd : 123671 ≤ d ∧ d ≤ 123672)
    (he : 68248063 ≤ e ∧ e ≤ 68254065)
    (hf : 23654751 ≤ f ∧ f ≤ 23654752)
    (hg : 32788765 ≤ g ∧ g ≤ 32788766)
    (hh : 5050939 ≤ h ∧ h ≤ 5050940)
    (hi : 94670730 ≤ i ∧ i ≤ 94676732)
    (hj : 14453306 ≤ j ∧ j ≤ 14453307)
    (hk : 73457025 ≤ k ∧ k ≤ 73457026)
    (hl : 22110293 ≤ l ∧ l ≤ 22110294)
    (hm : 101280105 ≤ m ∧ m ≤ 101286107)
    (hn : 48916420 ≤ n ∧ n ≤ 48916421)
    (ho : 46918808 ≤ o ∧ o ≤ 46918809)
    (hp : 19618778 ≤ p ∧ p ≤ 19618779)
    : 612107 * 10^24 ≤ den a b c d e f g h i j k l m n o p ∧
      den a b c d e f g h i j k l m n o p ≤ 613025 * 10^24 := by
  unfold den
  have v0 := product_box ha hf hk hp (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v1 := product_box ha hf hl ho (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v2 := product_box ha hg hj hp (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v3 := product_box ha hg hl hn (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v4 := product_box ha hh hj ho (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v5 := product_box ha hh hk hn (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v6 := product_box hb he hk hp (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v7 := product_box hb he hl ho (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v8 := product_box hb hg hi hp (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v9 := product_box hb hg hl hm (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v10 := product_box hb hh hi ho (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v11 := product_box hb hh hk hm (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v12 := product_box hc he hj hp (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v13 := product_box hc he hl hn (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v14 := product_box hc hf hi hp (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v15 := product_box hc hf hl hm (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v16 := product_box hc hh hi hn (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v17 := product_box hc hh hj hm (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v18 := product_box hd he hj ho (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v19 := product_box hd he hk hn (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v20 := product_box hd hf hi ho (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v21 := product_box hd hf hk hm (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v22 := product_box hd hg hi hn (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v23 := product_box hd hg hj hm (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  constructor <;> linarith only [v0, v1, v2, v3, v4, v5, v6, v7, v8, v9, v10, v11, v12, v13, v14, v15, v16, v17, v18, v19, v20, v21, v22, v23]

/-- The first determinant of the scaled system. -/
def first (b c d f g h j k l n o p q r s t : ℝ) : ℝ :=
  - q*f*k*p + q*f*l*o + q*g*j*p + q*g*l*n - q*h*j*o - q*h*k*n - b*r*k*p + b*r*l*o + b*g*s*p + b*g*l*t - b*h*s*o - b*h*k*t - c*r*j*p - c*r*l*n + c*f*s*p + c*f*l*t + c*h*s*n - c*h*j*t + d*r*j*o + d*r*k*n - d*f*s*o - d*f*k*t - d*g*s*n + d*g*j*t

/-- Interval propagation through the first determinant. -/
theorem first_box (b c d f g h j k l n o p q r s t : ℝ)
    (hb : 3389875 ≤ b ∧ b ≤ 3389876)
    (hc : 4188097 ≤ c ∧ c ≤ 4188098)
    (hd : 123671 ≤ d ∧ d ≤ 123672)
    (hf : 23654751 ≤ f ∧ f ≤ 23654752)
    (hg : 32788765 ≤ g ∧ g ≤ 32788766)
    (hh : 5050939 ≤ h ∧ h ≤ 5050940)
    (hj : 14453306 ≤ j ∧ j ≤ 14453307)
    (hk : 73457025 ≤ k ∧ k ≤ 73457026)
    (hl : 22110293 ≤ l ∧ l ≤ 22110294)
    (hn : 48916420 ≤ n ∧ n ≤ 48916421)
    (ho : 46918808 ≤ o ∧ o ≤ 46918809)
    (hp : 19618778 ≤ p ∧ p ≤ 19618779)
    (hq : 111072073 ≤ q ∧ q ≤ 111072074)
    (hr : 333216220 ≤ r ∧ r ≤ 333216221)
    (hs : 444288293 ≤ s ∧ s ≤ 444288294)
    (ht : 444288293 ≤ t ∧ t ≤ 444288294)
    : 2416413 * 10^24 ≤ first b c d f g h j k l n o p q r s t ∧
      first b c d f g h j k l n o p q r s t ≤ 2416423 * 10^24 := by
  unfold first
  have v0 := product_box hq hf hk hp (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v1 := product_box hq hf hl ho (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v2 := product_box hq hg hj hp (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v3 := product_box hq hg hl hn (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v4 := product_box hq hh hj ho (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v5 := product_box hq hh hk hn (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v6 := product_box hb hr hk hp (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v7 := product_box hb hr hl ho (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v8 := product_box hb hg hs hp (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v9 := product_box hb hg hl ht (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v10 := product_box hb hh hs ho (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v11 := product_box hb hh hk ht (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v12 := product_box hc hr hj hp (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v13 := product_box hc hr hl hn (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v14 := product_box hc hf hs hp (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v15 := product_box hc hf hl ht (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v16 := product_box hc hh hs hn (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v17 := product_box hc hh hj ht (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v18 := product_box hd hr hj ho (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v19 := product_box hd hr hk hn (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v20 := product_box hd hf hs ho (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v21 := product_box hd hf hk ht (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v22 := product_box hd hg hs hn (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v23 := product_box hd hg hj ht (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  constructor <;> linarith only [v0, v1, v2, v3, v4, v5, v6, v7, v8, v9, v10, v11, v12, v13, v14, v15, v16, v17, v18, v19, v20, v21, v22, v23]

/-- The second determinant of the scaled system. -/
def second (a c d e g h i k l m o p q r s t : ℝ) : ℝ :=
  - a*r*k*p + a*r*l*o + a*g*s*p + a*g*l*t - a*h*s*o - a*h*k*t + q*e*k*p - q*e*l*o - q*g*i*p - q*g*l*m + q*h*i*o + q*h*k*m - c*e*s*p - c*e*l*t + c*r*i*p + c*r*l*m + c*h*i*t - c*h*s*m + d*e*s*o + d*e*k*t - d*r*i*o - d*r*k*m - d*g*i*t + d*g*s*m

/-- Interval propagation through the second determinant. -/
theorem second_box (a c d e g h i k l m o p q r s t : ℝ)
    (ha : 28082970 ≤ a ∧ a ≤ 28088972)
    (hc : 4188097 ≤ c ∧ c ≤ 4188098)
    (hd : 123671 ≤ d ∧ d ≤ 123672)
    (he : 68248063 ≤ e ∧ e ≤ 68254065)
    (hg : 32788765 ≤ g ∧ g ≤ 32788766)
    (hh : 5050939 ≤ h ∧ h ≤ 5050940)
    (hi : 94670730 ≤ i ∧ i ≤ 94676732)
    (hk : 73457025 ≤ k ∧ k ≤ 73457026)
    (hl : 22110293 ≤ l ∧ l ≤ 22110294)
    (hm : 101280105 ≤ m ∧ m ≤ 101286107)
    (ho : 46918808 ≤ o ∧ o ≤ 46918809)
    (hp : 19618778 ≤ p ∧ p ≤ 19618779)
    (hq : 111072073 ≤ q ∧ q ≤ 111072074)
    (hr : 333216220 ≤ r ∧ r ≤ 333216221)
    (hs : 444288293 ≤ s ∧ s ≤ 444288294)
    (ht : 444288293 ≤ t ∧ t ≤ 444288294)
    : 836655 * 10^24 ≤ second a c d e g h i k l m o p q r s t ∧
      second a c d e g h i k l m o p q r s t ≤ 850895 * 10^24 := by
  unfold second
  have v0 := product_box ha hr hk hp (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v1 := product_box ha hr hl ho (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v2 := product_box ha hg hs hp (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v3 := product_box ha hg hl ht (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v4 := product_box ha hh hs ho (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v5 := product_box ha hh hk ht (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v6 := product_box hq he hk hp (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v7 := product_box hq he hl ho (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v8 := product_box hq hg hi hp (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v9 := product_box hq hg hl hm (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v10 := product_box hq hh hi ho (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v11 := product_box hq hh hk hm (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v12 := product_box hc he hs hp (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v13 := product_box hc he hl ht (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v14 := product_box hc hr hi hp (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v15 := product_box hc hr hl hm (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v16 := product_box hc hh hi ht (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v17 := product_box hc hh hs hm (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v18 := product_box hd he hs ho (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v19 := product_box hd he hk ht (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v20 := product_box hd hr hi ho (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v21 := product_box hd hr hk hm (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v22 := product_box hd hg hi ht (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v23 := product_box hd hg hs hm (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  constructor <;> linarith only [v0, v1, v2, v3, v4, v5, v6, v7, v8, v9, v10, v11, v12, v13, v14, v15, v16, v17, v18, v19, v20, v21, v22, v23]

/-- The third determinant of the scaled system. -/
def third (a b d e f h i j l m n p q r s t : ℝ) : ℝ :=
  - a*f*s*p - a*f*l*t + a*r*j*p + a*r*l*n + a*h*j*t - a*h*s*n - b*e*s*p - b*e*l*t + b*r*i*p + b*r*l*m + b*h*i*t - b*h*s*m - q*e*j*p - q*e*l*n + q*f*i*p + q*f*l*m + q*h*i*n - q*h*j*m - d*e*j*t + d*e*s*n + d*f*i*t - d*f*s*m - d*r*i*n + d*r*j*m

/-- Interval propagation through the third determinant. -/
theorem third_box (a b d e f h i j l m n p q r s t : ℝ)
    (ha : 28082970 ≤ a ∧ a ≤ 28088972)
    (hb : 3389875 ≤ b ∧ b ≤ 3389876)
    (hd : 123671 ≤ d ∧ d ≤ 123672)
    (he : 68248063 ≤ e ∧ e ≤ 68254065)
    (hf : 23654751 ≤ f ∧ f ≤ 23654752)
    (hh : 5050939 ≤ h ∧ h ≤ 5050940)
    (hi : 94670730 ≤ i ∧ i ≤ 94676732)
    (hj : 14453306 ≤ j ∧ j ≤ 14453307)
    (hl : 22110293 ≤ l ∧ l ≤ 22110294)
    (hm : 101280105 ≤ m ∧ m ≤ 101286107)
    (hn : 48916420 ≤ n ∧ n ≤ 48916421)
    (hp : 19618778 ≤ p ∧ p ≤ 19618779)
    (hq : 111072073 ≤ q ∧ q ≤ 111072074)
    (hr : 333216220 ≤ r ∧ r ≤ 333216221)
    (hs : 444288293 ≤ s ∧ s ≤ 444288294)
    (ht : 444288293 ≤ t ∧ t ≤ 444288294)
    : 752055 * 10^24 ≤ third a b d e f h i j l m n p q r s t ∧
      third a b d e f h i j l m n p q r s t ≤ 760873 * 10^24 := by
  unfold third
  have v0 := product_box ha hf hs hp (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v1 := product_box ha hf hl ht (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v2 := product_box ha hr hj hp (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v3 := product_box ha hr hl hn (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v4 := product_box ha hh hj ht (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v5 := product_box ha hh hs hn (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v6 := product_box hb he hs hp (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v7 := product_box hb he hl ht (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v8 := product_box hb hr hi hp (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v9 := product_box hb hr hl hm (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v10 := product_box hb hh hi ht (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v11 := product_box hb hh hs hm (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v12 := product_box hq he hj hp (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v13 := product_box hq he hl hn (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v14 := product_box hq hf hi hp (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v15 := product_box hq hf hl hm (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v16 := product_box hq hh hi hn (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v17 := product_box hq hh hj hm (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v18 := product_box hd he hj ht (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v19 := product_box hd he hs hn (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v20 := product_box hd hf hi ht (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v21 := product_box hd hf hs hm (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v22 := product_box hd hr hi hn (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v23 := product_box hd hr hj hm (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  constructor <;> linarith only [v0, v1, v2, v3, v4, v5, v6, v7, v8, v9, v10, v11, v12, v13, v14, v15, v16, v17, v18, v19, v20, v21, v22, v23]

/-- The fourth determinant of the scaled system. -/
def fourth (a b c e f g i j k m n o q r s t : ℝ) : ℝ :=
  - a*f*k*t - a*f*s*o + a*g*j*t - a*g*s*n + a*r*j*o + a*r*k*n - b*e*k*t - b*e*s*o + b*g*i*t - b*g*s*m + b*r*i*o + b*r*k*m - c*e*j*t + c*e*s*n + c*f*i*t - c*f*s*m - c*r*i*n + c*r*j*m - q*e*j*o - q*e*k*n + q*f*i*o + q*f*k*m + q*g*i*n - q*g*j*m

/-- Interval propagation through the fourth determinant. -/
theorem fourth_box (a b c e f g i j k m n o q r s t : ℝ)
    (ha : 28082970 ≤ a ∧ a ≤ 28088972)
    (hb : 3389875 ≤ b ∧ b ≤ 3389876)
    (hc : 4188097 ≤ c ∧ c ≤ 4188098)
    (he : 68248063 ≤ e ∧ e ≤ 68254065)
    (hf : 23654751 ≤ f ∧ f ≤ 23654752)
    (hg : 32788765 ≤ g ∧ g ≤ 32788766)
    (hi : 94670730 ≤ i ∧ i ≤ 94676732)
    (hj : 14453306 ≤ j ∧ j ≤ 14453307)
    (hk : 73457025 ≤ k ∧ k ≤ 73457026)
    (hm : 101280105 ≤ m ∧ m ≤ 101286107)
    (hn : 48916420 ≤ n ∧ n ≤ 48916421)
    (ho : 46918808 ≤ o ∧ o ≤ 46918809)
    (hq : 111072073 ≤ q ∧ q ≤ 111072074)
    (hr : 333216220 ≤ r ∧ r ≤ 333216221)
    (hs : 444288293 ≤ s ∧ s ≤ 444288294)
    (ht : 444288293 ≤ t ∧ t ≤ 444288294)
    : 1086535 * 10^24 ≤ fourth a b c e f g i j k m n o q r s t ∧
      fourth a b c e f g i j k m n o q r s t ≤ 1118637 * 10^24 := by
  unfold fourth
  have v0 := product_box ha hf hk ht (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v1 := product_box ha hf hs ho (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v2 := product_box ha hg hj ht (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v3 := product_box ha hg hs hn (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v4 := product_box ha hr hj ho (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v5 := product_box ha hr hk hn (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v6 := product_box hb he hk ht (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v7 := product_box hb he hs ho (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v8 := product_box hb hg hi ht (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v9 := product_box hb hg hs hm (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v10 := product_box hb hr hi ho (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v11 := product_box hb hr hk hm (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v12 := product_box hc he hj ht (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v13 := product_box hc he hs hn (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v14 := product_box hc hf hi ht (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v15 := product_box hc hf hs hm (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v16 := product_box hc hr hi hn (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v17 := product_box hc hr hj hm (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v18 := product_box hq he hj ho (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v19 := product_box hq he hk hn (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v20 := product_box hq hf hi ho (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v21 := product_box hq hf hk hm (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v22 := product_box hq hg hi hn (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  have v23 := product_box hq hg hj hm (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  constructor <;> linarith only [v0, v1, v2, v3, v4, v5, v6, v7, v8, v9, v10, v11, v12, v13, v14, v15, v16, v17, v18, v19, v20, v21, v22, v23]

set_option maxHeartbeats 2000000 in
/-- Each compatible real moment matrix admits a zero-prime solution below 3.948. -/
theorem solution (a b c d e f g h i j k l m n o p q r s t : ℝ)
    (ha : 28082970 ≤ a ∧ a ≤ 28088972)
    (hb : 3389875 ≤ b ∧ b ≤ 3389876)
    (hc : 4188097 ≤ c ∧ c ≤ 4188098)
    (hd : 123671 ≤ d ∧ d ≤ 123672)
    (he : 68248063 ≤ e ∧ e ≤ 68254065)
    (hf : 23654751 ≤ f ∧ f ≤ 23654752)
    (hg : 32788765 ≤ g ∧ g ≤ 32788766)
    (hh : 5050939 ≤ h ∧ h ≤ 5050940)
    (hi : 94670730 ≤ i ∧ i ≤ 94676732)
    (hj : 14453306 ≤ j ∧ j ≤ 14453307)
    (hk : 73457025 ≤ k ∧ k ≤ 73457026)
    (hl : 22110293 ≤ l ∧ l ≤ 22110294)
    (hm : 101280105 ≤ m ∧ m ≤ 101286107)
    (hn : 48916420 ≤ n ∧ n ≤ 48916421)
    (ho : 46918808 ≤ o ∧ o ≤ 46918809)
    (hp : 19618778 ≤ p ∧ p ≤ 19618779)
    (hq : 111072073 ≤ q ∧ q ≤ 111072074)
    (hr : 333216220 ≤ r ∧ r ≤ 333216221)
    (hs : 444288293 ≤ s ∧ s ≤ 444288294)
    (ht : 444288293 ≤ t ∧ t ≤ 444288294)
    : ∃ x y z w : ℝ, 0 < x ∧ x < 3948/1000 ∧ 0 < y ∧ y < 3948/1000 ∧ 0 < z ∧ z < 3948/1000 ∧ 0 < w ∧ w < 3948/1000 ∧
      a*x - b*y + c*z - d*w = q ∧ e*x + f*y + g*z - h*w = r ∧
      i*x + j*y + k*z - l*w = s ∧ m*x + n*y - o*z + p*w = t := by
  have hden := den_box a b c d e f g h i j k l m n o p ha hb hc hd he hf hg hh hi hj hk hl hm hn ho hp
  have hfirst := first_box b c d f g h j k l n o p q r s t hb hc hd hf hg hh hj hk hl hn ho hp hq hr hs ht
  have hsecond := second_box a c d e g h i k l m o p q r s t ha hc hd he hg hh hi hk hl hm ho hp hq hr hs ht
  have hthird := third_box a b d e f h i j l m n p q r s t ha hb hd he hf hh hi hj hl hm hn hp hq hr hs ht
  have hfourth := fourth_box a b c e f g i j k m n o q r s t ha hb hc he hf hg hi hj hk hm hn ho hq hr hs ht
  have hp : 0 < den a b c d e f g h i j k l m n o p := by linarith only [hden]
  refine ⟨first b c d f g h j k l n o p q r s t / den a b c d e f g h i j k l m n o p,
    second a c d e g h i k l m o p q r s t / den a b c d e f g h i j k l m n o p,
    third a b d e f h i j l m n p q r s t / den a b c d e f g h i j k l m n o p,
    fourth a b c e f g i j k m n o q r s t / den a b c d e f g h i j k l m n o p, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · exact div_pos (by linarith only [hfirst]) hp
  · apply (div_lt_iff₀ hp).mpr
    linarith only [hfirst, hden]
  · exact div_pos (by linarith only [hsecond]) hp
  · apply (div_lt_iff₀ hp).mpr
    linarith only [hsecond, hden]
  · exact div_pos (by linarith only [hthird]) hp
  · apply (div_lt_iff₀ hp).mpr
    linarith only [hthird, hden]
  · exact div_pos (by linarith only [hfourth]) hp
  · apply (div_lt_iff₀ hp).mpr
    linarith only [hfourth, hden]
  all_goals
    field_simp [hp.ne']
    unfold den first second third fourth
    ring

#print axioms product_box
#print axioms den_box
#print axioms first_box
#print axioms second_box
#print axioms third_box
#print axioms fourth_box
#print axioms solution

end Conf2Round30.FourCells
