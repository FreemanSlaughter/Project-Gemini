import Mathlib

namespace Conf2Round33Island3Quorum

/-- Euler-factor collapse: the squared-mean ratio of the singular-series factor is `1 + 1/(r-1)^3`. -/
theorem singular_series_variance_factor (r : ℝ) (h0 : r ≠ 0) (h1 : r ≠ 1) (h2 : r ≠ 2) :
    (1 + (2 * r - 3) / (r * (r - 2) ^ 2)) / (1 + 1 / (r * (r - 2))) ^ 2 = 1 + 1 / (r - 1) ^ 3 := by
  have a : r - 2 ≠ 0 := sub_ne_zero.2 h2
  have b : r - 1 ≠ 0 := sub_ne_zero.2 h1
  have c : r * (r - 2) + 1 ≠ 0 := by
    have : r * (r - 2) + 1 = (r - 1) ^ 2 := by ring
    rw [this]; exact pow_ne_zero 2 b
  have d : r * (r - 2) ≠ 0 := mul_ne_zero h0 a
  have e : 1 + 1 / (r * (r - 2)) ≠ 0 := by
    have : 1 + 1 / (r * (r - 2)) = (r * (r - 2) + 1) / (r * (r - 2)) := by field_simp
    rw [this]; exact div_ne_zero c d
  field_simp
  ring

/-- Exact ten-prime product of `1 + 1/(r-1)^3` for `r = 3, 5, …, 31`, with the stated rational bracket.
The tail bound `4624/4623` is taken as an explicit hypothesis, not proved here. -/
theorem singular_series_ten_prime_bracket :
    (1 + 1/((3:ℚ)-1)^3) * (1 + 1/((5:ℚ)-1)^3) * (1 + 1/((7:ℚ)-1)^3) * (1 + 1/((11:ℚ)-1)^3)
      * (1 + 1/((13:ℚ)-1)^3) * (1 + 1/((17:ℚ)-1)^3) * (1 + 1/((19:ℚ)-1)^3)
      * (1 + 1/((23:ℚ)-1)^3) * (1 + 1/((29:ℚ)-1)^3) * (1 + 1/((31:ℚ)-1)^3)
      = 195202711205810489590220201 / 169688142326893274726400000 ∧
    195202711205810489590220201 / 169688142326893274726400000 * (4624/4623) < (1151/1000 : ℚ) ∧
    1 + 1 / (1151/1000 : ℚ) = 2151/1151 ∧ (1868/1000 : ℚ) < 2151/1151 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Multiplicity undo: occurrence marking times `1/(1+v)` returns distinct-prime marking. -/
theorem dilation_multiplicity_undo (v om Om : ℝ) (hv : 1 ≤ v) (hom : 1 ≤ om) (hOm : 1 ≤ Om) :
    (1 + v) * (1 / (1 + v)) = 1 ∧
    ((1 + v) / (1 + Om)) * ((1 + Om) / ((1 + v) * om)) = 1 / om := by
  have a : (1 + v) ≠ 0 := by linarith
  have b : (1 + Om) ≠ 0 := by linarith
  have c : om ≠ 0 := by linarith
  constructor
  · field_simp
  · field_simp

/-- Core inequality for the general quartic simplex floor, for real `k ≥ 4`. -/
theorem affine_quartic_core (k E2 E3 E4 : ℝ) (hk : 4 ≤ k) (h2 : 0 ≤ E2) (hE4 : 0 ≤ E4)
    (h4 : E4 ≤ E2 ^ 2) (h3 : E3 ^ 2 ≤ E2 * E4) :
    (5 * k - 18) * E2 + k ^ 2 * E2 ^ 2
      ≤ 5 * (k - 2) * E2 + 5 * k ^ 2 * E2 ^ 2 - 8 * k * E3 - 2 * k ^ 2 * E4 := by
  have hk0 : 0 < k := by linarith
  have h3' : E3 ^ 2 ≤ E2 ^ 3 := by nlinarith [mul_le_mul_of_nonneg_left h4 h2]
  have hsq : (8 * k * E3) ^ 2 ≤ (8 * E2 + 2 * k ^ 2 * E2 ^ 2) ^ 2 := by
    nlinarith [sq_nonneg (E2 * (4 - k ^ 2 * E2)), mul_nonneg (sq_nonneg k) h2,
      mul_le_mul_of_nonneg_left h3' (sq_nonneg k)]
  have hB : 0 ≤ 8 * E2 + 2 * k ^ 2 * E2 ^ 2 := by positivity
  have : 8 * k * E3 ≤ 8 * E2 + 2 * k ^ 2 * E2 ^ 2 := by
    by_contra hc; push_neg at hc; nlinarith
  nlinarith [mul_le_mul_of_nonneg_left h4 (sq_nonneg k)]

/-- General quartic simplex floor on the affine hyperplane `Σ x_i = 1` (written with `x_i = 1/k + e_i`,
`Σ e_i = 0`, `k = |s| ≥ 4`): `k²(5S₂² - 2S₄) - (5k-2)S₂ ≥ (5k-18)E₂ + k²E₂² ≥ 0`. -/
theorem affine_quartic_simplex_floor {ι : Type*} (s : Finset ι) (e : ι → ℝ)
    (hk : 4 ≤ (s.card : ℝ)) (he : ∑ i ∈ s, e i = 0) :
    let k : ℝ := s.card
    let S2 := ∑ i ∈ s, (1 / k + e i) ^ 2
    let S4 := ∑ i ∈ s, (1 / k + e i) ^ 4
    let E2 := ∑ i ∈ s, e i ^ 2
    let E3 := ∑ i ∈ s, e i ^ 3
    let E4 := ∑ i ∈ s, e i ^ 4
    k ^ 2 * (5 * S2 ^ 2 - 2 * S4) - (5 * k - 2) * S2
        = 5 * (k - 2) * E2 + 5 * k ^ 2 * E2 ^ 2 - 8 * k * E3 - 2 * k ^ 2 * E4 ∧
    (5 * k - 18) * E2 + k ^ 2 * E2 ^ 2 ≤ k ^ 2 * (5 * S2 ^ 2 - 2 * S4) - (5 * k - 2) * S2 ∧
    0 ≤ k ^ 2 * (5 * S2 ^ 2 - 2 * S4) - (5 * k - 2) * S2 := by
  intro k S2 S4 E2 E3 E4
  have hk0 : 0 < k := by linarith
  have hkne : k ≠ 0 := hk0.ne'
  have hS2 : S2 = 1 / k + E2 := by
    have : ∀ i ∈ s, (1 / k + e i) ^ 2 = 1 / k ^ 2 + 2 * (1 / k) * e i + e i ^ 2 := by
      intro i _; ring
    simp only [S2, E2]
    rw [Finset.sum_congr rfl this, Finset.sum_add_distrib, Finset.sum_add_distrib,
      ← Finset.mul_sum, he, Finset.sum_const, nsmul_eq_mul]
    have : (s.card : ℝ) * (1 / k ^ 2) = 1 / k := by
      show k * (1 / k ^ 2) = 1 / k
      field_simp
    rw [this]; ring
  have hS4 : S4 = 1 / k ^ 3 + 6 / k ^ 2 * E2 + 4 / k * E3 + E4 := by
    have : ∀ i ∈ s, (1 / k + e i) ^ 4
        = 1 / k ^ 4 + 4 * (1 / k ^ 3) * e i + 6 / k ^ 2 * e i ^ 2 + 4 / k * e i ^ 3 + e i ^ 4 := by
      intro i _; field_simp; ring
    simp only [S4, E2, E3, E4]
    rw [Finset.sum_congr rfl this, Finset.sum_add_distrib, Finset.sum_add_distrib,
      Finset.sum_add_distrib, Finset.sum_add_distrib, ← Finset.mul_sum, he, Finset.sum_const,
      nsmul_eq_mul, ← Finset.mul_sum, ← Finset.mul_sum]
    have : (s.card : ℝ) * (1 / k ^ 4) = 1 / k ^ 3 := by
      show k * (1 / k ^ 4) = 1 / k ^ 3
      field_simp
    rw [this]; ring
  have hid : k ^ 2 * (5 * S2 ^ 2 - 2 * S4) - (5 * k - 2) * S2
      = 5 * (k - 2) * E2 + 5 * k ^ 2 * E2 ^ 2 - 8 * k * E3 - 2 * k ^ 2 * E4 := by
    rw [hS2, hS4]; field_simp; ring
  have hE2 : 0 ≤ E2 := Finset.sum_nonneg (fun i _ => sq_nonneg (e i))
  have hE4n : 0 ≤ E4 := Finset.sum_nonneg (fun i _ => by positivity)
  have hE4 : E4 ≤ E2 ^ 2 := by
    have hle : ∀ i ∈ s, e i ^ 4 ≤ e i ^ 2 * E2 := by
      intro i hi
      have : e i ^ 2 ≤ E2 :=
        Finset.single_le_sum (f := fun j => e j ^ 2) (fun j _ => sq_nonneg (e j)) hi
      calc e i ^ 4 = e i ^ 2 * e i ^ 2 := by ring
        _ ≤ e i ^ 2 * E2 := mul_le_mul_of_nonneg_left this (sq_nonneg _)
    calc E4 ≤ ∑ i ∈ s, e i ^ 2 * E2 := Finset.sum_le_sum hle
      _ = E2 * E2 := by rw [← Finset.sum_mul]
      _ = E2 ^ 2 := by ring
  have hE3 : E3 ^ 2 ≤ E2 * E4 := by
    have := Finset.sum_mul_sq_le_sq_mul_sq s (fun i => e i) (fun i => e i ^ 2)
    have h1 : ∑ i ∈ s, e i * e i ^ 2 = E3 := Finset.sum_congr rfl (fun i _ => by ring)
    have h2 : ∑ i ∈ s, e i ^ 2 = E2 := rfl
    have h3 : ∑ i ∈ s, (e i ^ 2) ^ 2 = E4 := Finset.sum_congr rfl (fun i _ => by ring)
    rw [h1, h2, h3] at this
    exact this
  have hc := affine_quartic_core k E2 E3 E4 hk hE2 hE4n hE4 hE3
  refine ⟨hid, by rw [hid]; exact hc, ?_⟩
  rw [hid]
  have : 0 ≤ (5 * k - 18) * E2 + k ^ 2 * E2 ^ 2 := by
    have : 0 ≤ 5 * k - 18 := by linarith
    positivity
  linarith

/-- The floor `(5 S₂² - 2 S₄)/S₂ ≥ (5k-2)/k²` is sharp at the centre `x_i = 1/k`; its values for
`k = 4, 5, 6, 7, 8` are `9/8, 23/25, 7/9, 33/49, 19/32`. -/
theorem affine_quartic_centre_values :
    (fun k : ℚ => (5 * (1/k) ^ 2 - 2 * (1/k ^ 3)) / (1/k)) 4 = 9/8 ∧
    (fun k : ℚ => (5 * (1/k) ^ 2 - 2 * (1/k ^ 3)) / (1/k)) 5 = 23/25 ∧
    (fun k : ℚ => (5 * (1/k) ^ 2 - 2 * (1/k ^ 3)) / (1/k)) 6 = 7/9 ∧
    (fun k : ℚ => (5 * (1/k) ^ 2 - 2 * (1/k ^ 3)) / (1/k)) 7 = 33/49 ∧
    (fun k : ℚ => (5 * (1/k) ^ 2 - 2 * (1/k ^ 3)) / (1/k)) 8 = 19/32 := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Exact rational vertices of the Maynard forbidden-gap polytope. Note `12α+7β = 82/21`, not `83/21`. -/
theorem maynard_forbidden_gap_boundaries :
    ((1/5 : ℚ) + 2/5 = 3/5 ∧ (1/5 : ℚ) ≤ (2/5) / 2 ∧ 2 * (1 - 1/5) / (2/5 : ℚ) = 4) ∧
    ((2/7 : ℚ) + 2/7 = 4/7 ∧ (2/7 : ℚ) ≤ 2/7 ∧ 2 * (1 - 2/7) / (2/7 : ℚ) = 5) ∧
    ((1/2 : ℚ) - 1/42 = 10/21 ∧ 2 * (1/42 : ℚ) = 1/21 ∧ (1/21 : ℚ) + 10/21 = 11/21 ∧
      12 * (1/21 : ℚ) + 7 * (10/21) = 82/21 ∧ (82/21 : ℚ) < 4 ∧
      20 * (1/21 : ℚ) + 19 * (10/21) = 10 ∧ 2 * (1 - 10/21) / (1/21 : ℚ) = 22) := by
  refine ⟨⟨?_, ?_, ?_⟩, ⟨?_, ?_, ?_⟩, ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩⟩ <;> norm_num

/-- The forbidden-divisor-gap equivalences: `α > 2(α-η) ↔ α < 2η` and `α + 2(1/2-η) < 1 ↔ α < 2η`. -/
theorem maynard_gap_equivalences (α η : ℝ) :
    (α > 2 * (α - η) ↔ α < 2 * η) ∧ (α + 2 * (1/2 - η) < 1 ↔ α < 2 * η) := by
  constructor <;> constructor <;> intro h <;> linarith

/-- Coefficients of `P_19` (numerators over 1000). -/
def cP19 (m : ℕ) : ℚ := ([9664, -63640, 257040, -657888, 1089480, -1164408, 775628, -292952, 47932] :
  List ℚ).getD m 0 / 1000

/-- Giant-vertex value `R_k(1,0,…,0)` for the degree-19 odd-power polynomial. -/
def giantVertex (k : ℕ) : ℚ :=
  (2 : ℚ) ^ (k - 1) / ((k.factorial : ℚ) * ((k - 1).factorial : ℚ)) *
    ∑ m ∈ Finset.range ((19 - k) / 2 + 1),
      ((k + 2 * m).factorial : ℚ) / ((2 * m + 1).factorial : ℚ) * cP19 ((k + 2 * m - 3) / 2)

/-- Exact giant-vertex values on `P_19`. -/
theorem p19_giant_vertex_values :
    giantVertex 3 = -2/25 ∧ giantVertex 5 = 12971/1875 ∧ giantVertex 7 = 206846/1875 ∧
    giantVertex 9 = 41887399/354375 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;>
    norm_num [giantVertex, cP19, Finset.sum_range_succ, Nat.factorial]

/-- One telescoping term: `1/(8k³) ≤ (1/16)(1/((k-1)k) - 1/(k(k+1)))` for `k ≥ 2`. -/
theorem tail_term_telescopes (k : ℝ) (hk : 2 ≤ k) :
    1 / (8 * k ^ 3) ≤ (1/16) * (1 / ((k - 1) * k) - 1 / (k * (k + 1))) := by
  have h1 : 0 < k - 1 := by linarith
  have h0 : 0 < k := by linarith
  have h2 : 0 < k + 1 := by linarith
  rw [div_sub_div _ _ (by positivity) (by positivity), ← mul_div_assoc, div_le_div_iff₀ (by positivity) (by positivity)]
  have : (k - 1) * k * (k * (k + 1)) * 16 - 0 = 16 * (k - 1) * k * (k * (k + 1)) := by ring
  nlinarith [mul_pos h1 h0, mul_pos h0 h2, mul_pos (mul_pos h1 h0) h2, mul_pos (mul_pos h1 h0) (mul_pos h0 h2)]

/-- Finite partial tail bound: `Σ_{k=18}^{N} 1/(8k³) ≤ 1/4896 - 1/(16 N (N+1))` for `N ≥ 17`. -/
theorem tail_partial_sum (N : ℕ) (hN : 17 ≤ N) :
    ∑ k ∈ Finset.Icc 18 N, (1 : ℝ) / (8 * (k : ℝ) ^ 3) ≤ 1 / 4896 - 1 / (16 * ((N : ℝ) * (N + 1))) := by
  induction N, hN using Nat.le_induction with
  | base => norm_num
  | succ N hN ih =>
    rw [Finset.sum_Icc_succ_top (by omega)]
    have hNr : (17 : ℝ) ≤ N := by exact_mod_cast hN
    have h := tail_term_telescopes ((N : ℝ) + 1) (by linarith)
    push_cast
    have e : (1/16 : ℝ) * (1 / (((N : ℝ) + 1 - 1) * ((N : ℝ) + 1)) - 1 / (((N : ℝ) + 1) * ((N : ℝ) + 1 + 1)))
        = 1 / (16 * ((N : ℝ) * (N + 1))) - 1 / (16 * (((N : ℝ) + 1) * ((N : ℝ) + 1 + 1))) := by
      have h1 : (N : ℝ) ≠ 0 := by linarith
      have h2 : (N : ℝ) + 1 ≠ 0 := by linarith
      have h3 : (N : ℝ) + 1 + 1 ≠ 0 := by linarith
      have h4 : (N : ℝ) + 1 - 1 = N := by ring
      rw [h4]
      field_simp
    linarith

/-- Prime-free tail bound: for any finite set `K` of integers `k ≥ 18`,
`∏ (1 + 1/(8k³)) ≤ 4896/4895 < 4624/4623`.  With `r = 2k + 1` this bounds the
`1 + 1/(r-1)³` Euler tail over primes `r ≥ 37`. -/
theorem euler_tail_bound (K : Finset ℕ) (hK : ∀ k ∈ K, 18 ≤ k) :
    ∏ k ∈ K, (1 + 1 / (8 * (k : ℝ) ^ 3)) ≤ 4896 / 4895 := by
  set N := max (K.sup id) 17 with hN
  have hsub : K ⊆ Finset.Icc 18 N := by
    intro k hk
    rw [Finset.mem_Icc]
    refine ⟨hK k hk, ?_⟩
    have : k ≤ K.sup id := Finset.le_sup (f := id) hk
    omega
  have hsum : ∑ k ∈ K, (1 : ℝ) / (8 * (k : ℝ) ^ 3) ≤ 1 / 4896 := by
    calc ∑ k ∈ K, (1 : ℝ) / (8 * (k : ℝ) ^ 3)
        ≤ ∑ k ∈ Finset.Icc 18 N, (1 : ℝ) / (8 * (k : ℝ) ^ 3) :=
          Finset.sum_le_sum_of_subset_of_nonneg hsub (fun k _ _ => by positivity)
      _ ≤ 1 / 4896 - 1 / (16 * ((N : ℝ) * (N + 1))) := tail_partial_sum N (le_max_right _ _)
      _ ≤ 1 / 4896 := by
          have : (0 : ℝ) ≤ 1 / (16 * ((N : ℝ) * (N + 1))) := by positivity
          linarith
  calc ∏ k ∈ K, (1 + 1 / (8 * (k : ℝ) ^ 3))
      ≤ ∏ k ∈ K, Real.exp (1 / (8 * (k : ℝ) ^ 3)) :=
        by
          apply Finset.prod_le_prod₀
          · intro k _; positivity
          · intro k _; linarith [Real.add_one_le_exp (1 / (8 * (k : ℝ) ^ 3))]
    _ = Real.exp (∑ k ∈ K, 1 / (8 * (k : ℝ) ^ 3)) := (Real.exp_sum _ _).symm
    _ ≤ Real.exp (1 / 4896) := Real.exp_le_exp.2 hsum
    _ ≤ 4896 / 4895 := by
        have h := Real.add_one_le_exp (-(1 / 4896 : ℝ))
        have hpos : 0 < Real.exp (-(1 / 4896 : ℝ)) := Real.exp_pos _
        have : Real.exp (1 / 4896) * Real.exp (-(1 / 4896 : ℝ)) = 1 := by
          rw [← Real.exp_add]; simp
        nlinarith [Real.exp_pos (1 / 4896 : ℝ)]

/-- The tail constant is below the room's `4624/4623`. -/
theorem euler_tail_constant_gate : (4896 / 4895 : ℚ) < 4624 / 4623 := by norm_num

/-- Parity-kernel splitting for `U^(4)`: the main and parity kernels recombine to `u^3 - a4 u^4 - a2 u^2` and `u`. -/
theorem u4_parity_kernel_splitting (u a4 a2 : ℝ) :
    u ^ 3 - ((u ^ 3 - u) / 2 + (a4 * u ^ 4 + a2 * u ^ 2) / 2)
      = (u + u ^ 3 - a4 * u ^ 4 - a2 * u ^ 2) / 2 ∧
    (u + u ^ 3 - a4 * u ^ 4 - a2 * u ^ 2) / 2 + (-u + u ^ 3 - a4 * u ^ 4 - a2 * u ^ 2) / 2
      = u ^ 3 - a4 * u ^ 4 - a2 * u ^ 2 ∧
    (u + u ^ 3 - a4 * u ^ 4 - a2 * u ^ 2) / 2 - (-u + u ^ 3 - a4 * u ^ 4 - a2 * u ^ 2) / 2 = u := by
  refine ⟨by ring, by ring, by ring⟩

/-- Uniform simplex fractions in the Maynard zone and the exact decomposition of `Y^(4)`. -/
theorem maynard_zone_uniform_simplex_fractions :
    1 - (1 - 3 * (1/5 : ℚ)) ^ 2 = 21/25 ∧ 1 - (1 - 3 * (2/7 : ℚ)) ^ 2 = 48/49 ∧
    1 - (1 - 4 * (1/5 : ℚ)) ^ 3 = 124/125 ∧
    (71/100 : ℚ) * (8/3) + (3/10) * 2 + 2 + (71/100) * (4/3) = 136/25 ∧
    (71/100 : ℚ) * (8/3) + (3/10) * 2 = 187/75 ∧ (71/100 : ℚ) * (4/3) = 71/75 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Scalar gates for `W^(9)` with `(b9, b7) = (13/20, 2/5)` and the exact `m = 10` phase boundary. -/
theorem w9_unimodal_scalar_gates :
    (8 : ℚ) - 8 * (13/20) - 6 * (2/5) = 2/5 ∧ (2/9 : ℚ) < (13/20) ^ 2 ∧
    36 * (13/20 : ℚ) ^ 2 = 1521/100 ∧ (7 : ℚ) < 1521/100 ∧
    ((12/7) * (13/20) + 2/5 : ℚ) ^ 2 = 2809/1225 ∧ (16/7 : ℚ) < 2809/1225 ∧
    (625 : ℚ) < 2484 * (13/20) ^ 2 ∧
    75 * ((138/125) * (13/20) + 2/5 : ℚ) ^ 2 = 5854827/62500 ∧ (92 : ℚ) < 5854827/62500 ∧
    (13/20 : ℚ) * (2/5) = 13/50 ∧ (7/27 : ℚ) < 13/50 ∧
    (7 * 10 - 7 = 6 * 10 + 3) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- The `m = 10` boundary: `7m - 7 < 6m + 3 ↔ m < 10` for natural `m`. -/
theorem w_phase_boundary_m10 (m : ℕ) : 7 * m - 7 < 6 * m + 3 ↔ m < 10 := by
  omega

/-- Closed-form Chowla adversary algebra: the weight lies in `[0, 2]` and has the stated values. -/
theorem a_star_counterexample_algebra (s ε : ℝ) (hs0 : 0 ≤ s) (hs1 : s ≤ 1) (hε : ε = 1 ∨ ε = -1) :
    0 ≤ 1 + ε * (1 - 2 * s) ∧ 1 + ε * (1 - 2 * s) ≤ 2 := by
  rcases hε with rfl | rfl <;> constructor <;> linarith

/-- Values of the adversary weight at primes and at a balanced semiprime, plus the `N`-identities. -/
theorem a_star_values_and_identities (N q : ℝ) (hN : N ≠ 0) (hq : q ≠ 0) :
    1 + (-1 : ℝ) * (1 - 2 * 0) = 0 ∧ 1 + (1 : ℝ) * (1 - 2 * (1/2)) = 1 ∧
    1 - 2 * ((N / 2 - 1) / N) = 2 / N ∧
    (1 / q) * (1 - 2 * q / N - 2 * ((N / 2 - 1) / N)) = (2 / N) * (1 / q - 1) := by
  refine ⟨by norm_num, by norm_num, ?_, ?_⟩
  · field_simp; ring
  · field_simp; ring

/-- The `GL_2` spectral wall: the exponent identity and the exact gaps. -/
def spectralDW (θ : ℚ) : ℚ := (1 - 2 * θ) / (3 - 2 * θ)

/-- The `a_max` exponent. -/
def spectralAmax (δ θ : ℚ) : ℚ :=
  min ((1 - θ) * (1 - δ)) ((5 - 9 * δ) / 4 - (3 / 2) * θ * (1 - δ))

theorem group_d_spectral_wall :
    (∀ α m δ : ℝ, (α - m / 2 + δ) - ((m + δ) + (2 * α - 2 * m + 2 * δ - 1)) / 2 = (1 - δ) / 2) ∧
    spectralDW 0 = 1/3 ∧ spectralDW (7/64) = 25/89 ∧
    spectralAmax (1/4) 0 = 11/16 ∧ spectralAmax (1/4) (7/64) = 289/512 ∧
    (1/2 : ℚ) - 25/89 = 39/178 ∧ (1/6 : ℚ) < 39/178 ∧ (987/10000 : ℚ) < 1/6 := by
  refine ⟨fun α m δ => by ring, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;>
    norm_num [spectralDW, spectralAmax, min_def]

/-- Rational bracket for the cubic constant `4/3 + 8 log(4/3) - π²/3` from bounds on `L` and `P`. -/
theorem g_cubic_c3_bracket (L P : ℝ) (hL1 : 287682 / 10 ^ 6 < L) (hL2 : L < 287683 / 10 ^ 6)
    (hP1 : 3141592 / 10 ^ 6 < P) (hP2 : P < 3141593 / 10 ^ 6) :
    34491 / 10 ^ 5 < 4 / 3 + 8 * L - P ^ 2 / 3 ∧ 4 / 3 + 8 * L - P ^ 2 / 3 < 34494 / 10 ^ 5 := by
  have hP0 : 0 < P := by linarith
  constructor <;> nlinarith

/-- Beta-half denominator: `7! · (15/8) = 9450`. -/
theorem beta_half_denominator : (Nat.factorial 7 : ℚ) * (15/8) = 9450 := by
  norm_num [Nat.factorial]

/-- Six-chamber proof that the quadratic form `F` is nonpositive on `y₁ ≥ … ≥ y₅ ≥ 0`, `y₁ ≤ 1`, `Σ y = 2`.
Each chamber gives the exact identity by `ring` and then the sign. -/
theorem q5_chamber_0 (y1 y2 y3 y4 y5 : ℝ) (h12 : y2 ≤ y1) (h23 : y3 ≤ y2) (h34 : y4 ≤ y3) (h45 : y5 ≤ y4) (h5 : 0 ≤ y5) (h1 : y1 ≤ 1) (hs : y1 + y2 + y3 + y4 + y5 = 2)
    (hc : y1 + y2 ≤ 1) :
    -(y1 ^ 2 + y2 ^ 2 + y3 ^ 2 + y4 ^ 2 + y5 ^ 2) + (1 - y1 - y2) ^ 2 + (1 - y1 - y3) ^ 2 + (1 - y1 - y4) ^ 2 + (1 - y1 - y5) ^ 2 + (1 - y2 - y3) ^ 2 + (1 - y2 - y4) ^ 2 + (1 - y2 - y5) ^ 2 + (1 - y3 - y4) ^ 2 + (1 - y3 - y5) ^ 2 + (1 - y4 - y5) ^ 2 = 2 * (y1 ^ 2 + y2 ^ 2 + y3 ^ 2 + y4 ^ 2 + y5 ^ 2 - 1) ∧ 2 * (y1 ^ 2 + y2 ^ 2 + y3 ^ 2 + y4 ^ 2 + y5 ^ 2 - 1) ≤ 0 := by
  constructor
  · have : y5 = 2 - y1 - y2 - y3 - y4 := by linarith
    subst this; ring
  · rcases le_total y1 (1/2) with hh | hh
    · nlinarith [mul_nonneg h5 (sub_nonneg.2 h45), mul_nonneg (h5.trans h45) (sub_nonneg.2 h34),
        mul_nonneg (h5.trans (h45.trans h34)) (sub_nonneg.2 h23), mul_nonneg (h5.trans (h45.trans (h34.trans h23))) (sub_nonneg.2 h12),
        mul_nonneg (h5.trans (h45.trans (h34.trans (h23.trans h12)))) (sub_nonneg.2 hh)]
    · nlinarith [mul_nonneg h5 (sub_nonneg.2 (h45.trans (h34.trans h23))),
        mul_nonneg (h5.trans h45) (sub_nonneg.2 (h34.trans h23)),
        mul_nonneg (h5.trans (h45.trans h34)) (sub_nonneg.2 h23),
        mul_nonneg (sub_nonneg.2 hh) (sub_nonneg.2 h1),
        mul_nonneg (sub_nonneg.2 (show y2 ≤ 1 - y1 by linarith)) (show 0 ≤ y2 + y3 + y4 + y5 by linarith)]

theorem q5_chamber_1 (y1 y2 y3 y4 y5 : ℝ) (h12 : y2 ≤ y1) (h23 : y3 ≤ y2) (h34 : y4 ≤ y3) (h45 : y5 ≤ y4) (h5 : 0 ≤ y5) (h1 : y1 ≤ 1) (hs : y1 + y2 + y3 + y4 + y5 = 2)
    (hc1 : 1 ≤ y1 + y2) (hc2 : y1 + y3 ≤ 1) :
    -(y1 ^ 2 + y2 ^ 2 + y3 ^ 2 + y4 ^ 2 + y5 ^ 2) - (1 - y1 - y2) ^ 2 + (1 - y1 - y3) ^ 2 + (1 - y1 - y4) ^ 2 + (1 - y1 - y5) ^ 2 + (1 - y2 - y3) ^ 2 + (1 - y2 - y4) ^ 2 + (1 - y2 - y5) ^ 2 + (1 - y3 - y4) ^ 2 + (1 - y3 - y5) ^ 2 + (1 - y4 - y5) ^ 2 = -4 * y4 * y5 + 2 * (1 - y1 - y3) ^ 2 + 2 * (1 - y2 - y3) ^ 2 ∧ -4 * y4 * y5 + 2 * (1 - y1 - y3) ^ 2 + 2 * (1 - y2 - y3) ^ 2 ≤ 0 := by
  constructor
  · have : y5 = 2 - y1 - y2 - y3 - y4 := by linarith
    subst this; ring
  · have ha : 0 ≤ 1 - y1 - y3 := by linarith
    have hb : 0 ≤ 1 - y2 - y3 := by linarith
    have hab : (1 - y1 - y3) + (1 - y2 - y3) ≤ y5 := by linarith
    nlinarith [mul_nonneg ha hb, mul_nonneg h5 (sub_nonneg.2 h45), mul_nonneg (h5.trans h45) (sub_nonneg.2 h45),
      mul_nonneg (add_nonneg ha hb) (sub_nonneg.2 hab), mul_nonneg h5 (h5.trans h45)]

theorem q5_chamber_2 (y1 y2 y3 y4 y5 : ℝ) (h12 : y2 ≤ y1) (h23 : y3 ≤ y2) (h34 : y4 ≤ y3) (h45 : y5 ≤ y4) (h5 : 0 ≤ y5) (h1 : y1 ≤ 1) (hs : y1 + y2 + y3 + y4 + y5 = 2)
    (hc1 : 1 ≤ y1 + y3) (hc2 : y1 + y4 ≤ 1) (hc3 : y2 + y3 ≤ 1) :
    -(y1 ^ 2 + y2 ^ 2 + y3 ^ 2 + y4 ^ 2 + y5 ^ 2) - (1 - y1 - y2) ^ 2 - (1 - y1 - y3) ^ 2 + (1 - y1 - y4) ^ 2 + (1 - y1 - y5) ^ 2 + (1 - y2 - y3) ^ 2 + (1 - y2 - y4) ^ 2 + (1 - y2 - y5) ^ 2 + (1 - y3 - y4) ^ 2 + (1 - y3 - y5) ^ 2 + (1 - y4 - y5) ^ 2 = -4 * y4 * y5 + 2 * (1 - y2 - y3) ^ 2 ∧ -4 * y4 * y5 + 2 * (1 - y2 - y3) ^ 2 ≤ 0 := by
  constructor
  · have : y5 = 2 - y1 - y2 - y3 - y4 := by linarith
    subst this; ring
  · have hcc : 0 ≤ 1 - y2 - y3 := by linarith
    have hcy : 1 - y2 - y3 ≤ y5 := by linarith
    nlinarith [mul_nonneg hcc (sub_nonneg.2 hcy), mul_nonneg h5 (sub_nonneg.2 h45), mul_nonneg (h5.trans h45) (sub_nonneg.2 h45)]

theorem q5_chamber_3 (y1 y2 y3 y4 y5 : ℝ) (h12 : y2 ≤ y1) (h23 : y3 ≤ y2) (h34 : y4 ≤ y3) (h45 : y5 ≤ y4) (h5 : 0 ≤ y5) (h1 : y1 ≤ 1) (hs : y1 + y2 + y3 + y4 + y5 = 2)
    (hc : 1 ≤ y2 + y3) :
    -(y1 ^ 2 + y2 ^ 2 + y3 ^ 2 + y4 ^ 2 + y5 ^ 2) - (1 - y1 - y2) ^ 2 - (1 - y1 - y3) ^ 2 + (1 - y1 - y4) ^ 2 + (1 - y1 - y5) ^ 2 - (1 - y2 - y3) ^ 2 + (1 - y2 - y4) ^ 2 + (1 - y2 - y5) ^ 2 + (1 - y3 - y4) ^ 2 + (1 - y3 - y5) ^ 2 + (1 - y4 - y5) ^ 2 = -4 * y4 * y5 ∧ -4 * y4 * y5 ≤ 0 := by
  constructor
  · have : y5 = 2 - y1 - y2 - y3 - y4 := by linarith
    subst this; ring
  · nlinarith [mul_nonneg h5 (h5.trans h45), mul_nonneg h5 (show 0 ≤ y4 by linarith)]

theorem q5_chamber_4 (y1 y2 y3 y4 y5 : ℝ) (h12 : y2 ≤ y1) (h23 : y3 ≤ y2) (h34 : y4 ≤ y3) (h45 : y5 ≤ y4) (h5 : 0 ≤ y5) (h1 : y1 ≤ 1) (hs : y1 + y2 + y3 + y4 + y5 = 2)
    (hc1 : 1 ≤ y1 + y4) (hc2 : y1 + y5 ≤ 1) :
    -(y1 ^ 2 + y2 ^ 2 + y3 ^ 2 + y4 ^ 2 + y5 ^ 2) - (1 - y1 - y2) ^ 2 - (1 - y1 - y3) ^ 2 - (1 - y1 - y4) ^ 2 + (1 - y1 - y5) ^ 2 + (1 - y2 - y3) ^ 2 + (1 - y2 - y4) ^ 2 + (1 - y2 - y5) ^ 2 + (1 - y3 - y4) ^ 2 + (1 - y3 - y5) ^ 2 + (1 - y4 - y5) ^ 2 = -2 * y5 * (y2 + y3 + y4 - y1) ∧ -2 * y5 * (y2 + y3 + y4 - y1) ≤ 0 := by
  constructor
  · have : y5 = 2 - y1 - y2 - y3 - y4 := by linarith
    subst this; ring
  · have : 0 ≤ y2 + y3 + y4 - y1 := by linarith
    nlinarith [mul_nonneg h5 this]

theorem q5_chamber_5 (y1 y2 y3 y4 y5 : ℝ) (h12 : y2 ≤ y1) (h23 : y3 ≤ y2) (h34 : y4 ≤ y3) (h45 : y5 ≤ y4) (h5 : 0 ≤ y5) (h1 : y1 ≤ 1) (hs : y1 + y2 + y3 + y4 + y5 = 2)
    (hc : 1 ≤ y1 + y5) :
    -(y1 ^ 2 + y2 ^ 2 + y3 ^ 2 + y4 ^ 2 + y5 ^ 2) - (1 - y1 - y2) ^ 2 - (1 - y1 - y3) ^ 2 - (1 - y1 - y4) ^ 2 - (1 - y1 - y5) ^ 2 + (1 - y2 - y3) ^ 2 + (1 - y2 - y4) ^ 2 + (1 - y2 - y5) ^ 2 + (1 - y3 - y4) ^ 2 + (1 - y3 - y5) ^ 2 + (1 - y4 - y5) ^ 2 = -2 * (1 - y1) ^ 2 ∧ -2 * (1 - y1) ^ 2 ≤ 0 := by
  constructor
  · have : y5 = 2 - y1 - y2 - y3 - y4 := by linarith
    subst this; ring
  · nlinarith [sq_nonneg (1 - y1)]

/-- `r_d` wall and Kim-Sarnak `Δ₃` coverage, the unitarity corridor values, and the Selberg lift. -/
theorem group_d_unitarity_corridor_and_delta3_coverage (rd : ℚ) (hrd : -1 < rd) :
    1/2 - ((rd + 1) / 2) * (1 / (rd + 1)) = 0 ∧
    1 - (1 - 3 * (25/89 : ℚ)) ^ 2 = 7725/7921 ∧ (975/1000 : ℚ) < 7725/7921 ∧ (1/4 : ℚ) < 25/89 ∧
    (2 - 1/6 : ℚ) / 3 = 11/18 ∧ (2 - 1/4 : ℚ) / 3 = 7/12 ∧ (2 - 1/3 : ℚ) / 3 = 5/9 ∧
    (2 - 2/5 : ℚ) / 3 = 8/15 ∧ (2 - 1/2 : ℚ) / 3 = 1/2 ∧
    (2 - 4013/10000 : ℚ) / 3 = 15987/30000 ∧ (1/2 : ℚ) < 15987/30000 ∧ (2 : ℚ) - 25/16 = 7/16 := by
  have h : rd + 1 ≠ 0 := by linarith
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · field_simp; ring
  all_goals norm_num

/-- The unitarity corridor equivalence `(2α+δ-1) - α/2 ≤ δ/2 ↔ α ≤ (2-δ)/3`. -/
theorem unitarity_corridor_iff (α δ : ℝ) :
    (2 * α + δ - 1) - α / 2 ≤ δ / 2 ↔ α ≤ (2 - δ) / 3 := by
  constructor <;> intro h <;> linarith

/-- Core of the tent odd-pairing identity: `(1-2x) + (1-2(1-x)) = 0` and `(μ²-μ)/2` is the prime indicator. -/
theorem tent_odd_pairing_step (x : ℝ) (μ : ℤ) (hμ : μ = 0 ∨ μ = 1 ∨ μ = -1) :
    (1 - 2 * x) + (1 - 2 * (1 - x)) = 0 ∧
    ((μ = 0 ∨ μ = 1) → ((μ : ℚ) ^ 2 - μ) / 2 = 0) ∧ (μ = -1 → ((μ : ℚ) ^ 2 - μ) / 2 = 1) := by
  refine ⟨by ring, ?_, ?_⟩
  · rintro (rfl | rfl) <;> norm_num
  · rintro rfl; norm_num

/-- Exact `K_13` arithmetic: Wallis complement and the Karamata rollup. -/
theorem k13_zero_param_parity_break :
    1 - (111868243 / 145422675 : ℚ) = 33554432 / 145422675 ∧
    (33554432 : ℚ) = 2 ^ 25 ∧
    (36364099/100000000 + 3688221/50000000 + 1100353/20000000 + 302911/100000000
      + 42799/100000000 + 101/12500000 + 9/20000000 + 6 * (1/100000000) : ℚ) = 396711/800000 ∧
    (201658/100000 : ℚ) < 800000/396711 ∧ (2 : ℚ) < 201658/100000 ∧
    (1 - 2 * (396711/800000)) / (111868243/145422675) = (19131807123/1789891888000 : ℚ) ∧
    (10688/1000000 : ℚ) < 19131807123/1789891888000 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Convexity on `[0,1]` with `f 0 = 0`: `f u ≤ u f 1`. -/
theorem convex_chord_zero (f : ℝ → ℝ) (h0 : f 0 = 0) (hconv : ConvexOn ℝ (Set.Icc 0 1) f)
    (u : ℝ) (hu0 : 0 ≤ u) (hu1 : u ≤ 1) : f u ≤ u * f 1 := by
  have h := hconv.2 (x := 1) (by simp) (y := 0) (by simp) hu0 (sub_nonneg.2 hu1) (by ring)
  simpa [h0] using h

/-- Convexity chord between `a` and `1`: for `a < 1`, `u ∈ [a,1]`,
`f u ≤ ((u-a)/(1-a)) f 1 + ((1-u)/(1-a)) f a`. -/
theorem convex_chord_between (f : ℝ → ℝ) (hconv : ConvexOn ℝ (Set.Icc 0 1) f)
    (a u : ℝ) (ha0 : 0 ≤ a) (ha1 : a < 1) (hu1 : a ≤ u) (hu2 : u ≤ 1) :
    f u ≤ ((u - a) / (1 - a)) * f 1 + ((1 - u) / (1 - a)) * f a := by
  have hd : 0 < 1 - a := by linarith
  have h := hconv.2 (show (1:ℝ) ∈ Set.Icc (0:ℝ) 1 by simp)
    (show a ∈ Set.Icc (0:ℝ) 1 from ⟨ha0, ha1.le⟩)
    (show (0:ℝ) ≤ (u - a) / (1 - a) from div_nonneg (by linarith) hd.le)
    (show (0:ℝ) ≤ (1 - u) / (1 - a) from div_nonneg (by linarith) hd.le)
    (show (u - a) / (1 - a) + (1 - u) / (1 - a) = 1 by field_simp; ring)
  have hne : 1 - a ≠ 0 := hd.ne'
  have e : ((u - a) / (1 - a)) • (1 : ℝ) + ((1 - u) / (1 - a)) • a = u := by
    simp only [smul_eq_mul]; field_simp; ring
  rw [e] at h
  simpa [smul_eq_mul] using h

/-- Karamata for odd convex `f` on three simplex shares with `x₁ > 1/2`. -/
theorem karamata_odd_convex_big_first (f : ℝ → ℝ) (hodd : ∀ u, f (-u) = -f u) (h0 : f 0 = 0)
    (hconv : ConvexOn ℝ (Set.Icc 0 1) f) (x1 x2 x3 : ℝ) (hx2 : 0 ≤ x2) (hx3 : 0 ≤ x3)
    (hs : x1 + x2 + x3 = 1) (hbig : 1/2 < x1) :
    f (1 - 2 * x1) + f (1 - 2 * x2) + f (1 - 2 * x3) ≤ f 1 := by
  set a := 2 * x1 - 1 with ha
  have ha0 : 0 ≤ a := by linarith
  have e1 : f (1 - 2 * x1) = - f a := by
    have := hodd a
    have e : -a = 1 - 2 * x1 := by rw [ha]; ring
    rw [e] at this; exact this
  rcases lt_or_ge a 1 with ha1 | ha1
  · have hu2a : a ≤ 1 - 2 * x2 := by linarith
    have hu2b : 1 - 2 * x2 ≤ 1 := by linarith
    have hu3a : a ≤ 1 - 2 * x3 := by linarith
    have hu3b : 1 - 2 * x3 ≤ 1 := by linarith
    have c2 := convex_chord_between f hconv a (1 - 2 * x2) ha0 ha1 hu2a hu2b
    have c3 := convex_chord_between f hconv a (1 - 2 * x3) ha0 ha1 hu3a hu3b
    have hd : 0 < 1 - a := by linarith
    have hsum : ((1 - 2 * x2 - a) / (1 - a)) * f 1 + ((1 - 2 * x3 - a) / (1 - a)) * f 1 = f 1 := by
      rw [← add_mul, ← add_div]
      have : (1 - 2 * x2 - a + (1 - 2 * x3 - a)) = 1 - a := by rw [ha]; linarith
      rw [this, div_self hd.ne', one_mul]
    have hsum2 : ((1 - (1 - 2 * x2)) / (1 - a)) * f a + ((1 - (1 - 2 * x3)) / (1 - a)) * f a = f a := by
      rw [← add_mul, ← add_div]
      have : (1 - (1 - 2 * x2) + (1 - (1 - 2 * x3))) = 1 - a := by rw [ha]; linarith
      rw [this, div_self hd.ne', one_mul]
    rw [e1]
    linarith
  · -- a = 1: x1 = 1, x2 = x3 = 0
    have h1 : x1 = 1 := by linarith
    have h2 : x2 = 0 := by linarith
    have h3 : x3 = 0 := by linarith
    subst h2; subst h3
    have : a = 1 := by rw [ha, h1]; norm_num
    rw [e1, this]; norm_num

/-- Karamata for odd convex `f` on `[0,1]` with `f 0 = 0`:
`f(1-2x₁) + f(1-2x₂) + f(1-2x₃) ≤ f 1` on the simplex. -/
theorem karamata_odd_convex_r3_nonneg (f : ℝ → ℝ) (hodd : ∀ u, f (-u) = -f u) (h0 : f 0 = 0)
    (hconv : ConvexOn ℝ (Set.Icc 0 1) f) (x1 x2 x3 : ℝ) (hx1 : 0 ≤ x1) (hx2 : 0 ≤ x2)
    (hx3 : 0 ≤ x3) (hs : x1 + x2 + x3 = 1) :
    f (1 - 2 * x1) + f (1 - 2 * x2) + f (1 - 2 * x3) ≤ f 1 := by
  by_cases b1 : 1/2 < x1
  · exact karamata_odd_convex_big_first f hodd h0 hconv x1 x2 x3 hx2 hx3 hs b1
  by_cases b2 : 1/2 < x2
  · have := karamata_odd_convex_big_first f hodd h0 hconv x2 x1 x3 hx1 hx3 (by linarith) b2
    linarith
  by_cases b3 : 1/2 < x3
  · have := karamata_odd_convex_big_first f hodd h0 hconv x3 x1 x2 hx1 hx2 (by linarith) b3
    linarith
  push_neg at b1 b2 b3
  have c1 := convex_chord_zero f h0 hconv (1 - 2 * x1) (by linarith) (by linarith)
  have c2 := convex_chord_zero f h0 hconv (1 - 2 * x2) (by linarith) (by linarith)
  have c3 := convex_chord_zero f h0 hconv (1 - 2 * x3) (by linarith) (by linarith)
  have : (1 - 2 * x1) * f 1 + (1 - 2 * x2) * f 1 + (1 - 2 * x3) * f 1 = f 1 := by
    rw [← add_mul, ← add_mul]
    have : (1 - 2 * x1) + (1 - 2 * x2) + (1 - 2 * x3) = 1 := by linarith
    rw [this, one_mul]
  linarith

/-- Dual-band mask: the omitted set `(a,c) ∪ (1/2-η, ∞)` has no triple or quadruple summing to one. -/
theorem dual_band_minkowski_no_triple_or_quad_leak (a c η : ℝ) (ha : 1/4 < a) (hac : a < c)
    (hc : c ≤ 1/3) (hη0 : 0 ≤ η) (hη : η ≤ 2 * a - 1/2) :
    (∀ x1 x2 x3 x4 : ℝ,
      ((a < x1 ∧ x1 < c) ∨ 1/2 - η < x1) → ((a < x2 ∧ x2 < c) ∨ 1/2 - η < x2) →
      ((a < x3 ∧ x3 < c) ∨ 1/2 - η < x3) → ((a < x4 ∧ x4 < c) ∨ 1/2 - η < x4) →
      x1 + x2 + x3 + x4 ≠ 1) ∧
    (∀ x1 x2 x3 : ℝ,
      ((a < x1 ∧ x1 < c) ∨ 1/2 - η < x1) → ((a < x2 ∧ x2 < c) ∨ 1/2 - η < x2) →
      ((a < x3 ∧ x3 < c) ∨ 1/2 - η < x3) → x1 + x2 + x3 ≠ 1) := by
  have hgt : ∀ x : ℝ, ((a < x ∧ x < c) ∨ 1/2 - η < x) → a < x := by
    intro x hx
    rcases hx with ⟨h, _⟩ | h
    · exact h
    · linarith
  constructor
  · intro x1 x2 x3 x4 h1 h2 h3 h4
    have := hgt x1 h1; have := hgt x2 h2; have := hgt x3 h3; have := hgt x4 h4
    intro h; linarith
  · intro x1 x2 x3 h1 h2 h3 h
    have g1 := hgt x1 h1; have g2 := hgt x2 h2; have g3 := hgt x3 h3
    rcases h1 with ⟨_, l1⟩ | b1
    · rcases h2 with ⟨_, l2⟩ | b2
      · rcases h3 with ⟨_, l3⟩ | b3
        · linarith
        · linarith
      · linarith
    · linarith

/-- Prefix polynomial of the `a_k^*` excess on `Y^(4)`. -/
def prefixExcess (a4 a2 u : ℚ) : ℚ := (a4 + a2) * (1 - u ^ 2) + (a4 / 2) * (1 - u ^ 4)

/-- Reference mean of `U^(4)` and the total adversary excess. -/
def eRef (a4 a2 : ℚ) : ℚ := 4 - 4 * a4 - 2 * a2

/-- Total excess of `a_k^*` on `Y^(4)`. -/
def eTot (a4 a2 : ℚ) : ℚ := (3/2 * a4 + a2) + 0 + (-1/2 * a4)

/-- Exact `a_k^*` excess identities and the zone splits on `U^(4)` at `(71/100, 3/10)`. -/
theorem a_star_y4_exact_excess_and_zone_splits :
    (∀ a4 a2 : ℚ, eTot a4 a2 = a4 + a2 ∧ eRef a4 a2 - eTot a4 a2 = 4 - 5 * a4 - 3 * a2 ∧
      prefixExcess a4 a2 0 = 3/2 * a4 + a2) ∧
    prefixExcess (71/100) (3/10) 0 = 273/200 ∧
    prefixExcess (71/100) (3/10) (3/5) = 14928/15625 ∧
    prefixExcess (71/100) (3/10) (3/7) = 14016/12005 ∧
    prefixExcess (71/100) (3/10) (1/3) = 2528/2025 ∧
    273/200 - prefixExcess (71/100) (3/10) (4/25) = (254772/9765625 : ℚ) ∧
    eRef (71/100) (3/10) - (eTot (71/100) (3/10) - prefixExcess (71/100) (3/10) (3/5))
      = 31587/62500 ∧
    (0 : ℚ) < 31587/62500 := by
  refine ⟨fun a4 a2 => ⟨?_, ?_, ?_⟩, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;>
    first | (simp only [eTot, eRef, prefixExcess]; ring) | norm_num [eTot, eRef, prefixExcess]

/-- Beta-tent derivative identity: `d/dx [1 - (1-x)^(n+1) (1 + (n+1) x)] = (n+1)(n+2) x (1-x)^n`. -/
theorem beta_tent_derivative (n : ℕ) (x : ℝ) :
    HasDerivAt (fun x : ℝ => 1 - (1 - x) ^ (n + 1) * (1 + ((n : ℝ) + 1) * x))
      (((n : ℝ) + 1) * ((n : ℝ) + 2) * x * (1 - x) ^ n) x := by
  have h1 : HasDerivAt (fun x : ℝ => (1 - x) ^ (n + 1)) (-(((n : ℝ) + 1) * (1 - x) ^ n)) x := by
    have h : HasDerivAt (fun y : ℝ => (1 - y) ^ (n + 1))
        (((n + 1 : ℕ) : ℝ) * (1 - x) ^ (n + 1 - 1) * -1) x :=
      (hasDerivAt_pow (n + 1) (1 - x)).comp x ((hasDerivAt_id x).const_sub 1)
    refine h.congr_deriv ?_
    simp only [Nat.add_sub_cancel]
    push_cast
    ring
  have h2 : HasDerivAt (fun x : ℝ => 1 + ((n : ℝ) + 1) * x) ((n : ℝ) + 1) x := by
    simpa using ((hasDerivAt_id x).const_mul ((n : ℝ) + 1)).const_add 1
  have h3 := (h1.mul h2).const_sub 1
  convert h3 using 1
  ring

/-- Exact normalised complements for the beta-tent family. -/
theorem beta_tent_values :
    1 - (1503829 / 2028117 : ℚ) = 524288 / 2028117 ∧ (524288 : ℚ) = 2 ^ 19 ∧
    1 - (2232200321 / 3305942145 : ℚ) = 1073741824 / 3305942145 ∧ (1073741824 : ℚ) = 2 ^ 30 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Four-variable finite-difference annihilation: orders `0..3` vanish and order `4` gives `24 u₁u₂u₃u₄`.
The signed sum is over all subsets of `{1,2,3,4}` with sign `(-1)^|S|`. -/
theorem finite_difference_four (s u1 u2 u3 u4 : ℝ) :
    let D := fun d : ℕ =>
      (s + 0) ^ d - (s + u1) ^ d - (s + u2) ^ d - (s + u3) ^ d - (s + u4) ^ d
      + (s + u1 + u2) ^ d + (s + u1 + u3) ^ d + (s + u1 + u4) ^ d + (s + u2 + u3) ^ d
      + (s + u2 + u4) ^ d + (s + u3 + u4) ^ d
      - (s + u1 + u2 + u3) ^ d - (s + u1 + u2 + u4) ^ d - (s + u1 + u3 + u4) ^ d
      - (s + u2 + u3 + u4) ^ d + (s + u1 + u2 + u3 + u4) ^ d
    D 0 = 0 ∧ D 1 = 0 ∧ D 2 = 0 ∧ D 3 = 0 ∧ D 4 = 24 * u1 * u2 * u3 * u4 := by
  intro D
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> simp only [D] <;> ring

/-- Pure rational gates from verified logarithm brackets: Wu/BFI fails, Maynard II and Lichtman clear,
and the Kim-Sarnak plus Lichtman dual-band gate. -/
theorem ink_mask_historical_split_and_ks_lichtman_gate :
    ((7/2 : ℚ) - 1) * (20273/50000) = 20273/20000 ∧ (1 : ℚ) < 20273/20000 ∧
    ((24/7 : ℚ) - 1) * (40547/100000) = 689299/700000 ∧ (689299/700000 : ℚ) < 1 ∧
    ((336447/100000 : ℚ) - 1) * (40547/100000) = 9587216509/10000000000 ∧
    (9587216509/10000000000 : ℚ) < 1 ∧
    (219/5000 : ℚ) < 11/178 ∧
    ((336447/100000 : ℚ) - 1) * (24687/100000 + 8783/50000) = 9990595091/10000000000 ∧
    (9990595091/10000000000 : ℚ) < 1 ∧
    (2 - 2281/5000 : ℚ) / 3 = 2573/5000 ∧ (1/2 : ℚ) < 2573/5000 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Truncated Vaughan identity: for squarefree `n` with no divisor equal to `√n`,
`Σ_{d | n, d² < n} μ(d) (log(n/d) + μ(n) log d) = Λ(n)`. -/
theorem vaughan_truncated_vonMangoldt (n : ℕ) (hn : 0 < n) (hsq : Squarefree n)
    (hno : ∀ d, d ∣ n → d * d ≠ n) :
    ∑ d ∈ n.divisors.filter (fun d => d * d < n),
        (ArithmeticFunction.moebius d : ℝ) *
          (Real.log ((n / d : ℕ) : ℝ) + (ArithmeticFunction.moebius n : ℝ) * Real.log (d : ℝ))
      = ArithmeticFunction.vonMangoldt n := by
  classical
  have key : ∑ d ∈ n.divisors, (ArithmeticFunction.moebius d : ℝ) * Real.log ((n / d : ℕ) : ℝ)
      = ArithmeticFunction.vonMangoldt n := by
    have h := congrArg (fun f : ArithmeticFunction ℝ => f n)
      ArithmeticFunction.moebius_mul_log_eq_vonMangoldt
    simp only [ArithmeticFunction.mul_apply] at h
    rw [Nat.sum_divisorsAntidiagonal (fun a b =>
      ((ArithmeticFunction.moebius : ArithmeticFunction ℤ) : ArithmeticFunction ℝ) a *
        ArithmeticFunction.log b)] at h
    simpa [ArithmeticFunction.log_apply, ArithmeticFunction.intCoe_apply] using h
  rw [← key]
  set P : ℕ → Prop := fun d => d * d < n with hP
  have split := Finset.sum_filter_add_sum_filter_not n.divisors P
    (fun d => (ArithmeticFunction.moebius d : ℝ) * Real.log ((n / d : ℕ) : ℝ))
  -- reflected part
  have refl : ∑ d ∈ n.divisors.filter (fun d => ¬ P d),
        (ArithmeticFunction.moebius d : ℝ) * Real.log ((n / d : ℕ) : ℝ)
      = ∑ d ∈ n.divisors.filter P,
        (ArithmeticFunction.moebius n : ℝ) * ((ArithmeticFunction.moebius d : ℝ) * Real.log (d : ℝ)) := by
    refine Finset.sum_nbij' (fun d => n / d) (fun e => n / e) ?_ ?_ ?_ ?_ ?_
    · intro d hd
      simp only [Finset.mem_filter, Nat.mem_divisors, hP] at hd ⊢
      obtain ⟨⟨hdn, _⟩, hnp⟩ := hd
      obtain ⟨k, hk⟩ := hdn
      have hdpos : 0 < d := Nat.pos_of_ne_zero (by rintro rfl; simp at hk; omega)
      have hkpos : 0 < k := Nat.pos_of_ne_zero (by rintro rfl; simp at hk; omega)
      have hdiv : n / d = k := by rw [hk]; exact Nat.mul_div_cancel_left k hdpos
      rw [hdiv]
      refine ⟨⟨⟨d, by rw [hk]; ring⟩, by omega⟩, ?_⟩
      have hne : d ≠ k := by
        intro h; exact hno d ⟨k, hk⟩ (by rw [hk, h])
      push_neg at hnp
      have : k < d := by
        by_contra hc; push_neg at hc
        have : d < k := lt_of_le_of_ne hc hne
        nlinarith
      nlinarith
    · intro e he
      simp only [Finset.mem_filter, Nat.mem_divisors, hP] at he ⊢
      obtain ⟨⟨hen, _⟩, hep⟩ := he
      obtain ⟨k, hk⟩ := hen
      have hepos : 0 < e := Nat.pos_of_ne_zero (by rintro rfl; simp at hk; omega)
      have hkpos : 0 < k := Nat.pos_of_ne_zero (by rintro rfl; simp at hk; omega)
      have hdiv : n / e = k := by rw [hk]; exact Nat.mul_div_cancel_left k hepos
      rw [hdiv]
      refine ⟨⟨⟨e, by rw [hk]; ring⟩, by omega⟩, ?_⟩
      have : e < k := by nlinarith
      nlinarith
    · intro d hd
      simp only [Finset.mem_filter, Nat.mem_divisors] at hd
      obtain ⟨⟨hdn, _⟩, _⟩ := hd
      exact Nat.div_div_self hdn (by omega)
    · intro e he
      simp only [Finset.mem_filter, Nat.mem_divisors] at he
      obtain ⟨⟨hen, _⟩, _⟩ := he
      exact Nat.div_div_self hen (by omega)
    · intro d hd
      simp only [Finset.mem_filter, Nat.mem_divisors] at hd
      obtain ⟨⟨hdn, _⟩, _⟩ := hd
      obtain ⟨k, hk⟩ := hdn
      have hdpos : 0 < d := Nat.pos_of_ne_zero (by rintro rfl; simp at hk; omega)
      have hdiv : n / d = k := by rw [hk]; exact Nat.mul_div_cancel_left k hdpos
      have hcop : Nat.Coprime d k := Nat.coprime_of_squarefree_mul (hk ▸ hsq)
      have hmul : (ArithmeticFunction.moebius n : ℤ)
          = ArithmeticFunction.moebius d * ArithmeticFunction.moebius k := by
        rw [hk]; exact ArithmeticFunction.isMultiplicative_moebius.map_mul_of_coprime hcop
      have hk2 : (ArithmeticFunction.moebius k : ℤ) * ArithmeticFunction.moebius k = 1 := by
        have hsk : Squarefree k := hsq.squarefree_of_dvd ⟨d, by rw [hk]; ring⟩
        rw [ArithmeticFunction.moebius_apply_of_squarefree hsk]
        rcases neg_one_pow_eq_or ℤ (ArithmeticFunction.cardFactors k) with h | h <;> simp [h]
      have hd' : (ArithmeticFunction.moebius d : ℤ)
          = ArithmeticFunction.moebius n * ArithmeticFunction.moebius k := by
        rw [hmul]
        calc (ArithmeticFunction.moebius d : ℤ)
            = ArithmeticFunction.moebius d * (ArithmeticFunction.moebius k * ArithmeticFunction.moebius k) := by
              rw [hk2, mul_one]
          _ = _ := by ring
      have hd'' : ((ArithmeticFunction.moebius d : ℤ) : ℝ)
          = ((ArithmeticFunction.moebius n : ℤ) : ℝ) * ((ArithmeticFunction.moebius k : ℤ) : ℝ) := by
        exact_mod_cast hd'
      show (ArithmeticFunction.moebius d : ℝ) * Real.log ((n / d : ℕ) : ℝ)
        = (ArithmeticFunction.moebius n : ℝ) * ((ArithmeticFunction.moebius (n / d) : ℝ) * Real.log ((n / d : ℕ) : ℝ))
      rw [hdiv, hd'']; ring
  rw [← split, refl, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro d _
  ring

/-- Parseval-Laplace rational identities for `A = (z²+(t₁+t₂)²)/(z²+(t₁-t₂)²)`. -/
theorem parseval_laplace_rational_identities (z t1 t2 : ℝ) (h1 : z ^ 2 + (t1 - t2) ^ 2 ≠ 0)
    (h2 : z ^ 2 + (t1 + t2) ^ 2 ≠ 0) :
    let A := (z ^ 2 + (t1 + t2) ^ 2) / (z ^ 2 + (t1 - t2) ^ 2)
    (A - 1 / A) / 2 = 2 * t1 * t2 * (1 / (z ^ 2 + (t1 - t2) ^ 2) + 1 / (z ^ 2 + (t1 + t2) ^ 2)) ∧
    (A + 1 / A) / 2 - 1 = 2 * t1 * t2 * (1 / (z ^ 2 + (t1 - t2) ^ 2) - 1 / (z ^ 2 + (t1 + t2) ^ 2)) := by
  intro A
  simp only [A]
  constructor <;> (field_simp; ring)

/-- Exact Parseval polynomial sums. -/
theorem parseval_polynomial_checks :
    (320/189 + 16/189 : ℚ) = 16/9 ∧ (47236/19305 + 112/351 + 64/19305 : ℚ) = 36/13 ∧
    (208/105 + 32/105 : ℚ) = 16/7 ∧ (8236/3465 + 608/693 + 64/3465 : ℚ) = 36/11 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> norm_num

/-- `Q₃(E_m) ≥ 0` ingredients: `(2x)^m ≤ 2x` on `[0,1/2]` and superadditivity of powers. -/
theorem sparse_karamata_ingredients (m : ℕ) (hm : 2 ≤ m) (x1 x2 x3 : ℝ) (h1 : 0 ≤ x1) (h2 : 0 ≤ x2)
    (h3 : 0 ≤ x3) (hs : x1 + x2 + x3 = 1) (a1 : 2 * x1 ≤ 1) (a2 : 2 * x2 ≤ 1) (a3 : 2 * x3 ≤ 1) :
    (2 * x1) ^ m + (2 * x2) ^ m + (2 * x3) ^ m ≤ 2 ∧
    ∀ a b : ℝ, 0 ≤ a → 0 ≤ b → a ^ m + b ^ m ≤ (a + b) ^ m := by
  have key : ∀ t : ℝ, 0 ≤ t → t ≤ 1 → t ^ m ≤ t := by
    intro t ht0 ht1
    have : t ^ m ≤ t ^ 1 := pow_le_pow_of_le_one ht0 ht1 (by omega)
    simpa using this
  refine ⟨?_, fun a b ha hb => pow_add_pow_le ha hb (by omega)⟩
  have := key (2 * x1) (by linarith) a1
  have := key (2 * x2) (by linarith) a2
  have := key (2 * x3) (by linarith) a3
  linarith

/-- Bettin-Chandee Cor. 1 linear gates and corridor comparisons. -/
theorem bettin_chandee_corridor_gates :
    22 * (1/2 : ℚ) + 17 * (1/2) = 39/2 ∧ (39/2 : ℚ) < 20 ∧ (1/2 : ℚ) < 20/39 ∧
    1 - (20/39 : ℚ) = 19/39 ∧ (19/39 : ℚ) < 1/2 ∧
    (20 - 17 * (1/3 : ℚ)) / 22 = 43/66 ∧ (5/9 : ℚ) < 43/66 ∧
    (20 - 17 * (2/5 : ℚ)) / 22 = 3/5 ∧ (8/15 : ℚ) < 3/5 ∧
    (20 - 17 * (2281/5000 : ℚ)) / 22 = 61223/110000 ∧ (2573/5000 : ℚ) < 61223/110000 ∧
    (1/2 : ℚ) < 2573/5000 ∧ (20 - 17 * (1/2 : ℚ)) / 22 = 23/44 ∧ (1/2 : ℚ) < 23/44 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Type-II razor edge `M (M/D²) D Q² (H (D/H)) = (M Q)²` for `H = D²/M`, and the `1/3` wall. -/
theorem type2_razor_edge_and_wall (M Q D : ℝ) (hM : M ≠ 0) (hD : D ≠ 0) :
    M * (M / D ^ 2) * D * Q ^ 2 * ((D ^ 2 / M) * (D / (D ^ 2 / M))) = (M * Q) ^ 2 ∧
    (∀ δ : ℝ, (3/2) * δ < 1/2 ↔ δ < 1/3) := by
  have hH : D ^ 2 / M ≠ 0 := div_ne_zero (pow_ne_zero 2 hD) hM
  refine ⟨?_, fun δ => by constructor <;> intro h <;> linarith⟩
  field_simp

/-- Partial fraction and the `K_σ` step identities. -/
theorem k_sigma_step_identities (u p : ℝ) (hu0 : u ≠ 0) (hu2 : u ≠ 2) :
    1 / (u * (1 - u / 2)) = 1 / u + (1 / 2) / (1 - u / 2) ∧
    (2 / 3) * (p / 6 + p / 12) = p / 6 ∧ (1 + 1/2 + 3/16 : ℚ) = 27/16 := by
  have h : 1 - u / 2 ≠ 0 := by
    intro h; apply hu2; linarith
  refine ⟨?_, by ring, by norm_num⟩
  field_simp
  ring

/-- Bernoulli cubic envelope: `1 - (1-t)^m ≤ m t` for `0 ≤ t ≤ 1`. -/
theorem bernoulli_cubic_envelope (t : ℝ) (m : ℕ) (ht0 : 0 ≤ t) (ht1 : t ≤ 1) :
    0 ≤ 1 - (1 - t) ^ m ∧ 1 - (1 - t) ^ m ≤ (m : ℝ) * t := by
  constructor
  · have : (1 - t) ^ m ≤ 1 := pow_le_one₀ (by linarith) (by linarith)
    linarith
  · have := one_add_mul_le_pow (a := -t) (by linarith) m
    have e : (1 + -t) = 1 - t := by ring
    rw [e] at this
    linarith

/-- Scalar bound behind the pair-term loss: for `0 ≤ L ≤ 7/10` (so in particular `L = log 2`),
`(2/3)(L(2L-1) + (1/2)(2L - 5/4)) < 1/4`. -/
theorem pair_loss_scalar_bound (L : ℝ) (h0 : 0 ≤ L) (h1 : L ≤ 7/10) :
    (2/3) * (L * (2 * L - 1) + (1/2) * (2 * L - 5/4)) < 1/4 := by
  nlinarith [mul_nonneg h0 (sub_nonneg.2 h1)]

/-- Schatten-`p` wall: `p (2d - b) < p d/2 ↔ d < (2/3) b` for `p > 0`. -/
theorem schatten_wall (p b d : ℝ) (hp : 0 < p) :
    p * (2 * d - b) < p * (d / 2) ↔ d < (2 / 3) * b := by
  rw [mul_lt_mul_iff_right₀ hp]
  constructor <;> intro h <;> linarith

/-- `S₄` `c`-fraction equivalence: `(2d-b)(2-c) < c d ↔ d < ((2-c)/(4-3c)) b` for `3c < 4`. -/
theorem s4_c_fraction_equivalence (c b d : ℝ) (hc : 3 * c < 4) :
    (2 * d - b) * (2 - c) < c * d ↔ d < ((2 - c) / (4 - 3 * c)) * b := by
  have h : 0 < 4 - 3 * c := by linarith
  rw [div_mul_eq_mul_div, lt_div_iff₀ h]
  constructor <;> intro h' <;> nlinarith

/-- Exact corridor landmarks and critical cancellation fractions. -/
theorem s4_corridor_landmarks :
    (2/3 : ℚ) * (19/39) = 38/117 ∧
    (2 - 0 : ℚ) / (4 - 3 * 0) * (1/2) = 1/4 ∧
    (2 - 1/2 : ℚ) / (4 - 3 * (1/2)) * (1/2) = 3/10 ∧
    (2 - 2/3 : ℚ) / (4 - 3 * (2/3)) * (1/2) = 1/3 ∧
    (2 - 6/7 : ℚ) / (4 - 3 * (6/7)) * (1/2) = 2/5 ∧
    (2 - 1 : ℚ) / (4 - 3 * 1) * (19/39) = 19/39 ∧ (2281/5000 : ℚ) < 19/39 ∧
    (4 * (2281/5000) - 2 * (19/39) : ℚ) / (3 * (2281/5000) - 19/39) = 165836/171877 ∧
    (165836/171877 : ℚ) < 1 ∧
    (4 * (3958/10000) - 2 * (19/39) : ℚ) / (3 * (3958/10000) - 19/39) = 118724/136543 ∧
    (118724/136543 : ℚ) < 1 ∧ 1 - (20/39 : ℚ) / 2 = 29/39 ∧ (1/2 : ℚ) < 29/39 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

end Conf2Round33Island3Quorum
