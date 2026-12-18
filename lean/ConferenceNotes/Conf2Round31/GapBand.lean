import Mathlib.Tactic

/-!
# The gap at the quarter to third band

Scalar checks for r31_gapband. The reference simplex integrations are on paper.
-/

namespace Conf2Round31.GapBand

/-- Positive-series lower polynomial for log of the ratio (1+t)/(1-t). -/
def lo (t : ℚ) := 2*(t + t^3/3 + t^5/5 + t^7/7)

/-- Positive-series lower polynomial for the exponential. -/
def ex (x : ℚ) := 1+x+x^2/2+x^3/6+x^4/24+x^5/120+x^6/720+x^7/5040+x^8/40320

/-- The two logarithmic endpoint estimates and the smaller log for the mass. -/
theorem logs :
    lo (1/3) > 6931/10000 ∧
    2*(lo (1/3)+2*(1/3)^9/(9*(1-(1/3)^2))) < 13864/10000 ∧
    lo (1/9) > 223/1000 ∧ lo (569/4569) > 1/4 ∧
    ex (1235/1000) > 2000000/582087 ∧ ex (13/10) > 11/3 := by norm_num [lo, ex]

/-- The chord starts above the loss and bounds the other endpoint. -/
theorem chord :
    let x : ℚ := 477/2000
    (1/6)/(1/3-x)/(3/4-x) = 2000000/582087 ∧
    x*(1-x) > 18/100 ∧ (1235:ℚ)/1000 < 99/100*(1+1/4) ∧
    (13864:ℚ)/10000 < 99/100*(1+223/1000)+176/1000 ∧
    (99:ℚ)/100 + 176/1000 < 13864/10000 := by norm_num

/-- The single small mark can be split between the two recovery regions. -/
theorem split (s h r : ℝ) (hs : 0 ≤ s) (hh : 0 < h) (hr : 0 ≤ r)
    (hb : s ≤ r*(1+h)) :
    0 ≤ min s r ∧ min s r ≤ r ∧ 0 ≤ (s-min s r)/h ∧
    (s-min s r)/h ≤ r ∧ min s r + (s-min s r)/h*h = s := by
  refine ⟨le_min hs hr, min_le_right _ _, div_nonneg (sub_nonneg.mpr (min_le_left _ _)) hh.le,
    (div_le_iff₀ hh).2 ?_, ?_⟩
  · rcases le_total s r with hsr | hrs
    · rw [min_eq_left hsr, sub_self]
      exact mul_nonneg hr hh.le
    · rw [min_eq_right hrs]
      linarith
  · rw [div_mul_cancel₀ _ hh.ne']
    ring

/-- Summand for the integrated logarithmic lower bound. -/
def term (n : ℕ) : ℚ :=
  ((2:ℚ)^n + (1/3)^n + 2*(-1)^(n+1))/n *
  (((1/3)^n-(1/11)^n)/n - (1/11)^n*(13/10))/2

/-- First twelve terms suffice. -/
theorem mass :
    term 1 + term 2 + term 3 + term 4 + term 5 + term 6 + term 7 + term 8 +
    term 9 + term 10 + term 11 + term 12 > 31965/100000 := by norm_num [term]

/-- Loss from thinning pairs is charged once at each end. -/
theorem thinning (x y : ℝ) (hx : x ≤ 1) (hy : y ≤ 1) :
    1-x*y ≤ (1-x)+(1-y) := by nlinarith [mul_nonneg (sub_nonneg.mpr hx) (sub_nonneg.mpr hy)]

/-- Total composite budget strictly exceeds one. -/
theorem budget :
    (31965:ℚ)/100000 + 99/100*(6931/10000) -
      (176/1000)*(1/4-477/2000)/(2*(18/100)) = 9001771/9000000 ∧
    (9001771:ℚ)/9000000 > 1 := by norm_num

end Conf2Round31.GapBand
