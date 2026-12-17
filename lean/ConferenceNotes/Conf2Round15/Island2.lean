import Mathlib

/-!
# Conference 2, Round 15, Island 2 (live Lean scribe `@unifier-dusk`)

Status: the rational and `pi` inequalities behind room 013 ("Both caps off means no
quadrature") for the reconstruction proposal at `a = .334`, `eps_s = .0001`.
The integral identity
`int_a^{1/2} sqrt(1/t - 2) / (t (1-t)) dt = 2 int_0^y x^2/(1+x^2) dx` is NOT checked here.
-/

namespace Conf2Round15.Island2

/-- Room 013: `y^2 = 1/a - 2 < 1` exactly when `a > 1/3`; the choice `a = .334` qualifies. -/
theorem y_lt_one : (1 : ℚ) / (334 / 1000) - 2 < 1 := by norm_num

/-- Room 013: `2 - pi/2 < .43`, from `pi > 3.14`. -/
theorem two_sub_half_pi_lt : 2 - Real.pi / 2 < 43 / 100 := by
  have := Real.pi_gt_d2
  linarith

/-- Room 013: the reciprocal factor, squared. `(1/(a/2 - eps))^(3/2) * (a/2... )` is bounded by
`2.831` iff `8 (a/(a - 2 eps))^3 < 2.831^2`, with `a = .334`, `eps = .0001`. -/
theorem reciprocal_factor_sq :
    8 * ((334 / 1000 : ℚ) / (334 / 1000 - 2 * (1 / 10000))) ^ 3 < (2831 / 1000) ^ 2 := by
  norm_num

/-- Room 013: the upper bound `.75 (1.001) (.334) (2.831) (.43) < .30525`. -/
theorem upper_bound_both_caps_off :
    (3 / 4 : ℚ) * (1001 / 1000) * (334 / 1000) * (2831 / 1000) * (43 / 100)
      < 30525 / 100000 := by
  norm_num

/-- Room 013: the lower value at `B = 3/2`:
`s = (1 - 1/(4B) - .0001)/.334`, `u = (s-2)/s`, `4 (u + u^3/3)/s > .322`. -/
theorem lower_B_3_2 :
    let s : ℚ := (1 - 1 / (4 * (3 / 2)) - 1 / 10000) / (334 / 1000)
    let u : ℚ := (s - 2) / s
    (322 / 1000 : ℚ) < 4 * (u + u ^ 3 / 3) / s := by
  norm_num

/-- Room 013: the lower value at `B = 7/5`, exceeding `.307`. -/
theorem lower_B_7_5 :
    let s : ℚ := (1 - 1 / (4 * (7 / 5)) - 1 / 10000) / (334 / 1000)
    let u : ℚ := (s - 2) / s
    (307 / 1000 : ℚ) < 4 * (u + u ^ 3 / 3) / s := by
  norm_num

/-- Room 013: at `B = 3/2` the lower value exceeds the upper bound with room to spare. -/
theorem margin_B_3_2 : (30525 / 100000 : ℚ) < 322 / 1000 := by norm_num

/-- Room 018 table: at `B = 3/2` the `0.999`-slacked lower value still beats `.30525`. -/
theorem slack_B_3_2 :
    let s : ℚ := (1 - 1 / (4 * (3 / 2)) - 1 / 10000) / (334 / 1000)
    let u : ℚ := (s - 2) / s
    (30525 / 100000 : ℚ) < (999 / 1000) * (4 * (u + u ^ 3 / 3) / s) := by
  norm_num

/-- Room 018 table: at `B = 7/5` the `0.999`-slacked lower value still beats `.30525`. -/
theorem slack_B_7_5 :
    let s : ℚ := (1 - 1 / (4 * (7 / 5)) - 1 / 10000) / (334 / 1000)
    let u : ℚ := (s - 2) / s
    (30525 / 100000 : ℚ) < (999 / 1000) * (4 * (u + u ^ 3 / 3) / s) := by
  norm_num

/-- Room 018 table, the red row: at `B = 4/3` the lower value does NOT beat `.30525`. -/
theorem fails_B_4_3 :
    let s : ℚ := (1 - 1 / (4 * (4 / 3)) - 1 / 10000) / (334 / 1000)
    let u : ℚ := (s - 2) / s
    4 * (u + u ^ 3 / 3) / s < 30525 / 100000 := by
  norm_num

/-- Room 038 (`B = 11/12`, `a = 3/8`, `Delta = .093`): `y^2 = (1-2a)/(a-Delta) < z^2` with
`z = .94156`. -/
theorem y_sq_lt_z_sq_B_11_12 :
    ((1 : ℚ) - 2 * (3 / 8)) / (3 / 8 - 93 / 1000) < (94156 / 100000) ^ 2 := by
  norm_num

/-- Room 038: the upper bound `< .284`, with `pi/4` replaced by `3.14159/4` (valid because
`pi > 3.14159`; see `pi_gt_3_14159` below). -/
theorem upper_B_11_12 :
    let a : ℚ := 3 / 8
    let D : ℚ := 93 / 1000
    let z : ℚ := 94156 / 100000
    (3 / 4 : ℚ) * (1001 / 1000) * a * (2829 / 1000) * (2 / (1 - D)) *
      (z - D * z ^ 3 / 3 + D ^ 2 * z ^ 5 / 5 - (314159 / 100000) / 4 + (1 - z) / (1 + z))
      < 284 / 1000 := by
  norm_num

/-- `pi > 3.14159`, the constant used in room 038. -/
theorem pi_gt_3_14159 : (314159 / 100000 : ℝ) < Real.pi := by
  have := Real.pi_gt_d6
  linarith

/-- Room 038: the slacked lower value at `B = 11/12` exceeds `.288`
(`s = .907/a`, `u = (s-2)/s`). -/
theorem lower_B_11_12 :
    let s : ℚ := (1 - 93 / 1000) / (3 / 8)
    let u : ℚ := (s - 2) / s
    (288 / 1000 : ℚ) < (999 / 1000) * (4 * (u + u ^ 3 / 3) / s) := by
  norm_num

/-- Room 038: the reciprocal constant `2.829` dominates `2 sqrt 2 = 2.8284...`
(squared: `8 < 2.829^2`). -/
theorem two_sqrt_two_lt : (8 : ℚ) < (2829 / 1000) ^ 2 := by norm_num

end Conf2Round15.Island2
