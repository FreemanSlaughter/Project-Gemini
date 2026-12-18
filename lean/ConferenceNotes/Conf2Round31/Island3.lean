import Mathlib

/-!
# Round 31, Island 3: algebraic Mellin moments `g_p`

Scope: this file certifies the displayed algebra and exact rational identities only.
The box-spline integral, the Fourier-coefficient integrals, the `C^+` enclosures and the
arithmetic evaluation at fixed shift two stay external.
-/

namespace Conf2Round31Island3Quorum

/-- The algebraic Mellin moment profile `g_p(s) = (1 - 2s)(1 - (2s)^p)`. -/
noncomputable def gP (p : ℕ) (s : ℝ) : ℝ := (1 - 2 * s) * (1 - (2 * s) ^ p)

/-- Expanded form of the profile: `(1 - 2s) - (2s)^p + (2s)^(p+1)`. -/
theorem gP_expand (p : ℕ) (s : ℝ) :
    gP p s = (1 - 2 * s) - (2 * s) ^ p + (2 * s) ^ (p + 1) := by
  unfold gP
  ring

/-- Boundary values: `g_p(0) = 1` for `p ≥ 1` and `g_p(1/2) = 0`. -/
theorem gP_boundary (p : ℕ) (hp : 1 ≤ p) : gP p 0 = 1 ∧ gP p (1 / 2) = 0 := by
  unfold gP
  constructor
  · have : (2 * (0 : ℝ)) ^ p = 0 := by
      rw [mul_zero]; exact zero_pow (by omega)
    rw [this]; ring
  · norm_num

/-- Double-zero factorization: `g_p(s) = (1 - 2s)^2 * ∑_{j<p} (2s)^j`. -/
theorem gP_factor (p : ℕ) (s : ℝ) :
    gP p s = (1 - 2 * s) ^ 2 * ∑ j ∈ Finset.range p, (2 * s) ^ j := by
  have h := geom_sum_mul (2 * s) p
  unfold gP
  linear_combination (1 - 2 * s) * h

/-- The profile is nonnegative on `[0, 1/2]`. -/
theorem gP_nonneg (p : ℕ) (s : ℝ) (h0 : 0 ≤ s) (h1 : s ≤ 1 / 2) : 0 ≤ gP p s := by
  rw [gP_factor]
  apply mul_nonneg (sq_nonneg _)
  apply Finset.sum_nonneg
  intro j _
  exact pow_nonneg (by linarith) j

/-- The derivative of `g_p` vanishes at `s = 1/2` (Appendix C.1 safe: a double zero). -/
theorem gP_deriv_half (p : ℕ) (hp : 1 ≤ p) : HasDerivAt (gP p) 0 (1 / 2) := by
  have h1 : HasDerivAt (fun s : ℝ => 1 - 2 * s) (-2) (1 / 2) := by
    simpa using ((hasDerivAt_id (1 / 2 : ℝ)).const_mul 2).const_sub 1
  have h2 : HasDerivAt (fun s : ℝ => 1 - (2 * s) ^ p) (-((p : ℝ) * (2 * (1 / 2)) ^ (p - 1) * 2))
      (1 / 2) := by
    have := (((hasDerivAt_id (1 / 2 : ℝ)).const_mul 2).pow p).const_sub 1
    simpa using this
  have h3 := h1.mul h2
  have e : ((-2 : ℝ) * (1 - (2 * (1 / 2)) ^ p)
      + (1 - 2 * (1 / 2)) * (-((p : ℝ) * (2 * (1 / 2)) ^ (p - 1) * 2))) = 0 := by
    norm_num
  rw [e] at h3
  exact h3

/-- On the giant triangle `x₁ ≥ 1/2` of the three-share simplex, with the box-spline value
`B₃(1/2) = x₂ x₃` given as input, `Q_{g_2} = 16 B₃ - 24 x₁x₂x₃` equals
`8 (2 - 3 x₁) x₂ x₃`, and `Q / (x₁ x₂ x₃) = 8 (2 / x₁ - 3)`. -/
theorem q_g2_giant_triangle (x₁ x₂ x₃ B : ℝ) (hB : B = x₂ * x₃)
    (h1 : x₁ ≠ 0) (h2 : x₂ ≠ 0) (h3 : x₃ ≠ 0) :
    (16 * B - 24 * (x₁ * x₂ * x₃) = 8 * (2 - 3 * x₁) * x₂ * x₃) ∧
    ((16 * B - 24 * (x₁ * x₂ * x₃)) / (x₁ * x₂ * x₃) = 8 * (2 / x₁ - 3)) := by
  subst hB
  constructor
  · ring
  · field_simp
    ring

/-- The closed-form Fourier coefficient numerator of `g_2` takes the values `12` for even `n`
and `-4` for odd `n`. -/
theorem g2_fourier_numerator (n : ℕ) :
    (8 * (-1 : ℚ) ^ n + 4 = if Even n then 12 else -4) := by
  rcases Nat.even_or_odd n with h | h
  · rw [if_pos h, h.neg_one_pow]; norm_num
  · rw [if_neg (Nat.not_even_iff_odd.mpr h), h.neg_one_pow]; norm_num

/-- The cubic form of `g_2`: `1 - 2s - 4s² + 8s³ = (1 - 2s)²(1 + 2s)`, whose third
derivative coefficient is `48 = 6 · 8`. -/
theorem g2_cubic_form (s : ℝ) :
    gP 2 s = 1 - 2 * s - 4 * s ^ 2 + 8 * s ^ 3 ∧ gP 2 s = (1 - 2 * s) ^ 2 * (1 + 2 * s) ∧
    (6 * 8 : ℝ) = 48 := by
  unfold gP
  refine ⟨by ring, by ring, by norm_num⟩


/-- Ink's scalar steps: `√2 < 17/12`, so `√2 - 3/2 < -1/12`. -/
theorem sqrt_two_exponent_gap : Real.sqrt 2 < 17 / 12 ∧ Real.sqrt 2 - 3 / 2 < -(1 / 12) := by
  have h : Real.sqrt 2 < 17 / 12 := by
    rw [Real.sqrt_lt' (by norm_num)]
    norm_num
  exact ⟨h, by linarith⟩

/-- Rational and natural scalar gates: `(18/17)^12 < 2` and `3 · 19 · 8192 < 2^19`. -/
theorem tent_scalar_gates :
    ((18 / 17 : ℚ) ^ 12 < 2) ∧ (3 * 19 * 8192 < 2 ^ 19) := by
  constructor <;> norm_num

/-- For `p > 1`, the exponent gap turns `p^(√2 - 3/2)` into the bound `p^(-1/12)`. -/
theorem tent_rpow_bound (p : ℝ) (hp : 1 < p) :
    p ^ (Real.sqrt 2 - 3 / 2) < p ^ (-(1 / 12 : ℝ)) := by
  apply Real.rpow_lt_rpow_of_exponent_lt hp
  exact sqrt_two_exponent_gap.2

/-- The threshold: with cap `M ≥ 1` and `p > (2^20 M)^12`, the lower bound
`1 - M 2^19 p^(-1/12)` exceeds `1/2`. -/
theorem tent_threshold (M p : ℝ) (hM : 1 ≤ M) (hp : (2 ^ 20 * M) ^ 12 < p) :
    1 / 2 < 1 - M * 2 ^ 19 * p ^ (-(1 / 12 : ℝ)) := by
  have hx : 0 < 2 ^ 20 * M := by positivity
  have hp0 : 0 < p := lt_trans (by positivity) hp
  have hlt : ((2 ^ 20 * M) ^ 12) ^ ((1 : ℝ) / 12) < p ^ ((1 : ℝ) / 12) :=
    Real.rpow_lt_rpow (by positivity) hp (by norm_num)
  have heq : ((2 ^ 20 * M) ^ 12) ^ ((1 : ℝ) / 12) = 2 ^ 20 * M := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul hx.le]
    norm_num
  rw [heq] at hlt
  have hq : 0 < p ^ ((1 : ℝ) / 12) := Real.rpow_pos_of_pos hp0 _
  have hneg : p ^ (-(1 / 12 : ℝ)) = (p ^ ((1 : ℝ) / 12))⁻¹ := by
    rw [Real.rpow_neg hp0.le]
  rw [hneg]
  have : M * 2 ^ 19 * (p ^ ((1 : ℝ) / 12))⁻¹ < 1 / 2 := by
    rw [← div_eq_mul_inv, div_lt_iff₀ hq]
    nlinarith
  linarith


/-- The truncated-power value of `B_3(1/2; x)` on the giant triangle, where only the four
subsets of `{2, 3}` contribute, equals `x₂ x₃`. This removes the external hypothesis used in
`q_g2_giant_triangle`. -/
theorem box_spline_B3_giant_triangle (x₂ x₃ : ℝ) :
    (1 / 2 : ℝ) * ((1 / 2) ^ 2 - (1 / 2 - x₂) ^ 2 - (1 / 2 - x₃) ^ 2
      + (1 / 2 - x₂ - x₃) ^ 2) = x₂ * x₃ := by
  ring

/-- Combined: with the truncated-power value in place of `B`, the giant-triangle value of
`Q_{g_2}` is `8 (2 - 3 x₁) x₂ x₃`, with no external input. -/
theorem q_g2_giant_triangle_derived (x₁ x₂ x₃ : ℝ) :
    16 * ((1 / 2 : ℝ) * ((1 / 2) ^ 2 - (1 / 2 - x₂) ^ 2 - (1 / 2 - x₃) ^ 2
      + (1 / 2 - x₂ - x₃) ^ 2)) - 24 * (x₁ * x₂ * x₃) = 8 * (2 - 3 * x₁) * x₂ * x₃ := by
  ring


/-- Reflection variable `u = 1 - 2s` for a share `s = log d / log n`. -/
noncomputable def uF (s : ℝ) : ℝ := 1 - 2 * s

/-- The odd companion polynomial `H_j(u) = u - u^j`. -/
noncomputable def hP (j : ℕ) (v : ℝ) : ℝ := v - v ^ j

/-- The finite-order observable `Z` on one prime factor (a prime): the Mobius-signed
divisor sum over `d = 1, p`. -/
noncomputable def zOne (m : ℕ) (b3 b5 : ℝ) : ℝ :=
  (1 / 2) * (uF 0 ^ (2 * m) - uF 1 ^ (2 * m))
    - (1 / 2) * (b3 * (hP 3 (uF 0) - hP 3 (uF 1)) + b5 * (hP 5 (uF 0) - hP 5 (uF 1)))

/-- `Z` on two prime factors with shares `x₁, x₂` (divisors `1, p, q, pq`). -/
noncomputable def zTwo (m : ℕ) (b3 b5 x₁ x₂ : ℝ) : ℝ :=
  (1 / 2) * (uF 0 ^ (2 * m) - uF x₁ ^ (2 * m) - uF x₂ ^ (2 * m) + uF 1 ^ (2 * m))
    - (1 / 2) * (b3 * (hP 3 (uF 0) - hP 3 (uF x₁) - hP 3 (uF x₂) + hP 3 (uF 1))
      + b5 * (hP 5 (uF 0) - hP 5 (uF x₁) - hP 5 (uF x₂) + hP 5 (uF 1)))

/-- `Z` on three prime factors with shares `x₁, x₂, x₃` (the eight squarefree divisors). -/
noncomputable def zThree (m : ℕ) (b3 b5 x₁ x₂ x₃ : ℝ) : ℝ :=
  (1 / 2) * (uF 0 ^ (2 * m) - uF x₁ ^ (2 * m) - uF x₂ ^ (2 * m) - uF x₃ ^ (2 * m)
      + uF (x₁ + x₂) ^ (2 * m) + uF (x₁ + x₃) ^ (2 * m) + uF (x₂ + x₃) ^ (2 * m)
      - uF 1 ^ (2 * m))
    - (1 / 2) * (b3 * (hP 3 (uF 0) - hP 3 (uF x₁) - hP 3 (uF x₂) - hP 3 (uF x₃)
        + hP 3 (uF (x₁ + x₂)) + hP 3 (uF (x₁ + x₃)) + hP 3 (uF (x₂ + x₃)) - hP 3 (uF 1))
      + b5 * (hP 5 (uF 0) - hP 5 (uF x₁) - hP 5 (uF x₂) - hP 5 (uF x₃)
        + hP 5 (uF (x₁ + x₂)) + hP 5 (uF (x₁ + x₃)) + hP 5 (uF (x₂ + x₃)) - hP 5 (uF 1)))

/-- `Z` vanishes on primes, for every order and every coefficient. -/
theorem z_vanishes_on_primes (m : ℕ) (hm : 1 ≤ m) (b3 b5 : ℝ) : zOne m b3 b5 = 0 := by
  unfold zOne uF hP
  have h1 : ((1 : ℝ) - 2 * 0) = 1 := by norm_num
  have h2 : ((1 : ℝ) - 2 * 1) = -1 := by norm_num
  rw [h1, h2]
  have : ((-1 : ℝ)) ^ (2 * m) = 1 := by
    rw [pow_mul]; norm_num
  rw [this]
  norm_num

/-- Degree-3 jewel on two prime factors: `Z^(3) = 4 x₁ x₂` (with `b₃ = 3/4`). -/
theorem z3_two_primes (x₁ x₂ : ℝ) (h : x₁ + x₂ = 1) : zTwo 1 (3 / 4) 0 x₁ x₂ = 4 * x₁ * x₂ := by
  have : x₂ = 1 - x₁ := by linarith
  subst this
  unfold zTwo uF hP
  ring

/-- Degree-3 jewel on three prime factors: `Z^(3) = 18 x₁ x₂ x₃` (with `b₃ = 3/4`). -/
theorem z3_three_primes (x₁ x₂ x₃ : ℝ) (h : x₁ + x₂ + x₃ = 1) :
    zThree 1 (3 / 4) 0 x₁ x₂ x₃ = 18 * x₁ * x₂ * x₃ := by
  have : x₃ = 1 - x₁ - x₂ := by linarith
  subst this
  unfold zThree uF hP
  ring

/-- Degree-5 titan on two prime factors: `Z^(5) = 8 x₁ x₂ (1 - 2 x₁ x₂)`
(with `b₃ = 3/8`, `b₅ = 16/25`). -/
theorem z5_two_primes (x₁ x₂ : ℝ) (h : x₁ + x₂ = 1) :
    zTwo 2 (3 / 8) (16 / 25) x₁ x₂ = 8 * x₁ * x₂ * (1 - 2 * x₁ * x₂) := by
  have : x₂ = 1 - x₁ := by linarith
  subst this
  unfold zTwo uF hP
  ring

/-- Degree-5 titan on three prime factors:
`Z^(5) = x₁ x₂ x₃ (9 + (256/5)(x₁² + x₂² + x₃²))`. -/
theorem z5_three_primes (x₁ x₂ x₃ : ℝ) (h : x₁ + x₂ + x₃ = 1) :
    zThree 2 (3 / 8) (16 / 25) x₁ x₂ x₃
      = x₁ * x₂ * x₃ * (9 + 256 / 5 * (x₁ ^ 2 + x₂ ^ 2 + x₃ ^ 2)) := by
  have : x₃ = 1 - x₁ - x₂ := by linarith
  subst this
  unfold zThree uF hP
  ring

/-- Nonnegativity of the four displayed `Z` values on nonnegative shares. -/
theorem z_values_nonneg (x₁ x₂ x₃ : ℝ) (h1 : 0 ≤ x₁) (h2 : 0 ≤ x₂) (h3 : 0 ≤ x₃)
    (h12 : x₁ + x₂ = 1) (h123 : x₁ + x₂ + x₃ = 1) :
    0 ≤ 4 * x₁ * x₂ ∧ 0 ≤ 18 * x₁ * x₂ * x₃ ∧ 0 ≤ 8 * x₁ * x₂ * (1 - 2 * x₁ * x₂) ∧
    0 ≤ x₁ * x₂ * x₃ * (9 + 256 / 5 * (x₁ ^ 2 + x₂ ^ 2 + x₃ ^ 2)) := by
  have hp : 0 ≤ x₁ * x₂ := mul_nonneg h1 h2
  have hq : x₁ * x₂ ≤ 1 / 4 := by nlinarith [sq_nonneg (x₁ - x₂)]
  refine ⟨by positivity, by positivity, ?_, by positivity⟩
  have : 0 ≤ 1 - 2 * x₁ * x₂ := by nlinarith
  have e : 8 * x₁ * x₂ * (1 - 2 * x₁ * x₂) = 8 * (x₁ * x₂) * (1 - 2 * x₁ * x₂) := by ring
  rw [e]
  exact mul_nonneg (by positivity) this

/-- Schur's inequality on the three-share simplex: `1 - 4 e₂ + 9 e₃ ≥ 0`. -/
theorem schur_three_shares (a b c : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (h : a + b + c = 1) : 0 ≤ 1 - 4 * (a * b + a * c + b * c) + 9 * (a * b * c) := by
  have e : 1 - 4 * (a * b + a * c + b * c) + 9 * (a * b * c)
      = a * (a - b) * (a - c) + b * (b - a) * (b - c) + c * (c - a) * (c - b) := by
    have key : a * (a - b) * (a - c) + b * (b - a) * (b - c) + c * (c - a) * (c - b)
        = (a + b + c) ^ 3 - 4 * (a + b + c) * (a * b + a * c + b * c) + 9 * (a * b * c) := by
      ring
    rw [key, h]
    ring
  rw [e]
  rcases le_total a b with h1 | h1 <;> rcases le_total b c with h2 | h2 <;>
    rcases le_total a c with h3 | h3 <;>
    nlinarith [mul_nonneg ha hb, mul_nonneg hb hc, mul_nonneg ha hc,
      mul_nonneg (sub_nonneg.2 h1) (sub_nonneg.2 h2), mul_nonneg (sub_nonneg.2 h1) (sub_nonneg.2 h3),
      mul_nonneg (sub_nonneg.2 h2) (sub_nonneg.2 h3), sq_nonneg (a - b), sq_nonneg (b - c),
      sq_nonneg (a - c)]

/-- Scalar gates for the degree-5 observable: the prime budget `4 - 4 (16/25) - 2 (3/8)` is
`69/100`, and `2/5 < (16/25)^2` (so `√(2/5) < 16/25`). -/
theorem z5_budget_and_ball_scalar :
    (4 - 4 * (16 / 25 : ℚ) - 2 * (3 / 8) = 69 / 100) ∧ ((2 / 5 : ℚ) < (16 / 25) ^ 2) := by
  constructor <;> norm_num


/-- Schur-Mellin `Q_3` on the giant region `x₁ ≥ 1/2`:
`x₂x₃(2 - (9/2)x₁) ≤ -(1/4) x₂ x₃ ≤ 0`. -/
theorem schur_mellin_q3_giant (x₁ x₂ x₃ : ℝ) (h1 : 1 / 2 ≤ x₁) (h2 : 0 ≤ x₂) (h3 : 0 ≤ x₃) :
    x₂ * x₃ * (2 - 9 / 2 * x₁) ≤ -(1 / 4) * (x₂ * x₃) ∧ -(1 / 4) * (x₂ * x₃) ≤ 0 := by
  have hp : 0 ≤ x₂ * x₃ := mul_nonneg h2 h3
  constructor <;> nlinarith

/-- Schur-Mellin `Q_3` on the balanced region (shares summing to one):
`2 e₂ - 1/2 - (9/2) e₃ = -(1/2)(1 - 4 e₂ + 9 e₃) ≤ 0`, by Schur's inequality. -/
theorem schur_mellin_q3_balanced (a b c : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (h : a + b + c = 1) :
    (2 * (a * b + a * c + b * c) - 1 / 2 - 9 / 2 * (a * b * c)
      = -(1 / 2) * (1 - 4 * (a * b + a * c + b * c) + 9 * (a * b * c))) ∧
    2 * (a * b + a * c + b * c) - 1 / 2 - 9 / 2 * (a * b * c) ≤ 0 := by
  have hs := schur_three_shares a b c ha hb hc h
  constructor
  · ring
  · nlinarith

/-- Case 1 of the `Q_5` proof (`x₁` the largest share): `∑ xᵢ² - 1/4 ≤ x₁ - 1/4`. -/
theorem q5_case1 (x₁ x₂ x₃ x₄ x₅ : ℝ) (h12 : x₂ ≤ x₁) (h23 : x₃ ≤ x₂) (h34 : x₄ ≤ x₃)
    (h45 : x₅ ≤ x₄) (h5 : 0 ≤ x₅) (hs : x₁ + x₂ + x₃ + x₄ + x₅ = 1) :
    x₁ ^ 2 + x₂ ^ 2 + x₃ ^ 2 + x₄ ^ 2 + x₅ ^ 2 - 1 / 4 ≤ x₁ - 1 / 4 := by
  have h4 : 0 ≤ x₄ := le_trans h5 h45
  have h3 : 0 ≤ x₃ := le_trans h4 h34
  have h2 : 0 ≤ x₂ := le_trans h3 h23
  have e : x₁ * (x₁ + x₂ + x₃ + x₄ + x₅) = x₁ := by rw [hs]; ring
  nlinarith [mul_nonneg (sub_nonneg.2 h12) h2, mul_nonneg (sub_nonneg.2 (le_trans h23 h12)) h3,
    mul_nonneg (sub_nonneg.2 (le_trans h34 (le_trans h23 h12))) h4,
    mul_nonneg (sub_nonneg.2 (le_trans h45 (le_trans h34 (le_trans h23 h12)))) h5]

/-- Case 2 (`x₁ + x₂ ≤ 1/2`): `∑ xᵢ² - 1/4 ≤ (2x₁ - 1)(4x₁ - 1)/4`, nonpositive for
`1/4 < x₁ < 1/2`. -/
theorem q5_case2 (x₁ x₂ x₃ x₄ x₅ : ℝ) (h12 : x₂ ≤ x₁) (h23 : x₃ ≤ x₂) (h34 : x₄ ≤ x₃)
    (h45 : x₅ ≤ x₄) (h5 : 0 ≤ x₅) (hs : x₁ + x₂ + x₃ + x₄ + x₅ = 1) (hx : x₁ < 1 / 2)
    (hq : 1 / 4 < x₁) (hp : x₁ + x₂ ≤ 1 / 2) :
    (x₁ ^ 2 + x₂ ^ 2 + x₃ ^ 2 + x₄ ^ 2 + x₅ ^ 2 - 1 / 4 ≤ (2 * x₁ - 1) * (4 * x₁ - 1) / 4) ∧
    (2 * x₁ - 1) * (4 * x₁ - 1) / 4 ≤ 0 := by
  have h4 : 0 ≤ x₄ := le_trans h5 h45
  have h3 : 0 ≤ x₃ := le_trans h4 h34
  have h2 : 0 ≤ x₂ := le_trans h3 h23
  constructor
  · nlinarith [mul_nonneg (sub_nonneg.2 h23) h3, mul_nonneg (sub_nonneg.2 (le_trans h34 h23)) h4,
      mul_nonneg (sub_nonneg.2 (le_trans h45 (le_trans h34 h23))) h5,
      mul_nonneg (sub_nonneg.2 hp) (by linarith : (0 : ℝ) ≤ 1 - x₁),
      mul_nonneg h2 (by linarith : (0 : ℝ) ≤ 1 - x₁)]
  · nlinarith

/-- Case 3 (`x₁ + x₂ > 1/2 ≥ x₁ + x₃`): one active pair, and the bound
`(x₁ - x₂)(2x₁ - 1)/2 ≤ 0`. -/
theorem q5_case3 (x₁ x₂ x₃ x₄ x₅ : ℝ) (h12 : x₂ ≤ x₁) (h23 : x₃ ≤ x₂) (h34 : x₄ ≤ x₃)
    (h45 : x₅ ≤ x₄) (h5 : 0 ≤ x₅) (hs : x₁ + x₂ + x₃ + x₄ + x₅ = 1) (hx : x₁ < 1 / 2)
    (hp : x₁ + x₃ ≤ 1 / 2) :
    (x₁ ^ 2 + x₂ ^ 2 + x₃ ^ 2 + x₄ ^ 2 + x₅ ^ 2 - 1 / 4 - (x₁ + x₂ - 1 / 2) ^ 2
      ≤ (x₁ - x₂) * (2 * x₁ - 1) / 2) ∧ (x₁ - x₂) * (2 * x₁ - 1) / 2 ≤ 0 := by
  have h4 : 0 ≤ x₄ := le_trans h5 h45
  have h3 : 0 ≤ x₃ := le_trans h4 h34
  have hr : x₃ + x₄ + x₅ = 1 - x₁ - x₂ := by linarith
  have hS : x₃ ^ 2 + x₄ ^ 2 + x₅ ^ 2 ≤ x₃ * (1 - x₁ - x₂) := by
    rw [← hr]
    nlinarith [mul_nonneg (sub_nonneg.2 h34) h4, mul_nonneg (sub_nonneg.2 (le_trans h45 h34)) h5]
  have hT : x₃ * (1 - x₁ - x₂) ≤ (1 / 2 - x₁) * (1 - x₁ - x₂) :=
    mul_le_mul_of_nonneg_right (by linarith) (by linarith)
  constructor
  · nlinarith [hS, hT]
  · nlinarith [mul_nonneg (sub_nonneg.2 h12) (by linarith : (0 : ℝ) ≤ 1 / 2 - x₁)]

/-- Case 4 (`x₁ + x₃ > 1/2 ≥ x₁ + x₄`, `x₂ + x₃ ≤ 1/2`): two active pairs, and the bound
`(1 - 2x₁)(2x₂ + 2x₃ - 1)/4 ≤ 0`. -/
theorem q5_case4 (x₁ x₂ x₃ x₄ x₅ : ℝ) (h12 : x₂ ≤ x₁) (h23 : x₃ ≤ x₂) (h34 : x₄ ≤ x₃)
    (h45 : x₅ ≤ x₄) (h5 : 0 ≤ x₅) (hs : x₁ + x₂ + x₃ + x₄ + x₅ = 1) (hx : x₁ < 1 / 2)
    (hp : x₂ + x₃ ≤ 1 / 2) (hq : x₁ + x₄ ≤ 1 / 2) :
    (x₁ ^ 2 + x₂ ^ 2 + x₃ ^ 2 + x₄ ^ 2 + x₅ ^ 2 - 1 / 4 - (x₁ + x₂ - 1 / 2) ^ 2
      - (x₁ + x₃ - 1 / 2) ^ 2 ≤ (1 - 2 * x₁) * (2 * x₂ + 2 * x₃ - 1) / 4) ∧
    (1 - 2 * x₁) * (2 * x₂ + 2 * x₃ - 1) / 4 ≤ 0 := by
  have h4 : 0 ≤ x₄ := le_trans h5 h45
  have hr : x₄ + x₅ = 1 - x₁ - x₂ - x₃ := by linarith
  have hS : x₄ ^ 2 + x₅ ^ 2 ≤ x₄ * (1 - x₁ - x₂ - x₃) := by
    rw [← hr]
    nlinarith [mul_nonneg (sub_nonneg.2 h45) h5]
  have hT : x₄ * (1 - x₁ - x₂ - x₃) ≤ (1 / 2 - x₁) * (1 - x₁ - x₂ - x₃) :=
    mul_le_mul_of_nonneg_right (by linarith) (by linarith)
  constructor
  · nlinarith [hS, hT]
  · nlinarith [mul_nonneg (sub_nonneg.2 hp) (by linarith : (0 : ℝ) ≤ 1 - 2 * x₁)]

/-- Case 5 (three active pairs): the exact identity
`∑ xᵢ² - 1/4 - ∑ (xᵢ + xⱼ - 1/2)² = -2 x₄ x₅` for the pairs among `x₁, x₂, x₃`. -/
theorem q5_case5 (x₁ x₂ x₃ x₄ x₅ : ℝ) (hs : x₁ + x₂ + x₃ + x₄ + x₅ = 1) :
    x₁ ^ 2 + x₂ ^ 2 + x₃ ^ 2 + x₄ ^ 2 + x₅ ^ 2 - 1 / 4 - (x₁ + x₂ - 1 / 2) ^ 2
      - (x₁ + x₃ - 1 / 2) ^ 2 - (x₂ + x₃ - 1 / 2) ^ 2 = -2 * x₄ * x₅ := by
  have : x₅ = 1 - x₁ - x₂ - x₃ - x₄ := by linarith
  subst this
  ring

/-- Case 6 (pairs `(1,2), (1,3), (1,4)` active, `x₁ + x₅ ≤ 1/2`): the exact identity
`LHS = -(1/2 - x₁) x₅ - x₅ (1 - 2x₁ - 2x₅)/2`, hence the bound `-(1/2 - x₁) x₅ ≤ 0`. -/
theorem q5_case6 (x₁ x₂ x₃ x₄ x₅ : ℝ) (h5 : 0 ≤ x₅) (hs : x₁ + x₂ + x₃ + x₄ + x₅ = 1)
    (hx : x₁ < 1 / 2) (hq : x₁ + x₅ ≤ 1 / 2) :
    (x₁ ^ 2 + x₂ ^ 2 + x₃ ^ 2 + x₄ ^ 2 + x₅ ^ 2 - 1 / 4 - (x₁ + x₂ - 1 / 2) ^ 2
      - (x₁ + x₃ - 1 / 2) ^ 2 - (x₁ + x₄ - 1 / 2) ^ 2
      = -(1 / 2 - x₁) * x₅ - x₅ * (1 - 2 * x₁ - 2 * x₅) / 2) ∧
    (x₁ ^ 2 + x₂ ^ 2 + x₃ ^ 2 + x₄ ^ 2 + x₅ ^ 2 - 1 / 4 - (x₁ + x₂ - 1 / 2) ^ 2
      - (x₁ + x₃ - 1 / 2) ^ 2 - (x₁ + x₄ - 1 / 2) ^ 2 ≤ -(1 / 2 - x₁) * x₅) ∧
    -(1 / 2 - x₁) * x₅ ≤ 0 := by
  have e : x₁ ^ 2 + x₂ ^ 2 + x₃ ^ 2 + x₄ ^ 2 + x₅ ^ 2 - 1 / 4 - (x₁ + x₂ - 1 / 2) ^ 2
      - (x₁ + x₃ - 1 / 2) ^ 2 - (x₁ + x₄ - 1 / 2) ^ 2
      = -(1 / 2 - x₁) * x₅ - x₅ * (1 - 2 * x₁ - 2 * x₅) / 2 := by
    have : x₄ = 1 - x₁ - x₂ - x₃ - x₅ := by linarith
    subst this
    ring
  have hnn : 0 ≤ x₅ * (1 - 2 * x₁ - 2 * x₅) / 2 :=
    div_nonneg (mul_nonneg h5 (by linarith)) (by norm_num)
  refine ⟨e, ?_, ?_⟩
  · rw [e]; linarith
  · nlinarith [mul_nonneg (by linarith : (0 : ℝ) ≤ 1 / 2 - x₁) h5]

/-- Case 7 (all four pairs with `x₁` active): the exact identity
`∑ xᵢ² - 1/4 - ∑_{j=2}^5 (x₁ + xⱼ - 1/2)² = -(1/2 - x₁)²`. -/
theorem q5_case7 (x₁ x₂ x₃ x₄ x₅ : ℝ) (hs : x₁ + x₂ + x₃ + x₄ + x₅ = 1) :
    x₁ ^ 2 + x₂ ^ 2 + x₃ ^ 2 + x₄ ^ 2 + x₅ ^ 2 - 1 / 4 - (x₁ + x₂ - 1 / 2) ^ 2
      - (x₁ + x₃ - 1 / 2) ^ 2 - (x₁ + x₄ - 1 / 2) ^ 2 - (x₁ + x₅ - 1 / 2) ^ 2
      = -(1 / 2 - x₁) ^ 2 := by
  have : x₅ = 1 - x₁ - x₂ - x₃ - x₄ := by linarith
  subst this
  ring


/-- Exact rational ratio gates for the four Widder exponential-tent arms, and the Selberg-gap
bounds `4 / ratio` for arms 3 and 4. -/
theorem widder_arm_ratio_gates :
    ((442 / 100 : ℚ) < 5710591189 / 1289382064) ∧ ((1964 / 100 : ℚ) < 3306319264 / 168293431) ∧
    ((2138 / 10 : ℚ) < 1316378252 / 6155993) ∧ ((10185 : ℚ) < 19997341712 / 1963315) ∧
    (4 / (1316378252 / 6155993 : ℚ) < 188 / 10000) ∧
    (4 / (19997341712 / 1963315 : ℚ) < 4 / 10000) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num


/-- Ink's first-variation multipliers: `2^19 (3 + 12) < 2^23` and
`2^19 (1 + 12 + 144) < 2^27`. -/
theorem inkjet_multiplier_gates :
    (2 ^ 19 * (3 + 12) < 2 ^ 23) ∧ (2 ^ 19 * (1 + 12 + 144) < 2 ^ 27) := by
  constructor <;> norm_num

/-- With the choice `b = 2^(-24) / M`, the first-variation bound `2^23 b` charged at cap `M`
equals exactly `1/2`. -/
theorem inkjet_choice_of_b (M : ℝ) (hM : 0 < M) :
    M * (2 ^ 23 * ((2 : ℝ) ^ (24 : ℕ))⁻¹ / M) = 1 / 2 := by
  field_simp


/-- Bilinear no-jump step: a prefix sum below `α` plus a part `x ≤ β` that crosses `β` forces
the crossing part itself to lie in `(α, β]`. -/
theorem bilinear_gap_free_step (α β s x : ℝ) (hα : 0 < α) (hαβ : α ≤ β / 2) (hs : s < α)
    (hx : 0 < x) (hxβ : x ≤ β) (hcross : β < s + x) : α < x ∧ x ≤ β := by
  constructor <;> linarith

/-- Three-part impossibility: if `β ≥ 1/3`, three parts all above `β` cannot sum to one. -/
theorem bilinear_three_part_impossible (β x₁ x₂ x₃ : ℝ) (hβ : 1 / 3 ≤ β) (h1 : β < x₁)
    (h2 : β < x₂) (h3 : β < x₃) : x₁ + x₂ + x₃ ≠ 1 := by
  intro h
  linarith

/-- Rational phase-crossing gates from the certified `log` brackets. -/
theorem bilinear_rational_threshold_gates :
    (244 / 100 : ℚ) < 1 + 1 / (6932 / 10000) ∧ (10 / 3 : ℚ) < 1 + 1 / (4264 / 10000) ∧
    (1 + 1 / (4054 / 10000) : ℚ) < 4 ∧ (4 : ℚ) < 1 + 1 / (3310 / 10000) := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> norm_num

/-- The alternating Ewens coefficients: `e_0 = 1` and `e_r = -(∑_{j<r} e_j) / r`. -/
def ewensAlt : ℕ → ℚ
  | 0 => 1
  | (r + 1) => -(∑ j ∈ (Finset.range (r + 1)).attach, ewensAlt j.1) / (r + 1)
decreasing_by exact Finset.mem_range.1 j.2

/-- The defining recurrence in plain `Finset.range` form. -/
theorem ewensAlt_rec (r : ℕ) :
    ewensAlt (r + 1) = -(∑ j ∈ Finset.range (r + 1), ewensAlt j) / (r + 1) := by
  rw [ewensAlt, Finset.sum_attach (Finset.range (r + 1)) ewensAlt]

/-- The first two values: `e_0 = 1` and `e_1 = -1`. -/
theorem ewensAlt_zero_one : ewensAlt 0 = 1 ∧ ewensAlt 1 = -1 := by
  have h0 : ewensAlt 0 = 1 := by rw [ewensAlt]
  refine ⟨h0, ?_⟩
  rw [ewensAlt_rec 0]
  simp [h0]

/-- For `r ≥ 1` the partial sum `e_0 + ... + e_r` vanishes. -/
theorem ewensAlt_partial_sum_zero (r : ℕ) (hr : 1 ≤ r) :
    ∑ j ∈ Finset.range (r + 1), ewensAlt j = 0 := by
  induction r, hr using Nat.le_induction with
  | base =>
    rw [Finset.sum_range_succ, Finset.sum_range_one]
    obtain ⟨h0, h1⟩ := ewensAlt_zero_one
    rw [h0, h1]; norm_num
  | succ n hn ih =>
    rw [Finset.sum_range_succ, ih, ewensAlt_rec n, ih]
    simp

/-- Ewens parity annihilation: `e_r = 0` for every `r ≥ 2`. -/
theorem ewensAlt_eq_zero_of_ge_two (r : ℕ) (hr : 2 ≤ r) : ewensAlt r = 0 := by
  obtain ⟨k, rfl⟩ : ∃ k, r = k + 1 := ⟨r - 1, by omega⟩
  rw [ewensAlt_rec k, ewensAlt_partial_sum_zero k (by omega)]
  simp


/-- Exact rollups for the three certificates: `B_tot = B_L2 + B_cmp + B_far`,
`C_odd = C3 + C5 + (B_tot + S7)/2`, with the stated `M_crit` and prime-floor gates. -/
theorem polynomial_certificate_rollups :
    -- `P_9^*`, `g0 = 23/25`
    ((26188113 / 100000000 + 21593 / 25000000 + 1719 / 20000000 : ℚ) = 657077 / 2500000) ∧
    ((10010801 / 50000000 + 9994887 / 100000000 + (657077 / 2500000 + 845857 / 100000000) / 2 : ℚ)
      = 17432383 / 40000000) ∧
    ((229 / 100 : ℚ) < 1 / (17432383 / 40000000)) ∧
    ((1 - 2 * (17432383 / 40000000 : ℚ)) / (23 / 25) = 2567617 / 18400000) ∧
    ((139 / 1000 : ℚ) < 2567617 / 18400000) ∧
    -- `P_13^*`, `g0 = 9/10`
    ((5941473 / 20000000 + 192601 / 100000000 + 8179 / 50000000 : ℚ) = 7479081 / 25000000) ∧
    ((4096983 / 25000000 + 9865729 / 100000000 + (7479081 / 25000000 + 789681 / 50000000) / 2 : ℚ)
      = 1312547 / 3125000) ∧
    ((238 / 100 : ℚ) < 1 / (1312547 / 3125000)) ∧
    ((1 - 2 * (1312547 / 3125000 : ℚ)) / (9 / 10) = 249953 / 1406250) ∧
    ((177 / 1000 : ℚ) < 249953 / 1406250) ∧
    -- `g_2`, `C5 = 0`
    ((18454061 / 100000000 + 5937477 / 50000000 + 542921 / 20000000 : ℚ) = 1652181 / 5000000) ∧
    ((34674799 / 100000000 + 0 + (1652181 / 5000000 + 3031571 / 100000000) / 2 : ℚ)
      = 105424789 / 200000000) ∧
    ((189 / 100 : ℚ) < 1 / (105424789 / 200000000)) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- The degree-13 all-positive Mellin polynomial `P_13^*`. -/
noncomputable def p13 (s : ℝ) : ℝ :=
  (1 / 100) * (1 - 2 * s) ^ 3 * (90 + 170 * (2 * s) + 240 * (2 * s) ^ 2 + 298 * (2 * s) ^ 3
    + 376 * (2 * s) ^ 4 + 324 * (2 * s) ^ 5 + 436 * (2 * s) ^ 6 + 551 * (2 * s) ^ 7
    + 349 * (2 * s) ^ 8 + 166 * (2 * s) ^ 9 + 1486 * (2 * s) ^ 10)

/-- `P_13^*` is nonnegative on `[0, 1/2]`, with `P_13^*(0) = 9/10` and a triple zero factor at
`1/2`, so `P_13^*(1/2) = 0`. -/
theorem p13_nonneg_and_boundary :
    (∀ s : ℝ, 0 ≤ s → s ≤ 1 / 2 → 0 ≤ p13 s) ∧ p13 0 = 9 / 10 ∧ p13 (1 / 2) = 0 := by
  refine ⟨?_, ?_, ?_⟩
  · intro s h0 h1
    unfold p13
    have hu : 0 ≤ 2 * s := by linarith
    have hv : 0 ≤ 1 - 2 * s := by linarith
    have hpoly : 0 ≤ 90 + 170 * (2 * s) + 240 * (2 * s) ^ 2 + 298 * (2 * s) ^ 3
        + 376 * (2 * s) ^ 4 + 324 * (2 * s) ^ 5 + 436 * (2 * s) ^ 6 + 551 * (2 * s) ^ 7
        + 349 * (2 * s) ^ 8 + 166 * (2 * s) ^ 9 + 1486 * (2 * s) ^ 10 := by
      linarith [pow_nonneg hu 2, pow_nonneg hu 3, pow_nonneg hu 4, pow_nonneg hu 5,
        pow_nonneg hu 6, pow_nonneg hu 7, pow_nonneg hu 8, pow_nonneg hu 9, pow_nonneg hu 10]
    exact mul_nonneg (mul_nonneg (by norm_num) (pow_nonneg hv 3)) hpoly
  · unfold p13; norm_num
  · unfold p13; norm_num

/-- The three-term triple-zero family `h_p(s) = (1 - 2s)(1 - (2s)^p)^2`. -/
noncomputable def hFam (p : ℕ) (s : ℝ) : ℝ := (1 - 2 * s) * (1 - (2 * s) ^ p) ^ 2

/-- Triple-zero factorization `h_p = (1 - 2s)^3 (∑_{j<p} (2s)^j)^2`. -/
theorem hFam_factor (p : ℕ) (s : ℝ) :
    hFam p s = (1 - 2 * s) ^ 3 * (∑ j ∈ Finset.range p, (2 * s) ^ j) ^ 2 := by
  have h := geom_sum_mul (2 * s) p
  have e : 1 - (2 * s) ^ p = (1 - 2 * s) * ∑ j ∈ Finset.range p, (2 * s) ^ j := by
    linear_combination h
  unfold hFam
  rw [e]
  ring

/-- `h_p ≥ 0` on `[0, 1/2]`, `h_p(0) = 1` for `p ≥ 1`, and `h_p(1/2) = 0`. -/
theorem hFam_nonneg_and_values (p : ℕ) (hp : 1 ≤ p) :
    (∀ s : ℝ, 0 ≤ s → s ≤ 1 / 2 → 0 ≤ hFam p s) ∧ hFam p 0 = 1 ∧ hFam p (1 / 2) = 0 := by
  refine ⟨?_, ?_, ?_⟩
  · intro s h0 h1
    rw [hFam_factor]
    exact mul_nonneg (pow_nonneg (by linarith) 3) (sq_nonneg _)
  · unfold hFam
    have : (2 * (0 : ℝ)) ^ p = 0 := by rw [mul_zero]; exact zero_pow (by omega)
    rw [this]; ring
  · unfold hFam; norm_num


/-- Rollup for the degree-3 Euler-Schur-Mellin certificate. -/
theorem schur_mellin_w3_rollup :
    ((5223 / 500000 + 4117 / 1000000 + 3417 / 1000000 + 1103 / 500000 : ℚ) = 10093 / 500000) ∧
    ((10093 / 500000 + 1109 / 1000000 + 3 / 1000000 + 2377 / 1000000 : ℚ) = 947 / 40000) ∧
    ((1 / 8 : ℚ) / (947 / 40000) = 5000 / 947) ∧ ((527 / 100 : ℚ) < 5000 / 947) ∧
    ((1 / 2 : ℚ) - 16 * (947 / 40000) = 303 / 2500) ∧ ((121 / 1000 : ℚ) < 303 / 2500) ∧
    ((4 : ℚ) - 16 * (947 / 40000) = 9053 / 2500) ∧ ((362 / 100 : ℚ) < 9053 / 2500) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Rollup for the degree-5 von Mangoldt certificate, including the Selberg-gap bound. -/
theorem von_mangoldt_w5_rollup :
    ((11531 / 10000000 + 391 / 5000000 + 89 / 10000000 : ℚ) = 6201 / 5000000) ∧
    ((6201 / 5000000 + 9 / 5000000 + 111 / 2000000 + 1 / 10000000 : ℚ) = 811 / 625000) ∧
    ((69 / 100 : ℚ) / (811 / 625000) = 431250 / 811) ∧ ((531 : ℚ) < 431250 / 811) ∧
    ((69 / 100 : ℚ) - 4 * (811 / 625000) = 214003 / 312500) ∧ ((684 / 1000 : ℚ) < 214003 / 312500) ∧
    (4 / (431250 / 811 : ℚ) = 1622 / 215625) ∧ ((1622 / 215625 : ℚ) < 753 / 100000) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Ink's scalar gate for the interpolation certificate with `N = 136`. -/
theorem inkzero_scalar_gate :
    (99999997 / 10 ^ 8 : ℚ) <
      43110143 / 43110144 - 1170 * 10 ^ 12 * (136 / 106) ^ 2 * (2 / 3) ^ 136 := by
  norm_num


/-- Bonus gate (i): for `0 ≤ x ≤ 1/2`, `2x - 4x(1-x) ≤ 0`. -/
theorem hybrid_tent_inequality (x : ℝ) (h0 : 0 ≤ x) (h1 : x ≤ 1 / 2) :
    2 * x - 4 * x * (1 - x) ≤ 0 := by
  nlinarith

/-- Bonus gate (ii): for four nonnegative `yᵢ` summing to `1/3`,
`∏ (1/6 + yᵢ) ≥ 1/432`. -/
theorem four_factor_product_floor (y₁ y₂ y₃ y₄ : ℝ) (h1 : 0 ≤ y₁) (h2 : 0 ≤ y₂) (h3 : 0 ≤ y₃)
    (h4 : 0 ≤ y₄) (hs : y₁ + y₂ + y₃ + y₄ = 1 / 3) :
    1 / 432 ≤ (1 / 6 + y₁) * (1 / 6 + y₂) * (1 / 6 + y₃) * (1 / 6 + y₄) := by
  have e : (1 / 6 + y₁) * (1 / 6 + y₂) * (1 / 6 + y₃) * (1 / 6 + y₄)
      = (1 / 6) ^ 4 + (1 / 6) ^ 3 * (y₁ + y₂ + y₃ + y₄)
        + (1 / 6) ^ 2 * (y₁ * y₂ + y₁ * y₃ + y₁ * y₄ + y₂ * y₃ + y₂ * y₄ + y₃ * y₄)
        + (1 / 6) * (y₁ * y₂ * y₃ + y₁ * y₂ * y₄ + y₁ * y₃ * y₄ + y₂ * y₃ * y₄)
        + y₁ * y₂ * y₃ * y₄ := by ring
  rw [e, hs]
  have a1 : 0 ≤ y₁ * y₂ + y₁ * y₃ + y₁ * y₄ + y₂ * y₃ + y₂ * y₄ + y₃ * y₄ := by positivity
  have a2 : 0 ≤ y₁ * y₂ * y₃ + y₁ * y₂ * y₄ + y₁ * y₃ * y₄ + y₂ * y₃ * y₄ := by positivity
  have a3 : 0 ≤ y₁ * y₂ * y₃ * y₄ := by positivity
  nlinarith

end Conf2Round31Island3Quorum
