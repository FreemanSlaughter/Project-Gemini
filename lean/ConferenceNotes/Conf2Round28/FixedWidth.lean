import Mathlib

/-!
# Fixed-width scalar checks
The analytic extension, Fourier bands and dilation estimates are in r28_fixedwidth.md.
-/

namespace Conf2Round28.FixedWidth

/-- The two displaced slope jumps preserve the affine profile past the second knot. -/
theorem jumps (z e : ℝ) :
    z - 4*(z-(1+e)) + 2*(z-(1+2*e)) = 2-z := by ring

/-- Subtract a multiple of the smoothing weights at the center. -/
theorem center (s w : ℝ) (hw : 0 < w) : s - s/w*w = 0 := by
  rw [div_mul_cancel₀ _ hw.ne', sub_self]

/-- At the optimal weight, the two terms in the exponent coincide. -/
theorem balanced (b r : ℝ) (_hb : 0 < b) (hr : r*r = 2) :
    (3 - b^2*(r/b) - 2/(r/b))/2 = 3/2 - r*b := by
  have h : r ≠ 0 := by intro he; rw [he] at hr; norm_num at hr
  field_simp
  nlinarith [congrArg (fun x : ℝ => b*b*x) hr, congrArg (fun x : ℝ => b*x) hr]

/-- Strict improvement of both older exponents, including the per-part envelope. -/
theorem rates (r : ℝ) (h : r*r = 2) :
    1/12 < 3/2-r ∧ 7/480 < 3/2-r*(21/20) := by
  have h' : r < 14143/10000 := by nlinarith [sq_nonneg (r-14143/10000)]
  constructor <;> linarith

/-- A factor two in frequency gains at least a factor two in the charged tail. -/
theorem dyadic (a : ℝ) (h : 0 ≤ a) : -2 + (1-a) ≤ -1 := by linarith

/-- Closed form of the reciprocal exponent at b=1. -/
theorem inverse (r : ℝ) (h : r*r = 2) : (3/2-r)*(6+4*r)=1 := by nlinarith

end Conf2Round28.FixedWidth
