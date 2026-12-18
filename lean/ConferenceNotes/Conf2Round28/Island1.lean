import Mathlib

/-!
# Round 28, Island 1 (Quorum-Trellis)

Finite rational and algebraic gates only.  External inputs are named in each docstring.
-/

namespace Conf2Round28Island1Quorum

/-- Echo's cell-10 scalar bound (R28 room note 001): with `P_j = z^j X + Y`, `P_1 ≤ 1`,
`Y ≥ -1` and `0 < z ≤ 1`, one has `z (1 + P_0) ≤ 2`. -/
theorem corner_scalar_upper_bound (z X Y : ℝ) (hz1 : z ≤ 1)
    (hP1 : z * X + Y ≤ 1) (hY : -1 ≤ Y) :
    z * (1 + (X + Y)) ≤ 2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hz1) (show 0 ≤ Y + 1 by linarith)]

/-- Echo's equality gate: `-49 (w/48) - (1 - w - w/48) = -1`. -/
theorem corner_equality_gate (w : ℝ) :
    -49 * (w / 48) - (1 - w - w / 48) = -1 := by
  ring

/-- The value `2/z` at `z = 3/5` is `10/3`. -/
theorem corner_density_at_three_fifths : (2 : ℚ) / (3 / 5) = 10 / 3 := by
  norm_num

/-- Complex master identity: `Σ_S (-1)^|S| exp(iθ(T - 2 Σ_S x)) = Π_i (2 i sin(θ x_i))` with `T = Σ x`, by `Finset.prod_add` and `e^{iy} - e^{-iy} = 2i sin y`. -/
theorem pouly_complex_identity {ι : Type*} [DecidableEq ι] (s : Finset ι) (x : ι → ℝ) (θ : ℝ) :
    ∑ S ∈ s.powerset, (-1 : ℂ) ^ S.card *
        Complex.exp (((θ * (∑ i ∈ s, x i - 2 * ∑ i ∈ S, x i) : ℝ) : ℂ) * Complex.I)
      = ∏ i ∈ s, (2 * Complex.I * ((Real.sin (θ * x i) : ℝ) : ℂ)) := by
  have hf : ∀ i, 2 * Complex.I * ((Real.sin (θ * x i) : ℝ) : ℂ)
      = (-Complex.exp (-(((θ * x i : ℝ) : ℂ) * Complex.I)))
        + Complex.exp (((θ * x i : ℝ) : ℂ) * Complex.I) := by
    intro i
    rw [Complex.ofReal_sin, Complex.sin]
    have : Complex.I * Complex.I = -1 := Complex.I_mul_I
    ring_nf
    rw [Complex.I_sq]; ring
  rw [Finset.prod_congr rfl (fun i _ => hf i), Finset.prod_add]
  refine Finset.sum_congr rfl (fun S hS => ?_)
  have hS' : S ⊆ s := Finset.mem_powerset.mp hS
  rw [Finset.prod_neg, ← Complex.exp_sum, ← Complex.exp_sum, mul_assoc]
  have hsd : ∑ i ∈ s \ S, ((θ * x i : ℝ) : ℂ) * Complex.I
      = ((θ * (∑ i ∈ s, x i - ∑ i ∈ S, x i) : ℝ) : ℂ) * Complex.I := by
    rw [← Finset.sum_mul]
    congr 1
    rw [← Complex.ofReal_sum, ← Finset.mul_sum, Finset.sum_sdiff_eq_sub hS']
  rw [hsd, ← Complex.exp_add]
  congr 2
  have h1 : ∑ x_1 ∈ S, -(((θ * x x_1 : ℝ) : ℂ) * Complex.I)
      = -(((θ * ∑ i ∈ S, x i : ℝ) : ℂ) * Complex.I) := by
    rw [Finset.sum_neg_distrib, ← Finset.sum_mul, ← Complex.ofReal_sum, ← Finset.mul_sum]
  rw [h1]
  push_cast
  ring

/-- For `|s| = 2m` the product `Π (2 i sin)` is the real number `(-4)^m Π sin`. -/
theorem pouly_rhs_even {ι : Type*} [DecidableEq ι] (s : Finset ι) (x : ι → ℝ) (θ : ℝ) (m : ℕ)
    (hk : s.card = 2 * m) :
    ∏ i ∈ s, (2 * Complex.I * ((Real.sin (θ * x i) : ℝ) : ℂ))
      = (((-4 : ℝ) ^ m * ∏ i ∈ s, Real.sin (θ * x i) : ℝ) : ℂ) := by
  rw [Finset.prod_mul_distrib, Finset.prod_const, hk, pow_mul]
  have : (2 * Complex.I) ^ 2 = -4 := by
    rw [mul_pow, Complex.I_sq]; norm_num
  rw [this]; push_cast; rfl

/-- For `|s| = 2m+1` the product `Π (2 i sin)` is `i` times the real `2 (-4)^m Π sin`. -/
theorem pouly_rhs_odd {ι : Type*} [DecidableEq ι] (s : Finset ι) (x : ι → ℝ) (θ : ℝ) (m : ℕ)
    (hk : s.card = 2 * m + 1) :
    ∏ i ∈ s, (2 * Complex.I * ((Real.sin (θ * x i) : ℝ) : ℂ))
      = (((2 * (-4 : ℝ) ^ m * ∏ i ∈ s, Real.sin (θ * x i) : ℝ) : ℂ)) * Complex.I := by
  rw [Finset.prod_mul_distrib, Finset.prod_const, hk, pow_succ, pow_mul]
  have : (2 * Complex.I) ^ 2 = -4 := by
    rw [mul_pow, Complex.I_sq]; norm_num
  rw [this]; push_cast; ring

/-- Real part of the master sum is the signed cosine sum. -/
theorem pouly_cos_sum_re {ι : Type*} [DecidableEq ι] (s : Finset ι) (x : ι → ℝ) (θ : ℝ) :
    (∑ S ∈ s.powerset, (-1 : ℂ) ^ S.card *
        Complex.exp (((θ * (∑ i ∈ s, x i - 2 * ∑ i ∈ S, x i) : ℝ) : ℂ) * Complex.I)).re
      = ∑ S ∈ s.powerset, (-1 : ℝ) ^ S.card * Real.cos (θ * (∑ i ∈ s, x i - 2 * ∑ i ∈ S, x i)) := by
  rw [Complex.re_sum]
  refine Finset.sum_congr rfl (fun S _ => ?_)
  have : (-1 : ℂ) ^ S.card = (((-1 : ℝ) ^ S.card : ℝ) : ℂ) := by push_cast; rfl
  rw [this, Complex.re_ofReal_mul, Complex.exp_ofReal_mul_I_re]

/-- Imaginary part of the master sum is the signed sine sum. -/
theorem pouly_sin_sum_im {ι : Type*} [DecidableEq ι] (s : Finset ι) (x : ι → ℝ) (θ : ℝ) :
    (∑ S ∈ s.powerset, (-1 : ℂ) ^ S.card *
        Complex.exp (((θ * (∑ i ∈ s, x i - 2 * ∑ i ∈ S, x i) : ℝ) : ℂ) * Complex.I)).im
      = ∑ S ∈ s.powerset, (-1 : ℝ) ^ S.card * Real.sin (θ * (∑ i ∈ s, x i - 2 * ∑ i ∈ S, x i)) := by
  rw [Complex.im_sum]
  refine Finset.sum_congr rfl (fun S _ => ?_)
  have : (-1 : ℂ) ^ S.card = (((-1 : ℝ) ^ S.card : ℝ) : ℂ) := by push_cast; rfl
  rw [this, Complex.im_ofReal_mul, Complex.exp_ofReal_mul_I_im]

/-- Stratum's even-length Pouly cosine identity: for `k = 2m` and `Σ x = 1`, `Σ_S (-1)^|S| cos(θ(1 - 2 Σ_S x)) = (-4)^m Π sin(θ x_i)`. -/
theorem even_length_pouly_cos_product (m : ℕ) (θ : ℝ) (x : Fin (2 * m) → ℝ)
    (hx : ∑ i, x i = 1) :
    ∑ S : Finset (Fin (2 * m)), (-1 : ℝ) ^ S.card * Real.cos (θ * (1 - 2 * ∑ i ∈ S, x i))
      = (-4 : ℝ) ^ m * ∏ i, Real.sin (θ * x i) := by
  have h := congrArg Complex.re (pouly_complex_identity (Finset.univ : Finset (Fin (2 * m))) x θ)
  rw [pouly_cos_sum_re, pouly_rhs_even _ x θ m (by simp), Complex.ofReal_re, hx,
    Finset.powerset_univ] at h
  exact h

/-- Odd-length companion: for `k = 2m+1` and `Σ x = 1` the signed cosine sum is `0`. -/
theorem odd_length_pouly_cos_zero (m : ℕ) (θ : ℝ) (x : Fin (2 * m + 1) → ℝ)
    (hx : ∑ i, x i = 1) :
    ∑ S : Finset (Fin (2 * m + 1)), (-1 : ℝ) ^ S.card * Real.cos (θ * (1 - 2 * ∑ i ∈ S, x i))
      = 0 := by
  have h := congrArg Complex.re (pouly_complex_identity (Finset.univ : Finset (Fin (2 * m + 1))) x θ)
  rw [pouly_cos_sum_re, pouly_rhs_odd _ x θ m (by simp), hx, Finset.powerset_univ, Complex.mul_I_re, Complex.ofReal_im, neg_zero] at h
  exact h

/-- Odd-length Pouly sine identity over all subsets: the signed sine sum is `2 (-4)^m Π sin(θ x_i)`. The half-sum form in note 022 is half of this by complement pairing (not sealed here). -/
theorem odd_length_pouly_sin_full (m : ℕ) (θ : ℝ) (x : Fin (2 * m + 1) → ℝ)
    (hx : ∑ i, x i = 1) :
    ∑ S : Finset (Fin (2 * m + 1)), (-1 : ℝ) ^ S.card * Real.sin (θ * (1 - 2 * ∑ i ∈ S, x i))
      = 2 * (-4 : ℝ) ^ m * ∏ i, Real.sin (θ * x i) := by
  have h := congrArg Complex.im (pouly_complex_identity (Finset.univ : Finset (Fin (2 * m + 1))) x θ)
  rw [pouly_sin_sum_im, pouly_rhs_odd _ x θ m (by simp), hx, Finset.powerset_univ] at h
  rw [Complex.mul_I_im, Complex.ofReal_re] at h
  exact h

/-- Echo's upper bound (R28 note 002): `z ≤ 1`, `X ≥ -1`, `X + zY ≤ 1` give `z(1+X+Y) ≤ 2`. -/
theorem corner_upper_bound_note002 (z X Y : ℝ) (hz1 : z ≤ 1) (hX : -1 ≤ X)
    (h : X + z * Y ≤ 1) : z * (1 + X + Y) ≤ 2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hz1) (show 0 ≤ 1 + X by linarith)]

/-- Echo's pair margin: if `59 z f = 6` and `z ≠ 0` then `295 z (8/5 - 239 f/30) = 472 z - 239`. -/
theorem pair_margin_identity (z f : ℝ) (hz : z ≠ 0) (h : 59 * z * f = 6) :
    295 * z * (8 / 5 - 239 * f / 30) = 472 * z - 239 := by
  have : z * f = 6 / 59 := by field_simp; linarith
  nlinarith [this]

/-- Dickman-Pouly coefficient identity: the degree `n+1` coefficient of
`(1 - w̄ t)/(1 - w t)`, with `w = e^{iθ}` and `w̄ = e^{-iθ}`, written as `(1 - w̄ t)` times the
geometric series, is `2 i sin θ · e^{i n θ}`. -/
theorem dickman_pouly_coeff_identity (n : ℕ) (θ : ℝ) :
    PowerSeries.coeff (n + 1)
      ((1 - PowerSeries.C (Complex.exp (-(θ : ℂ) * Complex.I)) * PowerSeries.X) *
        PowerSeries.mk (fun k => Complex.exp ((θ : ℂ) * Complex.I) ^ k))
      = 2 * Complex.I * (Real.sin θ : ℂ) * Complex.exp ((n : ℂ) * (θ : ℂ) * Complex.I) := by
  rw [sub_mul, one_mul, map_sub, mul_assoc, mul_comm PowerSeries.X, ← mul_assoc,
    PowerSeries.coeff_succ_mul_X]
  rw [PowerSeries.coeff_C_mul, PowerSeries.coeff_mk, PowerSeries.coeff_mk]
  rw [Complex.ofReal_sin, Complex.sin, ← Complex.exp_nat_mul, ← Complex.exp_nat_mul]
  have e1 : Complex.exp (((n + 1 : ℕ) : ℂ) * ((θ : ℂ) * Complex.I))
      = Complex.exp ((θ : ℂ) * Complex.I) * Complex.exp ((n : ℂ) * (θ : ℂ) * Complex.I) := by
    rw [← Complex.exp_add]; congr 1; push_cast; ring
  rw [e1, ← mul_assoc (n : ℂ) (θ : ℂ) Complex.I]
  linear_combination ((Complex.exp ((θ : ℂ) * Complex.I) - Complex.exp (-(θ : ℂ) * Complex.I))
    * Complex.exp ((n : ℂ) * (θ : ℂ) * Complex.I)) * Complex.I_sq

/-- Real part of the Dickman-Pouly coefficient: `-2 sin θ sin (n θ)`. -/
theorem dickman_pouly_coeff_re (n : ℕ) (θ : ℝ) :
    (2 * Complex.I * (Real.sin θ : ℂ) * Complex.exp ((n : ℂ) * (θ : ℂ) * Complex.I)).re
      = -2 * Real.sin θ * Real.sin (n * θ) := by
  have h : Complex.exp ((n : ℂ) * (θ : ℂ) * Complex.I) = Complex.exp (((n * θ : ℝ) : ℂ) * Complex.I) := by
    push_cast; rfl
  rw [h, show (2 * Complex.I * (Real.sin θ : ℂ)) = (((2 * Real.sin θ : ℝ) : ℂ) * Complex.I) by
    push_cast; ring, mul_assoc]
  simp only [Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, Complex.I_re, Complex.I_im,
    Complex.exp_ofReal_mul_I_re, Complex.exp_ofReal_mul_I_im]
  ring

/-- Note 005 residual gate: `g > 0`, `57 g ≤ 57 r ≤ 881 g`, `881 P ≤ W`, `57 P ≤ W` give
`57 r P ≤ g W`, splitting on the sign of `P`. -/
theorem residual_sign_split_gate (g r P W : ℝ) (hg : 0 < g) (hlo : 57 * g ≤ 57 * r)
    (hhi : 57 * r ≤ 881 * g) (h881 : 881 * P ≤ W) (h57 : 57 * P ≤ W) :
    57 * r * P ≤ g * W := by
  rcases le_total 0 P with hP | hP
  · nlinarith [mul_le_mul_of_nonneg_right hhi hP]
  · nlinarith [mul_le_mul_of_nonpos_right hlo hP]

/-- Note 005 corner-sum gate: `A, B ≥ -1` and `C, D ≤ 1` give
`3 (1188 - 111 A - 232 B + 111 C + 575 D) ≤ 6651`. -/
theorem corner_sum_gate (A B C D : ℝ) (hA : -1 ≤ A) (hB : -1 ≤ B) (hC : C ≤ 1) (hD : D ≤ 1) :
    3 * (1188 - 111 * A - 232 * B + 111 * C + 575 * D) ≤ 6651 := by
  linarith

/-- Note 006 factorization: `(t - y)² (t² + 2 y t + 3 y²) = t⁴ - 4 y³ t + 3 y⁴`. -/
theorem moving_quartic_factorization (t y : ℝ) :
    (t - y) ^ 2 * (t ^ 2 + 2 * y * t + 3 * y ^ 2) = t ^ 4 - 4 * y ^ 3 * t + 3 * y ^ 4 := by
  ring

/-- Note 006 real gate: `824 X + 57 P0 ≤ 6651`, `3 y⁴ P0 ≤ 4 y³ + 1 + C X` and `C ≥ 0` give
`(2472 y⁴ + 57 C) P0 ≤ 824 (4 y³ + 1) + 6651 C`. -/
theorem moving_real_gate (X P0 y C : ℝ) (hC : 0 ≤ C) (h1 : 824 * X + 57 * P0 ≤ 6651)
    (h2 : 3 * y ^ 4 * P0 ≤ 4 * y ^ 3 + 1 + C * X) :
    (2472 * y ^ 4 + 57 * C) * P0 ≤ 824 * (4 * y ^ 3 + 1) + 6651 * C := by
  nlinarith [mul_le_mul_of_nonneg_left h1 hC]

/-- Note 009 aggregate: the dot product, its rounded-up quotient, and the final bound. -/
theorem c126_aggregate_gate :
    (3610763 * 474709 + 3869642 * 6586553 + 3484835 * 471619 + 3597620 * 12962441
        + 3859895 * 40044630 + 3829162 * 321801 + 3841057 * 35378503
        + 4011641 * 82960171 + 3919256 * 9036577 : ℕ) = 735393339054884 ∧
    735393339054883 < 735393340 * 1000000 ∧ 735393339054884 ≤ 735393340 * 1000000 ∧
    735393340 + 351 * 1414 + 2561 = 735892215 ∧ 735892215 < 737206463 := by
  refine ⟨by norm_num, by norm_num, by norm_num, by norm_num, by norm_num⟩

/-- Note 010 trillionth sum and its margin below `737206463`. -/
theorem single_merge_trillionth_sum :
    477063727 + 259536094 + 498875 = 737098696 ∧ 737098696 < 737206463 := by
  constructor <;> norm_num

/-- Note 010 pointwise residual gate: for `H, M, f ≥ 0` and `-M ≤ P ≤ H`,
`R P - f (824 P₊ + 57 P)/881 ≤ max 0 (max (H (R - f)) (M (57 f/881 - R)))`. -/
theorem single_merge_pointwise_gate (R P H M f : ℝ) (hH : 0 ≤ H) (hM : 0 ≤ M) (hf : 0 ≤ f)
    (hPH : P ≤ H) (hPM : -M ≤ P) :
    R * P - f * (824 * max P 0 + 57 * P) / 881
      ≤ max 0 (max (H * (R - f)) (M * (57 * f / 881 - R))) := by
  rcases le_total 0 P with hP | hP
  · rw [max_eq_left hP]
    have h : R * P - f * (824 * P + 57 * P) / 881 = P * (R - f) := by ring
    rw [h]
    rcases le_total 0 (R - f) with hR | hR
    · exact le_trans (mul_le_mul_of_nonneg_right hPH hR)
        (le_trans (le_max_left _ _) (le_max_right _ _))
    · exact le_trans (mul_nonpos_of_nonneg_of_nonpos hP hR) (le_max_left _ _)
  · rw [max_eq_right hP]
    have h : R * P - f * (824 * 0 + 57 * P) / 881 = (-P) * (57 * f / 881 - R) := by ring
    rw [h]
    rcases le_total 0 (57 * f / 881 - R) with hR | hR
    · have : -P ≤ M := by linarith
      exact le_trans (mul_le_mul_of_nonneg_right this hR)
        (le_trans (le_max_right _ _) (le_max_right _ _))
    · exact le_trans (mul_nonpos_of_nonneg_of_nonpos (by linarith) hR) (le_max_left _ _)

/-- Ink's D-chord: `3 ≤ D ≤ H` gives `1/D ≤ (3 + H - D)/(3H)`, from `(D-3)(H-D) ≥ 0`. -/
theorem ink_D_chord_le (D H : ℝ) (h3 : 3 ≤ D) (hDH : D ≤ H) :
    1 / D ≤ (3 + H - D) / (3 * H) := by
  have hD : 0 < D := by linarith
  have hH : 0 < H := by linarith
  rw [div_le_div_iff₀ hD (by linarith)]
  nlinarith [mul_nonneg (sub_nonneg.mpr h3) (sub_nonneg.mpr hDH)]

/-- Ink's exact D-moments (note 011, target 2). -/
theorem ink_D_exact_moments :
    (∑ j ∈ Finset.range 8, (2 : ℚ) ^ j * (Nat.choose 7 j) * 720 / ((6 + j).factorial : ℚ))
        = 466619 / 90090 ∧
    (∑ j ∈ Finset.range 8, ((2 : ℚ) ^ j * (Nat.choose 7 j) * 720 / ((6 + j).factorial : ℚ))
        * (14 + 4 * j) / ((7 + j) * (8 + j))) = 3448693 / 2702700 := by
  constructor <;>
    simp [Finset.sum_range_succ, Nat.choose, Nat.factorial] <;> norm_num

/-- Note 014 cancellation target: on a finite type with at least two elements the signs of
all permutations sum to zero, by composing with a transposition. -/
theorem perm_sign_sum_zero (α : Type*) [Fintype α] [DecidableEq α] (h : 2 ≤ Fintype.card α) :
    ∑ σ : Equiv.Perm α, ((Equiv.Perm.sign σ : ℤˣ) : ℤ) = 0 := by
  have h1 : 1 < Fintype.card α := by omega
  obtain ⟨a, b, hab⟩ := Fintype.one_lt_card_iff.mp h1
  have key := Equiv.sum_comp (Equiv.mulLeft (Equiv.swap a b))
    (fun σ : Equiv.Perm α => ((Equiv.Perm.sign σ : ℤˣ) : ℤ))
  simp only [Equiv.coe_mulLeft, Equiv.Perm.sign_mul, Equiv.Perm.sign_swap hab,
    Units.val_mul, Units.val_neg, Units.val_one, neg_mul, one_mul,
    Finset.sum_neg_distrib] at key
  linarith

/-- Note 015 arithmetic: `max(732992576, 736939530 + 16908) + 211591 = 737168029 < 737206463`,
while the old tail `498875` misses (`737455313 > 737206463`). -/
theorem chorus_730_tail_gate :
    max (732992576 : ℕ) (736939530 + 16908) + 211591 = 737168029 ∧ 737168029 < 737206463 ∧
    737206463 < max (732992576 : ℕ) (736939530 + 16908) + 498875 := by
  refine ⟨by norm_num, by norm_num, by norm_num⟩

/-- Complement pairing for the signed sine terms on an odd-size full index set with `Σ x = 1`. -/
theorem odd_pouly_sin_term_compl (m : ℕ) (θ : ℝ) (x : Fin (2 * m + 1) → ℝ)
    (hx : ∑ i, x i = 1) (S : Finset (Fin (2 * m + 1))) :
    (-1 : ℝ) ^ (Sᶜ).card * Real.sin (θ * (1 - 2 * ∑ i ∈ Sᶜ, x i))
      = (-1 : ℝ) ^ S.card * Real.sin (θ * (1 - 2 * ∑ i ∈ S, x i)) := by
  have hsum : ∑ i ∈ Sᶜ, x i = 1 - ∑ i ∈ S, x i := by
    have := Finset.sum_compl_add_sum S x
    linarith
  have hc : S.card + (Sᶜ).card = 2 * m + 1 := by
    rw [Finset.card_add_card_compl]; simp
  have hpar : (-1 : ℝ) ^ (Sᶜ).card = -((-1 : ℝ) ^ S.card) := by
    have h1 : (-1 : ℝ) ^ S.card * (-1) ^ (Sᶜ).card = -1 := by
      rw [← pow_add, hc, pow_succ, pow_mul]; simp
    rcases neg_one_pow_eq_or ℝ S.card with h | h <;> rw [h] at h1 ⊢ <;> linarith
  rw [hsum, hpar]
  have : θ * (1 - 2 * (1 - ∑ i ∈ S, x i)) = -(θ * (1 - 2 * ∑ i ∈ S, x i)) := by ring
  rw [this, Real.sin_neg]; ring

/-- Half-sum form of the odd-length Pouly sine identity (closes the pairing noted in R28-002):
over subsets with `Σ_S x < 1/2` the signed sine sum is `(-4)^m Π sin(θ x_i)`. -/
theorem odd_length_pouly_sin_half (m : ℕ) (θ : ℝ) (x : Fin (2 * m + 1) → ℝ)
    (hx : ∑ i, x i = 1) :
    ∑ S ∈ (Finset.univ : Finset (Finset (Fin (2 * m + 1)))).filter (fun S => ∑ i ∈ S, x i < 1 / 2),
        (-1 : ℝ) ^ S.card * Real.sin (θ * (1 - 2 * ∑ i ∈ S, x i))
      = (-4 : ℝ) ^ m * ∏ i, Real.sin (θ * x i) := by
  set f : Finset (Fin (2 * m + 1)) → ℝ :=
    fun S => (-1 : ℝ) ^ S.card * Real.sin (θ * (1 - 2 * ∑ i ∈ S, x i)) with hf
  set g : Finset (Fin (2 * m + 1)) → ℝ := fun S => if ∑ i ∈ S, x i < 1 / 2 then f S else 0 with hg
  set h : Finset (Fin (2 * m + 1)) → ℝ := fun S => if 1 / 2 < ∑ i ∈ S, x i then f S else 0 with hh
  have hfgh : ∀ S, f S = g S + h S := by
    intro S
    rcases lt_trichotomy (∑ i ∈ S, x i) (1 / 2) with hlt | heq | hgt
    · have : ¬ (1 / 2 < ∑ i ∈ S, x i) := not_lt.mpr hlt.le
      simp only [hg, hh]; rw [if_pos hlt, if_neg this]; ring
    · have h0 : f S = 0 := by
        simp only [hf]; rw [heq]; norm_num
      have h1 : ¬ (∑ i ∈ S, x i < 1 / 2) := by rw [heq]; exact lt_irrefl _
      have h2 : ¬ (1 / 2 < ∑ i ∈ S, x i) := by rw [heq]; exact lt_irrefl _
      simp [hg, hh, h0, h1, h2]
    · have : ¬ (∑ i ∈ S, x i < 1 / 2) := not_lt.mpr hgt.le
      simp only [hg, hh]; rw [if_pos hgt, if_neg this]; ring
  have hfull := odd_length_pouly_sin_full m θ x hx
  have hgh : ∑ S, h S = ∑ S, g S := by
    refine Fintype.sum_equiv (Equiv.mk compl compl compl_compl compl_compl) _ _ (fun S => ?_)
    have hsum : ∑ i ∈ Sᶜ, x i = 1 - ∑ i ∈ S, x i := by
      have := Finset.sum_compl_add_sum S x; linarith
    have hfc := odd_pouly_sin_term_compl m θ x hx S
    have hiff : (1 - ∑ i ∈ S, x i < 1 / 2) ↔ (1 / 2 < ∑ i ∈ S, x i) := by
      constructor <;> intro hh' <;> linarith
    show h S = g Sᶜ
    simp only [hh, hg, hf, hsum]
    by_cases hc : 1 / 2 < ∑ i ∈ S, x i
    · rw [if_pos hc, if_pos (hiff.mpr hc)]
      rw [hsum] at hfc; exact hfc.symm
    · rw [if_neg hc, if_neg (fun h' => hc (hiff.mp h'))]
  have hall : ∑ S, f S = 2 * ∑ S, g S := by
    rw [Finset.sum_congr rfl (fun S _ => hfgh S), Finset.sum_add_distrib, hgh]; ring
  have hgsum : ∑ S, g S = ∑ S ∈ (Finset.univ : Finset (Finset (Fin (2 * m + 1)))).filter
      (fun S => ∑ i ∈ S, x i < 1 / 2), f S := by
    rw [Finset.sum_filter]
  have hfull' : ∑ S, f S = 2 * (-4 : ℝ) ^ m * ∏ i, Real.sin (θ * x i) := by
    have := hfull
    rw [← Finset.powerset_univ] at this
    simpa [hf] using this
  rw [← hgsum]
  linarith

/-- Ink's tangent bound removing Jensen: `(2 d0 - D)/d0² ≤ 1/D` for `D, d0 > 0`. -/
theorem ink_D_tangent_ge (D d0 : ℝ) (hD : 0 < D) (hd : 0 < d0) :
    (2 * d0 - D) / d0 ^ 2 ≤ 1 / D := by
  rw [div_le_div_iff₀ (by positivity) hD]
  nlinarith [sq_nonneg (D - d0)]

/-- Note 019 rational assembly for the rough-7 and rough-9 v2 bounds. -/
theorem rough7_rough9_v2_rational_assembly :
    (7 : ℚ) / 10 < ((2828427 - 794364 - 52430 : ℚ) / 10 ^ 6) / (2828428 / 10 ^ 6) ∧
    (1006 : ℚ) <
      (((2828427 - 1336851 - 310390 : ℚ) / 10 ^ 6 + 1859 / 10 ^ 8) /
        ((71338 + 46021 : ℚ) / 10 ^ 8)) := by
  constructor <;> norm_num

/-- Note 017 propagation: `a (i+1) ≥ a i - c i · E` for `i < b` and `a b = 0` give
`a 0 ≤ (Σ_{i<b} c i) E`. -/
theorem propagation_sum_bound (a c : ℕ → ℝ) (E : ℝ) (b : ℕ)
    (h : ∀ i < b, a i - c i * E ≤ a (i + 1)) (hb : a b = 0) :
    a 0 ≤ (∑ i ∈ Finset.range b, c i) * E := by
  have key : ∀ n ≤ b, a 0 ≤ a n + (∑ i ∈ Finset.range n, c i) * E := by
    intro n
    induction n with
    | zero => intro _; simp
    | succ k ih =>
      intro hk
      have h1 := ih (by omega)
      have h2 := h k (by omega)
      rw [Finset.sum_range_succ]
      nlinarith
  have := key b le_rfl
  rw [hb] at this
  linarith

/-- Note 021 group gate: if each `d i` is zero or above `e > 0`, then `Σ d ≥ 0`, equality forces
every `d i = 0`, and otherwise `Σ d > e`. -/
theorem group_mass_gate {ι : Type*} (s : Finset ι) (d : ι → ℝ) (e : ℝ) (he : 0 < e)
    (hd : ∀ i ∈ s, d i = 0 ∨ e < d i) :
    0 ≤ ∑ i ∈ s, d i ∧ (∑ i ∈ s, d i = 0 → ∀ i ∈ s, d i = 0) ∧
      ((∃ i ∈ s, d i ≠ 0) → e < ∑ i ∈ s, d i) := by
  have hnn : ∀ i ∈ s, 0 ≤ d i := by
    intro i hi
    rcases hd i hi with h | h <;> linarith
  refine ⟨Finset.sum_nonneg hnn, ?_, ?_⟩
  · intro h0 i hi
    exact (Finset.sum_eq_zero_iff_of_nonneg hnn).mp h0 i hi
  · rintro ⟨j, hj, hne⟩
    have hjg : e < d j := by
      rcases hd j hj with h | h
      · exact absurd h hne
      · exact h
    have := Finset.single_le_sum hnn hj
    linarith

/-- Note 022 ratio gate: for `a, b > 0`, `a (b + (l-1) c) ≥ l b²` gives
`l b / a - 1 ≤ (l - 1) c / b`. -/
theorem sign_atom_ratio_gate (a b c l : ℝ) (ha : 0 < a) (hb : 0 < b)
    (h : l * b ^ 2 ≤ a * (b + (l - 1) * c)) :
    l * b / a - 1 ≤ (l - 1) * c / b := by
  have key : (l * b / a - 1) * (a * b) ≤ ((l - 1) * c / b) * (a * b) := by
    have e1 : (l * b / a - 1) * (a * b) = l * b ^ 2 - a * b := by
      field_simp
    have e2 : ((l - 1) * c / b) * (a * b) = a * ((l - 1) * c) := by
      field_simp
    rw [e1, e2]; nlinarith
  exact le_of_mul_le_mul_right key (by positivity)

/-- Note 024 gate: `r > 0`, `(r (y - x))² ≤ x (1 - x) r (s - r)` and `r ≤ s` give
`4 r (y - x)² ≤ s - r`, since `x (1 - x) ≤ 1/4`. -/
theorem singleton_increment_gate (r x y s : ℝ) (hr : 0 < r) (hrs : r ≤ s)
    (h : (r * (y - x)) ^ 2 ≤ x * (1 - x) * r * (s - r)) :
    4 * r * (y - x) ^ 2 ≤ s - r := by
  have h1 : r * (r * (y - x) ^ 2) ≤ r * ((1 / 4) * (s - r)) := by
    nlinarith [mul_nonneg (sq_nonneg (x - 1 / 2)) (mul_nonneg hr.le (sub_nonneg.mpr hrs))]
  have h2 := le_of_mul_le_mul_left h1 hr
  linarith

/-- Note 026 gate: with `u + v = 1`, `0 ≤ h ≤ 7u/25`, `0 ≤ B ≤ u² - h` and
`D ≤ 1 - 3/102400 + 104 v/127`, one has `h + B D ≤ (1 - 1/60000 - 17/3840000) u`. -/
theorem lag_patch_gate (u v h B D : ℝ) (hu : 0 ≤ u) (hv : 0 ≤ v) (huv : u + v = 1)
    (hh0 : 0 ≤ h) (hh1 : h ≤ 7 * u / 25) (hB0 : 0 ≤ B) (hB1 : B ≤ u ^ 2 - h)
    (hD : D ≤ 1 - 3 / 102400 + 104 * v / 127) :
    h + B * D ≤ (1 - 1 / 60000 - 17 / 3840000) * u := by
  have hv' : v = 1 - u := by linarith
  subst hv'
  have hu1 : u ≤ 1 := by linarith
  have hDm : 0 ≤ 1 - 3 / 102400 + 104 * (1 - u) / 127 := by nlinarith
  have s1 : B * D ≤ B * (1 - 3 / 102400 + 104 * (1 - u) / 127) :=
    mul_le_mul_of_nonneg_left hD hB0
  have s2 : B * (1 - 3 / 102400 + 104 * (1 - u) / 127)
      ≤ (u ^ 2 - h) * (1 - 3 / 102400 + 104 * (1 - u) / 127) :=
    mul_le_mul_of_nonneg_right hB1 hDm
  have hq : 0 ≤ u * (1 - u) := mul_nonneg hu (by linarith)
  nlinarith [mul_nonneg hh0 hq, mul_nonneg (sub_nonneg.mpr hh1) hq, mul_nonneg hu hq,
    mul_nonneg hh0 hu, mul_nonneg (sub_nonneg.mpr hh1) hu, mul_nonneg hq hq]

/-- Note 027 scalar target: `u > 0`, `0 ≤ x ≤ 1`, `H ≤ h`, `δ ≥ 0` and `h + u δ < H + u x`
give `δ < x` and `h - u < H`. -/
theorem power_scalar_gate (u x H h δ : ℝ) (hu : 0 < u) (hx0 : 0 ≤ x) (hx1 : x ≤ 1)
    (hHh : H ≤ h) (hδ : 0 ≤ δ) (hlt : h + u * δ < H + u * x) :
    δ < x ∧ h - u < H := by
  constructor
  · by_contra hc
    have hxd : x ≤ δ := not_lt.mp hc
    nlinarith [mul_le_mul_of_nonneg_left hxd hu.le]
  · nlinarith [mul_le_mul_of_nonneg_left hx1 hu.le, mul_nonneg hu.le hδ, mul_nonneg hu.le hx0]

/-- Note 027 covariance numbers for the strict-separation example of note 022:
`p - p² = 12/50`, `q - p² = -11/50` for `p = 3/5`, `q = 7/50`, with eigenvalues
`12/50 - 11/50 = 1/50` and `12/50 + 11/50 = 23/50`, both positive. -/
theorem separation_covariance_gate :
    (3 / 5 : ℚ) - (3 / 5) ^ 2 = 12 / 50 ∧ (7 / 50 : ℚ) - (3 / 5) ^ 2 = -11 / 50 ∧
    (12 / 50 : ℚ) + (-11 / 50) = 1 / 50 ∧ (12 / 50 : ℚ) - (-11 / 50) = 23 / 50 ∧
    (0 : ℚ) < 1 / 50 := by
  refine ⟨by norm_num, by norm_num, by norm_num, by norm_num, by norm_num⟩

/-- Note 029 scalar target in trillionths: for `a ≤ 188103549`, `b ≤ 49272357`, `c ≤ 1139484`,
`(a-b)·77/20 + 4(b-c) + 7c + 43592503/20 ≤ 14743751887/20 < 737206463`. -/
theorem mixed_c126_scalar_gate (a b c : ℝ) (ha : a ≤ 188103549) (hb : b ≤ 49272357)
    (hc : c ≤ 1139484) :
    (a - b) * 77 / 20 + 4 * (b - c) + 7 * c + 43592503 / 20 ≤ 14743751887 / 20 ∧
      (14743751887 / 20 : ℝ) < 737206463 := by
  constructor
  · linarith
  · norm_num

/-- Note 031 real gates: for `0 < a ≤ 10⁻⁶`, `72 a/(1-6a)^5 < 100 a` and
`1/(1+512 a) + 100 a ≤ 1 - a`. -/
theorem uniform_threshold_gates (a : ℝ) (ha : 0 < a) (ha1 : a ≤ 1 / 1000000) :
    72 * a / (1 - 6 * a) ^ 5 < 100 * a ∧ 1 / (1 + 512 * a) + 100 * a ≤ 1 - a := by
  constructor
  · have h1 : (99 / 100 : ℝ) ≤ 1 - 6 * a := by linarith
    have h2 : (99 / 100 : ℝ) ^ 5 ≤ (1 - 6 * a) ^ 5 := pow_le_pow_left₀ (by norm_num) h1 5
    have h3 : (0 : ℝ) < (1 - 6 * a) ^ 5 := lt_of_lt_of_le (by norm_num) h2
    rw [div_lt_iff₀ h3]
    have h4 : (72 / 100 : ℝ) < (99 / 100) ^ 5 := by norm_num
    nlinarith
  · have h : 1 / (1 + 512 * a) ≤ 1 - 101 * a := by
      rw [div_le_iff₀ (by linarith)]
      nlinarith
    linarith

/-- Note 032 arithmetic in trillionths: the sum is `460639756196/625 < 737206463`, and replacing
`2500` by `2000` loses (the sum then exceeds `737206463`). -/
theorem oneway_arithmetic_gate :
    (3675039846 / 5 + 16 * 188103549 / 2500 + 574 * 1414 + 142 : ℚ) = 460639756196 / 625 ∧
    (460639756196 / 625 : ℚ) < 737206463 ∧
    737206463 < (3675039846 / 5 + 16 * 188103549 / 2000 + 574 * 1414 + 142 : ℚ) := by
  refine ⟨by norm_num, by norm_num, by norm_num⟩

/-- Note 034 scalar gate: `v > 0`, `3 n² v ≥ 1` and `X² n² ≤ 4 B c D` give
`2 M X ≤ v M² + 12 B c D`. -/
theorem both_budget_scalar_gate (v n X M B c D : ℝ) (hv : 0 < v) (hn : 1 ≤ 3 * n ^ 2 * v)
    (hX : X ^ 2 * n ^ 2 ≤ 4 * B * c * D) :
    2 * M * X ≤ v * M ^ 2 + 12 * B * c * D := by
  have h1 : X ^ 2 ≤ 12 * v * (B * c * D) := by
    have h2 : X ^ 2 ≤ X ^ 2 * (3 * n ^ 2 * v) := by
      nlinarith [sq_nonneg X]
    nlinarith [mul_le_mul_of_nonneg_left hX (by positivity : (0 : ℝ) ≤ 3 * v)]
  have h3 : v * (2 * M * X) ≤ v * (v * M ^ 2 + 12 * B * c * D) := by
    nlinarith [sq_nonneg (v * M - X)]
  exact le_of_mul_le_mul_left h3 hv

/-- Note 035 rough-9 joint-layer assembly: the ratio exceeds `123459/100` and hence `1234`. -/
theorem rough9_joint_layer_v2_assembly :
    (123459 : ℚ) / 100 < (2828427124 - 1336850828 - 310389773 + 99787 : ℚ) / (713380 + 243442) ∧
    (1234 : ℚ) < (2828427124 - 1336850828 - 310389773 + 99787 : ℚ) / (713380 + 243442) := by
  constructor <;> norm_num

/-- Note 037 exact gate: `187897649·797/203 > 737206463 > 188103549·199/51 + 811778`. -/
theorem merger_203_204_gate :
    (737206463 : ℚ) < 187897649 * 797 / 203 ∧ (188103549 * 199 / 51 + 811778 : ℚ) < 737206463 := by
  constructor <;> norm_num

/-- Note 038 scalar gate: `v > 0`, `3 n² v ≥ 1` and `16 n² X² ≤ 169 B c D` give
`2 M X ≤ v M² + (507/16) B c D`. -/
theorem weighted_budget_scalar_gate (v n X M B c D : ℝ) (hv : 0 < v) (hn : 1 ≤ 3 * n ^ 2 * v)
    (hX : 16 * n ^ 2 * X ^ 2 ≤ 169 * B * c * D) :
    2 * M * X ≤ v * M ^ 2 + 507 / 16 * B * c * D := by
  have h1 : X ^ 2 ≤ 507 / 16 * v * (B * c * D) := by
    have h2 : X ^ 2 ≤ X ^ 2 * (3 * n ^ 2 * v) := by
      nlinarith [sq_nonneg X]
    nlinarith [mul_le_mul_of_nonneg_left hX (by positivity : (0 : ℝ) ≤ 3 * v)]
  have h3 : v * (2 * M * X) ≤ v * (v * M ^ 2 + 507 / 16 * B * c * D) := by
    nlinarith [sq_nonneg (v * M - X)]
  exact le_of_mul_le_mul_left h3 hv

/-- Note 040 target 1: the degree `n+1` coefficient of `(1 - z X)/(1 - X)` is `1 - z`. -/
theorem dickman_prime_budget_gf (z : ℝ) (n : ℕ) :
    PowerSeries.coeff (n + 1)
      ((1 - PowerSeries.C z * PowerSeries.X) * PowerSeries.mk (fun _ => (1 : ℝ))) = 1 - z := by
  rw [sub_mul, one_mul, map_sub, mul_assoc, mul_comm PowerSeries.X, ← mul_assoc,
    PowerSeries.coeff_succ_mul_X, PowerSeries.coeff_C_mul, PowerSeries.coeff_mk,
    PowerSeries.coeff_mk]
  ring

/-- Note 040 target 2: the degree `n+1` coefficient of `(1 - X) Σ z^k X^k` is `z^(n+1) - z^n`. -/
theorem dickman_parity_cancel_gf (z : ℝ) (n : ℕ) :
    PowerSeries.coeff (n + 1) ((1 - PowerSeries.X) * PowerSeries.mk (fun k => z ^ k))
      = z ^ (n + 1) - z ^ n := by
  rw [sub_mul, one_mul, map_sub, PowerSeries.coeff_succ_X_mul, PowerSeries.coeff_mk,
    PowerSeries.coeff_mk]

/-- Note 040 target 3: the slope at the cutoff is positive exactly when `α < 1/2`. -/
theorem g2_g3_slope_at_zero_cutoff (α : ℝ) :
    0 < -(1 / 2 : ℝ) * (-(Real.pi * Real.sqrt 2 / 2) + α * (Real.pi * Real.sqrt 2)) ↔ α < 1 / 2 := by
  have hk : 0 < Real.pi * Real.sqrt 2 := by positivity
  constructor
  · intro h; nlinarith
  · intro h; nlinarith

/-- Note 044 gate: for `u, v ≥ 0`, `x ≤ 476/67`, `y ≤ 116/15`, `x + y ≤ 1386/103`,
`u (476/67 - x) + v (116/15 - y) ≥ min u v · 143006/103515`, and
`5380513 · 143006/103515 > 7433180`. -/
theorem pair_weight_gate (u v x y : ℝ) (hu : 0 ≤ u) (hv : 0 ≤ v) (hx : x ≤ 476 / 67)
    (hy : y ≤ 116 / 15) (hxy : x + y ≤ 1386 / 103) :
    min u v * (143006 / 103515) ≤ u * (476 / 67 - x) + v * (116 / 15 - y) ∧
      (7433180 : ℚ) < 5380513 * 143006 / 103515 := by
  constructor
  · have ha : 0 ≤ 476 / 67 - x := by linarith
    have hb : 0 ≤ 116 / 15 - y := by linarith
    have hab : (143006 / 103515 : ℝ) ≤ (476 / 67 - x) + (116 / 15 - y) := by linarith
    have hm1 : min u v ≤ u := min_le_left _ _
    have hm2 : min u v ≤ v := min_le_right _ _
    nlinarith [mul_le_mul_of_nonneg_right hm1 ha, mul_le_mul_of_nonneg_right hm2 hb,
      mul_le_mul_of_nonneg_left hab (le_min hu hv)]
  · norm_num

/-- Note 046 target 1: `20u² - 43u + 18 = 20 (u - 1/2)² + 23 (1/2 - u) + 3/2`, positive for `u ≤ 1/2`. -/
theorem g761_monotone_poly_pos (u : ℝ) :
    20 * u ^ 2 - 43 * u + 18 = 20 * (u - 1 / 2) ^ 2 + 23 * (1 / 2 - u) + 3 / 2 ∧
      (u ≤ 1 / 2 → 0 < 20 * u ^ 2 - 43 * u + 18) := by
  refine ⟨by ring, fun h => ?_⟩
  nlinarith [sq_nonneg (u - 1 / 2)]

/-- Note 046 target 2: `(39/1000)(24/10)(29/10)³ > 228/100 > 1`. -/
theorem g2_unb_global_sine_ratio_gate :
    (228 : ℚ) / 100 < (39 / 1000) * (24 / 10) * (29 / 10) ^ 3 ∧
      (1 : ℚ) < (39 / 1000) * (24 / 10) * (29 / 10) ^ 3 := by
  constructor <;> norm_num

/-- Note 046 target 3: ordered `x2 ≥ … ≥ x6`, `x2 + x3 + sT < 1/4` and `x4 + x5 + x6 > b`
give `3 sT < 3/4 - 2 b`. -/
theorem a6_small_tail_bounds (x2 x3 x4 x5 x6 sT b : ℝ) (h23 : x3 ≤ x2) (h34 : x4 ≤ x3)
    (h45 : x5 ≤ x4) (h56 : x6 ≤ x5) (hs : x2 + x3 + sT < 1 / 4) (hb : b < x4 + x5 + x6) :
    3 * sT < 3 / 4 - 2 * b := by
  linarith

/-- Note 046 target 4, arms 1A and 1B: exact sums and ratios. -/
theorem r28_track2_continuum_rational_gates :
    ((1414213 : ℚ) / 10 ^ 6 + 119 / 12500 - 59907 / 10 ^ 6 + 3 / 2500 - 2863 / 10 ^ 6
        - 5213 / 200000 - 13589 / 10 ^ 6 - 24331 / 10 ^ 6 - 1537 / 500000 = 20236 / 15625) ∧
    ((54307 : ℚ) / 250000 + 1383 / 10 ^ 6 + 329 / 500000 + 1973 / 10 ^ 6 + 291 / 125000
        + 3 / 6250 + 31019 / 10 ^ 6 + 1537 / 500000 = 258143 / 10 ^ 6) ∧
    ((20236 : ℚ) / 15625) / (258143 / 10 ^ 6) = 1295104 / 258143 ∧ (5 : ℚ) < 1295104 / 258143 ∧
    ((4949747 : ℚ) / 500000 - 436997 / 200000 - 560039 / 10 ^ 6 + 35309 / 10 ^ 6 - 5827 / 500000
        - 53603 / 250000 - 29167 / 250000 - 108867 / 500000 - 79 / 2500 = 6597711 / 10 ^ 6) ∧
    ((632059 : ℚ) / 10 ^ 6 + 8899 / 100000 + 40621 / 10 ^ 6 + 10769 / 500000 + 14659 / 500000
        + 6213 / 250000 + 1019 / 250000 + 28003 / 100000 + 79 / 2500 = 288271 / 250000) ∧
    ((6597711 : ℚ) / 10 ^ 6) / (288271 / 250000) = 6597711 / 1153084 ∧
    (572 : ℚ) / 100 < 6597711 / 1153084 := by
  refine ⟨by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num,
    by norm_num, by norm_num⟩

end Conf2Round28Island1Quorum
