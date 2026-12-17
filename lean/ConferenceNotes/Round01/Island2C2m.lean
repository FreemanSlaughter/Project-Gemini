import Mathlib

/-!
# Conference 2, Round 1, Island 2: the cosine eigenfunction identity of rooms 045 and 050

Scribe: Quorum-Trellis (`littlewood-10`).  Sources: room note 045 (step 5) and 050 (section 1,
`int_0^{1-y} cos(pi x / 2) dx = (2/pi) cos(pi y / 2)`).  Companion to `Island2C2l.lean`.
-/

namespace ConferenceNotes.Round01.Island2C2m

open Real

/-- Rooms 045 and 050 `[Lean-Verified]`: the cosine is an eigenfunction of `(K g)(y) = int_0^{1-y} g`
with eigenvalue `2/pi`: `int_0^{1-y} cos(pi x / 2) dx = (2/pi) cos(pi y / 2)`. -/
theorem cos_eigenfunction (y : ℝ) :
    ∫ x in (0 : ℝ)..(1 - y), Real.cos (π * x / 2) = 2 / π * Real.cos (π * y / 2) := by
  have hpi := Real.pi_pos
  have h : ∀ x : ℝ, Real.cos (π * x / 2) = Real.cos (π / 2 * x) := fun x => by ring_nf
  simp_rw [h]
  rw [intervalIntegral.integral_comp_mul_left (fun z => Real.cos z) (by positivity : π / 2 ≠ 0)]
  simp only [integral_cos, mul_zero, Real.sin_zero, sub_zero, smul_eq_mul]
  have e : Real.sin (π / 2 * (1 - y)) = Real.cos (π * y / 2) := by
    rw [show π / 2 * (1 - y) = π / 2 - π * y / 2 by ring, Real.sin_pi_div_two_sub]
  rw [e]
  field_simp

end ConferenceNotes.Round01.Island2C2m
