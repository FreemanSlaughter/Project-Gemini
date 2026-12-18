import Mathlib

/-!
# Transfer of the signed Laplace bound to four discrete harmonics

The pointwise majorant, integrals and the finite numerical enclosures in
r29_screen and r28_tight are inputs. We prove the rational kernel expansion,
transfer and conditional threshold in r30_far.
-/

namespace Conf2Round30.SignedScreen

/-- Expand the coefficient to two signed moments before taking absolute values. -/
theorem two_moments (x z : ℝ) (h : 1 - z*x ≠ 0) :
    x / (1 - z*x) = x + z*x^2 + z^2*x^3 / (1 - z*x) := by
  apply (div_eq_iff h).mpr
  rw [add_mul, div_mul_cancel₀ _ h]
  ring

/-- The affine term is controlled by its endpoints. -/
theorem affine_bound (a b z d : ℝ) (hd : 0 < d) (hz : 0 ≤ z) (hu : z ≤ 1/d) :
    |a+z*b| ≤ max |a| |a+b/d| := by
  have h : z*d ≤ 1 := (le_div_iff₀ hd).mp hu
  have hn : 0 ≤ z*d := mul_nonneg hz hd.le
  have iden : a+z*b = (1-z*d)*a + z*d*(a+b/d) := by
    field_simp
    ring
  rw [iden]
  refine (abs_add_le _ _).trans ?_
  rw [abs_mul, abs_mul, abs_of_nonneg (sub_nonneg.mpr h), abs_of_nonneg hn]
  have h₁ := mul_le_mul_of_nonneg_left (le_max_left |a| |a+b/d|) (sub_nonneg.mpr h)
  have h₂ := mul_le_mul_of_nonneg_left (le_max_right |a| |a+b/d|) hn
  linarith only [h₁, h₂]

/-- The signed second and fourth moments and absolute sixth moment of the four modes. -/
theorem moments :
    (19 - 21*3^2 + 4*5^2 - 2*7^2 : ℤ) = -168 ∧
    (19 - 21*3^4 + 4*5^4 - 2*7^4 : ℤ) = -3984 ∧
    (19 + 21*3^6 + 4*5^6 + 2*7^6 : ℤ) = 313126 := by
  norm_num

/-- Reprice the common Laplace integral at frequency cutoff 3000. -/
theorem far :
    (199987/20000000 : ℝ) * (125/1001) *
      (168 + 3984/144000000 + 313126/(144000000*(144000000-49))) ≤
      20977661/10^8 := by
  norm_num

/-- Add the old finite samples and the new high-frequency estimate. -/
theorem charge (C T : ℝ) (ht : T ≤ 20977661/10^8)
    (hc : C ≤ 687074156/10^8 + 2078156/10^6 +
      ((350748986+218901225+145853747)/10^8 + T + 674578/10^6)/2) :
    C ≤ 2593718931/200000000 := by
  linarith

/-- The exact ratio clears 2.14117402 and misses the 2.142 control. -/
theorem ratio :
    (27768018/10^6 : ℝ) / (2593718931/200000000) = 1851201200/864572977 ∧
    (214117402/10^8 : ℝ) < 1851201200/864572977 ∧
    (1851201200/864572977 : ℝ) < 2142/1000 := by
  norm_num

/-- Below the ratio the projected inequality forces positive mass. -/
theorem force (a M C : ℝ) (hm : 0 ≤ M) (hu : M < 1851201200/864572977)
    (hc : C ≤ 2593718931/200000000)
    (hp : 27768018/10^6 ≤ 17*Real.sqrt 2*a + M*C) : 0 < a := by
  by_contra! h
  have hz := mul_nonpos_of_nonneg_of_nonpos (show 0 ≤ 17*Real.sqrt 2 by positivity) h
  linarith [mul_le_mul_of_nonneg_left hc hm]

/-- The conditional mass floor at cap two. -/
theorem cap_two (a C : ℝ) (hc : C ≤ 2593718931/200000000)
    (hp : 27768018/10^6 ≤ 17*Real.sqrt 2*a + 2*C) : 7615243/10^8 < a := by
  have hs : Real.sqrt 2 < 1414213562374/10^12 := by
    nlinarith [Real.sq_sqrt (show (0 : ℝ) ≤ 2 by norm_num)]
  by_contra! h
  linarith [mul_le_mul_of_nonneg_left h (show 0 ≤ 17*Real.sqrt 2 by positivity)]

#print axioms two_moments
#print axioms affine_bound
#print axioms moments
#print axioms far
#print axioms charge
#print axioms ratio
#print axioms force
#print axioms cap_two

end Conf2Round30.SignedScreen
