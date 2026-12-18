import Mathlib

/-!
# Round 30, Island 1 (Quorum-Trellis)

Finite rational and algebraic gates only.  External inputs are named in each docstring.
-/

namespace Conf2Round30Island1Quorum

/-- Three-fifths shift-two gate: with `E ≥ 2.221439`, `T ≤ 1.215`, `fifth ≤ .002849`,
`six ≤ .19309576`, `B ≤ .34620342`, `S ≤ .05340517` and
`P ≥ E - T - 4 fifth - six - 2(B+S) - .00001`, one has `P ≥ .00272006`, hence
`P - .00164 ≥ .00108006`, and `1.21125377 + .0035 < 1.215`.  The first bound is exact. -/
theorem three_fifths_shift_two (E T fifth six B S P : ℝ) (hE : 2.221439 ≤ E) (hT : T ≤ 1.215)
    (hf : fifth ≤ 0.002849) (h6 : six ≤ 0.19309576) (hB : B ≤ 0.34620342)
    (hS : S ≤ 0.05340517)
    (hP : E - T - 4 * fifth - six - 2 * (B + S) - 0.00001 ≤ P) :
    0.00272006 ≤ P ∧ 0.00108006 ≤ P - 0.00164 ∧ (1.21125377 + 0.0035 : ℝ) < 1.215 := by
  refine ⟨?_, ?_, by norm_num⟩ <;> norm_num at * <;> linarith

/-- Number of cycles of a permutation, counting fixed points. -/
def cycleCount {α : Type*} [Fintype α] [DecidableEq α] (σ : Equiv.Perm α) : ℕ :=
  σ.cycleType.card + (σ.supportᶜ).card

/-- Sign of the cycle count: `(-1)^(number of cycles) = (-1)^n · sign σ`, where cycles include fixed
points and `n` is the size of the underlying finite type. -/
theorem cycleCount_sign {α : Type*} [Fintype α] [DecidableEq α] (σ : Equiv.Perm α) :
    ((-1 : ℤ) ^ cycleCount σ) = (-1) ^ Fintype.card α * ((Equiv.Perm.sign σ : ℤˣ) : ℤ) := by
  have h1 := Equiv.Perm.sign_of_cycleType σ
  have h2 := Equiv.Perm.sum_cycleType σ
  have h3 : σ.support.card + (σ.supportᶜ).card = Fintype.card α := by
    rw [Finset.card_add_card_compl]
  rw [h1, h2]
  unfold cycleCount
  rw [Units.val_pow_eq_pow_val]
  simp only [Units.val_neg, Units.val_one]
  rw [← h3, pow_add]
  have : ((-1 : ℤ) ^ σ.support.card) * (-1) ^ σ.support.card = 1 := by
    rw [← pow_add, ← two_mul, pow_mul]; simp
  calc (-1 : ℤ) ^ (Multiset.card σ.cycleType) * (-1) ^ (σ.supportᶜ).card
      = ((-1) ^ σ.support.card * (-1) ^ σ.support.card) *
          ((-1) ^ (σ.supportᶜ).card * (-1) ^ (Multiset.card σ.cycleType)) := by rw [this]; ring
    _ = _ := by ring

/-- Cycle-packing cancellation: on a finite type with at least two elements, the sum over all
permutations of `(-1)^(number of cycles)` vanishes (compose with a transposition). -/
theorem cycle_count_sum_zero (α : Type*) [Fintype α] [DecidableEq α] (h : 2 ≤ Fintype.card α) :
    ∑ σ : Equiv.Perm α, ((-1 : ℤ) ^ cycleCount σ) = 0 := by
  have h1 : 1 < Fintype.card α := by omega
  obtain ⟨a, b, hab⟩ := Fintype.one_lt_card_iff.mp h1
  have key := Equiv.sum_comp (Equiv.mulLeft (Equiv.swap a b))
    (fun σ : Equiv.Perm α => ((Equiv.Perm.sign σ : ℤˣ) : ℤ))
  simp only [Equiv.coe_mulLeft, Equiv.Perm.sign_mul, Equiv.Perm.sign_swap hab,
    Units.val_mul, Units.val_neg, Units.val_one, neg_mul, one_mul,
    Finset.sum_neg_distrib] at key
  have hs : ∑ σ : Equiv.Perm α, ((Equiv.Perm.sign σ : ℤˣ) : ℤ) = 0 := by linarith
  have : ∀ σ : Equiv.Perm α, ((-1 : ℤ) ^ cycleCount σ)
      = (-1) ^ Fintype.card α * ((Equiv.Perm.sign σ : ℤˣ) : ℤ) := cycleCount_sign
  rw [Finset.sum_congr rfl (fun σ _ => this σ), ← Finset.mul_sum, hs, mul_zero]

/-- The hypothesis cannot be dropped: on a one-element type the sum is `-1`. -/
theorem cycle_count_sum_unit : ∑ σ : Equiv.Perm Unit, ((-1 : ℤ) ^ cycleCount σ) = -1 := by
  have h := cycleCount_sign (Equiv.refl Unit)
  have hs : ∑ σ : Equiv.Perm Unit, ((-1 : ℤ) ^ cycleCount σ) = (-1) ^ cycleCount (1 : Equiv.Perm Unit) := by
    rw [Fintype.sum_unique]
    congr
  rw [hs]
  have h' : ((-1 : ℤ) ^ cycleCount (1 : Equiv.Perm Unit)) =
      (-1) ^ Fintype.card Unit * ((Equiv.Perm.sign (1 : Equiv.Perm Unit) : ℤˣ) : ℤ) := cycleCount_sign 1
  rw [h']; simp

/-- Parity and cutoff gate for the cycle-packing note: for naturals with `M` even, `W ≤ M`,
`n + W = 2M`, `U ≡ r (mod 2)` and `h + ξ = M - W + U`, one has
`(-1)^(n+r+ξ+j) = (-1)^(h+j)`, and `U ≤ M - W` gives `h ≤ 2 (M - W)`. -/
theorem cycle_parity_cutoff_gate (M W U xi n r h j : ℕ) (hM : M % 2 = 0) (hW : W ≤ M)
    (hn : n + W = 2 * M) (hUr : U % 2 = r % 2) (hh : h + xi = M - W + U) :
    ((-1 : ℤ) ^ (n + r + xi + j) = (-1) ^ (h + j)) ∧ (U ≤ M - W → h ≤ 2 * (M - W)) := by
  constructor
  · rw [neg_one_pow_eq_pow_mod_two (n + r + xi + j), neg_one_pow_eq_pow_mod_two (h + j)]
    congr 1
    omega
  · intro hU
    omega


/-- Prime-free even sine modes: the sine kernel vanishes at both endpoints, and the
complement pairing `x ↦ 1 - x` flips its sign, so the even-sine sector vanishes on primes and
on even `Ω`. -/
theorem even_sine_prime_and_even_vanish (m : ℤ) (x : ℝ) :
    (Real.sin (2 * Real.pi * m * 0) - Real.sin (2 * Real.pi * m * 1) = 0) ∧
    Real.sin (2 * Real.pi * m * (1 - x)) = - Real.sin (2 * Real.pi * m * x) := by
  constructor
  · have h : 2 * Real.pi * (m : ℝ) * 1 = (m : ℝ) * (2 * Real.pi) := by ring
    have h0 := Real.sin_int_mul_two_pi_sub 0 m
    rw [h]
    simp at h0 ⊢
    exact h0
  · have h : 2 * Real.pi * (m : ℝ) * (1 - x) = (m : ℝ) * (2 * Real.pi) - 2 * Real.pi * m * x := by
      ring
    rw [h, Real.sin_int_mul_two_pi_sub]

/-- Exact `C^3` harmonic decay: if `∑ c = 0` and `∑ c f² = 0` over `f = 1, 3, 5, 7`, then the
`1/(16u² - f²)` sum equals the fifth-order form with `f⁴`. -/
theorem c3_fifth_order_harmonic_decay (c₁ c₂ c₃ c₄ u : ℚ)
    (h0 : c₁ + c₂ + c₃ + c₄ = 0) (h2 : c₁ + 9 * c₂ + 25 * c₃ + 49 * c₄ = 0)
    (hu : u ≠ 0) (h1 : 16 * u ^ 2 ≠ 1) (h3 : 16 * u ^ 2 ≠ 9) (h5 : 16 * u ^ 2 ≠ 25)
    (h7 : 16 * u ^ 2 ≠ 49) :
    8 * u * c₁ / (16 * u ^ 2 - 1 ^ 2) + 8 * u * c₂ / (16 * u ^ 2 - 3 ^ 2)
      + 8 * u * c₃ / (16 * u ^ 2 - 5 ^ 2) + 8 * u * c₄ / (16 * u ^ 2 - 7 ^ 2)
    = (1 / (32 * u ^ 3)) * (1 ^ 4 * c₁ / (16 * u ^ 2 - 1 ^ 2) + 3 ^ 4 * c₂ / (16 * u ^ 2 - 3 ^ 2)
      + 5 ^ 4 * c₃ / (16 * u ^ 2 - 5 ^ 2) + 7 ^ 4 * c₄ / (16 * u ^ 2 - 7 ^ 2)) := by
  have key : ∀ c f : ℚ, 16 * u ^ 2 - f ^ 2 ≠ 0 →
      8 * u * c / (16 * u ^ 2 - f ^ 2)
        = 8 * u * c / (16 * u ^ 2) + 8 * u * (c * f ^ 2) / (256 * u ^ 4)
          + (1 / (32 * u ^ 3)) * (f ^ 4 * c / (16 * u ^ 2 - f ^ 2)) := by
    intro c f hf
    have hf' : u ^ 2 * 16 - f ^ 2 ≠ 0 := by rw [mul_comm]; exact hf
    field_simp [hf']
    ring
  have d1 : 16 * u ^ 2 - 1 ^ 2 ≠ 0 := sub_ne_zero.mpr (by intro h; apply h1; linarith)
  have d3 : 16 * u ^ 2 - 3 ^ 2 ≠ 0 := sub_ne_zero.mpr (by intro h; apply h3; linarith)
  have d5 : 16 * u ^ 2 - 5 ^ 2 ≠ 0 := sub_ne_zero.mpr (by intro h; apply h5; linarith)
  have d7 : 16 * u ^ 2 - 7 ^ 2 ≠ 0 := sub_ne_zero.mpr (by intro h; apply h7; linarith)
  rw [key c₁ 1 d1, key c₂ 3 d3, key c₃ 5 d5, key c₄ 7 d7]
  have e0 : 8 * u * c₁ / (16 * u ^ 2) + 8 * u * c₂ / (16 * u ^ 2)
      + 8 * u * c₃ / (16 * u ^ 2) + 8 * u * c₄ / (16 * u ^ 2) = 0 := by
    have : 8 * u * c₁ / (16 * u ^ 2) + 8 * u * c₂ / (16 * u ^ 2)
      + 8 * u * c₃ / (16 * u ^ 2) + 8 * u * c₄ / (16 * u ^ 2)
      = 8 * u * (c₁ + c₂ + c₃ + c₄) / (16 * u ^ 2) := by ring
    rw [this, h0]; simp
  have e2 : 8 * u * (c₁ * 1 ^ 2) / (256 * u ^ 4) + 8 * u * (c₂ * 3 ^ 2) / (256 * u ^ 4)
      + 8 * u * (c₃ * 5 ^ 2) / (256 * u ^ 4) + 8 * u * (c₄ * 7 ^ 2) / (256 * u ^ 4) = 0 := by
    have : 8 * u * (c₁ * 1 ^ 2) / (256 * u ^ 4) + 8 * u * (c₂ * 3 ^ 2) / (256 * u ^ 4)
      + 8 * u * (c₃ * 5 ^ 2) / (256 * u ^ 4) + 8 * u * (c₄ * 7 ^ 2) / (256 * u ^ 4)
      = 8 * u * (c₁ + 9 * c₂ + 25 * c₃ + 49 * c₄) / (256 * u ^ 4) := by ring
    rw [this, h2]; simp
  linear_combination e0 + e2

/-- The three arms satisfy `∑ c = ∑ c f² = 0` and have the stated `∑ |c| f⁴`. -/
theorem c3_arm_moment_gates :
    (2 + (-3) + 1 : ℚ) = 0 ∧ (2 * 1 + (-3) * 9 + 1 * 25 : ℚ) = 0 ∧
    (2 * 1 + 3 * 81 + 1 * 625 : ℚ) = 870 ∧
    (300 + (-402) + 70 + 32 : ℚ) = 0 ∧ (300 * 1 + (-402) * 9 + 70 * 25 + 32 * 49 : ℚ) = 0 ∧
    (300 * 1 + 402 * 81 + 70 * 625 + 32 * 2401 : ℚ) = 153444 ∧
    (600 + (-903) + 305 + (-2) : ℚ) = 0 ∧
    (600 * 1 + (-903) * 9 + 305 * 25 + (-2) * 49 : ℚ) = 0 ∧
    (600 * 1 + 903 * 81 + 305 * 625 + 2 * 2401 : ℚ) = 269170 := by
  norm_num

/-- Exact assembly of the three prime-free arms: the `C` totals, the `E/C` brackets and
the cap-4 prime floors. -/
theorem primefree_dual_modes_gates :
    (20315469 / 10 ^ 8 + 1856537 / 5000000 + (14437131 / 10 ^ 8 - 9123261 / 10 ^ 8) / 2 : ℚ)
      = 7512893 / 12500000 ∧
    (7085811 / 2500000 : ℚ) / (7512893 / 12500000) = 35429055 / 7512893 ∧
    (47157 / 10000 : ℚ) < 35429055 / 7512893 ∧ (35429055 / 7512893 : ℚ) < 472 / 100 ∧
    ((7085811 / 2500000 : ℚ) - 4 * (7512893 / 12500000)) / (282842713 / 10 ^ 8)
      = 43019864 / 282842713 ∧ (19 / 125 : ℚ) < 43019864 / 282842713 ∧
    (35779621 / 10 ^ 8 + 2135893 / 10 ^ 6 + (2319428129 / 10 ^ 8 - 528907297 / 10 ^ 8) / 2 : ℚ)
      = 1144629337 / 10 ^ 8 ∧
    (5782666871 / 20000000 : ℚ) / (1144629337 / 10 ^ 8) = 932688205 / 36923527 ∧
    (101 / 4 : ℚ) < 932688205 / 36923527 ∧ (932688205 / 36923527 : ℚ) < 253 / 10 ∧
    ((5782666871 / 20000000 : ℚ) - 4 * (1144629337 / 10 ^ 8)) / (46951890271 / 10 ^ 8)
      = 24334817007 / 46951890271 ∧ (259 / 500 : ℚ) < 24334817007 / 46951890271 ∧
    (1576603 / 10 ^ 8 + 48719591 / 10 ^ 8
        + (232268739 / 25000000 - 32594817 / 25000000) / 2 : ℚ) = 224822019 / 50000000 ∧
    (80460452951 / 10 ^ 8 : ℚ) / (224822019 / 50000000) = 80460452951 / 449644038 ∧
    (1789 / 10 : ℚ) < 80460452951 / 449644038 ∧ (80460452951 / 449644038 : ℚ) < 179 ∧
    ((80460452951 / 10 ^ 8 : ℚ) - 4 * (224822019 / 50000000)) / (84569971030 / 10 ^ 8)
      = 78661876799 / 84569971030 ∧ (93 / 100 : ℚ) < 78661876799 / 84569971030 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Twelve terms of the `log 2` series already exceed `69314718 / 10^8`. -/
theorem log_two_series_lower :
    (69314718 / 10 ^ 8 : ℚ) < ∑ k ∈ Finset.range 12, (2 : ℚ) / ((2 * k + 1) * 3 ^ (2 * k + 1)) := by
  simp only [Finset.sum_range_succ, Finset.sum_range_zero]
  norm_num

/-- Exact two-sided brackets for `V_31(8)` and `V_35(8)`: the primal objective over the
rational `log 2` lower bound lies strictly above the dual bound and at most the published
primal bound, with the stated widths. -/
theorem vn8_two_sided_brackets :
    let L : ℚ := 69314718 / 10 ^ 8
    let obj31 : ℚ := 283421985080711081355254709198332757608447 / 941781949332768860462492311274441932800000
    let obj35 : ℚ := 110795672699356171560807516410143390931716372259 / 375708212320485924067170266044417368391680000000
    (434103 / 10 ^ 6 < obj31 / L ∧ obj31 / L ≤ 54271 / 125000 ∧
      (54271 / 125000 : ℚ) - 434103 / 10 ^ 6 = 13 / 200000) ∧
    (425361 / 10 ^ 6 < obj35 / L ∧ obj35 / L ≤ 2127241 / 5000000 ∧
      (2127241 / 5000000 : ℚ) - 425361 / 10 ^ 6 = 109 / 1250000) := by
  intro L obj31 obj35
  refine ⟨⟨?_, ?_, ?_⟩, ⟨?_, ?_, ?_⟩⟩ <;> norm_num [L, obj31, obj35]

/-- Slater box repair: the box constraints on the damped point are exactly the two linear
threshold conditions on `λ`, and `λ = 1` always lands strictly inside when `0 < s < M`. -/
theorem slater_box_repair (M a s lam : ℝ) :
    (0 ≤ (1 - lam) * a + lam * s ∧ (1 - lam) * a + lam * s ≤ M) ↔
      (-a ≤ lam * (s - a) ∧ a - M ≤ lam * (a - s)) := by
  constructor <;> rintro ⟨h1, h2⟩ <;> constructor <;> nlinarith

/-- Full damping always repairs the overshoot when the interior point `s` lies in `(0, M)`. -/
theorem slater_full_damping (M a s : ℝ) (hs0 : 0 < s) (hsM : s < M) :
    ∃ lam : ℝ, 0 ≤ lam ∧ lam ≤ 1 ∧ 0 ≤ (1 - lam) * a + lam * s ∧
      (1 - lam) * a + lam * s ≤ M := by
  refine ⟨1, by norm_num, le_refl _, ?_, ?_⟩ <;> nlinarith


/-- Rational gates for one Type II band and one filter: with `sq2_hi = 141421357 / 10^8`,
the ratio `E / C` lies in the stated bracket, `E - 4 C` clears its floor, and the
shift-two prime floor `(E - 4 C) / (k sq2_hi)` clears its stated bound. -/
theorem type2_poisson_rational_gates :
    ((141421357 / 10 ^ 8 : ℚ) ^ 2 > 2) ∧
    ((4716 / 1000 : ℚ) < (1305177 / 10 ^ 6) / (276749 / 10 ^ 6) ∧ ((1305177 / 10 ^ 6 : ℚ)) / (276749 / 10 ^ 6) < 4717 / 1000 ∧
      (1305177 / 10 ^ 6 : ℚ) - 4 * (276749 / 10 ^ 6) = 198181 / 10 ^ 6 ∧ (19 / 100 : ℚ) < 198181 / 10 ^ 6 ∧
      (1401 / 10000 : ℚ) < ((1305177 / 10 ^ 6 : ℚ) - 4 * (276749 / 10 ^ 6)) / (1 * (141421357 / 10 ^ 8))) ∧
    ((5618 / 1000 : ℚ) < (6529887 / 10 ^ 6) / (1162227 / 10 ^ 6) ∧ ((6529887 / 10 ^ 6 : ℚ)) / (1162227 / 10 ^ 6) < 5619 / 1000 ∧
      (6529887 / 10 ^ 6 : ℚ) - 4 * (1162227 / 10 ^ 6) = 1880979 / 10 ^ 6 ∧ (188 / 100 : ℚ) < 1880979 / 10 ^ 6 ∧
      (19 / 100 : ℚ) < ((6529887 / 10 ^ 6 : ℚ) - 4 * (1162227 / 10 ^ 6)) / (7 * (141421357 / 10 ^ 8))) ∧
    ((4860 / 1000 : ℚ) < (1303129 / 500000) / (33513 / 62500) ∧ ((1303129 / 500000 : ℚ)) / (33513 / 62500) < 4861 / 1000 ∧
      (1303129 / 500000 : ℚ) - 4 * (33513 / 62500) = 230713 / 500000 ∧ (46 / 100 : ℚ) < 230713 / 500000 ∧
      (815 / 10000 : ℚ) < ((1303129 / 500000 : ℚ) - 4 * (33513 / 62500)) / (4 * (141421357 / 10 ^ 8))) ∧
    ((5508 / 1000 : ℚ) < (1312559 / 10 ^ 6) / (119141 / 500000) ∧ ((1312559 / 10 ^ 6 : ℚ)) / (119141 / 500000) < 5509 / 1000 ∧
      (1312559 / 10 ^ 6 : ℚ) - 4 * (119141 / 500000) = 359431 / 10 ^ 6 ∧ (359 / 1000 : ℚ) < 359431 / 10 ^ 6 ∧
      (2541 / 10000 : ℚ) < ((1312559 / 10 ^ 6 : ℚ) - 4 * (119141 / 500000)) / (1 * (141421357 / 10 ^ 8))) ∧
    ((7147 / 1000 : ℚ) < (861399 / 125000) / (241031 / 250000) ∧ ((861399 / 125000 : ℚ)) / (241031 / 250000) < 7148 / 1000 ∧
      (861399 / 125000 : ℚ) - 4 * (241031 / 250000) = 379337 / 125000 ∧ (3 : ℚ) < 379337 / 125000 ∧
      (3065 / 10000 : ℚ) < ((861399 / 125000 : ℚ) - 4 * (241031 / 250000)) / (7 * (141421357 / 10 ^ 8))) ∧
    ((6953 / 1000 : ℚ) < (184271 / 62500) / (52999 / 125000) ∧ ((184271 / 62500 : ℚ)) / (52999 / 125000) < 6954 / 1000 ∧
      (184271 / 62500 : ℚ) - 4 * (52999 / 125000) = 78273 / 62500 ∧ (5 / 4 : ℚ) < 78273 / 62500 ∧
      (2213 / 10000 : ℚ) < ((184271 / 62500 : ℚ) - 4 * (52999 / 125000)) / (4 * (141421357 / 10 ^ 8))) := by
  refine ⟨by norm_num, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;>
    refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- The `g431` and `g541` monotonicity polynomials on `0 ≤ u ≤ 1/2`. -/
theorem g431_g541_monotone_polys (u : ℝ) (h0 : 0 ≤ u) (h1 : u ≤ 1 / 2) :
    (4 - 9 * (3 - 4 * u) - 5 * (5 - 20 * u + 16 * u ^ 2)
        = -8 * ((1 - 2 * u) * (6 - 5 * u)) ∧ 0 ≤ (1 - 2 * u) * (6 - 5 * u)) ∧
    (5 - 12 * (3 - 4 * u) - 5 * (5 - 20 * u + 16 * u ^ 2)
        = -4 * (20 * (1 / 2 - u) ^ 2 + 17 * (1 / 2 - u) + 1 / 2) ∧
      0 < 20 * (1 / 2 - u) ^ 2 + 17 * (1 / 2 - u) + 1 / 2) := by
  refine ⟨⟨by ring, ?_⟩, ⟨by ring, ?_⟩⟩
  · exact mul_nonneg (by linarith) (by linarith)
  · nlinarith [sq_nonneg (1 / 2 - u)]

/-- Linear algebra for the six-element simplex tail: five strict simplex bounds force
`3 sT < 3/4 - 2 b`, hence `sT < 1/36` at `b = 1/3` and `sT < 1/60` at `b = 7/20`. -/
theorem a6_exact_simplex_tail (x2 x3 x4 x5 x6 sT b : ℝ)
    (h1 : x2 + x3 + sT < 1 / 4) (h2 : x4 + x5 + sT < 1 / 4) (h3 : x2 + x6 + sT < 1 / 4)
    (h4 : b < x2 + x3 + x4) (h5 : b < x2 + x5 + x6) :
    3 * sT < 3 / 4 - 2 * b ∧ (b = 1 / 3 → sT < 1 / 36) ∧ (b = 7 / 20 → sT < 1 / 60) := by
  have h : 3 * sT < 3 / 4 - 2 * b := by linarith
  refine ⟨h, ?_, ?_⟩
  · intro hb; subst hb; linarith
  · intro hb; subst hb; linarith

/-- The `V_39(8)` primal bracket: the exact objective over the rational `log 2` lower
bound lies above the dual bound and at most the published primal bound, with width
`1401 / 10^7`. -/
theorem vn8_n39_bracket :
    let L : ℚ := 69314718 / 10 ^ 8
    let obj39 : ℚ := 6758559192015750655111435573109660258030371301328486457 / 23362196385708649531779309093629045963493558190080000000
    (52153 / 125000 < obj39 / L ∧ obj39 / L ≤ 4173641 / 10 ^ 7 ∧
      (4173641 / 10 ^ 7 : ℚ) - 52153 / 125000 = 1401 / 10 ^ 7) := by
  intro L obj39
  refine ⟨?_, ?_, ?_⟩ <;> norm_num [L, obj39]

/-- Selberg-gap tolerances for the three prime-free arms: `1 - 4C/E` exceeds
15.17%, 84.16% and 97.76%, and equals `(E - 4C) / E` in each arm. -/
theorem selberg_gap_tolerances :
    (5377483 / 35429055 : ℚ) = 1 - 4 / (35429055 / 7512893) ∧ (1517 / 10000 : ℚ) < 5377483 / 35429055 ∧
    (784994097 / 932688205 : ℚ) = 1 - 4 / (932688205 / 36923527) ∧ (8416 / 10000 : ℚ) < 784994097 / 932688205 ∧
    (78661876799 / 80460452951 : ℚ) = 1 - 4 / (80460452951 / 449644038) ∧ (9776 / 10000 : ℚ) < 78661876799 / 80460452951 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

end Conf2Round30Island1Quorum
