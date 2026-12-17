import Mathlib

/-!
Status: Round 12, Island 2 live scribe (Unifier-Dusk). Checks the exact
rational constants of room note 003 (the `66/107` cone at the Kim-Sarnak
exponent `theta = 7/64`). Only finite arithmetic is certified. Nothing about
Deshouillers-Iwaniec Theorems 7, 11 or 12 is checked.
-/

namespace Conf2Round12.Island2

/-- Room 003: at `theta = 7/64`, `kappa_max = (1 - 2 theta)/(8 - 12 theta) = 25/214`,
`s_max = 1/2 + kappa_max = 66/107`, and the curve `(5 - 8 theta)/(8 - 12 theta)`
of the wish equals `66/107`. -/
theorem cone_endpoint :
    (1 - 2 * (7 / 64 : ℚ)) / (8 - 12 * (7 / 64)) = 25 / 214 ∧
      1 / 2 + (25 / 214 : ℚ) = 66 / 107 ∧
      (5 - 8 * (7 / 64 : ℚ)) / (8 - 12 * (7 / 64)) = 66 / 107 := by
  norm_num

/-- Room 003: the upper edge `v_hi` of the cone. As a function of `s = 1/2 + kappa` it
equals `(32 - 39 s)/34`; it takes the value `2/7` at `s = 4/7` and `2 kappa_max`
at `s = 66/107`; and the strip between `v_hi` and the lower edge `2 s - 1` is
`(66 - 107 s)/34`. -/
theorem upper_edge (s : ℚ) :
    (1 - 2 * (7 / 64 : ℚ) - (2 + 4 * (7 / 64)) * (s - 1 / 2)) / (3 - 8 * (7 / 64))
        = (32 - 39 * s) / 34 ∧
      (32 - 39 * (4 / 7 : ℚ)) / 34 = 2 / 7 ∧
      (32 - 39 * (66 / 107 : ℚ)) / 34 = 2 * (25 / 214) ∧
      (32 - 39 * s) / 34 - (2 * s - 1) = (66 - 107 * s) / 34 := by
  refine ⟨by ring, by norm_num, by norm_num, by ring⟩

/-- Room 003: the quadratic coefficient `9/98 + 17/5243 = 997/10486`, where `17/5243`
is the area of the two-prime strip `int_{4/7}^{66/107} (66 - 107 s)/34 ds`
(a triangle of base `34/749` and height `1/7`), about `1.589` times the `3/5`
strip `1/490`. The integral itself is a sympy check and is not proved here. -/
theorem strip_area :
    (1 / 2 : ℚ) * (34 / 749) * (1 / 7) = 17 / 5243 ∧
      (66 / 107 : ℚ) - 4 / 7 = 34 / 749 ∧ (66 - 107 * (4 / 7 : ℚ)) / 34 = 1 / 7 ∧
      (9 / 98 : ℚ) + 17 / 5243 = 997 / 10486 ∧
      (17 / 5243 : ℚ) / (1 / 490) = 8330 / 5243 := by
  norm_num

/-- Room 007: the small-`c` cubic coefficient. The combination
`83/6174 + I - V/6 - H/6`, with `I = 26996/11781021`, `V = 465349/117810210`
and `H = 34/36701` (the three integrals are sympy checks), equals
`10547941/706861260`. The same combination with the `3/5` inputs
`149/102900`, `64/25725`, `1/1715` gives `4439/308700`, the value of room 029
of Coffee Break 11. -/
theorem cubic_66_107 :
    (83 / 6174 : ℚ) + 26996 / 11781021 - (465349 / 117810210) / 6 - (34 / 36701) / 6
        = 10547941 / 706861260 ∧
      (83 / 6174 : ℚ) + 149 / 102900 - (64 / 25725) / 6 - (1 / 1715) / 6
        = 4439 / 308700 ∧
      (10547941 / 706861260 : ℚ) > 4439 / 308700 := by
  norm_num

/-- Room 003: the large-`c` rate `1 - 66/107 = 41/107` beats `2/5` by `9/535` and
`3/7` (the `4/7` cone rate) by `34/749`. -/
theorem large_c_rates :
    1 - (66 : ℚ) / 107 = 41 / 107 ∧ (2 : ℚ) / 5 - 41 / 107 = 9 / 535 ∧
      (3 : ℚ) / 7 - 41 / 107 = 34 / 749 := by
  norm_num

/-- Room 003, case 1: the combination `b_2 + t_{2,theta} - (4 d + 2 v)` equals
`-1 + 2 theta + (2 + 4 theta) kappa + (3 - 8 theta) v - (3 - 4 theta) gamma`,
and `3 - 8 theta = 17/8` at `theta = 7/64`. -/
theorem case_one_identity (θ κ v γ : ℚ) :
    (4 * κ + 2 * v - γ) + ((1 - 4 * θ) * (1 + 2 * κ + 3 * v - 2 * γ)
        + 4 * θ * (3 / 2 + 3 * κ + v - γ)) - (4 * (1 / 2 + κ) + 2 * v)
      = -1 + 2 * θ + (2 + 4 * θ) * κ + (3 - 8 * θ) * v - (3 - 4 * θ) * γ := by
  ring

/-- Room 003, case 2: the final margin is `-(8 - 10 theta) eps0`, and at
`theta = 7/64` the number `8 - 10 theta = 221/32` is about `6.9`, which is
below `7`. So the margin is not below `-7 eps0`, only below `-(221/32) eps0`.
This is a red witness against the displayed `< -7 eps0`. -/
theorem case_two_margin :
    (8 - 10 * (7 / 64 : ℚ)) = 221 / 32 ∧ (8 - 10 * (7 / 64 : ℚ)) < 7 := by
  norm_num

/-- Room 020 (preprint-conditional `5/8` cone): the strip is a triangle of base
`5/8 - 4/7 = 3/56` and height `1/7`, so its area is `3/784` and the quadratic
coefficient is `9/98 + 3/784 = 75/784`. The cubic combination
`83/6174 + I - V/6 - H/6` with `I = 237/87808`, `V = 3079/658560`, `H = 3/2744`
(sympy integrals, not proved here) equals `29993/1975680`, and the large-`c`
rate is `1 - 5/8 = 3/8`. -/
theorem cone_5_8_constants :
    (1 / 2 : ℚ) * (3 / 56) * (1 / 7) = 3 / 784 ∧ (5 / 8 : ℚ) - 4 / 7 = 3 / 56 ∧
      (9 / 98 : ℚ) + 3 / 784 = 75 / 784 ∧
      (83 / 6174 : ℚ) + 237 / 87808 - (3079 / 658560) / 6 - (3 / 2744) / 6
        = 29993 / 1975680 ∧ 1 - (5 : ℚ) / 8 = 3 / 8 := by
  norm_num

end Conf2Round12.Island2
