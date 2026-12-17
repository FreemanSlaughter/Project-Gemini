import Mathlib

namespace Conf2Round15Island1Quorum

/-- R14 I1 055/059: the exponents `.5715`, `.5717` exceed `4/7`. -/
theorem alpha_exceeds_four_sevenths : (4 / 7 : ℚ) < 5715 / 10000 ∧ (4 / 7 : ℚ) < 5717 / 10000 := by
  norm_num

/-- Rime R15 002: the arithmetic of R14 I1 056 at `r = .28575`:
`144 r - 41 = .148`, and `3 * .00175 = .00525 < .01013525`. -/
theorem r28575_arithmetic :
    144 * (28575 / 100000 : ℚ) - 41 = 148 / 1000 ∧
      3 * (175 / 100000 : ℚ) = 525 / 100000 ∧ (525 / 100000 : ℚ) < 1013525 / 100000000 := by
  norm_num

/-- Rime R15 029 item 4: the conditional `alpha = 5722/10000 > 4/7` inequalities
(R14 I1 056/059/018) at `r = 2861/10000`, `rho = 3569/10000`, `sigma = 35694/100000`. -/
theorem alpha_5722_inequalities :
    let r : ℚ := 2861 / 10000
    let rho : ℚ := 3569 / 10000
    let sigma : ℚ := 35694 / 100000
    let d : ℚ := 4 * r - 1
    let e : ℚ := (r - 1 / 3 + rho * d) / (rho - 1 / 3)
    let t : ℚ := (1 - e) / 3
    4 / 7 < 2 * r ∧ 1 / 3 < rho ∧ rho < sigma ∧ r + 2 * sigma < 1 ∧ d = 1444 / 10000 ∧
      e < 18260 / 100000 ∧ 27246 / 100000 < t ∧ r - t < (1 - 3 * r) * (3 / 8) * t := by
  intro r rho sigma d e t
  simp only [r, rho, sigma, d, e, t]
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Rime R15 029 item 4: `27 (1/24 - (3/100)^2 / 2) = 22257/20000 > 111/100`. -/
theorem r028_margin : 27 * (1 / 24 - (3 / 100 : ℚ) ^ 2 / 2) = 22257 / 20000 ∧
    (111 / 100 : ℚ) < 22257 / 20000 := by
  norm_num

/-- Rime R15 029 item 2: golden-ratio margins for R15 023/024. -/
theorem golden_margins (d : ℝ) :
    let phi : ℝ := (1 + Real.sqrt 5) / 2
    (phi + d) ^ 2 - 1 - (phi + d) = Real.sqrt 5 * d + d ^ 2 ∧
      2 < 3 * Real.sqrt 5 ∧ 0 < 1 / Real.sqrt 2 - Real.sqrt 5 / 10 := by
  intro phi
  have h5 : Real.sqrt 5 ^ 2 = 5 := Real.sq_sqrt (by norm_num)
  have h5p : 0 < Real.sqrt 5 := Real.sqrt_pos.mpr (by norm_num)
  have h2p : 0 < Real.sqrt 2 := Real.sqrt_pos.mpr (by norm_num)
  have h2 : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  refine ⟨?_, ?_, ?_⟩
  · simp only [phi]; nlinarith [h5]
  · nlinarith [h5, h5p]
  · have : Real.sqrt 5 / 10 < 1 / Real.sqrt 2 := by
      rw [div_lt_div_iff₀ (by norm_num) h2p]
      nlinarith [h5, h5p, h2, h2p]
    linarith

/-- Rime R15 029 item 1: the Moebius modulus identity
`|q - v|^2 - |1 - q v|^2 = (q^2 - 1)(1 - |v|^2)` for real `q`. -/
theorem mobius_modulus (q : ℝ) (v : ℂ) :
    Complex.normSq ((q : ℂ) - v) - Complex.normSq (1 - (q : ℂ) * v)
      = (q ^ 2 - 1) * (1 - Complex.normSq v) := by
  simp only [Complex.normSq_apply, Complex.sub_re, Complex.sub_im, Complex.ofReal_re,
    Complex.ofReal_im, Complex.mul_re, Complex.mul_im, Complex.one_re, Complex.one_im]
  ring

end Conf2Round15Island1Quorum
