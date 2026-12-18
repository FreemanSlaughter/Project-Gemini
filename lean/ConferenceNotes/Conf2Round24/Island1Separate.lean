import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! Scalar implications for the continuum first frequency. Geometry and
integration are separate inputs. -/
namespace Conf2Round24Separate

/-- A nonnegative slack against the pointwise cap controls signed loss. -/
theorem slack {q b t : ℝ} (h : q ≤ b) (hb : 0 ≤ b)
    (lo : 44/75 ≤ t) (hi : t ≤ 5/4) :
    44/75 * b - 5/4 * (b-q) ≤ t*q := by
  nlinarith [mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr hi),
    mul_nonneg hb (sub_nonneg.mpr lo)]

/-- Estimate for the other even lengths, with the geometric tail. -/
theorem even_bound :
    3*(11/7:ℝ)^4/144 + 3*(11/7:ℝ)^6/(720*120)*(100/99) < 1277/10000 := by
  norm_num

/-- A nonnegative first frequency forces a positive singleton value. -/
theorem separate {p R b o e u v : ℝ} (hb : b ≤ 1076/1000)
    (ho : 44/75*b - 5/4*(b-(1-p)) ≤ o)
    (he : e ≤ 19185/100000) (hu : u ≤ 5/2 * (1/15))
    (hv : v ≤ 1277/10000) (hR : R ≤ -o+e+u+v) :
    R < 5/4*p - 1/20 := by
  linarith

/-- The numerical implication including the strict endpoint. -/
theorem force {p R : ℝ} (hR : 0 ≤ R) (h : R < 5/4*p - 1/20) :
    1/25 < p := by linarith

/-- The combination of one low-subset identity with the two geometric bounds.
Here d is the off-band pair integral and t the signed band correction. -/
theorem pair_gate {p b o e d t g : ℝ} (hb : b ≤ 1076/1000)
    (ho : 44/75*b - 5/4*(b-g) ≤ o)
    (he : e ≤ 19185/100000)
    (hI : d + t + o - e - 5/4 * (p - 1 + g) = 0) :
    d + t ≤ 5/4*p - 103321/300000 ∧
    (-8/25 ≤ d + t → 19/1000 < p) := by
  constructor
  · linarith
  · intro h
    linarith

/-- One fiftieth is out of reach at the rounded scalar endpoints. -/
theorem pair_red : ((103321/300000:ℚ) - 8/25)/(5/4) < 1/50 := by norm_num

end Conf2Round24Separate
