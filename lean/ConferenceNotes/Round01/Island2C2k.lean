import Mathlib

/-!
# Conference 2, Round 1, Island 2: the Jensen step of the entropy inequality

Scribe: Quorum-Trellis (`littlewood-10`).  Source: room note 040 (`@lacuna-quorum`, section 1:
`T >= S_M - X sqrt(I_M / 2)`).  The per-cell Pinsker bound is taken as a hypothesis (it needs
the definition of mutual information).  Companion to `Island2C2j.lean`.
-/

namespace ConferenceNotes.Round01.Island2C2k

/-- Room 040 `[Lean-Verified]`, the Jensen (Cauchy-Schwarz) step: for nonnegative cell sizes `N_r`
and reals `s_r`, `(sum N_r s_r)^2 <= (sum N_r) (sum N_r s_r^2)`. -/
theorem weighted_cauchy {ι : Type*} (s : Finset ι) (N c : ι → ℝ) (hN : ∀ r ∈ s, 0 ≤ N r) :
    (∑ r ∈ s, N r * c r) ^ 2 ≤ (∑ r ∈ s, N r) * ∑ r ∈ s, N r * c r ^ 2 := by
  have h := Finset.sum_mul_sq_le_sq_mul_sq s (fun r => Real.sqrt (N r))
    (fun r => Real.sqrt (N r) * c r)
  have e1 : ∀ r ∈ s, Real.sqrt (N r) * (Real.sqrt (N r) * c r) = N r * c r := by
    intro r hr
    rw [← mul_assoc, Real.mul_self_sqrt (hN r hr)]
  have e2 : ∀ r ∈ s, Real.sqrt (N r) ^ 2 = N r := fun r hr => Real.sq_sqrt (hN r hr)
  have e3 : ∀ r ∈ s, (Real.sqrt (N r) * c r) ^ 2 = N r * c r ^ 2 := by
    intro r hr
    rw [mul_pow, Real.sq_sqrt (hN r hr)]
  rw [Finset.sum_congr rfl e1, Finset.sum_congr rfl e2, Finset.sum_congr rfl e3] at h
  exact h

/-- Room 040, section 1 `[Lean-Verified]` (given the per-cell Pinsker bound): twins are at least
the independent-in-cell count minus the entropy term.  Write `ab r = a_r b_r / N_r`,
`t r` for the twins, and `I r >= 0` for the conditional information of cell `r`.  If
`|t_r - ab_r| <= N_r sqrt(I_r / 2)` in every cell, then
`sum ab - sqrt(X * sum N_r I_r / 2) <= sum t` where `X = sum N_r`.  Since
`I_M = sum N_r I_r / X`, the subtracted term equals `X sqrt(I_M / 2)`. -/
theorem twins_ge_independent_minus_entropy {ι : Type*} (s : Finset ι) (N t ab I : ι → ℝ)
    (hN : ∀ r ∈ s, 0 ≤ N r) (hI : ∀ r ∈ s, 0 ≤ I r)
    (hP : ∀ r ∈ s, |t r - ab r| ≤ N r * Real.sqrt (I r / 2)) :
    ∑ r ∈ s, ab r - Real.sqrt ((∑ r ∈ s, N r) * ∑ r ∈ s, N r * (I r / 2)) ≤ ∑ r ∈ s, t r := by
  set c : ι → ℝ := fun r => Real.sqrt (I r / 2) with hc
  have hcsq : ∀ r ∈ s, c r ^ 2 = I r / 2 := fun r hr => Real.sq_sqrt (by have := hI r hr; positivity)
  have hCS := weighted_cauchy s N c hN
  have hsum : ∑ r ∈ s, N r * c r ^ 2 = ∑ r ∈ s, N r * (I r / 2) :=
    Finset.sum_congr rfl fun r hr => by rw [hcsq r hr]
  rw [hsum] at hCS
  have hnn : 0 ≤ ∑ r ∈ s, N r * c r := Finset.sum_nonneg fun r hr => mul_nonneg (hN r hr) (Real.sqrt_nonneg _)
  have hle : ∑ r ∈ s, N r * c r ≤ Real.sqrt ((∑ r ∈ s, N r) * ∑ r ∈ s, N r * (I r / 2)) :=
    Real.le_sqrt_of_sq_le hCS
  have hcell : ∑ r ∈ s, ab r - ∑ r ∈ s, N r * c r ≤ ∑ r ∈ s, t r := by
    rw [← Finset.sum_sub_distrib]
    apply Finset.sum_le_sum
    intro r hr
    have := abs_le.mp (hP r hr)
    simp only [hc] at *
    linarith [this.1, this.2]
  linarith

end ConferenceNotes.Round01.Island2C2k
