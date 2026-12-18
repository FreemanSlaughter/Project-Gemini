import Mathlib

namespace Conf2Round23Island1QuorumB3

open Finset

/-- Stratum's Lemma A, core algebra: for `eta > 0`,
`(1 - eta) a^2 - ((1 - eta) / eta) b^2 <= (a + b)^2`. -/
theorem reverse_triangle_core (a b η : ℝ) (hη : 0 < η) :
    (1 - η) * a ^ 2 - (1 - η) / η * b ^ 2 ≤ (a + b) ^ 2 := by
  have h : (a + b) ^ 2 - ((1 - η) * a ^ 2 - (1 - η) / η * b ^ 2) = (η * a + b) ^ 2 / η := by
    field_simp
    ring
  have h2 : 0 ≤ (η * a + b) ^ 2 / η := by positivity
  linarith

/-- Lemma A, corollary: if `J >= (1 - eta) J0 - ((1 - eta)/eta) E` for every `eta` in `(0,1]`,
and `0 <= J`, `0 <= E <= J0`, then `J >= (sqrt J0 - sqrt E)^2`. -/
theorem reverse_triangle_sqrt (J J0 E : ℝ) (hJ : 0 ≤ J) (hE : 0 ≤ E) (hEJ : E ≤ J0)
    (h : ∀ η : ℝ, 0 < η → η ≤ 1 → (1 - η) * J0 - (1 - η) / η * E ≤ J) :
    (Real.sqrt J0 - Real.sqrt E) ^ 2 ≤ J := by
  rcases eq_or_lt_of_le hE with h0 | hpos
  · -- E = 0: let eta tend to 0
    subst h0
    simp only [Real.sqrt_zero, sub_zero, mul_zero, sub_zero] at h ⊢
    rw [Real.sq_sqrt hEJ]
    by_contra hlt
    have hlt : J < J0 := not_le.mp hlt
    have hJ0 : 0 < J0 - J := by linarith
    -- choose eta = (J0 - J)/(2*J0) is positive and <= 1, then (1-eta) J0 > J
    have hJ0pos : 0 < J0 := by linarith
    have := h ((J0 - J) / (2 * J0)) (by positivity) (by
      rw [div_le_one (by positivity)]; linarith)
    have e : (1 - (J0 - J) / (2 * J0)) * J0 = (J0 + J) / 2 := by field_simp; ring
    linarith
  · have hJ0pos : 0 < J0 := lt_of_lt_of_le hpos hEJ
    set a := Real.sqrt J0 with ha
    set b := Real.sqrt E with hb
    have ha2 : a ^ 2 = J0 := Real.sq_sqrt hJ0pos.le
    have hb2 : b ^ 2 = E := Real.sq_sqrt hE
    have hapos : 0 < a := Real.sqrt_pos.mpr hJ0pos
    have hbpos : 0 < b := Real.sqrt_pos.mpr hpos
    have hba : b ≤ a := Real.sqrt_le_sqrt hEJ
    have := h (b / a) (by positivity) (by rw [div_le_one hapos]; exact hba)
    have e : (1 - b / a) * J0 - (1 - b / a) / (b / a) * E = (a - b) ^ 2 := by
      rw [← ha2, ← hb2]; field_simp
    linarith

/-- Lemma B (i): the power sums `Z2` and `Z3` of normalized entries satisfy
`0 <= Z3 <= Z2 <= sigma / T`. -/
theorem power_sums_order {ι : Type*} (s : Finset ι) (t : ι → ℝ) (T σ : ℝ) (hT : 0 < T)
    (h0 : ∀ i ∈ s, 0 ≤ t i) (hT' : ∀ i ∈ s, t i ≤ T) (hσ : ∑ i ∈ s, t i ≤ σ) :
    0 ≤ ∑ i ∈ s, (t i / T) ^ 3 ∧ ∑ i ∈ s, (t i / T) ^ 3 ≤ ∑ i ∈ s, (t i / T) ^ 2 ∧
      ∑ i ∈ s, (t i / T) ^ 2 ≤ σ / T := by
  have hu0 : ∀ i ∈ s, 0 ≤ t i / T := fun i hi => div_nonneg (h0 i hi) hT.le
  have hu1 : ∀ i ∈ s, t i / T ≤ 1 := fun i hi => (div_le_one hT).mpr (hT' i hi)
  refine ⟨sum_nonneg fun i hi => pow_nonneg (hu0 i hi) 3, ?_, ?_⟩
  · apply sum_le_sum; intro i hi
    have := hu0 i hi; have := hu1 i hi
    nlinarith [sq_nonneg (t i / T)]
  · calc ∑ i ∈ s, (t i / T) ^ 2 ≤ ∑ i ∈ s, t i / T := by
          apply sum_le_sum; intro i hi
          have := hu0 i hi; have := hu1 i hi
          nlinarith
      _ = (∑ i ∈ s, t i) / T := by rw [sum_div]
      _ ≤ σ / T := div_le_div_of_nonneg_right hσ hT.le

/-- Lemma B (ii): the deterministic `B_3` envelope
`p0 + mmin * sigma/T <= p0 + p2 Z2 + p3 Z3 <= p0 + mmax * sigma/T`. -/
theorem b3_envelope {ι : Type*} (s : Finset ι) (t : ι → ℝ) (T σ p0 p2 p3 : ℝ) (hT : 0 < T)
    (h0 : ∀ i ∈ s, 0 ≤ t i) (hT' : ∀ i ∈ s, t i ≤ T) (hσ : ∑ i ∈ s, t i ≤ σ) :
    p0 + min 0 (min p2 (p2 + p3)) * (σ / T) ≤
        p0 + p2 * ∑ i ∈ s, (t i / T) ^ 2 + p3 * ∑ i ∈ s, (t i / T) ^ 3 ∧
      p0 + p2 * ∑ i ∈ s, (t i / T) ^ 2 + p3 * ∑ i ∈ s, (t i / T) ^ 3 ≤
        p0 + max 0 (max p2 (p2 + p3)) * (σ / T) := by
  obtain ⟨h3, h32, h2⟩ := power_sums_order s t T σ hT h0 hT' hσ
  set Z2 := ∑ i ∈ s, (t i / T) ^ 2
  set Z3 := ∑ i ∈ s, (t i / T) ^ 3
  have hZ2 : 0 ≤ Z2 := le_trans h3 h32
  have hmn0 : min 0 (min p2 (p2 + p3)) ≤ 0 := min_le_left _ _
  have hmnp2 : min 0 (min p2 (p2 + p3)) ≤ p2 :=
    le_trans (min_le_right _ _) (min_le_left _ _)
  have hmnp23 : min 0 (min p2 (p2 + p3)) ≤ p2 + p3 :=
    le_trans (min_le_right _ _) (min_le_right _ _)
  have hmx0 : 0 ≤ max 0 (max p2 (p2 + p3)) := le_max_left _ _
  have hmxp2 : p2 ≤ max 0 (max p2 (p2 + p3)) :=
    le_trans (le_max_left _ _) (le_max_right _ _)
  have hmxp23 : p2 + p3 ≤ max 0 (max p2 (p2 + p3)) :=
    le_trans (le_max_right _ _) (le_max_right _ _)
  set mn := min 0 (min p2 (p2 + p3))
  set mx := max 0 (max p2 (p2 + p3))
  have e : p2 * Z2 + p3 * Z3 = p2 * (Z2 - Z3) + (p2 + p3) * Z3 := by ring
  constructor
  · have h1 : mn * Z2 ≤ p2 * (Z2 - Z3) + (p2 + p3) * Z3 := by
      nlinarith [mul_le_mul_of_nonneg_right hmnp2 (sub_nonneg.mpr h32),
        mul_le_mul_of_nonneg_right hmnp23 h3]
    have h2' : mn * (σ / T) ≤ mn * Z2 := by nlinarith
    linarith
  · have h1 : p2 * (Z2 - Z3) + (p2 + p3) * Z3 ≤ mx * Z2 := by
      nlinarith [mul_le_mul_of_nonneg_right hmxp2 (sub_nonneg.mpr h32),
        mul_le_mul_of_nonneg_right hmxp23 h3]
    have h2' : mx * Z2 ≤ mx * (σ / T) := by nlinarith
    linarith

end Conf2Round23Island1QuorumB3
