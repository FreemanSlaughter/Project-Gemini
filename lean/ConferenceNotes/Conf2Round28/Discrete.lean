import Mathlib

/-!
# Full-simplex four-mode certificate with discrete harmonics

The real inequalities cover interpolation, Laplace truncation and the
conditional density implication. Numeric component estimates come from
r28_discrete.md and its integer replays. Fourier inversion, the coefficient
enumerations and the four-mode hypothesis are external.
-/

namespace Conf2Round28.Discrete

/-- Error when the interpolated function is divided by its positive argument. -/
theorem chord_error (l r j t : ℝ) (hj : 0 < j) (ht : 0 ≤ t) (hu : t ≤ 1) :
    ((1-t)*j*l + t*(j+1)*r)/(j+t) ≤
    (1-t)*l + t*r + max 0 (r-l)/(4*j) := by
  have h : t*(1-t) ≤ 1/4 := by nlinarith [sq_nonneg (t - 1/2)]
  have h1 : 0 ≤ t*(1-t) := mul_nonneg ht (by linarith)
  have h2 : t*(1-t)*(r-l) ≤ 1/4 * max 0 (r-l) :=
    (mul_le_mul_of_nonneg_left (le_max_right _ _) h1).trans
      (mul_le_mul_of_nonneg_right h (le_max_left _ _))
  have den : 0 < j+t := by linarith
  have h3 : t*(1-t)*(r-l)/(j+t) ≤ 1/4 * max 0 (r-l)/j :=
    div_le_div₀ (by positivity) h2 hj (by linarith)
  calc
    _ = (1-t)*l + t*r + t*(1-t)*(r-l)/(j+t) := by field_simp; ring
    _ ≤ (1-t)*l + t*r + (1/4 * max 0 (r-l))/j := by gcongr
    _ = _ := by ring

/-- Antiderivative underlying the two periodic interval weights. -/
theorem weights (l r z w : ℝ) :
    l*z + (l*(w-z) + z*(r-l))/2 + (r-l)*(w-z)/3 =
      (l*(2*z+w) + r*(z+2*w))/6 := by ring

/-- The exponential atom at the Laplace cutoff covers the discarded kernel. -/
theorem laplace_endpoint (u U : ℝ) (h : 0 < U) (hU : U ≤ u) :
    (1+5/(4*U)*u)/u^2 ≤ (9/4)/U^2 := by
  have hu : 0 < u := by linarith
  have hp := mul_nonneg (sub_nonneg.mpr hU) (show 0 ≤ 9*u+4*U by positivity)
  field_simp
  nlinarith

/-- A sample may be displaced by a quarter of a unit for the cubic denominator. -/
theorem displacement (u v : ℝ) (hu : 3000 ≤ u) (hv : v ≤ u+1/4) :
    v ≤ (12001/12000)*u := by linarith

set_option exponentiation.threshold 600 in
/-- Rational-power upper root for the untwisted tail at U = 3000. -/
theorem power :
    (1/2400 : ℚ)^363 ≤ (549271/156250000 : ℚ)^500 := by
  norm_num

/-- All odd lengths above sample number 6000, after the Laplace estimate. -/
theorem high :
    (421/20 : ℚ)/(4*(14142/10000)) * (12001/12000)^3 * (96/10) *
      (549271/156250000) * (500/363+36/25) < 35389779/10^8 := by norm_num

/-- Four band upper bounds, remaining samples and the infinite remainder. -/
theorem tail :
    (350748986 + 148388718 + 44466227 + 15559090 + 175450632 + 35389779 : ℚ) /
      10^8 = 770003432/10^8 := by norm_num

/-- Combine the absolute and signed bounds at the same cutoff. -/
theorem charge (C c₃ c₅ B S : ℝ) (hc : C ≤ c₃+c₅+(B+S)/2)
    (h3 : c₃ ≤ 6906942/10^6) (h5 : c₅ ≤ 2078156/10^6)
    (hb : B ≤ 770003432/10^8) (hs : S ≤ 674578/10^6) :
    C ≤ 41163763/3125000 := by linarith

/-- The guaranteed ratio and the failing higher comparison. -/
theorem ratio :
    (27768018/10^6 : ℚ)/(41163763/3125000) = 347100225/164655052 ∧
    (21080447/10^7 : ℚ) < 347100225/164655052 ∧
    (347100225/164655052 : ℚ) < 210805/10^5 := by norm_num

/-- Positivity below the ratio given the projected density inequality. -/
theorem force (a M E C : ℝ) (hm : 0 ≤ M) (hm' : M < 347100225/164655052)
    (he : 27768018/10^6 ≤ E) (hc : C ≤ 41163763/3125000)
    (hp : E ≤ 17*Real.sqrt 2*a + M*C) : 0 < a := by
  by_contra! h
  have hz := mul_nonpos_of_nonneg_of_nonpos (show 0 ≤ 17*Real.sqrt 2 by positivity) h
  linarith [mul_le_mul_of_nonneg_left hc hm]

/-- At cap two the projected inequality gives a quantitative floor. -/
theorem cap_two (a E C : ℝ) (he : 27768018/10^6 ≤ E) (hc : C ≤ 41163763/3125000)
    (hp : E ≤ 17*Real.sqrt 2*a + 2*C) : 5919/100000 < a := by
  have hs : Real.sqrt 2 < 14143/10000 := by
    nlinarith [Real.sq_sqrt (show (0 : ℝ) ≤ 2 by norm_num)]
  by_contra! h
  have hz := mul_le_mul_of_nonneg_left h (show 0 ≤ 17*Real.sqrt 2 by positivity)
  linarith

#print axioms chord_error
#print axioms weights
#print axioms laplace_endpoint
#print axioms displacement
#print axioms power
#print axioms high
#print axioms tail
#print axioms charge
#print axioms ratio
#print axioms force
#print axioms cap_two

end Conf2Round28.Discrete
