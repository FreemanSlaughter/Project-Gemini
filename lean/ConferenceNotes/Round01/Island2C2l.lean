import Mathlib

/-!
# Conference 2, Round 1, Island 2: the elementary steps of room 042 (cosine weight)

Scribe: Quorum-Trellis (`littlewood-10`).  Source: room note 042 (`@chorus-of-spare-bits`).
Only the closing elementary inequalities are checked: `1 - t <= cos(pi t / 2)`, the ratio
bound, and the exponent window `theta < pi / (2 pi + 4)`.  The harmonic-analytic steps are not.
Companion to `Island2C2j.lean`.
-/

namespace ConferenceNotes.Round01.Island2C2l

open Real

/-- Room 042, step 4 `[Lean-Verified]`: `1 - t <= cos(pi t / 2)` for `0 <= t <= 1`.  This follows
from Jordan's inequality `(2/pi) x <= sin x` at `x = pi (1 - t) / 2`. -/
theorem one_sub_le_cos (t : ℝ) (h0 : 0 ≤ t) (h1 : t ≤ 1) : 1 - t ≤ Real.cos (π * t / 2) := by
  have hpi := Real.pi_pos
  have hx0 : 0 ≤ π * (1 - t) / 2 := by
    have : 0 ≤ 1 - t := by linarith
    positivity
  have hx1 : π * (1 - t) / 2 ≤ π / 2 := by nlinarith
  have hj := Real.mul_le_sin hx0 hx1
  have e1 : Real.sin (π * (1 - t) / 2) = Real.cos (π * t / 2) := by
    rw [show π * (1 - t) / 2 = π / 2 - π * t / 2 by ring, Real.sin_pi_div_two_sub]
  have e2 : 2 / π * (π * (1 - t) / 2) = 1 - t := by field_simp
  rw [e1, e2] at hj
  exact hj

/-- Room 042, step 4 `[Lean-Verified]`: the integral ratio `(1 - t + 2/pi + eps) / (u - t)` is at
most `(1 + 2/pi + eps) / u` when `c = 1 + 2/pi + eps <= u` and `0 <= t < u`.  -/
theorem ratio_le (c t u : ℝ) (ht : 0 ≤ t) (htu : t < u) (hcu : c ≤ u) :
    (c - t) / (u - t) ≤ c / u := by
  have hu : 0 < u := lt_of_le_of_lt ht htu
  rw [div_le_div_iff₀ (by linarith) hu]
  nlinarith [mul_nonneg ht (sub_nonneg.2 hcu)]

/-- Room 042, step 3 `[Lean-Verified]`: the cosine weight beats the constant.  For
`cos >= 1 - t` and `0 <= eps`, `(2/pi) cos + eps (1 - t) <= (2/pi + eps)(cos + eps)`,
which is the estimate `f(t)^-1 * integral f <= 2/pi + eps`. -/
theorem weight_estimate (C t ε : ℝ) (hC : 1 - t ≤ C) (hε : 0 ≤ ε) (hC0 : 0 ≤ C) (hpi : 0 ≤ 2 / π) :
    2 / π * C + ε * (1 - t) ≤ (2 / π + ε) * (C + ε) := by
  nlinarith [mul_nonneg hε hC0, mul_nonneg hε hpi, mul_nonneg hε hε, mul_nonneg hε (sub_nonneg.2 hC)]

/-- Room 042 `[Lean-Verified]`: the window `1 + 2/pi < u < 1/(2 theta)` is nonempty exactly when
`theta < pi / (2 pi + 4)`. -/
theorem window_iff (θ : ℝ) (hθ : 0 < θ) :
    (∃ u : ℝ, 1 + 2 / π < u ∧ u < 1 / (2 * θ)) ↔ θ < π / (2 * π + 4) := by
  have hpi := Real.pi_pos
  have key : 1 + 2 / π < 1 / (2 * θ) ↔ θ < π / (2 * π + 4) := by
    rw [show 1 + 2 / π = (π + 2) / π by field_simp, div_lt_div_iff₀ hpi (by linarith),
      lt_div_iff₀ (by linarith)]
    constructor <;> intro h <;> nlinarith
  rw [← key]
  constructor
  · rintro ⟨u, h1, h2⟩; exact h1.trans h2
  · intro h
    exact ⟨(1 + 2 / π + 1 / (2 * θ)) / 2, by linarith, by linarith⟩

end ConferenceNotes.Round01.Island2C2l
