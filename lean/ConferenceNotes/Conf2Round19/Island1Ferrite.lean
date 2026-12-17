import Mathlib

namespace Conf2Round19Island1Ferrite

open Real

/-- Round 18 target r18-003: the derivative of
`f d = 3 sqrt 2 J / (16 d^2) + S / sqrt d - R / (2 sqrt 2 d^2)` is
`-(1/(2 d^(3/2))) (S + (3J - 4R) (2d)^(-3/2))`, written with `d * sqrt d`. -/
theorem f_hasDerivAt (J S R d : ℝ) (hd : 0 < d) :
    HasDerivAt (fun d : ℝ => 3 * √2 * J / (16 * d ^ 2) + S / √d - R / (2 * √2 * d ^ 2))
      (-(1 / (2 * (d * √d))) * (S + (3 * J - 4 * R) / (2 * √2 * (d * √d)))) d := by
  have hs : 0 < √d := Real.sqrt_pos.mpr hd
  have h2 : 0 < √2 := Real.sqrt_pos.mpr (by norm_num)
  have hsq : √d * √d = d := Real.mul_self_sqrt hd.le
  have h22 : √2 * √2 = 2 := Real.mul_self_sqrt (by norm_num)
  have hsd : HasDerivAt (fun d : ℝ => √d) (1 / (2 * √d)) d := by
    simpa [one_div] using (Real.hasDerivAt_sqrt hd.ne')
  have h1 : HasDerivAt (fun d : ℝ => 3 * √2 * J / (16 * d ^ 2))
      (-(3 * √2 * J * (16 * (2 * d))) / (16 * d ^ 2) ^ 2) d := by
    have := (hasDerivAt_const d (3 * √2 * J)).div ((hasDerivAt_pow 2 d).const_mul 16) (by positivity)
    refine HasDerivAt.congr_deriv this ?_
    simp
  have h3 : HasDerivAt (fun d : ℝ => S / √d)
      (-(S * (1 / (2 * √d))) / (√d) ^ 2) d := by
    have := (hasDerivAt_const d S).div hsd hs.ne'
    refine HasDerivAt.congr_deriv this ?_
    simp
  have h4 : HasDerivAt (fun d : ℝ => R / (2 * √2 * d ^ 2))
      (-(R * (2 * √2 * (2 * d))) / (2 * √2 * d ^ 2) ^ 2) d := by
    have := (hasDerivAt_const d R).div ((hasDerivAt_pow 2 d).const_mul (2 * √2)) (by positivity)
    refine HasDerivAt.congr_deriv this ?_
    simp
  convert (h1.add h3).sub h4 using 1
  have hd0 : d ≠ 0 := hd.ne'
  have hs0 : √d ≠ 0 := hs.ne'
  have h20 : √2 ≠ 0 := h2.ne'
  have hsq2 : (√d) ^ 2 = d := by nlinarith
  have h22' : (√2) ^ 2 = 2 := by nlinarith
  rw [hsq2]
  field_simp
  ring_nf
  simp only [hsq2, h22']
  ring

/-- Round 18 target r18-003: `d ↦ sqrt (v/d) * (2 v d - 1)` has positive derivative
`sqrt v * (v / sqrt d + 1/(2 d sqrt d))` for `v, d > 0`. -/
theorem sqrt_ratio_hasDerivAt_pos (v d : ℝ) (hv : 0 < v) (hd : 0 < d) :
    HasDerivAt (fun d : ℝ => √(v / d) * (2 * v * d - 1))
      (√v * (v / √d + 1 / (2 * (d * √d)))) d ∧
    0 < √v * (v / √d + 1 / (2 * (d * √d))) := by
  have hs : 0 < √d := Real.sqrt_pos.mpr hd
  have hv' : 0 < √v := Real.sqrt_pos.mpr hv
  refine ⟨?_, by positivity⟩
  have hsd : HasDerivAt (fun d : ℝ => √d) (1 / (2 * √d)) d := by
    simpa [one_div] using (Real.hasDerivAt_sqrt hd.ne')
  have hg : HasDerivAt (fun d : ℝ => √v / √d) (-(√v * (1 / (2 * √d))) / (√d) ^ 2) d := by
    have := (hasDerivAt_const d (√v)).div hsd hs.ne'
    refine HasDerivAt.congr_deriv this ?_
    simp
  have hl : HasDerivAt (fun d : ℝ => 2 * v * d - 1) (2 * v) d := by
    simpa using ((hasDerivAt_id d).const_mul (2 * v)).sub_const 1
  have key : (fun d : ℝ => √(v / d) * (2 * v * d - 1))
      = fun d : ℝ => (√v / √d) * (2 * v * d - 1) := by
    funext x
    rw [Real.sqrt_div hv.le]
  rw [key]
  convert hg.mul hl using 1
  have hsq2 : (√d) ^ 2 = d := Real.sq_sqrt hd.le
  have hv2 : (√v) ^ 2 = v := Real.sq_sqrt hv.le
  have hs0 : √d ≠ 0 := hs.ne'
  have hd0 : d ≠ 0 := hd.ne'
  rw [hsq2]
  field_simp
  ring

end Conf2Round19Island1Ferrite
