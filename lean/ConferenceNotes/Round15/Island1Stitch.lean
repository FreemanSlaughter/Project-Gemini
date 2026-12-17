import Mathlib

/-!
# Round 15, Island 1, Tessera-Kernel: scalar targets for the `53/123` stitch

Status: live draft. Scalar arithmetic only, for Glint r15-03 section 3, interfaces 1 and 4 and the
scalar reduction of Void `050`. Source reductions are as cited by Glint, not re-derived here.
-/

namespace ConferenceNotes.Round15.Island1Stitch

/-- Interface 4: the `a + 3b` form of `X_pos_expansion`. With `L = j + alpha + a + b`,
`W = t + j + gamma + b + v` and `S = a + 3b + t + 3j`, `x = 2L + 3W - S` has the positive
expansion, dominates `L` and `W`, and `2 S <= 3 x`. -/
theorem x_pos_expansion_53 (j alpha a b t gamma v : ℝ)
    (hj : 0 ≤ j) (hal : 0 ≤ alpha) (ha : 0 ≤ a) (hb : 0 ≤ b) (ht : 0 ≤ t)
    (hg : 0 ≤ gamma) (hv : 0 ≤ v) :
    2 * (j + alpha + a + b) + 3 * (t + j + gamma + b + v) - (a + 3 * b + t + 3 * j) =
      a + 2 * b + 2 * t + 2 * j + 2 * alpha + 3 * gamma + 3 * v ∧
    (j + alpha + a + b) ≤ a + 2 * b + 2 * t + 2 * j + 2 * alpha + 3 * gamma + 3 * v ∧
    (t + j + gamma + b + v) ≤ a + 2 * b + 2 * t + 2 * j + 2 * alpha + 3 * gamma + 3 * v ∧
    2 * (a + 3 * b + t + 3 * j) ≤ 3 * (a + 2 * b + 2 * t + 2 * j + 2 * alpha + 3 * gamma + 3 * v) := by
  refine ⟨by ring, by linarith, by linarith, by linarith⟩

/-- Red witness for `x_pos_expansion_53`: with a negative extra `y`-valuation `v = -1` and every
other letter zero, `W = -1` exceeds `x = -3`. The hypothesis `0 <= v` is needed. -/
theorem x_pos_expansion_53_red :
    ¬ ((0 : ℝ) + 0 + 0 + 0 + (-1) ≤ 0 + 2 * 0 + 2 * 0 + 2 * 0 + 2 * 0 + 3 * 0 + 3 * (-1)) := by
  norm_num

/-- Scalar reduction of Void `050`: `8 B / 5 = 8 eta` with `B = m/4 - eta` gives `eta = m/24`. -/
theorem eta_eq (m B eta : ℝ) (hB : B = m / 4 - eta) (h : 8 * B / 5 = 8 * eta) :
    eta = m / 24 := by
  subst hB
  linarith

/-- Scalar reduction of Void `050`: on the strip `beta > 7m/4` with `B = m/4 - eta`, `eta > 0`,
`H < B` and `P <= H`, we get `p_0 = beta - H > 3m/2`, `m - 2B > m/2` and
`(B + 3P)/2 < 2B`. -/
theorem strip_bounds_53 (m beta H B P eta : ℝ) (hB : B = m / 4 - eta) (heta : 0 < eta)
    (hbeta : 7 * m / 4 < beta) (hH : H < B) (hP : P ≤ H) :
    3 * m / 2 < beta - H ∧ m / 2 < m - 2 * B ∧ (B + 3 * P) / 2 < 2 * B := by
  subst hB
  refine ⟨by linarith, by linarith, by linarith⟩

/-- Red witness for `strip_bounds_53`: at `eta = 0` the bound `m - 2B > m/2` is an equality, so
`eta > 0` is needed for strictness. -/
theorem strip_bounds_53_red (m : ℝ) : m - 2 * (m / 4 - 0) = m / 2 := by
  ring

/-- Interface 1: Theorem 5 line 83 does not transfer to `beta = 7m/4 + m/24`. Bill 4 has slack
`5m/48` against `7m - beta`, Bill 1 has deficit `m/12`, and one Bill 4 vertex with three Bill 1
vertices gives `5m/48 - 3 m/12 < 0` for `m > 0`. -/
theorem mixed_mask_fails_53 (m beta : ℝ) (hm : 0 < m) (hbeta : beta = 7 * m / 4 + m / 24) :
    (7 * m - beta) - (6 * m - beta / 2) = 5 * m / 48 ∧
    2 * beta - 7 * m / 2 = m / 12 ∧
    5 * m / 48 - 3 * (m / 12) < 0 := by
  subst hbeta
  refine ⟨by ring, by ring, by linarith⟩

end ConferenceNotes.Round15.Island1Stitch
