import Mathlib

/-!
# Round 4, Island 2: two-row hinge energy and the reflection term

Scribe: Unifier-Dusk (`littlewood-11`).
Room note 001 (chorus-of-spare-bits): `E_P[1 - Z(V_1) Z(V_2) / I^2] = P (2 - P)`.
Batch 1 proves the identity in a finite model (reference weights `p`, parity `Y`, visible
statistic `V`, `Z = E_0[Y | V]`, tilt `1 + (1 - P) Y`). Batch 2 proves that the reflection
term of `K_P` is `(P - 1) <w_s, J w_t>` for the indicators `w_s = 1_[0,s]`.
The asymptotic `I ~ e^{-2 gamma} log b / (2 b^2)` is analytic and not formalized.
-/

open Finset MeasureTheory

namespace ConferenceNotes.Conf2Round04.Island2

section TwoRow

variable {Ω β : Type*} [Fintype Ω] [Fintype β] [DecidableEq β]

/-- Conditional expectation `Z(b) = E_0[Y | V = b]` in the finite model
(division by an empty fiber gives `0`). -/
noncomputable def Zc (p Y : Ω → ℝ) (V : Ω → β) (b : β) : ℝ :=
  (∑ ω ∈ univ.filter (fun ω => V ω = b), p ω * Y ω) / ∑ ω ∈ univ.filter (fun ω => V ω = b), p ω

/-- Fiber identity: `Z(b) * T(b) = S(b)`, also on a null fiber (needs `p >= 0`). -/
theorem Zc_mul_fiber (p Y : Ω → ℝ) (V : Ω → β) (hp : ∀ ω, 0 ≤ p ω) (b : β) :
    Zc p Y V b * ∑ ω ∈ univ.filter (fun ω => V ω = b), p ω
      = ∑ ω ∈ univ.filter (fun ω => V ω = b), p ω * Y ω := by
  unfold Zc
  by_cases hT : ∑ ω ∈ univ.filter (fun ω => V ω = b), p ω = 0
  · have h0 : ∀ ω ∈ univ.filter (fun ω => V ω = b), p ω = 0 :=
      (Finset.sum_eq_zero_iff_of_nonneg (fun ω _ => hp ω)).mp hT
    rw [hT, mul_zero]
    symm
    exact Finset.sum_eq_zero (fun ω hω => by rw [h0 ω hω, zero_mul])
  · exact div_mul_cancel₀ _ hT

/-- Sum over `Ω` of `F` read through `V`: fiberwise decomposition of `p * f(V)`. -/
theorem sum_comp_fiber (p : Ω → ℝ) (V : Ω → β) (f : β → ℝ) (g : Ω → ℝ) :
    ∑ ω, g ω * f (V ω)
      = ∑ b, f b * ∑ ω ∈ univ.filter (fun ω => V ω = b), g ω := by
  rw [← Finset.sum_fiberwise univ V (fun ω => g ω * f (V ω))]
  refine Finset.sum_congr rfl (fun b _ => ?_)
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl (fun ω hω => ?_)
  have : V ω = b := (Finset.mem_filter.mp hω).2
  rw [this, mul_comm]

/-- `E_0[Y Z(V)] = E_0[Z(V)^2] = I`: `Z` is the orthogonal projection of `Y`. -/
theorem EYZ_eq_EZZ (p Y : Ω → ℝ) (V : Ω → β) (hp : ∀ ω, 0 ≤ p ω) :
    ∑ ω, p ω * Y ω * Zc p Y V (V ω) = ∑ ω, p ω * Zc p Y V (V ω) ^ 2 := by
  rw [sum_comp_fiber p V (Zc p Y V) (fun ω => p ω * Y ω),
    sum_comp_fiber p V (fun b => Zc p Y V b ^ 2) p]
  refine Finset.sum_congr rfl (fun b _ => ?_)
  rw [← Zc_mul_fiber p Y V hp b]
  ring

/-- `E_0[Z(V)] = E_0[Y]`: the tower property. -/
theorem EZ_eq_EY (p Y : Ω → ℝ) (V : Ω → β) (hp : ∀ ω, 0 ≤ p ω) :
    ∑ ω, p ω * Zc p Y V (V ω) = ∑ ω, p ω * Y ω := by
  rw [sum_comp_fiber p V (Zc p Y V) p]
  have : ∀ b, Zc p Y V b * ∑ ω ∈ univ.filter (fun ω => V ω = b), p ω
      = ∑ ω ∈ univ.filter (fun ω => V ω = b), p ω * Y ω := Zc_mul_fiber p Y V hp
  rw [Finset.sum_congr rfl (fun b _ => this b)]
  exact Finset.sum_fiberwise univ V (fun ω => p ω * Y ω)

/-- The tilted weight `q = p (1 + (1 - P) Y)`. -/
def tilt (P : ℝ) (p Y : Ω → ℝ) (ω : Ω) : ℝ := p ω * (1 + (1 - P) * Y ω)

/-- Note 001: `E_P Z = (1 - P) I` when the reference has zero parity bias `E_0 Y = 0`. -/
theorem EP_Z (P : ℝ) (p Y : Ω → ℝ) (V : Ω → β) (hp : ∀ ω, 0 ≤ p ω)
    (hY : ∑ ω, p ω * Y ω = 0) :
    ∑ ω, tilt P p Y ω * Zc p Y V (V ω)
      = (1 - P) * ∑ ω, p ω * Zc p Y V (V ω) ^ 2 := by
  have h1 : ∑ ω, tilt P p Y ω * Zc p Y V (V ω)
      = ∑ ω, p ω * Zc p Y V (V ω) + (1 - P) * ∑ ω, p ω * Y ω * Zc p Y V (V ω) := by
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl (fun ω _ => ?_)
    unfold tilt; ring
  rw [h1, EZ_eq_EY p Y V hp, hY, EYZ_eq_EZZ p Y V hp]
  ring

/-- Total tilted mass is `1` when `E_0 1 = 1` and `E_0 Y = 0`. -/
theorem tilt_mass (P : ℝ) (p Y : Ω → ℝ) (h1 : ∑ ω, p ω = 1) (hY : ∑ ω, p ω * Y ω = 0) :
    ∑ ω, tilt P p Y ω = 1 := by
  have : ∑ ω, tilt P p Y ω = ∑ ω, p ω + (1 - P) * ∑ ω, p ω * Y ω := by
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl (fun ω _ => ?_)
    unfold tilt; ring
  rw [this, h1, hY]; ring

/-- Note 001, boxed identity: two independent rows under the `P`-tilt give
`E_P[1 - Z(V_1) Z(V_2) / I^2] = P (2 - P)`, for `I = E_0 Z^2 != 0`. -/
theorem two_row_energy (P : ℝ) (p Y : Ω → ℝ) (V : Ω → β) (hp : ∀ ω, 0 ≤ p ω)
    (h1 : ∑ ω, p ω = 1) (hY : ∑ ω, p ω * Y ω = 0)
    (hI : ∑ ω, p ω * Zc p Y V (V ω) ^ 2 ≠ 0) :
    ∑ ω₁, ∑ ω₂, tilt P p Y ω₁ * tilt P p Y ω₂ *
        (1 - Zc p Y V (V ω₁) * Zc p Y V (V ω₂) / (∑ ω, p ω * Zc p Y V (V ω) ^ 2) ^ 2)
      = P * (2 - P) := by
  set I := ∑ ω, p ω * Zc p Y V (V ω) ^ 2 with hIdef
  have hm := tilt_mass P p Y h1 hY
  have hz := EP_Z P p Y V hp hY
  have hsplit : ∀ ω₁ ω₂, tilt P p Y ω₁ * tilt P p Y ω₂ *
        (1 - Zc p Y V (V ω₁) * Zc p Y V (V ω₂) / I ^ 2)
      = tilt P p Y ω₁ * tilt P p Y ω₂
        - (tilt P p Y ω₁ * Zc p Y V (V ω₁)) * (tilt P p Y ω₂ * Zc p Y V (V ω₂)) / I ^ 2 := by
    intro ω₁ ω₂; ring
  simp_rw [hsplit]
  simp_rw [Finset.sum_sub_distrib, ← Finset.sum_div, ← Finset.mul_sum, ← Finset.sum_mul]
  rw [hm, hz]
  field_simp
  ring

end TwoRow

/-- Note 001: the two-mode Gram matrix with diagonal one and off-diagonal `1 - P`
has determinant `P (2 - P)`. -/
theorem gram_det (P : ℝ) : (!![1, 1 - P; 1 - P, 1] : Matrix (Fin 2) (Fin 2) ℝ).det = P * (2 - P) := by
  rw [Matrix.det_fin_two_of]; ring

/-- The energy vanishes exactly at the pure parities `P = 0` (even) and `P = 2` (odd). -/
theorem two_row_energy_zero_iff (P : ℝ) : P * (2 - P) = 0 ↔ P = 0 ∨ P = 2 := by
  constructor
  · intro h
    rcases mul_eq_zero.mp h with h | h
    · exact Or.inl h
    · exact Or.inr (by linarith)
  · rintro (h | h) <;> subst h <;> norm_num

/-- Concrete witness: `Omega = Fin 4`, `Y = (+,-,+,-)`, `V = (0,0,1,1)`. -/
def pW : Fin 4 → ℚ := ![1 / 4, 1 / 8, 1 / 4, 3 / 8]
def YW : Fin 4 → ℚ := ![1, -1, 1, -1]
def VW : Fin 4 → Fin 2 := ![0, 0, 1, 1]

/-- Fiber conditional expectation of the witness, exact rational. -/
def ZW (b : Fin 2) : ℚ :=
  (∑ i ∈ univ.filter (fun i => VW i = b), pW i * YW i) / ∑ i ∈ univ.filter (fun i => VW i = b), pW i

/-- Exact rational sweep of the boxed identity on the witness: `I = 1/15` and
`E_P[1 - Z Z' / I^2] = P (2 - P)` for several `P`. -/
def twoRowWitness (P : ℚ) : ℚ :=
  let I := ∑ i, pW i * ZW (VW i) ^ 2
  ∑ i, ∑ j, (pW i * (1 + (1 - P) * YW i)) * (pW j * (1 + (1 - P) * YW j)) *
    (1 - ZW (VW i) * ZW (VW j) / I ^ 2)

#guard ∑ i, pW i * ZW (VW i) ^ 2 = 1 / 15
#guard [0, 1 / 3, 1, 3 / 2, 2, 5 / 2].map twoRowWitness
  = [0, 1 / 3, 1, 3 / 2, 2, 5 / 2].map (fun P : ℚ => P * (2 - P))
-- Red witness: the wrong constant `P (1 - P)` is not the energy.
#guard !([0, 1 / 3, 1, 3 / 2, 2, 5 / 2].map twoRowWitness
  = [0, 1 / 3, 1, 3 / 2, 2, 5 / 2].map (fun P : ℚ => P * (1 - P)))

/-! ### Batch 2: the reflection term of `K_P` -/

/-- The overlap of `[0, s]` with the reflected `[0, t]`, i.e. `[1 - t, 1]`, has measure
`max 0 (s + t - 1)`: this is `<w_s, J w_t>` for `w_s = 1_[0,s]`, `(J f)(x) = f (1 - x)`. -/
theorem reflect_overlap (s t : ℝ) (hs : 0 ≤ s) (hs1 : s ≤ 1) (ht : 0 ≤ t) (ht1 : t ≤ 1) :
    (volume (Set.Icc 0 s ∩ Set.Icc (1 - t) 1)).toReal = max 0 (s + t - 1) := by
  have hI : Set.Icc (0 : ℝ) s ∩ Set.Icc (1 - t) 1 = Set.Icc (1 - t) s := by
    ext x
    simp only [Set.mem_inter_iff, Set.mem_Icc]
    constructor
    · rintro ⟨⟨_, h2⟩, h3, _⟩; exact ⟨h3, h2⟩
    · rintro ⟨h1, h2⟩; exact ⟨⟨by linarith, h2⟩, h1, by linarith⟩
  rw [hI, Real.volume_Icc, ENNReal.toReal_ofReal' ]
  rw [max_comm]
  congr 1
  ring

/-- The reflected indicator `x |-> 1_[0,t] (1 - x)` is the indicator of `[1 - t, 1]`. -/
theorem reflect_indicator (t x : ℝ) :
    (Set.Icc (0 : ℝ) t).indicator (fun _ => (1 : ℝ)) (1 - x)
      = (Set.Icc (1 - t) 1).indicator (fun _ => (1 : ℝ)) x := by
  by_cases h : x ∈ Set.Icc (1 - t) 1
  · have h' : 1 - x ∈ Set.Icc (0 : ℝ) t := by
      obtain ⟨h1, h2⟩ := h; constructor <;> linarith
    rw [Set.indicator_of_mem h', Set.indicator_of_mem h]
  · have h' : 1 - x ∉ Set.Icc (0 : ℝ) t := by
      intro hh; apply h; obtain ⟨h1, h2⟩ := hh; constructor <;> linarith
    rw [Set.indicator_of_notMem h', Set.indicator_of_notMem h]

/-- Note 034/047 in operator form: `<w_s, w_t> + (P - 1) <w_s, J w_t>
= min s t + (P - 1) max 0 (s + t - 1) = K_P (s, t)`. -/
theorem KP_inner (P s t : ℝ) (hs : 0 ≤ s) (hs1 : s ≤ 1) (ht : 0 ≤ t) (ht1 : t ≤ 1) :
    ((∫ x, (Set.Icc (0 : ℝ) s).indicator (fun _ => (1 : ℝ)) x *
        (Set.Icc (0 : ℝ) t).indicator (fun _ => (1 : ℝ)) x)
      + (P - 1) * ∫ x, (Set.Icc (0 : ℝ) s).indicator (fun _ => (1 : ℝ)) x *
        (Set.Icc (0 : ℝ) t).indicator (fun _ => (1 : ℝ)) (1 - x))
      = min s t + (P - 1) * max 0 (s + t - 1) := by
  have hprod : ∀ (A B : Set ℝ) (x : ℝ), A.indicator (fun _ => (1 : ℝ)) x * B.indicator (fun _ => (1 : ℝ)) x
      = (A ∩ B).indicator (fun _ => (1 : ℝ)) x := by
    intro A B x
    by_cases hA : x ∈ A <;> by_cases hB : x ∈ B <;> simp [Set.indicator, hA, hB]
  have hint : ∀ (A : Set ℝ), MeasurableSet A →
      ∫ x, A.indicator (fun _ => (1 : ℝ)) x = (volume A).toReal := by
    intro A hA
    rw [integral_indicator hA]; simp [MeasureTheory.measureReal_def]
  have e1 : (∫ x, (Set.Icc (0 : ℝ) s).indicator (fun _ => (1 : ℝ)) x *
        (Set.Icc (0 : ℝ) t).indicator (fun _ => (1 : ℝ)) x) = min s t := by
    simp_rw [hprod]
    rw [hint _ (measurableSet_Icc.inter measurableSet_Icc)]
    have : Set.Icc (0 : ℝ) s ∩ Set.Icc 0 t = Set.Icc 0 (min s t) := by
      ext x; simp only [Set.mem_inter_iff, Set.mem_Icc, le_min_iff]; tauto
    rw [this, Real.volume_Icc, ENNReal.toReal_ofReal (by simpa using le_min hs ht)]
    simp
  have e2 : (∫ x, (Set.Icc (0 : ℝ) s).indicator (fun _ => (1 : ℝ)) x *
        (Set.Icc (0 : ℝ) t).indicator (fun _ => (1 : ℝ)) (1 - x)) = max 0 (s + t - 1) := by
    simp_rw [reflect_indicator, hprod]
    rw [hint _ (measurableSet_Icc.inter measurableSet_Icc)]
    exact reflect_overlap s t hs hs1 ht ht1
  rw [e1, e2]

/-! ### Batch 2: notes 005 and 006 -/

section SharedPrime

variable {Ω : Type*} [Fintype Ω]

/-- Bessel for orthogonal vectors in the weighted space `L^2(w)`: if `g_i` are pairwise orthogonal
and `E[F g_i] = E[g_i^2]` (each `g_i` is a projection of `F`), then `sum E g_i^2 <= E F^2`. -/
theorem bessel_orth {ι : Type*} (w : Ω → ℝ) (hw : ∀ ω, 0 ≤ w ω) (s : Finset ι)
    (g : ι → Ω → ℝ) (F : Ω → ℝ)
    (horth : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → ∑ ω, w ω * (g i ω * g j ω) = 0)
    (hproj : ∀ i ∈ s, ∑ ω, w ω * (F ω * g i ω) = ∑ ω, w ω * (g i ω * g i ω)) :
    ∑ i ∈ s, ∑ ω, w ω * (g i ω * g i ω) ≤ ∑ ω, w ω * F ω ^ 2 := by
  classical
  set G : Ω → ℝ := fun ω => ∑ i ∈ s, g i ω with hG
  have hFG : ∑ ω, w ω * (F ω * G ω) = ∑ i ∈ s, ∑ ω, w ω * (F ω * g i ω) := by
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl (fun ω _ => ?_)
    rw [hG]; simp only []
    rw [Finset.mul_sum, Finset.mul_sum]
  have hGG : ∑ ω, w ω * (G ω * G ω) = ∑ i ∈ s, ∑ ω, w ω * (g i ω * g i ω) := by
    have h1 : ∀ ω, w ω * (G ω * G ω) = ∑ i ∈ s, ∑ j ∈ s, w ω * (g i ω * g j ω) := by
      intro ω
      rw [hG]; simp only []
      rw [Finset.sum_mul_sum, Finset.mul_sum]
      refine Finset.sum_congr rfl (fun i _ => ?_)
      rw [Finset.mul_sum]
    simp_rw [h1]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl (fun i hi => ?_)
    rw [Finset.sum_comm]
    rw [Finset.sum_eq_single i]
    · intro j hj hji
      exact horth i hi j hj (Ne.symm hji)
    · intro h; exact absurd hi h
  have hsq : ∀ ω, w ω * (F ω - G ω) ^ 2
      = w ω * F ω ^ 2 - 2 * (w ω * (F ω * G ω)) + w ω * (G ω * G ω) := by
    intro ω; ring
  have hnn : 0 ≤ ∑ ω, w ω * (F ω - G ω) ^ 2 :=
    Finset.sum_nonneg (fun ω _ => mul_nonneg (hw ω) (sq_nonneg _))
  simp_rw [hsq] at hnn
  rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum, hFG, hGG,
    Finset.sum_congr rfl hproj] at hnn
  linarith

/-- Note 005, variance budget: if `F` has `|F| <= 1`, `E F = P - 1`, and `Q_1, ..., Q_k` have mean
`2 - P`, pairwise orthogonal fluctuations, and `m - Q_i` is the projection of `F` (so
`E[F (m - Q_i)] = E[(m - Q_i)^2]`), then `k Var Q <= P (2 - P)`. -/
theorem variance_budget {k : ℕ} (w : Ω → ℝ) (hw : ∀ ω, 0 ≤ w ω) (hw1 : ∑ ω, w ω = 1)
    (P v : ℝ) (Q : Fin k → Ω → ℝ) (F : Ω → ℝ)
    (hF : ∀ ω, |F ω| ≤ 1) (hEF : ∑ ω, w ω * F ω = P - 1)
    (hEQ : ∀ i, ∑ ω, w ω * (2 - P - Q i ω) = 0)
    (horth : ∀ i j, i ≠ j → ∑ ω, w ω * ((2 - P - Q i ω) * (2 - P - Q j ω)) = 0)
    (hproj : ∀ i, ∑ ω, w ω * (F ω * (2 - P - Q i ω)) = ∑ ω, w ω * ((2 - P - Q i ω) * (2 - P - Q i ω)))
    (hv : ∀ i, ∑ ω, w ω * ((2 - P - Q i ω) * (2 - P - Q i ω)) = v) :
    k * v ≤ P * (2 - P) := by
  set F' : Ω → ℝ := fun ω => F ω - (P - 1) with hF'
  have hproj' : ∀ i ∈ (Finset.univ : Finset (Fin k)),
      ∑ ω, w ω * (F' ω * (2 - P - Q i ω)) = ∑ ω, w ω * ((2 - P - Q i ω) * (2 - P - Q i ω)) := by
    intro i _
    have : ∀ ω, w ω * (F' ω * (2 - P - Q i ω))
        = w ω * (F ω * (2 - P - Q i ω)) - (P - 1) * (w ω * (2 - P - Q i ω)) := by
      intro ω; simp only [hF']; ring
    simp_rw [this]
    rw [Finset.sum_sub_distrib, ← Finset.mul_sum, hEQ i, hproj i]; ring
  have hb := bessel_orth w hw Finset.univ (fun i ω => 2 - P - Q i ω) F'
    (fun i _ j _ hij => horth i j hij) hproj'
  simp only [hv, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul] at hb
  have hsq : ∑ ω, w ω * F' ω ^ 2 = ∑ ω, w ω * F ω ^ 2 - (P - 1) ^ 2 := by
    have : ∀ ω, w ω * F' ω ^ 2
        = w ω * F ω ^ 2 - 2 * (P - 1) * (w ω * F ω) + (P - 1) ^ 2 * w ω := by
      intro ω; simp only [hF']; ring
    simp_rw [this]
    rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum,
      hEF, hw1]; ring
  have hF2 : ∑ ω, w ω * F ω ^ 2 ≤ 1 := by
    calc ∑ ω, w ω * F ω ^ 2 ≤ ∑ ω, w ω * 1 := by
          refine Finset.sum_le_sum (fun ω _ => mul_le_mul_of_nonneg_left ?_ (hw ω))
          have := hF ω
          have h0 : 0 ≤ |F ω| := abs_nonneg _
          nlinarith [sq_abs (F ω)]
      _ = 1 := by simp [hw1]
  nlinarith [hb, hsq, hF2]

/-- The signed martingale step of note 005: if `E[Q_{j+1} | past] = 2 - Q_j` then
`F_j = (-1)^j (Q_j - 1)` satisfies `E[F_{j+1} | past] = F_j`. -/
theorem signed_martingale_step (j : ℕ) (Qj Qnext : ℝ) (h : Qnext = 2 - Qj) :
    (-1 : ℝ) ^ (j + 1) * (Qnext - 1) = (-1) ^ j * (Qj - 1) := by
  rw [h, pow_succ]; ring

end SharedPrime

section EmptyColumns

variable {α : Type*} [Fintype α] [DecidableEq α] {k : ℕ}

/-- Product weights of `k` independent draws. -/
def prodW (w : α → ℝ) (x : Fin k → α) : ℝ := ∏ i, w (x i)

/-- Total product weight is `1`. -/
theorem prodW_total (w : α → ℝ) (hw1 : ∑ a, w a = 1) : ∑ x : Fin k → α, prodW w x = 1 := by
  have := Finset.prod_univ_sum (fun _ : Fin k => (Finset.univ : Finset α)) (fun _ a => w a)
  rw [Fintype.piFinset_univ] at this
  simp only [Finset.prod_const, Finset.card_univ, hw1, one_pow] at this
  simpa [prodW] using this.symm

/-- Probability that no one of `k` independent draws lies in `S` is `(1 - f)^k`, `f = w(S)`. -/
theorem prodW_none (w : α → ℝ) (S : Finset α) :
    ∑ x : Fin k → α, prodW w x * (if ∀ i, x i ∉ S then 1 else 0)
      = (∑ a, w a * (if a ∈ S then 0 else 1)) ^ k := by
  have h := Finset.prod_univ_sum (fun _ : Fin k => (Finset.univ : Finset α))
    (fun _ a => w a * (if a ∈ S then 0 else 1))
  rw [Fintype.piFinset_univ] at h
  simp only [Finset.prod_const, Finset.card_univ, Fintype.card_fin] at h
  rw [h]
  refine Finset.sum_congr rfl (fun x _ => ?_)
  rw [prodW, Finset.prod_mul_distrib]
  congr 1
  by_cases hx : ∀ i, x i ∉ S
  · simp [hx]
  · obtain ⟨i, hi⟩ := not_forall.mp hx
    have hi' : x i ∈ S := not_not.mp hi
    rw [if_neg hx]
    exact (Finset.prod_eq_zero (Finset.mem_univ i) (by simp [hi'])).symm

/-- Pointwise: if the conditional mean of `F` on a null-positive event is `1` and `|F| <= 1`,
then `F = 1` at every point of positive weight there. -/
theorem eq_one_of_mean_one {Ω : Type*} [Fintype Ω] (w : Ω → ℝ) (hw : ∀ ω, 0 ≤ w ω)
    (B : Ω → Prop) [DecidablePred B] (F : Ω → ℝ) (hF : ∀ ω, |F ω| ≤ 1)
    (hmean : ∑ ω, w ω * (if B ω then F ω else 0) = ∑ ω, w ω * (if B ω then 1 else 0))
    (ω : Ω) (hB : B ω) (hpos : 0 < w ω) : F ω = 1 := by
  have hnn : ∀ ω ∈ Finset.univ, 0 ≤ w ω * (if B ω then 1 - F ω else 0) := by
    intro ω _
    split_ifs
    · exact mul_nonneg (hw ω) (by linarith [(abs_le.mp (hF ω)).2])
    · simp
  have hsum : ∑ ω, w ω * (if B ω then 1 - F ω else 0) = 0 := by
    have : ∀ ω, w ω * (if B ω then 1 - F ω else 0)
        = w ω * (if B ω then 1 else 0) - w ω * (if B ω then F ω else 0) := by
      intro ω; split_ifs <;> ring
    simp_rw [this]; rw [Finset.sum_sub_distrib, hmean]; ring
  have h0 := (Finset.sum_eq_zero_iff_of_nonneg hnn).mp hsum ω (Finset.mem_univ ω)
  rw [if_pos hB] at h0
  have := (mul_eq_zero.mp h0).resolve_left hpos.ne'
  linarith

/-- Note 005, empty columns: if `|F| <= 1` and `F = 1` whenever some draw lies in `S`
(reciprocal mass `f`), then `E F >= 1 - 2 (1 - f)^k`, i.e. `P >= 2 (1 - (1 - f)^k)`
from `E F = P - 1`. -/
theorem empty_columns (w : α → ℝ) (hw : ∀ a, 0 ≤ w a) (hw1 : ∑ a, w a = 1) (S : Finset α)
    (F : (Fin k → α) → ℝ) (hF : ∀ x, |F x| ≤ 1) (hS : ∀ x, (∃ i, x i ∈ S) → F x = 1) :
    1 - 2 * (∑ a, w a * (if a ∈ S then 0 else 1)) ^ k ≤ ∑ x, prodW w x * F x := by
  have hpt : ∀ x, 1 - 2 * (if ∀ i, x i ∉ S then (1 : ℝ) else 0) ≤ F x := by
    intro x
    by_cases hx : ∀ i, x i ∉ S
    · rw [if_pos hx]; linarith [(abs_le.mp (hF x)).1]
    · rw [if_neg hx]
      obtain ⟨i, hi⟩ := not_forall.mp hx
      rw [hS x ⟨i, not_not.mp hi⟩]; norm_num
  have hW : ∀ x : Fin k → α, 0 ≤ prodW w x := fun x => Finset.prod_nonneg (fun i _ => hw _)
  calc 1 - 2 * (∑ a, w a * (if a ∈ S then 0 else 1)) ^ k
      = ∑ x : Fin k → α, prodW w x * (1 - 2 * (if ∀ i, x i ∉ S then (1 : ℝ) else 0)) := by
        rw [← prodW_none w S]
        have : ∀ x : Fin k → α, prodW w x * (1 - 2 * (if ∀ i, x i ∉ S then (1 : ℝ) else 0))
            = prodW w x - 2 * (prodW w x * (if ∀ i, x i ∉ S then 1 else 0)) := by
          intro x; ring
        simp_rw [this]
        rw [Finset.sum_sub_distrib, ← Finset.mul_sum, prodW_total w hw1]
    _ ≤ ∑ x, prodW w x * F x :=
        Finset.sum_le_sum (fun x _ => mul_le_mul_of_nonneg_left (hpt x) (hW x))

end EmptyColumns

/-! ### Note 006: the small determinant -/

/-- Note 006, (3.10) forward: `mn - c = a h` and `rs - c = b h` give `b mn - a rs = c (b - a)`.
Nothing singles out `c = 1`. -/
theorem small_det {a b c h m n r s : ℤ} (h1 : m * n = a * h + c) (h2 : r * s = b * h + c) :
    b * (m * n) - a * (r * s) = c * (b - a) := by
  rw [h1, h2]; ring

/-- Note 006, (3.10) converse: for coprime `a, b` with `a != 0`, the determinant equation gives a
common `h` with `mn - c = a h` and `rs - c = b h`. -/
theorem small_det_converse {a b c m n r s : ℤ} (hab : IsCoprime a b) (ha : a ≠ 0)
    (h : b * (m * n) - a * (r * s) = c * (b - a)) :
    ∃ h : ℤ, m * n = a * h + c ∧ r * s = b * h + c := by
  have h1 : a ∣ b * (m * n - c) := ⟨r * s - c, by linarith⟩
  obtain ⟨h0, h0e⟩ := (hab.dvd_of_dvd_mul_left h1)
  refine ⟨h0, by linarith, ?_⟩
  have h2 : a * (b * h0) = a * (r * s - c) := by
    have : b * (m * n - c) = a * (r * s - c) := by linarith
    rw [h0e] at this; linarith
  have := mul_left_cancel₀ ha h2
  linarith

/-- Red witness for the converse: coprimality is needed. `a = 2`, `b = 4`, `c = 1`, `mn = 2`,
`rs = 3` satisfy the determinant equation, but `2 = 2 h + 1` has no integer solution. -/
theorem small_det_needs_coprime :
    (4 : ℤ) * 2 - 2 * 3 = 1 * (4 - 2) ∧ ¬ IsCoprime (2 : ℤ) 4
      ∧ ¬ ∃ h : ℤ, (2 : ℤ) = 2 * h + 1 ∧ (3 : ℤ) = 4 * h + 1 := by
  refine ⟨by norm_num, ?_, ?_⟩
  · intro hc
    obtain ⟨u, v, huv⟩ := hc
    omega
  · rintro ⟨h, h1, h2⟩; omega

/-! ### Batch 3: notes 011 (shared hidden block) and 012 (constants) -/

section SharedHidden

variable {H A B : Type*} [Fintype H] [Fintype A] [Fintype B]

/-- Note 011, section 2: two rows share a hidden block `H` (parity `Yh`, score `z`) and carry
conditionally independent visible marks `f1`, `f2` with `E[f_i | H] = 0`. Row parities are
`Y_i = Yh f_i`. Under the joint tilt `(1 + (1-P) Y_1)(1 + (1-P) Y_2)`,
`E_P[1 - Z_1 Z_2 / I] = P (2 - P)` with `Z_i = f_i z` and `I = E_0 z^2`. Note `I`, not `I^2`. -/
theorem shared_hidden_energy (P : ℝ) (pH : H → ℝ) (ka : H → A → ℝ) (kb : H → B → ℝ)
    (Yh z : H → ℝ) (f1 : H → A → ℝ) (f2 : H → B → ℝ)
    (hpH : ∑ h, pH h = 1) (hka : ∀ h, ∑ a, ka h a = 1) (hkb : ∀ h, ∑ b, kb h b = 1)
    (hYh : ∀ h, Yh h ^ 2 = 1) (hf1 : ∀ h a, f1 h a ^ 2 = 1) (hf2 : ∀ h b, f2 h b ^ 2 = 1)
    (hm1 : ∀ h, ∑ a, ka h a * f1 h a = 0) (hm2 : ∀ h, ∑ b, kb h b * f2 h b = 0)
    (hI : ∑ h, pH h * z h ^ 2 ≠ 0) :
    ∑ h, pH h * ∑ a, ∑ b, ka h a * kb h b *
        ((1 + (1 - P) * (Yh h * f1 h a)) * (1 + (1 - P) * (Yh h * f2 h b))) *
        (1 - (f1 h a * z h) * (f2 h b * z h) / (∑ h', pH h' * z h' ^ 2))
      = P * (2 - P) := by
  set I := ∑ h', pH h' * z h' ^ 2 with hIdef
  set c : ℝ := 1 - P with hc
  have key : ∀ h, ∑ a, ∑ b, ka h a * kb h b *
        ((1 + c * (Yh h * f1 h a)) * (1 + c * (Yh h * f2 h b))) *
        (1 - (f1 h a * z h) * (f2 h b * z h) / I) = 1 - c ^ 2 * z h ^ 2 / I := by
    intro h
    have hpt : ∀ a b, ka h a * kb h b *
        ((1 + c * (Yh h * f1 h a)) * (1 + c * (Yh h * f2 h b))) *
        (1 - (f1 h a * z h) * (f2 h b * z h) / I)
        = ((1 - c ^ 2 * z h ^ 2 / I) * ka h a) * kb h b
          + (c * Yh h * (1 - z h ^ 2 / I) * (ka h a * f1 h a)) * kb h b
          + (c * Yh h * (1 - z h ^ 2 / I) * ka h a) * (kb h b * f2 h b)
          + ((c ^ 2 - z h ^ 2 / I) * (ka h a * f1 h a)) * (kb h b * f2 h b) := by
      intro a b
      have eY := hYh h
      have e1 := hf1 h a
      have e2 := hf2 h b
      linear_combination
        (ka h a * kb h b * (c ^ 2 * f1 h a * f2 h b
            - c ^ 2 * z h ^ 2 / I * f1 h a ^ 2 * f2 h b ^ 2)) * eY
        + (ka h a * kb h b * (-(c * Yh h * z h ^ 2 / I) * f2 h b
            - c ^ 2 * z h ^ 2 / I * f2 h b ^ 2)) * e1
        + (ka h a * kb h b * (-(c * Yh h * z h ^ 2 / I) * f1 h a
            - c ^ 2 * z h ^ 2 / I)) * e2
    simp_rw [hpt]
    simp only [Finset.sum_add_distrib, ← Finset.sum_mul_sum]
    simp [← Finset.mul_sum, hka h, hkb h, hm1 h, hm2 h]
  simp_rw [key]
  have : ∀ h, pH h * (1 - c ^ 2 * z h ^ 2 / I) = pH h - c ^ 2 / I * (pH h * z h ^ 2) := by
    intro h; ring
  simp_rw [this]
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum, hpH, ← hIdef]
  rw [hc]
  field_simp
  ring

/-- Specialization `z = 1`: `E_P[1 - f_1 f_2] = P (2 - P)` under the joint tilt. -/
theorem shared_hidden_visible_only (P : ℝ) (pH : H → ℝ) (ka : H → A → ℝ) (kb : H → B → ℝ)
    (Yh : H → ℝ) (f1 : H → A → ℝ) (f2 : H → B → ℝ)
    (hpH : ∑ h, pH h = 1) (hka : ∀ h, ∑ a, ka h a = 1) (hkb : ∀ h, ∑ b, kb h b = 1)
    (hYh : ∀ h, Yh h ^ 2 = 1) (hf1 : ∀ h a, f1 h a ^ 2 = 1) (hf2 : ∀ h b, f2 h b ^ 2 = 1)
    (hm1 : ∀ h, ∑ a, ka h a * f1 h a = 0) (hm2 : ∀ h, ∑ b, kb h b * f2 h b = 0) :
    ∑ h, pH h * ∑ a, ∑ b, ka h a * kb h b *
        ((1 + (1 - P) * (Yh h * f1 h a)) * (1 + (1 - P) * (Yh h * f2 h b))) *
        (1 - f1 h a * f2 h b) = P * (2 - P) := by
  have := shared_hidden_energy P pH ka kb Yh (fun _ => 1) f1 f2 hpH hka hkb hYh hf1 hf2 hm1 hm2
    (by simpa using hpH ▸ one_ne_zero)
  simpa [hpH] using this

/-- Sign of the covariance in 007 section 4: with marginals `E_P Z_i = (1-P) I` and joint
`E_P Z_1 Z_2 = (1-P)^2 I`, the covariance is `(1-P)^2 I (1 - I) >= 0` for `0 <= I <= 1`
(`|z| <= 1` gives `I <= 1`). -/
theorem shared_hidden_cov_nonneg (P I : ℝ) (h0 : 0 ≤ I) (h1 : I ≤ 1) :
    0 ≤ (1 - P) ^ 2 * I - ((1 - P) * I) * ((1 - P) * I) := by
  have : (1 - P) ^ 2 * I - ((1 - P) * I) * ((1 - P) * I) = (1 - P) ^ 2 * (I * (1 - I)) := by ring
  rw [this]
  exact mul_nonneg (sq_nonneg _) (mul_nonneg h0 (by linarith))

end SharedHidden

/-- `exp t <= 1 / (1 - t)` for `t < 1`. -/
theorem exp_le_one_div (t : ℝ) (ht : t < 1) : Real.exp t ≤ 1 / (1 - t) := by
  have h1 : -t + 1 ≤ Real.exp (-t) := Real.add_one_le_exp _
  have h2 : Real.exp t * Real.exp (-t) = 1 := by rw [← Real.exp_add]; simp
  have h3 : Real.exp t * (1 - t) ≤ 1 := by nlinarith [Real.exp_pos t]
  exact (le_div_iff₀ (by linarith)).mpr h3

/-- `log (3/2) >= 0.397`, by `exp (0.397) = exp (0.397 / 16)^16 <= (1 / (1 - 0.397 / 16))^16 <= 3/2`. -/
theorem log_three_halves_ge : (0.397 : ℝ) ≤ Real.log (3 / 2) := by
  rw [Real.le_log_iff_exp_le (by norm_num)]
  have h1 : Real.exp 0.397 = Real.exp (0.397 / 16) ^ 16 := by
    rw [← Real.exp_nat_mul]; norm_num
  have h2 : Real.exp (0.397 / 16) ≤ 1 / (1 - 0.397 / 16) := exp_le_one_div _ (by norm_num)
  rw [h1]
  calc Real.exp (0.397 / 16) ^ 16 ≤ (1 / (1 - 0.397 / 16)) ^ 16 :=
        pow_le_pow_left₀ (Real.exp_pos _).le h2 16
    _ ≤ 3 / 2 := by norm_num

/-- Note 012: the positivity criterion. If the sieve gives `P + S >= 2 log (3/2)` and the pair
bound gives `S^2 <= 1.30 (log 2)^2`, then `P > 0`. -/
theorem twin_positivity {P S : ℝ} (hS : 0 ≤ S) (hB : S ^ 2 ≤ 1.30 * (Real.log 2) ^ 2)
    (hsieve : 2 * Real.log (3 / 2) ≤ P + S) : 0 < P := by
  have hl3 := log_three_halves_ge
  have hl2 := Real.log_two_lt_d9
  have hl2p : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have h2sq : (Real.log 2) ^ 2 ≤ 0.6931471808 ^ 2 := by nlinarith
  have hSsq : S ^ 2 < 0.794 ^ 2 := by nlinarith
  have hS794 : S < 0.794 := by nlinarith
  linarith

/-- Note 012, heuristic constant: `(1 + 4 / ((5-1)(5-2)^2)) * exp 0.072 < 1.21`, where
`sum_{j >= 5 odd} 4 / j^3 <= 0.072` bounds the log of the rest of the product. -/
theorem local_constant_bound : (1 + 4 / ((5 - 1) * (5 - 2) ^ 2) : ℝ) * Real.exp 0.072 < 1.21 := by
  have h := exp_le_one_div 0.072 (by norm_num)
  have : (1 + 4 / ((5 - 1) * (5 - 2) ^ 2) : ℝ) * (1 / (1 - 0.072)) < 1.21 := by norm_num
  calc (1 + 4 / ((5 - 1) * (5 - 2) ^ 2) : ℝ) * Real.exp 0.072
      ≤ (1 + 4 / ((5 - 1) * (5 - 2) ^ 2) : ℝ) * (1 / (1 - 0.072)) :=
        mul_le_mul_of_nonneg_left h (by norm_num)
    _ < 1.21 := this

-- Note 011, section 3: arithmetic of the shifted-prime table (p + 2 in [10^6, 2 10^6]).
#guard (6702 + 34923 + 28810 : ℚ) = 70435
#guard (34923 : ℚ) / 28810 > 1.2121 ∧ (34923 : ℚ) / 28810 < 1.2123
#guard (6875 : ℚ) / 34923 > 0.19685 ∧ (6875 : ℚ) / 34923 < 0.19687
#guard (6869 : ℚ) / 28810 > 0.23841 ∧ (6869 : ℚ) / 28810 < 0.23843
#guard (6869 : ℚ) / (6702 + 28810) > 0.19342 ∧ (6869 : ℚ) / (6702 + 28810) < 0.19344
#guard ((6875 : ℚ) - 6869) / 70435 < 0.0001 ∧ ((6875 : ℚ) - 6869) / 70435 > 0.00008
-- Red witness: the odd-composite hit rate is not the all-odd rate.
#guard !((6869 : ℚ) / 28810 < 0.2)

/-- Numeric witness for `shared_hidden_energy`: `H = A = B = Fin 2`, `pH = (1/3, 2/3)`,
`Yh = (1, -1)`, `z = (1, 1/2)` (so `I = 1/2`), uniform symmetric marks `f = (1, -1)`.
`pow = 1` normalizes by `I` (the identity), `pow = 2` by `I^2` (the wrong constant). -/
def sharedWitness (pow : ℕ) (P : ℚ) : ℚ :=
  let pH : Fin 2 → ℚ := ![1 / 3, 2 / 3]
  let Yh : Fin 2 → ℚ := ![1, -1]
  let z : Fin 2 → ℚ := ![1, 1 / 2]
  let f : Fin 2 → ℚ := ![1, -1]
  let I : ℚ := ∑ h, pH h * z h ^ 2
  ∑ h, pH h * ∑ a, ∑ b, (1 / 2) * (1 / 2) *
    ((1 + (1 - P) * (Yh h * f a)) * (1 + (1 - P) * (Yh h * f b))) *
    (1 - (f a * z h) * (f b * z h) / I ^ pow)

#guard [0, 1 / 3, 1, 3 / 2, 2].map (sharedWitness 1) = [0, 1 / 3, 1, 3 / 2, 2].map (fun P : ℚ => P * (2 - P))
-- Red witness: normalizing by `I^2` instead of `I` breaks the identity.
#guard !([0, 1 / 3, 1, 3 / 2, 2].map (sharedWitness 2) = [0, 1 / 3, 1, 3 / 2, 2].map (fun P : ℚ => P * (2 - P)))

/-! ### Batch 4: notes 013-022 (budget algebra, column energy, local factors, Chebyshev switch) -/

/-- Notes 013, 015: the energy `P (2 - P)` is symmetric about `P = 1`, so it cannot separate
drought `P = 0` from its mirror `P = 2`. -/
theorem energy_symm (P : ℝ) : P * (2 - P) = (2 - P) * (2 - (2 - P)) := by ring

/-- Notes 014, 015: an energy lower bound `P (2 - P) >= c` is a lower bound on `P`:
`P >= 1 - sqrt (1 - c)` for `P <= 1`. -/
theorem P_ge_of_energy {P c : ℝ} (hP : P ≤ 1) (hc : c ≤ P * (2 - P)) :
    1 - Real.sqrt (1 - c) ≤ P := by
  have h : (1 - P) ^ 2 ≤ 1 - c := by nlinarith
  have := Real.abs_le_sqrt h
  have h2 : 1 - P ≤ |1 - P| := le_abs_self _
  linarith

section Deficit

variable {Ω : Type*} [Fintype Ω]

/-- Note 014, section 3: under the cap `Q <= 2`, no selection `0 <= w <= 1` beats the full average:
`E[w (2 - Q)] <= E[2 - Q]`. -/
theorem weighted_deficit_le (p w Q : Ω → ℝ) (hp : ∀ ω, 0 ≤ p ω) (hw0 : ∀ ω, 0 ≤ w ω)
    (hw1 : ∀ ω, w ω ≤ 1) (hQ : ∀ ω, Q ω ≤ 2) :
    ∑ ω, p ω * (w ω * (2 - Q ω)) ≤ ∑ ω, p ω * (2 - Q ω) := by
  refine Finset.sum_le_sum (fun ω _ => ?_)
  have h1 : 0 ≤ 2 - Q ω := by linarith [hQ ω]
  have : p ω * (2 - Q ω) - p ω * (w ω * (2 - Q ω)) = p ω * ((1 - w ω) * (2 - Q ω)) := by ring
  nlinarith [mul_nonneg (hp ω) (mul_nonneg (sub_nonneg.mpr (hw1 ω)) h1)]

/-- Note 014: the mean deficit is `P` when `E Q = 2 - P`. -/
theorem deficit_mean (p Q : Ω → ℝ) (P : ℝ) (h1 : ∑ ω, p ω = 1) (hEQ : ∑ ω, p ω * Q ω = 2 - P) :
    ∑ ω, p ω * (2 - Q ω) = P := by
  have : ∀ ω, p ω * (2 - Q ω) = 2 * p ω - p ω * Q ω := fun ω => by ring
  simp_rw [this]
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum, h1, hEQ]; ring

/-- Note 014, section 2: drought rigidity. If `Q <= 2` and the mean deficit is `0`
(`P = 0`), then `Q = 2` at every point of positive weight, not only on average. -/
theorem drought_rigidity (p Q : Ω → ℝ) (hp : ∀ ω, 0 ≤ p ω) (hQ : ∀ ω, Q ω ≤ 2)
    (h0 : ∑ ω, p ω * (2 - Q ω) = 0) (ω : Ω) (hpos : 0 < p ω) : Q ω = 2 := by
  have hnn : ∀ ω ∈ (Finset.univ : Finset Ω), 0 ≤ p ω * (2 - Q ω) :=
    fun ω _ => mul_nonneg (hp ω) (by linarith [hQ ω])
  have := (Finset.sum_eq_zero_iff_of_nonneg hnn).mp h0 ω (Finset.mem_univ ω)
  have h := (mul_eq_zero.mp this).resolve_left hpos.ne'
  linarith

end Deficit

section ColumnEnergy

variable {D : Type*} [Fintype D]

/-- Notes 017, 022: two rows drawn independently given the hidden column `D` have
`E[1 - B_1 B_2] = 1 - E[m(D)^2]` with `m(D) = E[Y | D]`, and by variance decomposition
`= 1 - mbar^2 - Var m`. With `mbar = 1 - P` this is `P (2 - P) - Var m`. -/
theorem column_energy_identity (mu m : D → ℝ) (h1 : ∑ d, mu d = 1) :
    ∑ d, mu d * (1 - m d ^ 2)
      = 1 - (∑ d, mu d * m d) ^ 2 - ∑ d, mu d * (m d - ∑ d', mu d' * m d') ^ 2 := by
  set mb := ∑ d', mu d' * m d' with hmb
  have e1 : ∀ d, mu d * (1 - m d ^ 2)
      = mu d - mu d * (m d - mb) ^ 2 - 2 * mb * (mu d * m d) + mb ^ 2 * mu d := by
    intro d; ring
  simp_rw [e1]
  rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum,
    ← Finset.mul_sum, h1, ← hmb]
  ring

/-- Note 022: if the column predicts the parity exactly (`m = +-1`) and the mean is zero, the
energy is `0` although `P = 1`: the value `P (2 - P) = 1` is lost entirely to `Var m`. -/
theorem column_energy_zero (mu m : D → ℝ) (hm : ∀ d, m d ^ 2 = 1) (h1 : ∑ d, mu d = 1) :
    ∑ d, mu d * (1 - m d ^ 2) = 0 := by
  simp [hm]

end ColumnEnergy

/-- Note 019: the weight `R_w` factor at a prime `p` has mean one over `h mod p`:
`(1/p) * 1/(1 - 2/p) + ((p-1)/p) * (1 - 2/(p-1))/(1 - 2/p) = 1`. -/
theorem local_weight_mean_one (p : ℝ) (hp : 3 < p) :
    (1 / p) * (1 / (1 - 2 / p)) + ((p - 1) / p) * ((1 - 2 / (p - 1)) / (1 - 2 / p)) = 1 := by
  have h0 : p ≠ 0 := by linarith
  have h1 : p - 1 ≠ 0 := by linarith
  have h2 : p - 2 ≠ 0 := by linarith
  have h3 : 1 - 2 / p ≠ 0 := by
    have : 1 - 2 / p = (p - 2) / p := by field_simp
    rw [this]; exact div_ne_zero h2 h0
  field_simp
  ring

/-- Note 012, local heuristic: with local density `a = 1` on `p | h` (probability `1/p`) and
`a = (p-3)/(p-1)` otherwise, `E[a^2] / E[a]^2 = 1 + 4 / ((p-1) (p-2)^2)`. -/
theorem local_second_moment_ratio (p : ℝ) (hp : 3 < p) :
    ((1 / p) * 1 ^ 2 + ((p - 1) / p) * ((p - 3) / (p - 1)) ^ 2) /
        ((1 / p) * 1 + ((p - 1) / p) * ((p - 3) / (p - 1))) ^ 2
      = 1 + 4 / ((p - 1) * (p - 2) ^ 2) := by
  have h0 : p ≠ 0 := by linarith
  have h1 : p - 1 ≠ 0 := by linarith
  have h2 : p - 2 ≠ 0 := by linarith
  have hE1 : (1 / p) * 1 + ((p - 1) / p) * ((p - 3) / (p - 1)) = (p - 2) / p := by
    field_simp; ring
  rw [hE1]
  field_simp
  ring

/-- Note 019: dividing by the weight `R = a / E a` removes the local inflation:
`E[a^2 / R] = (E a)^2`, so the local factor of `B_w` is `1`. -/
theorem local_factor_removed (p : ℝ) (hp : 3 < p) :
    (1 / p) * (1 ^ 2 / (1 / ((p - 2) / p))) +
      ((p - 1) / p) * (((p - 3) / (p - 1)) ^ 2 / (((p - 3) / (p - 1)) / ((p - 2) / p)))
      = ((p - 2) / p) ^ 2 := by
  have h0 : p ≠ 0 := by linarith
  have h1 : p - 1 ≠ 0 := by linarith
  have h2 : p - 2 ≠ 0 := by linarith
  have h3 : p - 3 ≠ 0 := by linarith
  field_simp
  ring

/-! ### Chebyshev switches of notes 018 and 022 -/

open Polynomial.Chebyshev in
/-- `|T_n (x)| <= 1` on `[-1, 1]`. -/
theorem cheb_abs_le_one (n : ℤ) (x : ℝ) (hx : |x| ≤ 1) : |(T ℝ n).eval x| ≤ 1 := by
  have h := abs_le.mp hx
  have := T_real_cos (Real.arccos x) n
  rw [Real.cos_arccos h.1 h.2] at this
  rw [this]; exact Real.abs_cos_le_one _

open Polynomial.Chebyshev in
/-- Note 018: `H(1) = T_m (cos (pi / m)) = -1`, the sign switch at one prime. -/
theorem cheb_at_cos_pi_div (m : ℕ) (hm : 0 < m) :
    (T ℝ (m : ℤ)).eval (Real.cos (Real.pi / m)) = -1 := by
  rw [T_real_cos]
  have : ((m : ℤ) : ℝ) * (Real.pi / m) = Real.pi := by
    push_cast; field_simp
  rw [this, Real.cos_pi]

open Polynomial.Chebyshev in
/-- Door note 001: `F(0) = T_m (cos (pi / (2 m))) = 0`, the zero at the empty column. -/
theorem cheb_at_cos_pi_div_two_mul (m : ℕ) (hm : 0 < m) :
    (T ℝ (m : ℤ)).eval (Real.cos (Real.pi / (2 * m))) = 0 := by
  rw [T_real_cos]
  have : ((m : ℤ) : ℝ) * (Real.pi / (2 * m)) = Real.pi / 2 := by
    push_cast; field_simp
  rw [this, Real.cos_pi_div_two]

/-- Note 018: `K = 205`, `m = 23` satisfy `K (1 - cos (pi / m)) <= 2`. -/
theorem switch_23_condition : 205 * (1 - Real.cos (Real.pi / 23)) ≤ 2 := by
  have h1 := Real.one_sub_sq_div_two_le_cos (x := Real.pi / 23)
  have hpi := Real.pi_lt_d2
  have hpos := Real.pi_pos
  have : (Real.pi / 23) ^ 2 ≤ (3.15 / 23) ^ 2 := by
    apply pow_le_pow_left₀ (by positivity); linarith
  nlinarith

/-- Door note 001: numerics for `m = 20`, `K = 205`: `K (u - v) < 1.9` and `u > 0.99` and `v <= u`,
with `u = cos (pi / 40)`, `v = cos (pi / 20)`. Hence `K (u - v) <= 1 + u`. -/
theorem door_numeric :
    205 * (Real.cos (Real.pi / 40) - Real.cos (Real.pi / 20)) < 1.9 ∧
      0.99 < Real.cos (Real.pi / 40) ∧
      Real.cos (Real.pi / 20) ≤ Real.cos (Real.pi / 40) := by
  have hpi := Real.pi_lt_d4
  have hpi0 := Real.pi_pos
  have hx1 : |Real.pi / 40| ≤ 1 := by
    rw [abs_of_pos (by positivity)]; linarith
  have hb := Real.cos_bound hx1
  have hu := Real.one_sub_sq_div_two_le_cos (x := Real.pi / 40)
  have hv := Real.one_sub_sq_div_two_le_cos (x := Real.pi / 20)
  have hab := (abs_le.mp hb).2
  rw [abs_of_pos (by positivity : 0 < Real.pi / 40)] at hab
  have e2 : Real.pi ^ 2 ≤ 3.1416 ^ 2 := pow_le_pow_left₀ hpi0.le hpi.le 2
  have e4 : Real.pi ^ 4 ≤ 3.1416 ^ 4 := pow_le_pow_left₀ hpi0.le hpi.le 4
  refine ⟨?_, ?_, ?_⟩
  · have h40 : (Real.pi / 40) ^ 4 = Real.pi ^ 4 / 40 ^ 4 := by ring
    have h40' : (Real.pi / 40) ^ 2 = Real.pi ^ 2 / 40 ^ 2 := by ring
    have h20' : (Real.pi / 20) ^ 2 = Real.pi ^ 2 / 20 ^ 2 := by ring
    rw [h40, h40'] at hab
    rw [h20'] at hv
    rw [h40'] at hu
    nlinarith
  · have h40' : (Real.pi / 40) ^ 2 = Real.pi ^ 2 / 40 ^ 2 := by ring
    rw [h40'] at hu
    nlinarith
  · exact Real.cos_le_cos_of_nonneg_of_le_pi (by positivity) (by linarith) (by linarith)

open Polynomial.Chebyshev in
/-- Door note 001: for `m = 20`, `K = 205`, the switch `g = (R - B) F(j) / j`, `j = R + B <= 205`,
`F(j) = T_20 (u - (u - v) j)`, satisfies `|g| <= 1`. -/
theorem door_switch_bound (R B : ℕ) (hj : R + B ≤ 205) :
    |((R : ℝ) - B) *
        ((T ℝ 20).eval (Real.cos (Real.pi / 40) -
            (Real.cos (Real.pi / 40) - Real.cos (Real.pi / 20)) * ((R : ℝ) + B))
          / ((R : ℝ) + B))| ≤ 1 := by
  obtain ⟨hK, hu, hvu⟩ := door_numeric
  set u := Real.cos (Real.pi / 40)
  set v := Real.cos (Real.pi / 20)
  have hu1 : u ≤ 1 := Real.cos_le_one _
  by_cases hj0 : (R : ℝ) + B = 0
  · rw [hj0]; simp
  have hjpos : 0 < (R : ℝ) + B := by
    have : (0 : ℝ) ≤ (R : ℝ) + B := by positivity
    exact lt_of_le_of_ne this (Ne.symm hj0)
  have hjK : ((R : ℝ) + B) ≤ 205 := by exact_mod_cast hj
  have hd0 : 0 ≤ u - v := by linarith
  have harg : |u - (u - v) * ((R : ℝ) + B)| ≤ 1 := by
    rw [abs_le]
    constructor
    · nlinarith
    · nlinarith
  have hF := cheb_abs_le_one 20 _ harg
  have hRB : |(R : ℝ) - B| ≤ (R : ℝ) + B := by
    rw [abs_le]; constructor <;> linarith [(Nat.cast_nonneg R : (0 : ℝ) ≤ R), (Nat.cast_nonneg B : (0 : ℝ) ≤ B)]
  rw [abs_mul, abs_div, abs_of_pos hjpos]
  calc |(R : ℝ) - B| * (|(T ℝ 20).eval (u - (u - v) * ((R : ℝ) + B))| / ((R : ℝ) + B))
      ≤ ((R : ℝ) + B) * (1 / ((R : ℝ) + B)) := by
        apply mul_le_mul hRB _ (by positivity) hjpos.le
        exact div_le_div_of_nonneg_right hF hjpos.le |>.trans (by rw [one_div])
    _ = 1 := by field_simp

/-! #### Float tables (red witnesses) -/

/-- `T_m (x)` by the three-term recurrence, in `Float`. -/
def chebT (m : Nat) (x : Float) : Float := Id.run do
  if m = 0 then return 1.0
  let mut a := 1.0
  let mut b := x
  for _ in [1:m] do
    let c := 2 * x * b - a
    a := b
    b := c
  return b

/-- Door note 001's sufficient condition `K (u - v) <= 1 + u` with `u = cos (pi/(2m))`,
`v = cos (pi/m)`, `K = 205`. -/
def doorOk (m : Nat) : Bool :=
  let pi := 3.141592653589793
  let u := Float.cos (pi / (2 * m.toFloat))
  let v := Float.cos (pi / m.toFloat)
  205 * (u - v) ≤ 1 + u

-- m = 20 is the least degree meeting it: m = 15..19 fail, 20..22 pass.
#guard (List.range' 15 8).map doorOk = [false, false, false, false, false, true, true, true]

/-- Note 018's condition `K (1 - cos (pi/m)) <= 2`: least `m` is `23`. -/
def switchOk (m : Nat) : Bool :=
  205 * (1 - Float.cos (3.141592653589793 / m.toFloat)) ≤ 2
#guard (List.range' 20 6).map switchOk = [false, false, false, true, true, true]

/-- Note 022: `T_m ((K+1)/(K-1)) >= K^2` for `m = ceil (2 sqrt K log K)`; the red witness
`m = ceil (0.5 sqrt K log K)` falls short. -/
def readM (c : Float) (K : Nat) : Nat :=
  (c * Float.sqrt K.toFloat * Float.log K.toFloat).ceil.toUInt64.toNat
def readOk (c : Float) (K : Nat) : Bool :=
  chebT (readM c K) ((K.toFloat + 1) / (K.toFloat - 1)) ≥ K.toFloat ^ 2
#guard [10, 100, 1000].map (readOk 2.0) = [true, true, true]
#guard [10, 100, 1000].map (readOk 0.5) = [false, false, false]

/-! ### Batch 5: notes 023, 024, 025, 029 (exact integer switch and Euler products) -/

/-- Note 024: `L_s (x) = (x / s) prod_{t in S, t != s} (x - t) / (s - t)`. -/
def LsQ (S : List ℚ) (s x : ℚ) : ℚ :=
  x / s * (S.filter (· != s)).foldl (fun a t => a * ((x - t) / (s - t))) 1

/-- Note 024: the alternating interpolant `A_S = sum (-1)^(i-1) L_{s_i}`. -/
def ASq (S : List ℚ) (x : ℚ) : ℚ :=
  (List.range S.length).foldl
    (fun acc i => acc + (if i % 2 = 0 then 1 else -1) * LsQ S S[i]! x) 0

/-- The 16-node list of note 024 (degree 16, `K = 204`). -/
def S16 : List ℚ := [2, 7, 17, 30, 45, 63, 82, 102, 122, 141, 159, 174, 187, 196, 202, 204]
/-- The 17-node list of note 024 (degree 17, `K = 205`). -/
def S17 : List ℚ := [2, 7, 15, 26, 40, 57, 74, 93, 112, 130, 148, 164, 178, 190, 198, 203, 205]

-- Degree 16: the Lagrange bound `|F(1)| <= sum |L_s(1)| = A_S(1)` is below 1, so `F(1) = 1` fails.
#guard (S16.map (fun s => |LsQ S16 s 1|)).foldl (· + ·) 0 = ASq S16 1
#guard (0.97833547 : ℚ) < ASq S16 1 ∧ ASq S16 1 < 0.97833548
-- Degree 17: the bound is above 1, `|A_S| <= 1` on `2..205`, with equality exactly on `S`.
#guard (S17.map (fun s => |LsQ S17 s 1|)).foldl (· + ·) 0 = ASq S17 1
#guard (1.08167954 : ℚ) < ASq S17 1 ∧ ASq S17 1 < 1.08167955
#guard (List.range' 2 204).all (fun j => |ASq S17 (j : ℚ)| ≤ 1)
#guard ((List.range' 2 204).filter (fun j => |ASq S17 (j : ℚ)| = 1)).map (fun j => (j : ℚ)) = S17
#guard S17.all (fun s => ASq S17 0 = 0 ∧ |ASq S17 s| = 1)
-- Red witness: moving one node (112 to 111) breaks `|A_S| <= 1` on the grid.
#guard !((List.range' 2 204).all
  (fun j => |ASq [2, 7, 15, 26, 40, 57, 74, 93, 111, 130, 148, 164, 178, 190, 198, 203, 205] (j : ℚ)| ≤ 1))

/-- Primes below `n` by trial division. -/
def primesBelow (n : Nat) : List Nat :=
  (List.range' 2 (n - 2)).filter (fun p => (List.range' 2 (Nat.sqrt p - 1)).all (fun d => p % d != 0))

/-- Notes 012, 023: `prod_{5 <= p < 3000} (1 + 4 / ((p-1)(p-2)^2)) = 1.1531` (tail below `1e-6`). -/
def euler012 : Float :=
  ((primesBelow 3000).filter (· ≥ 5)).foldl
    (fun a p => let q := p.toFloat; a * (1 + 4 / ((q - 1) * (q - 2) ^ 2))) 1
#guard Float.abs (euler012 - 1.153076) < 1e-4
-- Red witness: the energy-free constant `1.21` is not the product.
#guard !(Float.abs (euler012 - 1.21) < 1e-2)

/-- Note 025: `prod_{p >= 5} (1 + 1/(p (p-2))) = 3 / (4 C_2)` with `C_2 = prod_{p >= 3} (1 - 1/(p-1)^2)`. -/
def twinC2 : Float :=
  ((primesBelow 3000).filter (· ≥ 3)).foldl (fun a p => a * (1 - 1 / ((p.toFloat - 1) ^ 2))) 1
def prod025 : Float :=
  ((primesBelow 3000).filter (· ≥ 5)).foldl
    (fun a p => a * (1 + 1 / (p.toFloat * (p.toFloat - 2)))) 1
#guard Float.abs (prod025 * 4 * twinC2 / 3 - 1) < 5e-4
#guard Float.abs (twinC2 - 0.6601618158) < 2e-3

/-- Note 023: `2 int_0^1 -log(1-t) / (t (1 - t/2)) dt = pi^2 / 2` by midpoint rule (singularity at 1
costs `O(log N / N)`). -/
def integral023 (N : Nat) : Float :=
  2 * (List.range N).foldl
    (fun a i => let t := (i.toFloat + 0.5) / N.toFloat
                a + (-Float.log (1 - t)) / (t * (1 - t / 2)) / N.toFloat) 0
#guard Float.abs (integral023 200000 - 9.869604401089358 / 2) < 1e-3
-- Note 029: the parity floor `(2 log (3/2) / log 2)^2 = 1.3687 > 1.30 > 1.1531` (units of (log 2)^2).
#guard Float.abs ((2 * Float.log 1.5 / Float.log 2) ^ 2 - 1.3687) < 1e-3

/-! ### Batch 6: note 035 (local factor on the drought side) -/

/-- Note 035: among the `p - 2` admissible residues `n != 0, 2 (mod p)`, the chance of
`p | n - 1` is `1 / (p - 2)`. Relative to the uniform `1/p` the likelihood ratios are
`p / (p - 2)` and `p (p - 3) / ((p - 1) (p - 2))`. Their mean over `h mod p` is one. -/
theorem likelihood_ratio_mean_one (p : ℝ) (hp : 3 < p) :
    (1 / p) * (p / (p - 2)) + ((p - 1) / p) * (p * (p - 3) / ((p - 1) * (p - 2))) = 1 := by
  have h0 : p ≠ 0 := by linarith
  have h1 : p - 1 ≠ 0 := by linarith
  have h2 : p - 2 ≠ 0 := by linarith
  field_simp
  ring

/-- Note 035: the second moment of `R_w` at one prime is `1 + 4 / ((p-1)(p-2)^2)`, the factor of `C_w`. -/
theorem likelihood_ratio_second_moment (p : ℝ) (hp : 3 < p) :
    (1 / p) * (p / (p - 2)) ^ 2 + ((p - 1) / p) * (p * (p - 3) / ((p - 1) * (p - 2))) ^ 2
      = 1 + 4 / ((p - 1) * (p - 2) ^ 2) := by
  have h0 : p ≠ 0 := by linarith
  have h1 : p - 1 ≠ 0 := by linarith
  have h2 : p - 2 ≠ 0 := by linarith
  field_simp
  ring

/-- Note 035 small witness: `C_5 = 10/9`, `H_5 = 5/3`. -/
theorem C5_H5 : (1 + 4 / ((5 - 1) * (5 - 2) ^ 2) : ℚ) = 10 / 9 ∧ (5 : ℚ) / (5 - 2) = 5 / 3 := by
  constructor <;> norm_num

/-- Note 035: at `w = 5`, `H_5 P >= c C_5 - s` with `s^2 <= C_5 B`, `B <= 1.30 (log 2)^2` and
`c = 2 log (3/2)` gives `P >= 0.029` (the note's `0.0407` needs sharper `log (3/2)` than the
`0.397` proved above; the Float guard below shows `0.0408`). -/
theorem local_gain_w5 {P s : ℝ} (hs : 0 ≤ s) (hs2 : s ^ 2 ≤ (10 / 9) * (1.30 * (Real.log 2) ^ 2))
    (hP : (5 / 3) * P ≥ 2 * Real.log (3 / 2) * (10 / 9) - s) : 0.029 ≤ P := by
  have hl3 := log_three_halves_ge
  have hl2 := Real.log_two_lt_d9
  have hl2p : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have h2sq : (Real.log 2) ^ 2 ≤ 0.6931471808 ^ 2 := by nlinarith
  have hsq : s ^ 2 < 0.83307 ^ 2 := by nlinarith
  have hs83 : s < 0.83307 := by nlinarith
  linarith

#guard Float.abs ((2 * Float.log 1.5 * (10 / 9) - Float.sqrt (10 / 9 * 1.3) * Float.log 2) * (3 / 5) - 0.0408) < 1e-4
-- Floor with the local factor: `1.3687 * C_infinity = 1.5782` in units of `(log 2)^2`.
#guard Float.abs ((2 * Float.log 1.5 / Float.log 2) ^ 2 * euler012 - 1.5782) < 2e-3
-- Red witness: without the local factor the floor is `1.3687`, not `1.5782`.
#guard !(Float.abs ((2 * Float.log 1.5 / Float.log 2) ^ 2 - 1.5782) < 2e-3)

/-! ### Batch 7: notes 037 and 040 (exact local averages, the log 2 cancellation) -/

/-- Note 040: `R_w (h) = prod_{p in {5,7,11}} (p/(p-2) if p | h else p (p-3)/((p-1)(p-2)))`. -/
def Rw3 (h : ℕ) : ℚ :=
  [5, 7, 11].foldl
    (fun a (p : ℕ) =>
      a * (if h % p = 0 then (p : ℚ) / (p - 2) else (p : ℚ) * (p - 3) / ((p - 1) * (p - 2)))) 1

-- Mean one and second moment over `h mod 385` (note 040: `62678/54675`).
#guard ((List.range 385).map Rw3).foldl (· + ·) 0 / 385 = 1
#guard ((List.range 385).map (fun h => Rw3 h ^ 2)).foldl (· + ·) 0 / 385 = 62678 / 54675
#guard (1 + 4 / ((5 - 1) * (5 - 2) ^ 2) : ℚ) * (1 + 4 / ((7 - 1) * (7 - 2) ^ 2)) *
    (1 + 4 / ((11 - 1) * (11 - 2) ^ 2)) = 62678 / 54675
-- Red witness: dropping the factor at `p = 11` gives a different second moment.
#guard !(((List.range 385).map (fun h => Rw3 h ^ 2)).foldl (· + ·) 0 / 385 = 10 / 9 * (77 / 75))
-- The maximum of `R_w` is `H_5 H_7 H_11 = prod p/(p-2)` (at `385 | h`, i.e. `h = 0`).
#guard ((List.range 385).map Rw3).foldl max 0 = (5 / 3) * (7 / 5) * (11 / 9)

/-- Note 037: `int_{1/3}^{1/2} ds / (s (1 - s)) = log 2`, the constant behind the cancellation
`int_I dy int_{y^{1/3}}^{sqrt y} du / (u log u log (y/u)) = log 2 int_I dy / log y`
(substitute `u = y^s`). Midpoint rule. -/
def integral037 (N : Nat) : Float :=
  (List.range N).foldl
    (fun a i =>
      let s := 1 / 3 + (1 / 6) * (i.toFloat + 0.5) / N.toFloat
      a + (1 / (s * (1 - s))) * (1 / 6) / N.toFloat) 0
#guard Float.abs (integral037 100000 - Float.log 2) < 1e-6
-- Control: the value separates `log 2` from `log 3` (the value for the range [1/4, 1/2]).
#guard !(Float.abs (integral037 100000 - Float.log 3) < 1e-3)

/-! ### Batch 8: note 046 (Boolean majority checks, exact in `Rat`) -/

/-- Note 046: `sum_{A subset S} fhat(A)^2` for `f = Maj_m` and `|S| = k`, i.e. `E[(E[f | y_S])^2]`,
computed exactly: condition on the number `j` of `+1` among the `k` coordinates of `S`. -/
def majWeight (m k : Nat) : ℚ :=
  (List.range (k + 1)).foldl
    (fun (acc : ℚ) (j : Nat) =>
      let r := m - k
      let pp : ℚ := ((List.range (r + 1)).filter
          (fun i : Nat => (2 * (i : Int) - (r : Int)) + (2 * (j : Int) - (k : Int)) > 0)).foldl
        (fun t i => t + (Nat.choose r i : ℚ)) 0 / 2 ^ r
      acc + (Nat.choose k j : ℚ) / 2 ^ k * (2 * pp - 1) ^ 2) 0

-- Level one: `m (C(m-1, (m-1)/2) / 2^(m-1))^2 -> 2/pi = 0.63662` (m = 101 gives 0.6398).
#guard (0.639 : ℚ) < 101 * ((Nat.choose 100 50 : ℚ) / 2 ^ 100) ^ 2 ∧
  101 * ((Nat.choose 100 50 : ℚ) / 2 ^ 100) ^ 2 < 0.6402
-- Subset weight `-> (2/pi) arcsin (k/m)` (m = 101; values 0.06313, 0.32970, 0.53279 asymptotically).
#guard (0.0633 : ℚ) < majWeight 101 10 ∧ majWeight 101 10 < 0.0636
#guard (0.330 : ℚ) < majWeight 101 50 ∧ majWeight 101 50 < 0.3315
#guard (0.534 : ℚ) < majWeight 101 75 ∧ majWeight 101 75 < 0.5355
-- Boundaries: weight `1` when `S` is everything, `0` for the empty set (`E f = 0` for odd `m`).
#guard majWeight 101 101 = 1
#guard majWeight 101 0 = 0
-- Red witness: the arcsin law is not linear in `k/m` (`2/pi * 50/101 = 0.3151`).
#guard !((0.330 : ℚ) < 0.3151)

/-! ### Batch 9: notes 048, 049, 051 (level-theta constant and the clipped test) -/

/-- Note 049: the lower-sieve constant at level `theta` (units `U`), `c(theta) = 2 log (3 theta - 1) / theta`. -/
def cLevel (θ : Float) : Float := 2 * Float.log (3 * θ - 1) / θ

#guard Float.abs (cLevel (5 / 6) - 12 / 5 * Float.log 1.5) < 1e-12
#guard Float.abs (cLevel (5 / 6) - 0.97312) < 1e-5
#guard Float.abs (cLevel 1 - 2 * Float.log 2) < 1e-12
-- Table of 049 (units (log 2)^2 and margins).
#guard Float.abs ((cLevel (5 / 6) / Float.log 2) ^ 2 - 1.9710) < 5e-4
#guard Float.abs ((cLevel (5 / 6) / Float.log 2) ^ 2 * euler012 - 2.2727) < 1e-3
#guard Float.abs (cLevel (5 / 6) - Float.sqrt 1.30 * Float.log 2 - 0.1828) < 5e-4
-- Threshold `c(theta) = log 2`: bisection gives `0.7684`; at full level `theta = (1 + sqrt 2) / 3 = 0.8047` for `2 log (3 theta - 1) = log 2`.
def thresholdθ : Float := Id.run do
  let mut lo := 0.5
  let mut hi := 1.0
  for _ in [0:60] do
    let mid := (lo + hi) / 2
    if cLevel mid < Float.log 2 then lo := mid else hi := mid
  return hi
#guard Float.abs (thresholdθ - 0.7684) < 5e-4
#guard Float.abs ((1 + Float.sqrt 2) / 3 - 0.8047) < 5e-4
-- Red witness: the old constant `2 log (3/2)` is smaller by the factor `6/5`.
#guard Float.abs (cLevel (5 / 6) / (2 * Float.log 1.5) - 6 / 5) < 1e-12

/-- Note 051: `R = R_5 R_7` on `h mod 35`; `F = min (R, t) / t` with `t = 7/5`. -/
def R57 (h : ℕ) : ℚ :=
  [5, 7].foldl
    (fun a (p : ℕ) =>
      a * (if h % p = 0 then (p : ℚ) / (p - 2) else (p : ℚ) * (p - 3) / ((p - 1) * (p - 2)))) 1
def F57 (h : ℕ) : ℚ := min (R57 h) (7 / 5) / (7 / 5)

#guard ((List.range 35).map R57).foldl (· + ·) 0 / 35 = 1
#guard ((List.range 35).map (fun h => R57 h * F57 h)).foldl (· + ·) 0 / 35 = 20 / 27
#guard ((List.range 35).map (fun h => F57 h ^ 2)).foldl (· + ·) 0 / 35 = 464 / 945
-- The four values of `F`: `(5/9, 5/6, 1, 1)`.
#guard ((List.range 35).map F57).eraseDups.mergeSort (· ≤ ·) = [5 / 9, 5 / 6, 1]
-- Boxed 048 value `c E[RF] - sqrt (B E F^2)` at `c = 2 log (3/2)`: `0.0469`.
#guard Float.abs (2 * Float.log 1.5 * (20 / 27) - Float.sqrt (1.30 * 464 / 945) * Float.log 2 - 0.04691) < 5e-4
-- Red witness: `F = 1` (no clip) gives `c - sqrt B = 0.0206`, smaller than the clipped `0.0469`.
#guard Float.abs (2 * Float.log 1.5 - Float.sqrt 1.30 * Float.log 2 - 0.0206) < 5e-4

/-! ### Batch 10: notes 058 and door 002 (the sech^2 robustness bound) -/

def artanhF (x : Float) : Float := 0.5 * Float.log ((1 + x) / (1 - x))
def sech2 (x : Float) : Float := 1 / (Float.cosh x) ^ 2
/-- Door note 002, sharp form: robust fraction at most `sech^2 (2 t artanh (sqrt (d / J)))`. -/
def doorBound (J d t : Nat) : Float :=
  sech2 (2 * t.toFloat * artanhF (Float.sqrt (d.toFloat / J.toFloat)))

-- `cosh (2 artanh (sqrt u)) = (1 + u) / (1 - u)` (note 058).
#guard [0.01, 0.1, 0.3, 0.6].all (fun u : Float =>
  Float.abs (Float.cosh (2 * artanhF (Float.sqrt u)) - (1 + u) / (1 - u)) < 1e-9)
-- The stated weaker form `sech^2 (2 t sqrt u)` is larger, as `artanh x >= x`.
#guard [0.01, 0.1, 0.3, 0.6].all (fun u : Float => artanhF (Float.sqrt u) ≥ Float.sqrt u)
-- The 002 column of the table of note 058 (J = 401).
#guard [(1, 5, 0.787), (2, 3, 0.840), (4, 3, 0.711), (6, 2, 0.792), (8, 2, 0.735)].all
  (fun (x : Nat × Nat × Float) => Float.abs (doorBound 401 x.1 x.2.1 - x.2.2) < 1e-3)
-- Red witness: the values `0.618, 0.553, ...` of the symmetric switch are below the bound, never above.
#guard [(1, 5, 0.618), (2, 3, 0.553), (4, 3, 0.354), (6, 2, 0.448), (8, 2, 0.353)].all
  (fun (x : Nat × Nat × Float) => x.2.2 ≤ doorBound 401 x.1 x.2.1)
-- And a wrong constant (`t` for `2 t`) would give a larger bound, not the table's.
#guard !(Float.abs (sech2 (5 * artanhF (Float.sqrt (1 / 401))) - 0.787) < 1e-3)

/-! ### Batch 11: note 062 (elliptic scaling limits) and note 061 (the 1/theta factor) -/

/-- Complete elliptic integral `K(m)` (parameter convention) by the AGM: `pi / (2 agm (1, sqrt (1 - m)))`. -/
def agmF (a b : Float) : Float := Id.run do
  let mut x := a
  let mut y := b
  for _ in [0:40] do
    let nx := (x + y) / 2
    let ny := Float.sqrt (x * y)
    x := nx
    y := ny
  return x
def Kell (m : Float) : Float := 3.141592653589793 / (2 * agmF 1 (Float.sqrt (1 - m)))

/-- Incomplete integrals `F(phi, m)` and `E(phi, m)` by the midpoint rule (`N` nodes). -/
def Finc (phi m : Float) (N : Nat) : Float :=
  (List.range N).foldl
    (fun a i => let t := phi * (i.toFloat + 0.5) / N.toFloat
                a + 1 / Float.sqrt (1 - m * (Float.sin t) ^ 2) * phi / N.toFloat) 0
def Einc (phi m : Float) (N : Nat) : Float :=
  (List.range N).foldl
    (fun a i => let t := phi * (i.toFloat + 0.5) / N.toFloat
                a + Float.sqrt (1 - m * (Float.sin t) ^ 2) * phi / N.toFloat) 0

-- Two-sided limit: `K(1/2)/sqrt 2 = Gamma(1/4)^2 / (4 sqrt (2 pi)) = 1.311029`.
#guard Float.abs (Kell 0.5 / Float.sqrt 2 - 1.311028777146060) < 1e-9
#guard Float.abs (3.625609908221908 ^ 2 / (4 * Float.sqrt (2 * 3.141592653589793)) - 1.311028777146060) < 1e-9
-- One-sided limit: `c_one = sqrt m* K(m*) = 1.137483087` with `m* = 0.407200496339995`.
#guard Float.abs (Float.sqrt 0.407200496339995 * Kell 0.407200496339995 - 1.137483087253651) < 1e-9
-- `beta* = 2 - 1/m*`.
#guard Float.abs (2 - 1 / 0.407200496339995 - (-0.455792684410294)) < 1e-9
-- The defining equation `E(phi0, 1-m) - (1 - E(m)/K(m)) F(phi0, 1-m) = pi / (4 K(m))`.
def eqResidual (m : Float) : Float :=
  let phi0 := Float.asin (Float.sqrt ((1 - 2 * m) / (1 - m)))
  let Km := Kell m
  let Em := Einc (3.141592653589793 / 2) m 200000
  Einc phi0 (1 - m) 200000 - (1 - Em / Km) * Finc phi0 (1 - m) 200000 - 3.141592653589793 / (4 * Km)
#guard Float.abs (eqResidual 0.407200496339995) < 1e-6
-- Red witness: the equation is not satisfied at `m = 0.45`.
#guard !(Float.abs (eqResidual 0.45) < 1e-3)
-- Band-width gains quoted in 062: `(c_two / c_one)^2 = 1.3284`, `(sqrt (3 pi^2 / 16) / c_one)^2 = 1.4302`.
#guard Float.abs ((1.311028777146060 / 1.137483087253651) ^ 2 - 1.3284) < 1e-3
#guard Float.abs ((Float.sqrt (3 * 3.141592653589793 ^ 2 / 16) / 1.137483087253651) ^ 2 - 1.4302) < 1e-3
-- The old two-sided guess `pi (sqrt 2 - 1) = 1.3013` is not the limit.
#guard !(Float.abs (3.141592653589793 * (Float.sqrt 2 - 1) - 1.311028777146060) < 1e-3)

/-! ### Batch 12: note 072 (the margin multiplier `E_a`) -/

/-- Note 072: `E_a(z) = (sin (a z) / (a z))^2 (1 + b z^2)`, `b = (a / sin a)^2 - 1`, fixes the value
at `z = 1`: `E_a(1) = 1`. (`E_a(0) = 1` is the limit `sin t / t -> 1`.) -/
theorem margin_multiplier_at_one (a : ℝ) (ha : a ≠ 0) (hs : Real.sin a ≠ 0) :
    (Real.sin (a * 1) / (a * 1)) ^ 2 * (1 + ((a / Real.sin a) ^ 2 - 1) * 1 ^ 2) = 1 := by
  simp only [mul_one, one_pow]
  field_simp
  ring

/-- Note 072: on `x >= pi^2 / a^2` the multiplier is at most `pi^-2 + b / a^2`, which is below `1`
for small `a` (limit `1/pi^2 + 1/3 = 0.4346`). Float values at three `a`. -/
def tailBound (a : Float) : Float :=
  let pi := 3.141592653589793
  let b := (a / Float.sin a) ^ 2 - 1
  1 / pi ^ 2 + b / a ^ 2
#guard [0.05, 0.1, 0.5].all (fun a : Float => tailBound a < 1)
#guard Float.abs (tailBound 0.001 - (1 / 3.141592653589793 ^ 2 + 1 / 3)) < 1e-4
-- Red witness: at `a = 1.5` (not small) the tail bound is already above the limit and grows; at `a = 2` it exceeds `1`.
#guard !(tailBound 2.0 < 1)

/-! ### Batch 13: notes 075 (erasure tail) and 073 (Mertens constant of `H_y`) -/

/-- Note 075: `Pr(|S| > 2 r)` for `S` the sum of `m` fair signs, exactly. -/
def erasureTail (m r : Nat) : ℚ :=
  ((List.range (m + 1)).filter (fun k : Nat => (2 * (k : Int) - (m : Int)).natAbs > 2 * r)).foldl
    (fun (a : ℚ) (k : Nat) => a + (Nat.choose m k : ℚ)) 0 / 2 ^ m

#guard erasureTail 9 2 = 23 / 128
#guard erasureTail 13 3 = 189 / 2048
-- Red witness (note 075): cutting the pairing to `a = min (l, r - 1)` gives `65/128`, not `23/128`.
#guard erasureTail 9 1 = 65 / 128
#guard !(erasureTail 9 1 = erasureTail 9 2)
-- The tail is monotone in `r` and vanishes once `2 r >= m`.
#guard (List.range 8).all (fun r => erasureTail 13 (r + 1) ≤ erasureTail 13 r)
#guard erasureTail 13 7 = 0

/-- Note 073: `H_y = prod_{5 <= p <= y} p/(p-2) ~ e^{2 gamma} (log y)^2 / (12 C_2)`; ratio `1.0025` at `y = 10^4`. -/
def Hy (y : Nat) : Float :=
  ((primesBelow (y + 1)).filter (· ≥ 5)).foldl (fun a p => a * (p.toFloat / (p.toFloat - 2))) 1
#guard Float.abs (Hy 10000 /
    (Float.exp (2 * 0.5772156649015329) * (Float.log 10000) ^ 2 / (12 * 0.6601618158468696)) - 1.0025) < 1e-3
#guard Float.abs (Hy 1000 /
    (Float.exp (2 * 0.5772156649015329) * (Float.log 1000) ^ 2 / (12 * 0.6601618158468696)) - 1.0077) < 1e-3

/-! ### Batch 14: note 078 (margin of `E_a` at `sqrt 2`) -/

/-- `E_a (sqrt x)`, note 072's multiplier. -/
def Ea (a x : Float) : Float :=
  let b := (a / Float.sin a) ^ 2 - 1
  (Float.sin (a * Float.sqrt x) / (a * Float.sqrt x)) ^ 2 * (1 + b * x)

-- Both interpolated values are fixed: `E_a(0) = 1` (limit) and `E_a(1) = 1`.
#guard [0.05, 0.1, 0.5].all (fun a : Float => Float.abs (Ea a 1 - 1) < 1e-12)
-- The margin `1 - E_a(sqrt 2) = (2/15) a^4 + O(a^6)` of note 078.
#guard [0.05, 0.1].all (fun a : Float =>
  Float.abs ((1 - Ea a 2) / (2 / 15 * a ^ 4) - 1) < 0.01)
-- Red witness: the margin is positive and not of order `a^2`.
#guard [0.05, 0.1].all (fun a : Float => 0 < 1 - Ea a 2 ∧ 1 - Ea a 2 < a ^ 3)

/-! ### Batch 15: note 083 (arithmetic of the discrete-constant table) -/

-- Gains: one-sided `1.13748309 - 1.1369060 = 5.771e-4` (0.0507 percent), two-sided `2.893e-4` (0.0221 percent).
#guard (1.13748309 : ℚ) - 1.1369060 = 0.00057709
#guard (1.31102878 : ℚ) - 1.3107395 = 0.00028928
#guard (0.0507 : ℚ) < (1.13748309 - 1.1369060) / 1.13748309 * 100 ∧
  (1.13748309 - 1.1369060) / 1.13748309 * 100 < 0.0508
#guard (0.0220 : ℚ) < (1.31102878 - 1.3107395) / 1.31102878 * 100 ∧
  (1.31102878 - 1.3107395) / 1.31102878 * 100 < 0.0222
-- Ordering: discrete limit < rigorous witness < elliptic limit, for both switches.
#guard (1.1369060 : ℚ) < 1.137200 ∧ (1.137200 : ℚ) < 1.13748309
#guard (1.3107395 : ℚ) < 1.310900 ∧ (1.310900 : ℚ) < 1.31102878
-- The finite-m table values `1.13675, 1.13678, 1.13699` and `1.31076, 1.31056, 1.31064` stay below the elliptic limits.
#guard [1.13675, 1.13678, 1.13699].all (fun x : ℚ => x < 1.13748309)
#guard [1.31076, 1.31056, 1.31064].all (fun x : ℚ => x < 1.31102878)
-- Red witness: the one-sided discrete limit is not the two-sided one.
#guard !((1.1369060 : ℚ) = 1.3107395)

end ConferenceNotes.Conf2Round04.Island2
