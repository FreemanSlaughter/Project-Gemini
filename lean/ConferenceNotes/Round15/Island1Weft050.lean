import Mathlib

/-!
# Round 15, Island 1, Weft-Pulsar: scalars of Void R13 I1 note 050 (Glint r15-04 section 3)

Status: live draft. Already in `Round13/Island1.lean`: `direct_failure_050`, `H_lt_B_050`,
`two_T_050`, `tests_050`, `payment_050`, `level_050`. New here: the other two consequences of the
direct failure, the three test remainder identities, and a red witness for the `a + 3b` weight.
-/

namespace ConferenceNotes.Round15.Island1Weft050

/-- From the direct failure `x + H + 2 d0 + e - R + 3 Z/2 < (B + P)/2` with `R <= e`, `R <= P`,
`P <= H` and `x, d0, Z >= 0`: `H < B`, `(B + P)/2 - H <= (B - H)/2` and `x + e + H < 2 B`. -/
theorem consequences_050 (B P H x d0 e R Z : Real) (hx : 0 ≤ x) (hd : 0 ≤ d0) (hZ : 0 ≤ Z)
    (hRe : R ≤ e) (hRP : R ≤ P) (hP : P ≤ H)
    (h : x + H + 2 * d0 + e - R + 3 * Z / 2 < (B + P) / 2) :
    H < B ∧ (B + P) / 2 - H ≤ (B - H) / 2 ∧ x + e + H < 2 * B := by
  refine ⟨by linarith, by linarith, by linarith⟩

/-- Red witness: `H < B` needs `0 <= d0`. At `d0 = -10`, `x = e = R = P = Z = 0`, `H = 5`,
`B = 1` every other hypothesis holds and the failure inequality reads `-15 < 3`, but `5 < 1`
is false. -/
theorem H_lt_B_needs_d0_nonneg :
    ((0 : Real) + 5 + 2 * (-10) + 0 - 0 + 3 * 0 / 2 < (1 + 5) / 2) ∧ ¬ ((5 : Real) < 1) := by
  norm_num

/-- First test remainder, `L = j + alpha + e + a + b`, `W = t + j + gamma + Z + b + v`,
`S = a + 3 b + t + 3 j`. -/
theorem remainder_1 (j alpha e a b t gamma Z v : Real) :
    2 * (j + alpha + e + a + b) + 6 * (t + j + gamma + Z + b + v) -
        2 * (a + 3 * b + t + 3 * j) - 2 * e - 6 * Z =
      2 * alpha + 2 * b + 4 * t + 2 * j + 6 * gamma + 6 * v := by
  ring

/-- Second test remainder. -/
theorem remainder_2 (j alpha e a b t gamma Z v : Real) :
    3 * (j + alpha + e + a + b) + 4 * (t + j + gamma + Z + b + v) -
        2 * (a + 3 * b + t + 3 * j) - 3 * e - 4 * Z =
      a + b + 2 * t + j + 3 * alpha + 4 * gamma + 4 * v := by
  ring

/-- Third test remainder: coefficient `0` on `b`, `t` and `j`. -/
theorem remainder_3 (j alpha e a b t gamma Z v : Real) :
    4 * (j + alpha + e + a + b) + 2 * (t + j + gamma + Z + b + v) -
        2 * (a + 3 * b + t + 3 * j) - 4 * e - 2 * Z =
      2 * a + 4 * alpha + 2 * gamma + 2 * v := by
  ring

/-- All three remainders are nonnegative when the letters are. They do not involve `e` or `Z`. -/
theorem remainders_nonneg (j alpha a b t gamma v : Real) (hj : 0 ≤ j) (hα : 0 ≤ alpha)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (ht : 0 ≤ t) (hg : 0 ≤ gamma) (hv : 0 ≤ v) :
    0 ≤ 2 * alpha + 2 * b + 4 * t + 2 * j + 6 * gamma + 6 * v ∧
      0 ≤ a + b + 2 * t + j + 3 * alpha + 4 * gamma + 4 * v ∧
      0 ≤ 2 * a + 4 * alpha + 2 * gamma + 2 * v := by
  refine ⟨by linarith, by linarith, by linarith⟩

/-- Red witness for the weight `3b`: with `S' = a + 4 b + t + 3 j` the third remainder is
`2a + 4 alpha + 2 gamma + 2 v - 2 b`. At `b = 1` and every other letter `0`
(`L = 1`, `W = 1`, `S' = 4`, `e = Z = 0`) it equals `4 + 2 - 8 = -2 < 0`. -/
theorem remainder_3_needs_3b (j alpha e a b t gamma Z v : Real) :
    4 * (j + alpha + e + a + b) + 2 * (t + j + gamma + Z + b + v) -
        2 * (a + 4 * b + t + 3 * j) - 4 * e - 2 * Z =
      2 * a + 4 * alpha + 2 * gamma + 2 * v - 2 * b ∧
    4 * (0 + 0 + 0 + 0 + (1 : Real)) + 2 * (0 + 0 + 0 + 0 + 1 + 0) -
        2 * (0 + 4 * 1 + 0 + 3 * 0) - 4 * 0 - 2 * 0 = -2 := by
  refine ⟨by ring, by norm_num⟩

/-! ## Void r15-02 (room 016): scalar checks for the 2249/5247 candidate -/

/-- Void 016, `A >= 2`: `max (C_P, 0) <= A/2` for natural `f`, where `C_P = 1 + (A mod 2)/2` if
`f = 0` and `2 - f` otherwise (`CURIO-SHELF/004` line 129). With `sum b_i <= -A/2` (line 86)
this gives `sum b_i <= -max (C_P, 0)`. Even `A` gives `C_P <= 1`, odd `A >= 3` gives `3/2`. -/
theorem cP_le_half_A (A f : ℕ) (hA : 2 ≤ A) :
    max (if f = 0 then 1 + ((A % 2 : ℕ) : Real) / 2 else 2 - (f : Real)) 0 ≤ (A : Real) / 2 := by
  by_cases hf : f = 0
  · simp only [hf, ↓reduceIte]
    by_cases h2 : A = 2
    · subst h2
      norm_num
    · have hA3 : (3 : Real) ≤ A := by exact_mod_cast (by omega : 3 ≤ A)
      have hm : ((A % 2 : ℕ) : Real) ≤ 1 := by exact_mod_cast (by omega : A % 2 ≤ 1)
      apply max_le <;> linarith
  · have h1 : (1 : Real) ≤ f := by exact_mod_cast Nat.one_le_iff_ne_zero.mpr hf
    simp only [hf, ↓reduceIte]
    have hA2 : (2 : Real) ≤ A := by exact_mod_cast hA
    apply max_le <;> linarith

/-- Void 016, `A = 1`: three empty vertices score `1` each and the loaded vertex scores
`-9/2 - (1/2)[q > 1]`. The sum is at most `-3/2 = -max (C_P, 0)` with `C_P = 3/2` (`f = 0`).
The scores are taken as stated in 016, not recomputed from `b1BrZ`. -/
theorem A1_sum (q : Real) :
    3 * 1 + (-9 / 2 - (if 1 < q then 1 / 2 else 0)) ≤ -(3 / 2 : Real) := by
  split_ifs <;> linarith

/-- Void 016, second saving: with `c + d <= G`, `c, d >= 0`, `e = d`, the three printed costs are
at most `7 G`, `7 G` and `6 G`. -/
theorem second_saving (c d e G : Real) (hc : 0 ≤ c) (hd : 0 ≤ d) (hcd : c + d ≤ G)
    (he : e = d) :
    8 * c + 2 * d + 2 * e - G ≤ 7 * G ∧ 3 * c + 5 * d + 2 * e ≤ 7 * G ∧
      5 * c + 5 * d + 2 * e - G ≤ 6 * G := by
  subst he
  refine ⟨by linarith, by linarith, by linarith⟩

/-- Void 016, parameters `s = m/500`, `beta <= 7m/4 + s/2`, `T <= 5 s`: the mixed saving
`237 m/2000 > m/16`, the root rejection `2 T < 2 m - beta`, and the three exponents at most
`-m/12 + s/2 + T + 7 T <= -7 m/3000 < -s`. -/
theorem candidate_2249_margins (m beta T : Real) (hm : 0 < m)
    (hb : beta ≤ 7 * m / 4 + (m / 500) / 2) (hT : T ≤ 5 * (m / 500)) :
    beta ≤ 1751 * m / 1000 ∧
    237 * m / 2000 ≤ m - beta / 2 - 3 * (m / 500) ∧ m / 16 < 237 * m / 2000 ∧
    2 * T < 2 * m - beta ∧
    -m / 12 + (m / 500) / 2 + T + 7 * T ≤ -7 * m / 3000 ∧ -7 * m / 3000 < -(m / 500) := by
  refine ⟨by linarith, by linarith, by linarith, by linarith, by linarith, by linarith⟩

/-- Void 016, Step 11 at level `2249/5247`: `1749 d1 + 2749 l <= 4498 h` with `d1 <= (4498/1749 -
6 eps) h` and `l <= 3 eps h` leaves slack `2247 eps h`, and `1/2 - 2249/5247 = 749/10494`,
and the discard rate `(5/2 - 4000/1749)/6 = 745/20988`. -/
theorem candidate_2249_step11 (eps h d1 l : Real)
    (hd : d1 ≤ (4498 / 1749 - 6 * eps) * h) (hl : l ≤ 3 * eps * h) :
    1749 * d1 + 2749 * l ≤ 4498 * h - 2247 * eps * h ∧ (1 : Real) / 2 - 2249 / 5247 = 749 / 10494 ∧
      ((5 : Real) / 2 - 4000 / 1749) / 6 = 745 / 20988 := by
  refine ⟨?_, by norm_num, by norm_num⟩
  nlinarith

end ConferenceNotes.Round15.Island1Weft050
