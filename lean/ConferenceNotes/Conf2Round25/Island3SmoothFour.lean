import Mathlib

/-!
# Smooth four-factor signs

The polynomial and endpoint comparisons are those in r25_four.json. The
sliding-integral argument establishing unimodality is external. The sign
of a single quarter mark needs only convexity and the support condition.
-/

namespace Conf2Round25.SmoothFour

/-- Lower bound for the normalized slope in the variable v = u^8. -/
theorem slope_lower {v : ℝ} (hv : 0 ≤ v) (h1 : v ≤ 1) :
    (1 - v)^3 ≤ 1 - 24/19*v + 2/7*v^6 - 3/133*v^20 := by
  have hp : 0 ≤ (1-v)^3 * (231*v + 294*v^2 + 322*v^3 + 315*v^4 + 273*v^5 +
      234*v^6 + 198*v^7 + 165*v^8 + 135*v^9 + 108*v^10 + 84*v^11 + 63*v^12 +
      45*v^13 + 30*v^14 + 18*v^15 + 9*v^16 + 3*v^17) := by
    have : 0 ≤ 1 - v := sub_nonneg.mpr h1
    positivity
  linarith only [hp]

/-- The endpoint at one fifth handles both ranges of the second part. -/
theorem endpoints :
    max ((24:ℚ)/19*(4/5)^8) (24/19*(2/9)) < (1-(4/5)^8)^3/2 ∧
    (1-((4:ℚ)/5)^8)^3/2 < 13/10*(2/9) := by
  norm_num [max_lt_iff]

/-- The two endpoint bounds suffice for a nonnegative unimodal second difference. -/
theorem four_sign (F : ℝ → ℝ) {c d m : ℝ}
    (hd : 0 ≤ F d) (he : F 0 ≤ F m) (hu : min (F 0) (F m) ≤ F c) :
    F 0 - F c - F d ≤ 0 := by
  rw [min_eq_left he] at hu
  linarith

/-- Two increments of a convex function give a nonnegative mixed difference. -/
theorem two_steps {g : ℝ → ℝ} (hg : ConvexOn ℝ Set.univ g)
    (x : ℝ) {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) :
    0 ≤ g x - g (x+a) - g (x+b) + g (x+a+b) := by
  rcases eq_or_lt_of_le ha with h | h
  · simp [← h]
  have hp : 0 < a+b := by linarith
  have h1 : b/(a+b) + a/(a+b) = 1 := by rw [← add_div, add_comm b, div_self hp.ne']
  have h2 : a/(a+b) + b/(a+b) = 1 := by rw [add_comm]; exact h1
  have p := hg.2 (Set.mem_univ x) (Set.mem_univ (x+a+b))
    (div_nonneg hb hp.le) (div_nonneg ha hp.le) h1
  have q := hg.2 (Set.mem_univ x) (Set.mem_univ (x+a+b))
    (div_nonneg ha hp.le) (div_nonneg hb hp.le) h2
  simp only [smul_eq_mul] at p q
  rw [show b/(a+b)*x+a/(a+b)*(x+a+b) = x+a by field_simp; ring] at p
  rw [show a/(a+b)*x+b/(a+b)*(x+a+b) = x+b by field_simp; ring] at q
  linarith only [p, q, congrArg (fun t => t * (g x + g (x+a+b))) h1]

/-- With x marked and d the largest remaining part, the d terms disappear.
A nonnegative mark can only decrease the four-part score. -/
theorem quarter_mark {g : ℝ → ℝ} (hg : ConvexOn ℝ Set.univ g)
    (hz : ∀ t, 1/2 ≤ t → g t = 0) {x a b d w : ℝ}
    (hx : 1/4 ≤ x) (ha : 0 ≤ a) (hb : 0 ≤ b) (had : a ≤ d) (hbd : b ≤ d)
    (hs : x+a+b+d=1) (hw : 0 ≤ w) :
    -w * (g x - g (x+a) - g (x+b) - g (x+d) + g (x+a+b) + g (x+a+d) +
      g (x+b+d) - g (x+a+b+d)) ≤ 0 := by
  rw [hz (x+d) (by linarith), hz (x+a+d) (by linarith),
    hz (x+b+d) (by linarith), hz (x+a+b+d) (by linarith)]
  simp only [sub_zero, add_zero]
  exact mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr hw) (two_steps hg x ha hb)

end Conf2Round25.SmoothFour
