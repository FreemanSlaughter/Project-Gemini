import Mathlib

/-!
# Round 12, Island 1: N=72 score (Weft-Pulsar)

Uses the N=72 panel sum bounds `I <= 102689/200` (`I_panels_le` in `Island1PanelsI`) and
`J <= 31860821/60000000` (`J_panels_le` in `Island1PanelsJ`) as numeric constants, giving the
score bound `< 9.99997`. The constants are copied, not imported (the live checker cannot
import unbuilt modules).
Not proved here: that the panel sums bound the integrals `I` and `J`, and the delay
identity behind the endpoints.
-/

namespace ConferenceNotes.Round12.Island1

/-- Score `6/(D eta/m) + I J/(s^2 - 29) < 9.99997` for the N=72 bounds, `D/m = 49093/50000`,
`eta = 12/13`, `s = 377/36`. -/
theorem score72_lt :
    (6 : Real) / ((49093 / 50000 : Real) * (12 / 13 : Real))
      + (102689 / 200 : Real) * (31860821 / 60000000 : Real)
        / ((377 / 36 : Real) * (377 / 36 : Real) - 29) < (999997 / 100000 : Real) := by
  norm_num

/-- Room note 020: the candidate level at `H/m = 7/4 - 1/12000` equals `26999/62997`. -/
theorem level_candidate_eq :
    (1 : Real) / 3 + 1 / (6 * (7 / 4 - 1 / 12000)) = 26999 / 62997 := by
  norm_num

/-- Room note 020: that level exceeds `3/7` (by `2/(7 * 62997)`). -/
theorem level_candidate_gt : (3 : Real) / 7 < 26999 / 62997 := by
  norm_num

/-- Room note 020: the final excess coefficient `-1/12 + 1/12000 + 13 * (37/6000)` is `-37/12000`,
hence negative. -/
theorem margin_020 :
    (-1 : Real) / 12 + 1 / 12000 + 13 * (37 / 6000) = -37 / 12000 ∧
      (-1 : Real) / 12 + 1 / 12000 + 13 * (37 / 6000) < 0 := by
  constructor <;> norm_num

/-- Room note 020: with `X + Delta <= T` the loss bound `12 Delta + 4 X + T` is at most `13 T`. -/
theorem loss_le_13T (X Δ T : Real) (hX : 0 ≤ X) (h : X + Δ ≤ T) :
    12 * Δ + 4 * X + T ≤ 13 * T := by
  linarith

/-- Door note 001: the two exponent identities with `r = R + d - j`. -/
theorem parity_exponents (j R d D p : Real) :
    3 * j + 2 * (R + d - j) - 2 * D = 2 * R - 2 * D + 2 * d + j ∧
      3 * j + 4 * (R + d - j) - p + j = 4 * R - p + 4 * d := by
  constructor <;> ring

/-- Note 021: the candidate level at `eta = 1/8192` is `18431/43005` and beats `3/7`. -/
theorem level_8192 :
    (1 : Real) / 3 + 1 / (6 * (7 / 4 - 1 / 8192)) = 18431 / 43005 ∧
      (3 : Real) / 7 < 18431 / 43005 := by
  constructor <;> norm_num

/-- Note 021: `9 * 74 + 1 = 667` and `667/8192 < 1/12`. -/
theorem coeff_667 : (9 : Real) * 74 + 1 = 667 ∧ (667 : Real) / 8192 < 1 / 12 := by
  constructor <;> norm_num

/-- Note 021: with `T = 74 eta m`, `X >= 0` and `X + Delta <= T`, the excess is at most
`-m/12 + 667 eta m`. -/
theorem excess_667 (m η X Δ T : Real) (hT : T = 74 * η * m) (hX : 0 ≤ X) (h : X + Δ ≤ T) :
    -m / 12 + η * m + 8 * Δ + 4 * X + T ≤ -m / 12 + 667 * η * m := by
  subst hT
  linarith

/-- Note 021: the CRT identity `64 D - 21 (3m+1) = m - 384 w + 107` for `D = m - 6 w + 2`. -/
theorem crt_identity (m w : Real) :
    64 * (m - 6 * w + 2) - 21 * (3 * m + 1) = m - 384 * w + 107 := by
  ring

/-- Note 021: for `b >= 768` and `w = 2 * (m / b)` (natural division), `384 w <= m`. Hence
`64 D - 21 (3m+1) >= 107` and `64 D >= 63 m` for `b = 768, 800`. -/
theorem crt_bound (m b : Nat) (hb : 768 ≤ b) : 384 * (2 * (m / b)) ≤ m := by
  have h1 : b * (m / b) ≤ m := Nat.mul_div_le m b
  nlinarith

/-- Note 021: Burgess row `b = 200`, `D = floor (1969 m / 2000)`: `64 D >= 63 m` for `m >= 8000`. -/
theorem burgess_64D (m : Nat) (hm : 8000 ≤ m) : 63 * m ≤ 64 * (1969 * m / 2000) := by
  omega

/-- Note 021: and `64 D > 21 (3m+1)` for `m >= 11000`. -/
theorem burgess_rough (m : Nat) (hm : 11000 ≤ m) : 21 * (3 * m + 1) < 64 * (1969 * m / 2000) := by
  omega

/-- Note 021: the Burgess pin slack `1 - 1969/2000 - 1/10000 - 3/200 = 1/2500`. -/
theorem burgess_pin_slack : (1 : Real) - 1969 / 2000 - 1 / 10000 - 3 / 200 = 1 / 2500 := by
  norm_num

/-- Note 021: with `alpha = (1 + 4/b)/3`, `w = 2 * (m / b)` and `b >= 3`,
`m + 2 w > alpha (3m + 1) - 5`. -/
theorem alpha_bound (m b : Nat) (hb : 3 ≤ b) :
    ((1 : Real) + 4 / b) / 3 * (3 * m + 1) - 5 < m + 2 * (2 * ((m / b : Nat) : Real)) := by
  have hb0 : (0 : Real) < b := by
    have : (3 : Real) ≤ b := by exact_mod_cast hb
    linarith
  have hb3 : (3 : Real) ≤ b := by exact_mod_cast hb
  have h1 : m < b * (m / b + 1) := Nat.lt_mul_div_succ m (by omega)
  have h1' : (m : Real) < b * (((m / b : Nat) : Real) + 1) := by exact_mod_cast h1
  have h2 : (m : Real) / b < ((m / b : Nat) : Real) + 1 := by
    rw [div_lt_iff₀ hb0]; linarith
  have h3 : 1 / (b : Real) ≤ 1 / 3 := one_div_le_one_div_of_le (by norm_num) hb3
  have e : 4 / (b : Real) * (m + 1 / 3) = 4 * ((m : Real) / b) + 4 / 3 * (1 / b) := by
    field_simp
  have e2 : ((1 : Real) + 4 / b) / 3 * (3 * m + 1) = m + 1 / 3 + 4 / (b : Real) * (m + 1 / 3) := by
    ring
  rw [e2, e]
  linarith

/-- Note 023: the level for `H/m = 2799/1600` is `3599/8397` and beats `3/7`. -/
theorem level_3599 :
    (1 : Real) / 3 + 1 / (6 * (2799 / 1600)) = 3599 / 8397 ∧ (3 : Real) / 7 < 3599 / 8397 := by
  constructor <;> norm_num

/-- Note 023: `7198 / (6 * 2799) = 3599/8397`. -/
theorem step11_ratio : (7198 : Real) / (6 * 2799) = 3599 / 8397 := by
  norm_num

/-- Note 023: `-D + eta + 5 T` with `D = m/12`, `eta = m/1600`, `T = 13 s`, `s = 2 eta`
equals `-7m/4800`. -/
theorem budget_3599 (m : Real) :
    -(m / 12) + m / 1600 + 5 * (13 * (2 * (m / 1600))) = -7 * m / 4800 := by
  ring

/-- The level `1/3 + 1/(6 H)` beats `3/7` exactly when `H < 7/4` (here the direction used). -/
theorem level_gt_of_lt (H : Real) (h0 : 0 < H) (h : H < 7 / 4) :
    (3 : Real) / 7 < 1 / 3 + 1 / (6 * H) := by
  have h6 : (0 : Real) < 6 * H := by linarith
  have : (2 : Real) / 21 < 1 / (6 * H) := by
    rw [div_lt_div_iff₀ (by norm_num) h6]
    linarith
  linarith

/-- Notes 024, 025, 027: the three `H/m` values are `7/4 - eta` for `eta = 1/400, 1/384, 1/288`. -/
theorem H_values :
    (699 : Real) / 400 = 7 / 4 - 1 / 400 ∧ (671 : Real) / 384 = 7 / 4 - 1 / 384 ∧
      (503 : Real) / 288 = 7 / 4 - 1 / 288 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- Note 024: level `899/2097` at `H/m = 699/400`, above `3/7`. -/
theorem level_899 :
    (1 : Real) / 3 + 1 / (6 * (699 / 400)) = 899 / 2097 ∧ (3 : Real) / 7 < 899 / 2097 := by
  constructor <;> norm_num

/-- Note 025: level `863/2013` at `H/m = 671/384`, above `3/7`. -/
theorem level_863 :
    (1 : Real) / 3 + 1 / (6 * (671 / 384)) = 863 / 2013 ∧ (3 : Real) / 7 < 863 / 2013 := by
  constructor <;> norm_num

/-- Note 027: level `647/1509` at `H/m = 503/288`, above `3/7`. -/
theorem level_647 :
    (1 : Real) / 3 + 1 / (6 * (503 / 288)) = 647 / 1509 ∧ (3 : Real) / 7 < 647 / 1509 := by
  constructor <;> norm_num

/-- Note 024, step 3: `-m/12 + eta + 5 T = -7m/1200` for `eta = m/400`, `T = 3 (2 eta)`. -/
theorem budget_899 (m : Real) :
    -(m / 12) + m / 400 + 5 * (3 * (2 * (m / 400))) = -7 * m / 1200 := by
  ring

/-- Note 025: `-m/12 + eta + 5 (3 s) = -m/384` for `eta = m/384`, `s = 2 eta`. -/
theorem budget_863 (m : Real) :
    -(m / 12) + m / 384 + 5 * (3 * (2 * (m / 384))) = -m / 384 := by
  ring

/-- Note 024, step 1: `(m/4 - eta)/4 - 7 s > s` for `eta = m/400`, `s = m/200`, `m > 0`. -/
theorem second_branch_024 (m : Real) (hm : 0 < m) :
    m / 200 < (m / 4 - m / 400) / 4 - 7 * (m / 200) := by
  linarith

/-- Note 025: `2m - beta > 40 s` for `beta <= 7m/4 + eta`, `eta = m/384`, `s = 2 eta`, `m > 0`. -/
theorem second_branch_025 (m β : Real) (hm : 0 < m) (hβ : β ≤ 7 * m / 4 + m / 384) :
    40 * (2 * (m / 384)) < 2 * m - β := by
  linarith

/-- Note 027: `(2m - beta)/4 > 8 s` for `beta <= 7m/4 + eta`, `eta = m/288`, `s = m/144`,
`m > 0`. -/
theorem second_branch_027 (m β : Real) (hm : 0 < m) (hβ : β ≤ 7 * m / 4 + m / 288) :
    8 * (m / 144) < (2 * m - β) / 4 := by
  linarith

/-- Note 027: the three excess bounds with `s = m/144`, `eta = s/2`, `T = 3 s`, `D = 13 s`,
`m = 144 s`, and `X, d0 >= 0` with `X + Delta + 2 d0 <= T`. -/
theorem excess_647 (s η D T X Δ d0 m : Real) (hm : m = 144 * s) (hη : η = s / 2)
    (hD : D = 13 * s) (hT : T = 3 * s) (hX : 0 ≤ X) (hd : 0 ≤ d0) (h : X + Δ + 2 * d0 ≤ T) :
    (-m / 4 + 2 * D + η + 2 * Δ + d0 + 2 * X + T ≤ -s / 2) ∧
      (-D + 3 * Δ - X + T ≤ -s) ∧
      (-m / 4 + D + η + 4 * Δ + d0 + 4 * X + T ≤ -15 * s / 2) := by
  subst hm hη hD hT
  refine ⟨?_, ?_, ?_⟩ <;> linarith

/-- Notes 028, 031: `H/m = 419/240 = 7/4 - 1/240`, level `539/1257`, above `3/7`. -/
theorem level_539 :
    (419 : Real) / 240 = 7 / 4 - 1 / 240 ∧
      (1 : Real) / 3 + 1 / (6 * (419 / 240)) = 539 / 1257 ∧ (3 : Real) / 7 < 539 / 1257 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- Note 033: `H/m = 251/144 = 7/4 - 1/144`, level `323/753`, above `3/7`. -/
theorem level_323 :
    (251 : Real) / 144 = 7 / 4 - 1 / 144 ∧
      (1 : Real) / 3 + 1 / (6 * (251 / 144)) = 323 / 753 ∧ (3 : Real) / 7 < 323 / 753 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- Note 031: preliminary second-branch loss `(2m - beta)/4 - C_+/2 - s > s` with `s = m/120`,
`eta = m/240`, `C_+ <= 4 s`, `beta <= 7m/4 + eta` (the loss is at least `4.375 s`). -/
theorem second_branch_028 (m β C : Real) (hm : 0 < m) (hβ : β ≤ 7 * m / 4 + m / 240)
    (hC : C ≤ 4 * (m / 120)) :
    m / 120 < (2 * m - β) / 4 - C / 2 - m / 120 := by
  linarith

/-- Note 028: the three excess bounds with `m = 120 s`, `eta = s/2`, `D = 10 s`, `T = 3 s`,
`X, d0 >= 0`, `X + Delta + 2 d0 <= T`: bulk `-s/2`, paired `-s`, nonzero `-9s/2`. -/
theorem excess_539 (s η D T X Δ d0 m : Real) (hm : m = 120 * s) (hη : η = s / 2)
    (hD : D = 10 * s) (hT : T = 3 * s) (hX : 0 ≤ X) (hd : 0 ≤ d0) (h : X + Δ + 2 * d0 ≤ T) :
    (-m / 4 + 2 * D + η + 3 * T ≤ -s / 2) ∧
      (-D + 2 * Δ - X - 2 * d0 + T ≤ -s) ∧
      (-m / 4 + D + η + 5 * T ≤ -9 * s / 2) := by
  subst hm hη hD hT
  refine ⟨?_, ?_, ?_⟩ <;> linarith

/-- Note 033: a single second branch forces loss `(m/4 - eta)/4 - 3 s > s` for `eta = m/144`,
`s = 2 eta`, `m > 0`. -/
theorem second_branch_033 (m : Real) (hm : 0 < m) :
    2 * (m / 144) < (m / 4 - m / 144) / 4 - 3 * (2 * (m / 144)) := by
  linarith

/-- Note 033: `3 (s + C) - 2 Gbar <= 17 s/3` when `C <= 2 s` and `Gbar >= 5 C/6`. -/
theorem weighted_033 (s C Gb : Real) (hC : C ≤ 2 * s) (hG : 5 * C / 6 ≤ Gb) :
    3 * (s + C) - 2 * Gb ≤ 17 * s / 3 := by
  linarith

/-- Note 033: `17 s/3 = F - m/432` with `s = m/72`, `F = (m/4 - eta)/3`, `eta = m/144`. -/
theorem F_identity (m : Real) :
    17 * (m / 72) / 3 = (m / 4 - m / 144) / 3 - m / 432 := by
  ring

/-- Note 033: box bound `4 (s + C) <= 12 s = m/6` for `C <= 2 s`, `s = m/72`. -/
theorem box_033 (m C : Real) (hC : C ≤ 2 * (m / 72)) :
    4 * (m / 72 + C) ≤ 12 * (m / 72) ∧ 12 * (m / 72) = m / 6 := by
  constructor
  · linarith
  · ring

/-- Note 033: the weighted average of the two savings `G + R` and `F - 2R` with weights
`2, 1` cancels `R`. -/
theorem weights_cancel (G R F : Real) : 2 * (G + R) + (F - 2 * R) = 2 * G + F := by
  ring

/-- Note 033: per-`A` values of the forced debit `G_i` against `5 C/6`
(`A = 1`: `(2+3)/4` with `C = 3/2`. `A = 2`: `1` with `C <= 1`. `A >= 3`: `3/2` with `C <= 3/2`). -/
theorem Gbar_cases :
    (2 + 3 : Real) / 4 = 5 * (3 / 2) / 6 ∧ 5 * (1 : Real) / 6 ≤ 1 ∧ 5 * (3 / 2 : Real) / 6 ≤ 3 / 2 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- Note 033: the three excess bounds with `D = F`, `R = X' + Delta + 2 d0`, `X' <= X`,
`X', d0 >= 0` and `2 R <= F` (the case `R < F/2`). -/
theorem excess_323 (F D Δ d0 X X' R : Real) (hD : D = F) (hR : R = X' + Δ + 2 * d0)
    (hX' : X' ≤ X) (h0 : 0 ≤ X') (hd : 0 ≤ d0) (hRF : 2 * R ≤ F) :
    (-3 * F + 2 * D + 2 * Δ + d0 + 2 * X' ≤ -F + 2 * R) ∧
      (-D + 2 * Δ - X - 2 * d0 ≤ -F + 2 * R) ∧
      (-3 * F + D + 4 * Δ + d0 + 4 * X' ≤ -F + 2 * R) := by
  subst hD hR
  refine ⟨?_, ?_, ?_⟩ <;> linarith

/-- Note 035: `H/m = 223/128 = 7/4 - 1/128`, level `287/669`, above `3/7`. -/
theorem level_287 :
    (223 : Real) / 128 = 7 / 4 - 1 / 128 ∧
      (1 : Real) / 3 + 1 / (6 * (223 / 128)) = 287 / 669 ∧ (3 : Real) / 7 < 287 / 669 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- Note 035: with `s = m/64`, `eta = s/2`: `F = (m/4 - eta)/3 = 31 s/6 > 5 s`. -/
theorem F_value_035 (m : Real) (hm : 0 < m) :
    (m / 4 - m / 128) / 3 = 31 * (m / 64) / 6 ∧ 5 * (m / 64) < (m / 4 - m / 128) / 3 := by
  constructor
  · ring
  · linarith

/-- Note 035: a second branch loses `(2m - beta)/4 - s - C/4 > s` for `s = m/64`, `C <= 4 s`,
`beta <= 7m/4 + m/128`, `m > 0`. -/
theorem second_branch_035 (m β C : Real) (hm : 0 < m) (hβ : β ≤ 7 * m / 4 + m / 128)
    (hC : C ≤ 4 * (m / 64)) :
    m / 64 < (2 * m - β) / 4 - m / 64 - C / 4 := by
  linarith

/-- Note 035: `12 s = 3m/16` and `7m/4 - 12 s = 25 m/16` for `s = m/64`. -/
theorem box_035 (m : Real) : 12 * (m / 64) = 3 * m / 16 ∧ 7 * m / 4 - 12 * (m / 64) = 25 * m / 16 := by
  constructor <;> ring

/-- Note 035: `F > 3 s + C` for `C <= 2 s`, `s = m/64`, `m > 0`, and then
`(F + 2 C)/3 > s + C`. -/
theorem F_gt_035 (m C : Real) (hm : 0 < m) (hC : C ≤ 2 * (m / 64)) :
    3 * (m / 64) + C < (m / 4 - m / 128) / 3 ∧
      m / 64 + C < ((m / 4 - m / 128) / 3 + 2 * C) / 3 := by
  constructor <;> linarith

/-- Note 035: the saving `max (G + R) (min (F - 2R + 2G/5) (2F - 4R)) >= (F + 12 G/5)/3`,
in the two cases of its proof, for `F, G >= 0`. -/
theorem saving_branches (F G R : Real) (hF : 0 ≤ F) :
    (F - 3 * G / 5 ≤ 3 * R → (F + 12 * G / 5) / 3 ≤ G + R) ∧
      (3 * R < F - 3 * G / 5 →
        (F + 12 * G / 5) / 3 ≤ F - 2 * R + 2 * G / 5 ∧ (F + 12 * G / 5) / 3 ≤ 2 * F - 4 * R) := by
  constructor
  · intro h
    linarith
  · intro h
    constructor <;> linarith

/-- Note 035: with `G >= 5 C/6` the term `12 G/5` is at least `2 C`. -/
theorem twelve_G_fifths (G C : Real) (hG : 5 * C / 6 ≤ G) : 2 * C ≤ 12 * G / 5 := by
  linarith

/-- Note 035: bulk restoration `2b + j - E - Z <= 2 X' - 2 G/5` with `G = 2E + 3Z`, `Z <= E`,
`X' >= a + b + 2j + 2t` and `a, j, t >= 0`. -/
theorem bulk_restoration (a b j t E Z X' : Real) (ha : 0 ≤ a) (hj : 0 ≤ j) (ht : 0 ≤ t)
    (hZ : Z ≤ E) (hX : a + b + 2 * j + 2 * t ≤ X') :
    2 * b + j - E - Z ≤ 2 * X' - 2 * (2 * E + 3 * Z) / 5 := by
  linarith

/-- Note 034: with `3 Y <= p - W`, the extra exponent `M + 4Y - (p - W)` is at most `M + Y`. -/
theorem extra_exponent_034 (M Y p W : Real) (h : 3 * Y ≤ p - W) :
    M + 4 * Y - (p - W) ≤ M + Y := by
  linarith

/-- Note 037: `H/m = 125/72 = 7/4 - 1/72`, level `161/375`, above `3/7`. -/
theorem level_161 :
    (125 : Real) / 72 = 7 / 4 - 1 / 72 ∧
      (1 : Real) / 3 + 1 / (6 * (125 / 72)) = 161 / 375 ∧ (3 : Real) / 7 < 161 / 375 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- Note 037: with `s = m/36`, `eta = s/2`: `3F = m/4 - eta = 8.5 s`. -/
theorem threeF_037 (m : Real) : m / 4 - m / 72 = 17 * (m / 36) / 2 := by
  ring

/-- Note 037: two second branches save more than `4 s`: `6F + 4C/3 - sumA - 4C > 4 s` for
`3F = 8.5 s`, `C + sumA <= 4 s`, `C, sumA >= 0`, `s > 0`. -/
theorem two_seconds_037 (s F C A : Real) (hs : 0 < s) (hF : 3 * F = 17 * s / 2)
    (hA : 0 ≤ A) (h : C + A ≤ 4 * s) : 4 * s < 6 * F + 4 * C / 3 - A - 4 * C := by
  linarith

/-- Note 037: one second branch saves more than `4 s`: `3F - sumA - C > 4 s`. -/
theorem one_second_037 (s F C A : Real) (hs : 0 < s) (hF : 3 * F = 17 * s / 2)
    (h : C + A ≤ 4 * s) : 4 * s < 3 * F - A - C := by
  linarith

/-- Note 037: the three excesses over `B` with `T = 3 (F + G)/4`, `X = X' + G`,
`D = T - G - X'`, `Delta + 2 d0 < D`, and `F, G, X', d0 >= 0`. -/
theorem excess_037 (F G X' X D T Δ d0 : Real) (hT : T = 3 * (F + G) / 4) (hX : X = X' + G)
    (hD : D = T - G - X') (hΔ : Δ + 2 * d0 < D) (hF : 0 ≤ F) (hG : 0 ≤ G) (hX' : 0 ≤ X')
    (hd : 0 ≤ d0) :
    (-3 * F + 2 * D + 2 * X' - 2 * G / 5 ≤ -T) ∧ (-D - X - 2 * d0 = -T - 2 * d0) ∧
      (-3 * F + D + 2 * Δ + X' ≤ -T) := by
  subst hX hD
  refine ⟨?_, ?_, ?_⟩
  · subst hT; linarith
  · ring
  · subst hT; linarith

/-- Note 037: the mean target `3F/4 + 5C/8` exceeds `s + C` for `3F = 8.5 s`, `C <= 2 s`. -/
theorem mean_target_037 (s F C : Real) (hs : 0 < s) (hF : 3 * F = 17 * s / 2) (hC : C ≤ 2 * s) :
    s + C < 3 * F / 4 + 5 * C / 8 := by
  linarith

/-- Note 039: `-4 (l + e + i) - (L - e - i) + (l + e + i) + 1 <= -Y + D + 1` for
`L = Y - l - D` and `l, e, i >= 0`. -/
theorem exponent_039 (Y D L l e i : Real) (hL : L = Y - l - D) (hl : 0 ≤ l) (he : 0 ≤ e)
    (hi : 0 ≤ i) :
    -4 * (l + e + i) - (L - e - i) + (l + e + i) + 1 ≤ -Y + D + 1 := by
  subst hL
  linarith

/-- Note 039: with `deg b' = L - e - i - 1` and `L = Y - l - D`,
`Y = l + D + e + deg b' + 1 + i`. -/
theorem Y_relation_039 (Y D L l e i db : Real) (hL : L = Y - l - D) (hb : db = L - e - i - 1) :
    Y = l + D + e + db + 1 + i := by
  subst hb hL
  ring

/-- Note 041: `H/m = 111/64 = 7/4 - 1/64`, level `143/333`, above `3/7`. -/
theorem level_143 :
    (111 : Real) / 64 = 7 / 4 - 1 / 64 ∧
      (1 : Real) / 3 + 1 / (6 * (111 / 64)) = 143 / 333 ∧ (3 : Real) / 7 < 143 / 333 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- Note 041: with `s = m/32`, `eta = s/2`: `3F = m/4 - eta = 7.5 s`. -/
theorem threeF_041 (m : Real) : m / 4 - m / 64 = 15 * (m / 32) / 2 := by
  ring

/-- Note 041: two or more seconds save at least `11 s - 5C/3 >= 13 s/3 > 4 s`
(`6F = 15 s`, `C + sumA <= 4 s`, `sumA >= 0`, hence `C <= 4 s`, `s > 0`). -/
theorem two_seconds_041 (s F C A : Real) (hs : 0 < s) (hF : 3 * F = 15 * s / 2)
    (hA : 0 ≤ A) (h : C + A ≤ 4 * s) :
    11 * s - 5 * C / 3 ≤ 6 * F + 4 * C / 3 - A - 4 * C ∧ 13 * s / 3 ≤ 11 * s - 5 * C / 3 ∧
      4 * s < 13 * s / 3 := by
  refine ⟨?_, ?_, ?_⟩ <;> linarith

/-- Note 041: one second saves `3F - sumA - 2C/3 >= 3.5 s + C/3 > 4 s` when `C > 2 s`. -/
theorem one_second_041 (s F C A : Real) (hs : 0 < s) (hF : 3 * F = 15 * s / 2)
    (h : C + A ≤ 4 * s) (hC : 2 * s < C) :
    7 * s / 2 + C / 3 ≤ 3 * F - A - 2 * C / 3 ∧ 4 * s < 7 * s / 2 + C / 3 := by
  constructor <;> linarith

/-- Note 041: the sharpened per-prime inequality: if `x >= 5` and `0 <= C_P <= 3/2` then
`x - 4 C_P >= -2 C_P/3`. -/
theorem sharpened_041 (x CP : Real) (hx : 5 ≤ x) (h1 : CP ≤ 3 / 2) :
    -2 * CP / 3 ≤ x - 4 * CP := by
  linarith

/-- Note 041: for `Z >= 0`, `X >= G + A`, `G <= 3 F`: the average of `X` and `3F + 3Z - A`
is at least `(G + 3F)/2`, which is at least `T = 3 (F + G)/4`. -/
theorem max_step_041 (F G X Z A T : Real) (hZ : 0 ≤ Z) (hX : G + A ≤ X) (hG : G ≤ 3 * F)
    (hT : T = 3 * (F + G) / 4) :
    (G + 3 * F) / 2 ≤ (X + (3 * F + 3 * Z - A)) / 2 ∧ T ≤ (G + 3 * F) / 2 := by
  subst hT
  constructor <;> linarith

/-- Note 041: `T-bar >= 15 s/8 + 5C/8 >= s + C + s/8` for `C <= 2 s`, `3F = 7.5 s`. -/
theorem mean_target_041 (s F C : Real) (hF : 3 * F = 15 * s / 2) (hC : C ≤ 2 * s) :
    s + C + s / 8 ≤ 3 * F / 4 + 5 * C / 8 := by
  linarith

/-- Note 041: the mixed-mask gap `3 beta/2 - 5m/2 >= 4 s` (`s = m/32`) on `7m/4 <= beta`
and it exceeds `4 (2 beta - 7m/2)` throughout `beta <= 7m/4 + m/64`. -/
theorem mixed_gap_041 (m β : Real) (hm : 0 < m) (h1 : 7 * m / 4 ≤ β) (h2 : β ≤ 7 * m / 4 + m / 64) :
    4 * (m / 32) ≤ 3 * β / 2 - 5 * m / 2 ∧ 4 * (2 * β - 7 * m / 2) < 3 * β / 2 - 5 * m / 2 := by
  constructor <;> linarith

/-- Note 042: the gain `j_b + w = W - delta` for `w = W - j_b - delta`. -/
theorem gain_042 (jb W δ w : Real) (hw : w = W - jb - δ) : jb + w = W - δ := by
  subst hw
  ring

end ConferenceNotes.Round12.Island1
