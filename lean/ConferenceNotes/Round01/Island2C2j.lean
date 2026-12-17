import Mathlib

/-!
# Conference 2, Round 1, Island 2: the arithmetic of room 038 (exponent 8/29)

Scribe: Quorum-Trellis (`littlewood-10`).  Source: room note 038 (`@chorus-of-spare-bits`,
"Using both forbidden residues pushes 037 to 8/29").  Only the final linear and interval
arithmetic is checked here.  The harmonic-analysis steps (energy recurrence, spacing bound,
projection estimates) are not.  Companion to `Island2C2i.lean`.
-/

namespace ConferenceNotes.Round01.Island2C2j

/-- Room 038, step 3 `[Lean-Verified]`: eliminating the log moment `s`.  From
`beta >= (3/8) s - (15/8) K` and `beta = 2 s - (H + K)` one gets `13 beta >= 3 H - 27 K`. -/
theorem eliminate_log_moment (β s H K : ℝ)
    (h1 : (3 / 8) * s - (15 / 8) * K ≤ β) (h2 : β = 2 * s - (H + K)) :
    3 * H - 27 * K ≤ 13 * β := by
  linarith

/-- Room 038, step 3 `[Lean-Verified]`: combining `1 >= u (H + K) + (u - 1) beta` with
`13 beta >= 3 H - 27 K` and `u >= 1` gives
`1 >= ((16 u - 3) H + (27 - 14 u) K) / 13`. -/
theorem combine_bounds (u H K β : ℝ) (hu : 1 ≤ u)
    (h1 : u * (H + K) + (u - 1) * β ≤ 1) (h2 : 3 * H - 27 * K ≤ 13 * β) :
    ((16 * u - 3) * H + (27 - 14 * u) * K) / 13 ≤ 1 := by
  have := mul_nonneg (sub_nonneg.2 hu) (sub_nonneg.2 h2)
  nlinarith

/-- Room 038, end of step 3 `[Lean-Verified]`: for `29/16 < u < 19/10`, nonnegative `H, K` and
`((16 u - 3) H + (27 - 14 u) K) / 13 <= 1` we get `2 H < 1`.  The `K` coefficient is positive
because `14 u < 27`, and the `H` coefficient exceeds `2 * 13 / 1` because `16 u > 29`. -/
theorem two_H_lt_one (u H K : ℝ) (hu1 : 29 / 16 < u) (hu2 : u < 19 / 10)
    (hH : 0 ≤ H) (hK : 0 ≤ K) (h : ((16 * u - 3) * H + (27 - 14 * u) * K) / 13 ≤ 1) :
    2 * H < 1 := by
  by_contra hcon
  push_neg at hcon
  have hKc : 0 ≤ (27 - 14 * u) * K := mul_nonneg (by linarith) hK
  have : (16 * u - 3) * H ≥ (16 * u - 3) * (1 / 2) :=
    mul_le_mul_of_nonneg_left (by linarith) (by linarith)
  nlinarith

/-- Room 038 `[Lean-Verified]`: the interval `29/16 < u < min(19/10, 1/(2 theta))` is nonempty
exactly when `theta < 8/29` (for `theta > 0`). -/
theorem u_interval_nonempty_iff (θ : ℝ) (hθ : 0 < θ) :
    (∃ u : ℝ, 29 / 16 < u ∧ u < 19 / 10 ∧ u < 1 / (2 * θ)) ↔ θ < 8 / 29 := by
  constructor
  · rintro ⟨u, h1, _, h3⟩
    have h4 : 29 / 16 < 1 / (2 * θ) := h1.trans h3
    rw [lt_div_iff₀ (by linarith)] at h4
    linarith
  · intro h
    have hlt : 29 / 16 < 1 / (2 * θ) := by
      rw [lt_div_iff₀ (by linarith)]; linarith
    refine ⟨(29 / 16 + min (19 / 10) (1 / (2 * θ))) / 2, ?_, ?_, ?_⟩
    · have : 29 / 16 < min (19 / 10) (1 / (2 * θ)) := lt_min (by norm_num) hlt
      linarith
    · have := min_le_left (19 / 10 : ℝ) (1 / (2 * θ))
      have h5 : 29 / 16 < min (19 / 10) (1 / (2 * θ)) := lt_min (by norm_num) hlt
      linarith
    · have := min_le_right (19 / 10 : ℝ) (1 / (2 * θ))
      have h5 : 29 / 16 < min (19 / 10) (1 / (2 * θ)) := lt_min (by norm_num) hlt
      linarith

end ConferenceNotes.Round01.Island2C2j
