import Mathlib

/-!
# Round 13, Island 1: one parametric statement for the Paper D level ladder (Weft-Pulsar)

Round 12 checked eleven levels `1/3 + 1/(6 H/m)` with `H/m = 7/4 - 1/n` one by one. Here one
theorem covers them all: the level is `(9n-4)/(3(7n-4))` and exceeds `3/7` by `8/(21(7n-4))`.
Arithmetic only. Whether a given `eta = m/n` is allowed is the budget of the Paper D notes,
which is not checked here.
-/

namespace ConferenceNotes.Round13.Island1

/-- Level at `H/m = 7/4 - 1/n` equals `(9n-4)/(3(7n-4))`, for `n >= 1`. -/
theorem level_inv (n : Real) (hn : 1 ≤ n) :
    (1 : Real) / 3 + 1 / (6 * (7 / 4 - 1 / n)) = (9 * n - 4) / (3 * (7 * n - 4)) := by
  have hn0 : n ≠ 0 := by positivity
  have h7 : 7 * n - 4 ≠ 0 := by
    have : (0 : Real) < 7 * n - 4 := by linarith
    exact ne_of_gt this
  have h1 : (7 : Real) / 4 - 1 / n = (7 * n - 4) / (4 * n) := by
    field_simp
  rw [h1]
  field_simp
  ring

/-- The level exceeds `3/7` by exactly `8/(21(7n-4))`, so every `n >= 1` beats `3/7`. -/
theorem level_margin (n : Real) (hn : 1 ≤ n) :
    (9 * n - 4) / (3 * (7 * n - 4)) - 3 / 7 = 8 / (21 * (7 * n - 4)) := by
  have h7 : 7 * n - 4 ≠ 0 := by
    have : (0 : Real) < 7 * n - 4 := by linarith
    exact ne_of_gt this
  have hB : 3 * (7 * n - 4) ≠ 0 := mul_ne_zero (by norm_num) h7
  have hC : 21 * (7 * n - 4) ≠ 0 := mul_ne_zero (by norm_num) h7
  rw [div_sub_div _ _ hB (by norm_num : (7 : Real) ≠ 0), div_eq_div_iff (mul_ne_zero hB (by norm_num)) hC]
  ring

/-- Every `n >= 1` gives a level above `3/7`. -/
theorem level_gt (n : Real) (hn : 1 ≤ n) : (3 : Real) / 7 < 1 / 3 + 1 / (6 * (7 / 4 - 1 / n)) := by
  rw [level_inv n hn]
  have h := level_margin n hn
  have hpos : (0 : Real) < 8 / (21 * (7 * n - 4)) := by
    have : (0 : Real) < 7 * n - 4 := by linarith
    positivity
  linarith

/-- The Round 12 levels as instances: `n = 64, 72, 128` give `143/333`, `161/375`, `287/669`. -/
theorem instances_ladder :
    (9 * (64 : Real) - 4) / (3 * (7 * 64 - 4)) = 143 / 333 ∧
      (9 * (72 : Real) - 4) / (3 * (7 * 72 - 4)) = 161 / 375 ∧
      (9 * (128 : Real) - 4) / (3 * (7 * 128 - 4)) = 287 / 669 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- Note 004 (r13): the three excesses plus `T`, with `T = 3 (F + G)/4`, `D = T - G - x` and
`H + 2 d0 + 3 v <= D`. The first two are exact, the third is at most `-2x - 4 d0 - 9 v`. -/
theorem excess_r13_004 (F G x H d0 v D T : Real) (hT : T = 3 * (F + G) / 4)
    (hD : D = T - G - x) (hH : H + 2 * d0 + 3 * v ≤ D) :
    (-3 * F + 2 * D + 2 * x - 2 * G / 5 - v + T = -3 * F / 4 - 3 * G / 20 - v) ∧
      (-D - G - x - 3 * v - 2 * d0 + T = -3 * v - 2 * d0) ∧
      (-3 * F + D + 2 * H + x - 3 * v + T ≤ -2 * x - 4 * d0 - 9 * v) := by
  subst hD hT
  refine ⟨?_, ?_, ?_⟩
  · ring
  · ring
  · linarith

/-- Note 004 (r13): with `Z <= e` and `G = 2 e + 3 Z`, `5 (e + Z) >= 2 G`. -/
theorem five_eZ_ge (e Z G : Real) (hZ : Z ≤ e) (hG : G = 2 * e + 3 * Z) : 2 * G ≤ 5 * (e + Z) := by
  subst hG
  linarith

/-- Note 004 (r13): `3F/4 <= m/16` for `F = (m/4 - eta)/3` and `eta >= 0`. -/
theorem F_le_r13 (m η F : Real) (hF : F = (m / 4 - η) / 3) (hη : 0 ≤ η) : 3 * F / 4 ≤ m / 16 := by
  subst hF
  linarith

/-- Note 005 (r13), `r = 0`: blending `S >= 2C` (weight 3/7) and `S >= B0 - 3C/2` (weight 4/7)
gives `S >= 4 B0 / 7`. -/
theorem blend_005_r0 (S C B0 : Real) (h1 : 2 * C ≤ S) (h2 : B0 - 3 * C / 2 ≤ S) :
    4 * B0 / 7 ≤ S := by
  linarith

/-- Note 005, `r = 1`: blending `S >= B0/2 + 2C/3` (weight 9/13) and `S >= B0 - 3C/2`
(weight 4/13) gives `S >= 17 B0 / 26`. -/
theorem blend_005_r1 (S C B0 : Real) (h1 : B0 / 2 + 2 * C / 3 ≤ S) (h2 : B0 - 3 * C / 2 ≤ S) :
    17 * B0 / 26 ≤ S := by
  linarith

/-- Note 005, `r >= 3`: blending `S >= C + A` (weight 4/5) and `S >= r B0 - A - 4C` (weight 1/5)
gives `S >= 3 B0/5`, which exceeds `4 B0 / 7` for `B0 > 0`. -/
theorem blend_005_r3 (S C A B0 r : Real) (hA : 0 ≤ A) (hr : 3 ≤ r) (hB : 0 ≤ B0)
    (h1 : C + A ≤ S) (h2 : r * B0 - A - 4 * C ≤ S) : 3 * B0 / 5 ≤ S := by
  nlinarith

/-- Note 005: the closing numbers at `n = 60`: `B0 = m/4 - eta = 7 (2 eta)` and the Bill 4 gap
less need `m/8 - 13 eta/2` equals `eta`, for `m = 60 eta`. -/
theorem numbers_n60 (m η : Real) (hm : m = 60 * η) :
    m / 4 - η = 7 * (2 * η) ∧ m / 8 - 13 * η / 2 = m / 60 := by
  subst hm
  constructor <;> ring

/-- Note 005: `4 B0 / 7 = 8 eta` at `B0 = 14 eta`. -/
theorem four_B0_n60 (η : Real) : 4 * (14 * η) / 7 = 8 * η := by
  ring

/-- Note 007, `r = 0`: `1 : 2` blend of `S >= 4P - P1` and `S >= B0 - C + P1/4` gives
`S >= 2 B0/3` when `4P - P1/2 >= 2C`. -/
theorem blend_007_r0 (S P P1 C B0 : Real) (h1 : 4 * P - P1 ≤ S) (h2 : B0 - C + P1 / 4 ≤ S)
    (h3 : 2 * C ≤ 4 * P - P1 / 2) : 2 * B0 / 3 ≤ S := by
  linarith

/-- Note 007: the side condition `2C <= 4P - P1/2` follows from `P >= 2C/3`, `0 <= P1 <= P`,
`C >= 0`. -/
theorem side_007 (P P1 C : Real) (hC : 0 ≤ C) (hP : 2 * C / 3 ≤ P) (hP1 : P1 ≤ P) :
    2 * C ≤ 4 * P - P1 / 2 := by
  linarith

/-- Note 007, `r = 1`: `3 : 2` blend of `S >= B0/2 + 2C/3` and `S >= B0 - C` gives
`S >= 7 B0 / 10`. -/
theorem blend_007_r1 (S C B0 : Real) (h1 : B0 / 2 + 2 * C / 3 ≤ S) (h2 : B0 - C ≤ S) :
    7 * B0 / 10 ≤ S := by
  linarith

/-- Note 007, `r = 3`: `7 : 2` blend of `S >= C + A` and `S >= 3 B0 - A - 10C/3` gives
`S >= 2 B0 / 3` for `C, A >= 0`. -/
theorem blend_007_r3 (S C A B0 : Real) (hC : 0 ≤ C) (hA : 0 ≤ A) (h1 : C + A ≤ S)
    (h2 : 3 * B0 - A - 10 * C / 3 ≤ S) : 2 * B0 / 3 ≤ S := by
  linarith

/-- Note 007: the length inequality `3H/4 + x + 2 d0 + 3 v < 3F/4 - G/4` from
`H + 2 d0 + 3 v < T - G - x + P1/4`, `P1 <= H`, `T = 3 (F + G)/4`. -/
theorem length_007 (F G x H d0 v P1 T : Real) (hT : T = 3 * (F + G) / 4) (hP1 : P1 ≤ H)
    (h : H + 2 * d0 + 3 * v < T - G - x + P1 / 4) :
    3 * H / 4 + x + 2 * d0 + 3 * v < 3 * F / 4 - G / 4 := by
  subst hT
  linarith

/-- Note 007: the numbers at `n = 52`: `B0 = m/4 - eta = 12 eta`, `2 B0 / 3 = 8 eta`, and the
Bill 4 gap less need `m/8 - 13 eta/2` is `0`, for `m = 52 eta`. -/
theorem numbers_n52 (m η : Real) (hm : m = 52 * η) :
    m / 4 - η = 12 * η ∧ 2 * (12 * η) / 3 = 8 * η ∧ m / 8 - 13 * η / 2 = 0 := by
  subst hm
  refine ⟨?_, ?_, ?_⟩ <;> ring

/-- Notes 005 and 007: the levels at `n = 60` and `n = 52` are `67/156` and `58/135`. -/
theorem levels_60_52 :
    (9 * (60 : Real) - 4) / (3 * (7 * 60 - 4)) = 67 / 156 ∧
      (9 * (52 : Real) - 4) / (3 * (7 * 52 - 4)) = 58 / 135 := by
  constructor <;> norm_num

/-- Note 008 (r13): with `T = B/4 + 3 (G + K)/4`, `D = T - G - K - x` and
`(H - K) + 2 d0 + 3 v <= D`, the three excesses plus `T` are
`-(B - K)/4 - 3G/20 - v`, `-3v - 2 d0`, and at most `-2x - 4 d0 - 9 v`. -/
theorem excess_r13_008 (B G K x H d0 v D T : Real) (hT : T = B / 4 + 3 * (G + K) / 4)
    (hD : D = T - G - K - x) (hH : (H - K) + 2 * d0 + 3 * v ≤ D) :
    (-B + 2 * D + 2 * x - 2 * G / 5 - v + T = -(B - K) / 4 - 3 * G / 20 - v) ∧
      (-D - G - K - x - 3 * v - 2 * d0 + T = -3 * v - 2 * d0) ∧
      (-B + D + 2 * (H - K) + x - 3 * v + T ≤ -2 * x - 4 * d0 - 9 * v) := by
  subst hD hT
  refine ⟨?_, ?_, ?_⟩
  · ring
  · ring
  · linarith

/-- Note 008: the length chain. From `H - K + 2 d0 + 3 v < D = (B - G - K)/4 - x`, `d0, v >= 0`,
`K, G >= 0` and `G + K < B`: `x + G/2 + H + v + d0 < B`. -/
theorem length_008 (B G K x H d0 v : Real) (hG : 0 ≤ G) (hd : 0 ≤ d0) (hv : 0 ≤ v)
    (hGK : G + K < B) (h : (H - K) + 2 * d0 + 3 * v < (B - G - K) / 4 - x) :
    x + G / 2 + H + v + d0 < B := by
  linarith

/-- Note 008: `D <= B/4` when `G, K, x >= 0`. -/
theorem D_le_008 (B G K x : Real) (hG : 0 ≤ G) (hK : 0 ≤ K) (hx : 0 ≤ x) :
    (B - G - K) / 4 - x ≤ B / 4 := by
  linarith

/-- Note 008: `S >= sum T - 4C` with `sum T = B + 3 Sigma/4`. If `Sigma >= 4C` then `S >= B - C`,
and if `Sigma >= 16 C/3` (note 010) then `S >= B`. -/
theorem S_from_Sigma (S B Sg C : Real)
    (hS : B + 3 * Sg / 4 - 4 * C ≤ S) :
    (4 * C ≤ Sg → B - C ≤ S) ∧ (16 * C / 3 ≤ Sg → B ≤ S) := by
  constructor <;> intro h <;> linarith

/-- Note 008, `r = 0, 1`: blends of `S >= B - C` with `S >= 2C` (2:1) and with
`S >= B/2 + 2C/3` (2:3) give `2B/3` and `7B/10`. -/
theorem blend_008 (S C B : Real) (h0 : B - C ≤ S) :
    (2 * C ≤ S → 2 * B / 3 ≤ S) ∧ (B / 2 + 2 * C / 3 ≤ S → 7 * B / 10 ≤ S) := by
  constructor <;> intro h <;> linarith

/-- Note 008, `r = 3, 4`: blend of the crude root `S >= r B - A - c C` with `S >= C + A`
gives `S >= 2B/3` for `r = 3` (`c = 10/3`) and `r = 4` (`c = 4`), `A, C, B >= 0`. -/
theorem blend_008_r34 (S A C B : Real) (hA : 0 ≤ A) (hC : 0 ≤ C) (h2 : C + A ≤ S) :
    (3 * B - A - 10 * C / 3 ≤ S → 2 * B / 3 ≤ S) ∧ (4 * B - A - 4 * C ≤ S → 2 * B / 3 ≤ S) := by
  constructor <;> intro h <;> linarith

/-- Note 008: the C coefficient `1 - (5 - 2 (4 - r)/3) (2/(3r))` is `1/27` at `r = 3` and `1/6`
at `r = 4`. -/
theorem Ccoeff_008 :
    1 - (5 - 2 * (4 - (3 : Real)) / 3) * (2 / (3 * 3)) = 1 / 27 ∧
      1 - (5 - 2 * (4 - (4 : Real)) / 3) * (2 / (3 * 4)) = 1 / 6 := by
  constructor <;> norm_num

/-- Note 010: the local pays against `16 C_P / 3`: `A = 1`: `9 >= 8` at `C_P = 3/2`.
`A >= 4`: `8 >= 8`. `A = 2, q >= 2`: `4 + 4 >= 16/3`. `A = 3, q >= 2`: `6 + 4 >= 8`.
`q = 1, A = 3`: `6 + 4 >= 8`. `q = 1, A = 2`: `4 + 2 >= 16/3`. -/
theorem local_pays_010 :
    16 * (3 / 2 : Real) / 3 ≤ 9 ∧ 16 * (3 / 2 : Real) / 3 ≤ 8 ∧ 16 * (1 : Real) / 3 ≤ 4 + 4 ∧
      16 * (3 / 2 : Real) / 3 ≤ 6 + 4 ∧ 16 * (3 / 2 : Real) / 3 ≤ 6 + 4 ∧
      16 * (1 : Real) / 3 ≤ 4 + 2 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Note 011: `m/8 - 13 eta/2 + 3B/10 = (m - 34 eta)/5` for `B = m/4 - eta`. -/
theorem gap_011 (m η B : Real) (hB : B = m / 4 - η) :
    m / 8 - 13 * η / 2 + 3 * B / 10 = (m - 34 * η) / 5 := by
  subst hB
  ring

/-- Note 011: at `m = 34 eta`, `16 B/15 = 8 eta`. At `m = 44 eta`, `4 B/5 = 8 eta`. -/
theorem need_011 (m η B : Real) (hB : B = m / 4 - η) :
    (m = 34 * η → 16 * B / 15 = 8 * η) ∧ (m = 44 * η → 4 * B / 5 = 8 * η) := by
  subst hB
  constructor <;> intro h <;> subst h <;> ring

/-- Note 011: the second-branch blend `1/10 (B + 3Z - A) + 9/10 (G + A + Lam)` is at least
`B/10 + 9 (G + Lam)/10` for `Z, A >= 0`. -/
theorem bill1_second_011 (B Z A G Lam : Real) (hZ : 0 ≤ Z) (hA : 0 ≤ A) :
    B / 10 + 9 * (G + Lam) / 10 ≤ (B + 3 * Z - A) / 10 + 9 * (G + A + Lam) / 10 := by
  linarith

/-- Note 011: the literal blend `2/5 (B/4 + 3 (G + K)/4) + 3/5 (G + P)` is at least
`B/10 + 9 (G + Lam)/10` when `K = P - j'`, `Lam <= P - j'/2`, `j' >= 0`. -/
theorem bill1_literal_011 (B G K P j Lam : Real) (hj : 0 ≤ j) (hK : K = P - j)
    (hL : Lam ≤ P - j / 2) :
    B / 10 + 9 * (G + Lam) / 10 ≤ 2 * (B / 4 + 3 * (G + K) / 4) / 5 + 3 * (G + P) / 5 := by
  subst hK
  linarith

/-- Note 014: `m/8 - 13 eta/2 + 3B/4 = (5m - 116 eta)/16` for `B = m/4 - eta`, and at
`m = 24 eta` it equals `eta/4`. The other masks: `m/4 - 5 eta`, `3m/8 - 8 eta`,
`m/2 - 8 eta` equal `eta`, `eta`, `4 eta` at `m = 24 eta`. -/
theorem gap_014 (m η B : Real) (hB : B = m / 4 - η) :
    m / 8 - 13 * η / 2 + 3 * B / 4 = (5 * m - 116 * η) / 16 ∧
      (m = 24 * η → (5 * m - 116 * η) / 16 = η / 4 ∧ m / 4 - 5 * η = η ∧
        3 * m / 8 - 8 * η = η ∧ m / 2 - 8 * η = 4 * η) := by
  subst hB
  constructor
  · ring
  · intro h
    subst h
    refine ⟨?_, ?_, ?_, ?_⟩ <;> ring

/-- Note 012, `r = 1`: `8 : 3` blend of `S >= B - C/4` and `S >= B/2 + 2C/3` gives `19 B/22`,
which exceeds `4 B/5` for `B >= 0`. -/
theorem blend_012_r1 (S C B : Real) (hB : 0 ≤ B) (h1 : B - C / 4 ≤ S) (h2 : B / 2 + 2 * C / 3 ≤ S) :
    19 * B / 22 ≤ S ∧ 4 * B / 5 ≤ 19 * B / 22 := by
  constructor <;> linarith

/-- Note 012: three 010 literals and one 008 second: `sum T >= B + 15 C/4` when
`sum (G + K) >= 5 C`, so `S >= B - C/4`. -/
theorem S_r1_012 (S B Sg C : Real) (hS : B + 3 * Sg / 4 - 4 * C ≤ S) (h : 5 * C ≤ Sg) :
    B - C / 4 ≤ S := by
  linarith

/-- Note 012: local pays against `5 C_P` with `C_P <= 3/2` (`A = 1`, `A >= 4`) and `C_P <= 1`
for `A = 2`: `7.5 <= 8`, `7.5 <= 8`, `A = 2`: `5 <= 2*2 + 3`, `A = 3`: `7.5 <= 2*3 + 3`. -/
theorem local_pays_012 :
    5 * (3 / 2 : Real) ≤ 8 ∧ 5 * (1 : Real) ≤ 2 * 2 + 3 ∧ 5 * (3 / 2 : Real) ≤ 2 * 3 + 3 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- Note 012: the `r = 3` weights `w = 4/15`: `(11/15)/2 > 1/15` and
`2 w - (1 - w) = -1/5`. -/
theorem weights_012 :
    (1 : Real) / 15 < (11 / 15) / 2 ∧ 2 * (4 / 15 : Real) - (1 - 4 / 15) = -1 / 5 := by
  constructor <;> norm_num

/-- Levels at `n = 44, 34, 24`: `49/114`, `151/351`, `53/123`. -/
theorem levels_44_34_24 :
    (9 * (44 : Real) - 4) / (3 * (7 * 44 - 4)) = 49 / 114 ∧
      (9 * (34 : Real) - 4) / (3 * (7 * 34 - 4)) = 151 / 351 ∧
      (9 * (24 : Real) - 4) / (3 * (7 * 24 - 4)) = 53 / 123 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- Note 019: with `T = (B + 2G + 2K)/3`, `D = T - G - K - x` and `j_b + 2 d0 + 3 v <= D`,
the three excesses plus `T` are exactly `-2G/5 - v`, `-3v - 2 d0`, and at most
`-x - 2 d0 - 6 v`. -/
theorem excess_r13_019 (B G K x jb d0 v D T : Real) (hT : T = (B + 2 * G + 2 * K) / 3)
    (hD : D = T - G - K - x) (hH : jb + 2 * d0 + 3 * v ≤ D) :
    (-B + 2 * D + 2 * x - 2 * G / 5 - v + T = -2 * G / 5 - v) ∧
      (-D - G - x - K - 3 * v - 2 * d0 + T = -3 * v - 2 * d0) ∧
      (-B + D + jb + x - 3 * v + T ≤ -x - 2 * d0 - 6 * v) := by
  subst hD hT
  refine ⟨?_, ?_, ?_⟩
  · ring
  · ring
  · linarith

/-- Note 019: the length chain. From `H - K + 2 d0 + 3 v < D = (B - G - K)/3 - x`, `G, K, d0, v >= 0`
and `G + K < B`: `x + G/2 + H + v + d0 < B`. -/
theorem length_019 (B G K x H d0 v : Real) (hG : 0 ≤ G) (hd : 0 ≤ d0) (hv : 0 ≤ v)
    (hGK : G + K < B) (h : (H - K) + 2 * d0 + 3 * v < (B - G - K) / 3 - x) :
    x + G / 2 + H + v + d0 < B := by
  linarith

/-- Note 019: `D <= B/3` for `G, K, x >= 0`. -/
theorem D_le_019 (B G K x : Real) (hG : 0 ≤ G) (hK : 0 ≤ K) (hx : 0 ≤ x) :
    (B - G - K) / 3 - x ≤ B / 3 := by
  linarith

/-- Note 019: from `d + W <= H + j_b`, `2 d + 2 W - 2 H - j_b <= j_b`. -/
theorem overlap_019 (d W H jb : Real) (h : d + W ≤ H + jb) : 2 * d + 2 * W - 2 * H - jb ≤ jb := by
  linarith

/-- Note 018: literal failure forces `B > G + K + 3 j_b`, from `D > j_b` and `x >= 0`. -/
theorem B_forced_018 (B G K x jb : Real) (hx : 0 ≤ x) (h : jb < (B - G - K) / 3 - x) :
    G + K + 3 * jb < B := by
  linarith

/-- Note 016: the weights earn `r w + (4 - r) t = 1` at `(r, w, t) = (1, 1/2, 1/6), (2, 2/5, 1/10),
(3, 1/3, 0), (4, 1/4, 0)`. -/
theorem weights_016 :
    1 * (1 / 2 : Real) + (4 - 1) * (1 / 6) = 1 ∧ 2 * (2 / 5 : Real) + (4 - 2) * (1 / 10) = 1 ∧
      3 * (1 / 3 : Real) + (4 - 3) * 0 = 1 ∧ 4 * (1 / 4 : Real) + (4 - 4) * 0 = 1 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Note 016, `r = 4`: the local rows against `16 C_P / 3`. `A = 1`: `2 + 4 + 2 = 8` against
`C_P = 3/2`. `A = 2, q = 1`: `4 + 1 + 1/2` against `C_P = 1`. `A = 3, (2,1)`:
`6 + 3/2 + 1/2 = 8` against `C_P = 3/2` (tight). -/
theorem r4_rows_016 :
    16 * (3 / 2 : Real) / 3 ≤ 2 + 4 + 2 ∧ 16 * (1 : Real) / 3 ≤ 4 + 1 + 1 / 2 ∧
      16 * (3 / 2 : Real) / 3 ≤ 6 + 3 / 2 + 1 / 2 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- Note 016: at `n = 36` (`m = 36 eta`), `B = m/4 - eta = 8 eta`, so `S >= B` pays `8 eta`,
and the level is `40/93`. -/
theorem n36_016 (m η : Real) (hm : m = 36 * η) :
    m / 4 - η = 8 * η ∧ (9 * (36 : Real) - 4) / (3 * (7 * 36 - 4)) = 40 / 93 := by
  subst hm
  constructor
  · ring
  · norm_num

/-- Note 020: with `T = B/3 + 2(G + K)/3`, `D = T - G - K - x` and `(H - K) + 2 d0 + 3 v <= D`,
the nonzero line plus `T` is at most `-x - 4 d0 - 6 v` (the bulk and paired lines are those of
`excess_r13_019`). -/
theorem nonzero_020 (B G K x H d0 v D T : Real) (hT : T = B / 3 + 2 * (G + K) / 3)
    (hD : D = T - G - K - x) (hH : (H - K) + 2 * d0 + 3 * v ≤ D) :
    -B + D + (H - K) + x - 3 * v - 2 * d0 + T ≤ -x - 4 * d0 - 6 * v := by
  subst hD hT
  linarith

/-- Note 020, `r = 0`: `sum T = 4B/3 + 2 Sigma/3`, `Sigma >= 16C/3` gives `S >= 4B/3 - 4C/9`,
and the `9 : 2` blend with `S >= 2C` gives `S >= 12 B / 11`. -/
theorem r0_020 (S B Sg C : Real) (hS : 4 * B / 3 + 2 * Sg / 3 - 4 * C ≤ S) (hSg : 16 * C / 3 ≤ Sg)
    (h2 : 2 * C ≤ S) : 4 * B / 3 - 4 * C / 9 ≤ S ∧ 12 * B / 11 ≤ S := by
  constructor <;> linarith

/-- Note 020, `r = 1`: `Sigma >= 5C` gives `S >= 4B/3 - 2C/3`, and the `1 : 1` blend with
`S >= B/2 + 2C/3` gives `S >= 11 B / 12`. -/
theorem r1_020 (S B Sg C : Real) (hS : 4 * B / 3 + 2 * Sg / 3 - 4 * C ≤ S) (hSg : 5 * C ≤ Sg)
    (h2 : B / 2 + 2 * C / 3 ≤ S) : 4 * B / 3 - 2 * C / 3 ≤ S ∧ 11 * B / 12 ≤ S := by
  constructor <;> linarith

/-- Note 020: the single-Bill-4 gap with `B/3` per Bill 1 vertex is
`m/8 - 13 eta/2 + B = (3m - 60 eta)/8`, zero at `n = 20`. -/
theorem gap_020 (m η B : Real) (hB : B = m / 4 - η) :
    m / 8 - 13 * η / 2 + B = (3 * m - 60 * η) / 8 ∧ (m = 20 * η → (3 * m - 60 * η) / 8 = 0) := by
  subst hB
  constructor
  · ring
  · intro h
    subst h
    ring

/-- Notes 022, 023, 025: the weights earn at least `12/11` (022 earns `11/10`). Each row
`r w + (4 - r) t`. -/
theorem weights_022_023_025 :
    (1 * (1 / 2 : Real) + 3 * (1 / 5) = 11 / 10 ∧ 2 * (2 / 5 : Real) + 2 * (3 / 20) = 11 / 10 ∧
        3 * (1 / 3 : Real) + 1 * (1 / 10) = 11 / 10) ∧
      (12 / 11 ≤ 1 * (1 / 2 : Real) + 3 * (1 / 5) ∧ 12 / 11 ≤ 2 * (1 / 2 : Real) + 2 * (1 / 20) ∧
        12 / 11 ≤ 3 * (4 / 11 : Real) ∧ 12 / 11 ≤ 4 * (3 / 11 : Real) ∧ 12 / 11 ≤ 4 * (1 / 3 : Real)) ∧
      (12 / 11 ≤ 1 * (2 / 5 : Real) + 3 * (7 / 30) ∧ 12 / 11 ≤ 2 * (2 / 5 : Real) + 2 * (3 / 20) ∧
        12 / 11 ≤ 3 * (2 / 5 : Real) + 1 * 0 ∧ 12 / 11 ≤ 4 * (3 / 11 : Real) + 0 * 0) := by
  refine ⟨⟨?_, ?_, ?_⟩, ⟨?_, ?_, ?_, ?_, ?_⟩, ⟨?_, ?_, ?_, ?_⟩⟩ <;> norm_num

/-- Notes 023, 025: `eta = 3m/100`: `B = 22 eta / 3`, `12 B/11 = 8 eta`, `H/m = 43/25`
and the level `(9n - 4)/(3(7n - 4))` at `n = 100/3` is `37/86`. -/
theorem level_37_86 (m η B : Real) (hη : η = 3 * m / 100) (hB : B = m / 4 - η) :
    B = 22 * η / 3 ∧ 12 * B / 11 = 8 * η ∧ (7 : Real) / 4 - 3 / 100 = 43 / 25 ∧
      (9 * (100 / 3 : Real) - 4) / (3 * (7 * (100 / 3) - 4)) = 37 / 86 := by
  subst hη
  subst hB
  refine ⟨by ring, by ring, by norm_num, by norm_num⟩

/-- Note 025: with `T = (3B + 8 (G + K) - b)/11` and `D = T - G - K - x`, the three raw lines plus
`T` are `3T - B - 2K - 12G/5 - v`, `-3v - 2 d0`, `5 (G + K + 4b - B)/11 - 3v`. -/
theorem excess_r13_025 (B G K x b D T v d0 : Real) (hT : T = (3 * B + 8 * (G + K) - b) / 11)
    (hD : D = T - G - K - x) :
    (-B + 2 * D + 2 * x - 2 * G / 5 - v + T = 3 * T - B - 2 * K - 12 * G / 5 - v) ∧
      (-D - G - K - x - 3 * v - 2 * d0 + T = -3 * v - 2 * d0) ∧
      (-B + D + 2 * b + x - 3 * v + T = 5 * (G + K + 4 * b - B) / 11 - 3 * v) := by
  subst hD hT
  refine ⟨?_, ?_, ?_⟩ <;> ring

/-- Note 025: nonpositivity. With `B >= G + K + 4 b` and `G, b, v >= 0` the first line is
`<= -2G/5 - b - v <= 0` and the third is `<= 0`. -/
theorem nonpos_025 (B G K b v T : Real) (hT : T = (3 * B + 8 * (G + K) - b) / 11)
    (hB : G + K + 4 * b ≤ B) (hv : 0 ≤ v) :
    3 * T - B - 2 * K - 12 * G / 5 - v ≤ -2 * G / 5 - b - v ∧
      5 * (G + K + 4 * b - B) / 11 - 3 * v ≤ 0 := by
  subst hT
  constructor <;> linarith

/-- Note 025: `D <= 3B/11` and, if `D > b`, `B > G + K + 4 b`. -/
theorem D_025 (B G K x b : Real) (hG : 0 ≤ G) (hK : 0 ≤ K) (hb : 0 ≤ b) (hx : 0 ≤ x) :
    ((3 * B + 8 * (G + K) - b) / 11 - G - K - x ≤ 3 * B / 11) ∧
      (b < (3 * B + 8 * (G + K) - b) / 11 - G - K - x → G + K + 4 * b < B) := by
  constructor
  · linarith
  · intro h
    linarith

/-- Note 025, `r = 0`: the local row `8 (2A + 3 sum z + 4q) - 9 sum j >= 44 C_P`. `A = 2, q = 1`:
`64 - 18 = 46 >= 44`. `A = 1` (forced `z = 1`): `72 >= 66`. `A = 3`: `80 >= 66`. `A = 4`:
`8 (8 + 4) - 36 = 60 >= 44`. -/
theorem r0_local_025 :
    44 * (1 : Real) ≤ 8 * (2 * 2 + 4) - 9 * 2 ∧ 44 * (3 / 2 : Real) ≤ 8 * (2 + 3 + 4) ∧
      44 * (3 / 2 : Real) ≤ 8 * (2 * 3 + 4) ∧ 44 * (1 : Real) ≤ 8 * (2 * 4 + 4) - 9 * 4 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Notes 023 and 025, `A = 2, q = 1`, no `z`: the minimum row sums, with seconds paying
`5(1-w)/2` (a one) and `(1-w)/4` (an empty) and literals `3 - 5t` (023) or `3 - 6t` (025) and
`1 - t`. The values are `4 + 1/8`-or-better for 023 and `247/60, 9/2, 83/20, 4` for 025, each `>= 4`. -/
theorem rows_A2_025 :
    (2 * (3 - 6 * (7 / 30 : Real)) + (1 - 2 / 5) / 4 + (1 - 7 / 30) = 247 / 60) ∧
      (2 * (3 - 6 * (3 / 20 : Real)) + 2 * ((1 - 2 / 5) / 4) = 9 / 2) ∧
      (2 * (5 * (1 - 2 / 5 : Real) / 2) + (1 - 2 / 5) / 4 + 1 = 83 / 20) ∧
      (2 * (5 * (1 - 3 / 11 : Real) / 2) + 2 * ((1 - 3 / 11) / 4) = 4) ∧
      ((247 / 60 : Real) ≥ 4 ∧ (9 / 2 : Real) ≥ 4 ∧ (83 / 20 : Real) ≥ 4) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Note 025, `A = 3`, loads `(2, 1, 0, 0)`, `q = 1`: minimum sums `98/15, 25/4, 6, 70/11`, all
`>= 6 = 4 C_P` at `C_P = 3/2`. The values come from all-literal cost less the largest switch
savings. -/
theorem rows_A3_025 :
    (9 * (1 - 2 / 5 : Real) / 2 + 3 * (1 - 7 / 30) + 2 * (1 - 7 / 30) = 98 / 15) ∧
      (9 * (1 - 2 / 5 : Real) / 2 + 3 * (1 - 3 / 20) + (1 - 2 / 5) / 4 + (1 - 3 / 20) = 25 / 4) ∧
      (9 * (1 - 2 / 5 : Real) / 2 + 3 + 2 * ((1 - 2 / 5) / 4) = 6) ∧
      (9 * (1 - 3 / 11 : Real) / 2 + (3 * (1 - 3 / 11) + 2 * (3 / 11)) + 2 * ((1 - 3 / 11) / 4)
        = 70 / 11) ∧
      ((98 / 15 : Real) ≥ 6 ∧ (25 / 4 : Real) ≥ 6 ∧ (6 : Real) ≥ 6 ∧ (70 / 11 : Real) ≥ 6) := by
  refine ⟨?_, ?_, ?_, ?_, ⟨?_, ?_, ?_, ?_⟩⟩ <;> norm_num

/-- Note 031: the weights `(w, t) = (0, 1/3), (1/2, 5/18), (1/2, 1/6), (4/9, 0), (1/3, 0)` for
`r = 0..4` each earn `r w + (4 - r) t = 4/3`. Note 032: `w = 1/2` at `r = 3` earns `3/2`. -/
theorem weights_031 :
    0 * (0 : Real) + 4 * (1 / 3) = 4 / 3 ∧ 1 * (1 / 2 : Real) + 3 * (5 / 18) = 4 / 3 ∧
      2 * (1 / 2 : Real) + 2 * (1 / 6) = 4 / 3 ∧ 3 * (4 / 9 : Real) + 1 * 0 = 4 / 3 ∧
      4 * (1 / 3 : Real) + 0 * 0 = 4 / 3 ∧ 4 / 3 ≤ 3 * (1 / 2 : Real) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Note 031: at `eta = m/28`, `B = m/4 - eta = 6 eta`, `4B/3 = 8 eta`, and the level at `n = 28`
is `31/72`. -/
theorem n28_031 (m η : Real) (hm : m = 28 * η) :
    m / 4 - η = 6 * η ∧ 4 * (6 * η) / 3 = 8 * η ∧
      (9 * (28 : Real) - 4) / (3 * (7 * 28 - 4)) = 31 / 72 := by
  subst hm
  refine ⟨by ring, by ring, by norm_num⟩

/-- Note 031, `A = 2, q = 1`, no `z`: the minimum row sums `155/36, 25/6, 77/18, 13/3` for
`r = 1..4`, with seconds paying `5(1-w)/2` (a one) and `1/2` (an empty) and literals `3 - 5t` and
`1 - t`. All are at least `4`. -/
theorem rows_A2_031 :
    (5 / 4 + (3 - 5 * (5 / 18 : Real)) + 2 * (1 - 5 / 18) = 155 / 36) ∧
      (2 * (5 / 4 : Real) + 2 * (1 - 1 / 6) = 25 / 6) ∧
      (2 * (5 * (1 - 4 / 9 : Real) / 2) + 1 / 2 + 1 = 77 / 18) ∧
      (2 * (5 * (1 - 1 / 3 : Real) / 2) + 2 * (1 / 2) = 13 / 3) ∧
      ((155 / 36 : Real) ≥ 4 ∧ (25 / 6 : Real) ≥ 4 ∧ (77 / 18 : Real) ≥ 4 ∧ (13 / 3 : Real) ≥ 4) := by
  refine ⟨?_, ?_, ?_, ?_, ⟨?_, ?_, ?_, ?_⟩⟩ <;> norm_num

/-- Note 032: `w = 1/2` at `r = 3`: the two loaded seconds pay `5/4 + 5/4` and the other vertices
`1/2 + 1`, total `4`. A second empty at `r = 1` costs `1/2 + 58/18 + 13/18 > 4`. -/
theorem rows_032 :
    5 / 4 + 5 / 4 + 1 / 2 + 1 = (4 : Real) ∧ (4 : Real) < 1 / 2 + 58 / 18 + 13 / 18 ∧
      (4 : Real) < 5 / 4 + 29 / 18 + 26 / 18 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- Note 031, `A = 1` and `A = 3` totals against `4 C_P`: `A = 1` literal loaded `4` plus three
empties at `2/3`: `6`. `A = 3`, `(2,1,0,0)`: `3 + 2 + 1/2 + 1/2 = 6`. Both equal
`4 * (3/2)`, tight. -/
theorem A1_A3_031 :
    4 + 3 * (2 / 3 : Real) = 4 * (3 / 2) ∧ 3 + 2 + 1 / 2 + 1 / 2 = (4 : Real) * (3 / 2) := by
  constructor <;> norm_num

/-- Note 035, one weight rule: `w = (20 - r)/48`, `t = (16 - r)/48` earn `4/3` for every `r`. -/
theorem weights_035 (r : Real) :
    r * ((20 - r) / 48) + (4 - r) * ((16 - r) / 48) = 4 / 3 := by
  ring

/-- Note 035, the placement row: with `s1 = 5(1-w)/2`, `s0 = 1/2`, `l1 = 3 - 5t`, `l0 = 1 - t`
the total lower bound minus `4` equals `(2 r (4-r) + (28 - 3r) a)/96`. -/
theorem row_035 (r a : Real) :
    a * (5 * (1 - (20 - r) / 48) / 2) + (r - a) * (1 / 2) + (2 - a) * (3 - 5 * ((16 - r) / 48)) +
        (2 - r + a) * (1 - (16 - r) / 48) - 4 =
      (2 * r * (4 - r) + (28 - 3 * r) * a) / 96 := by
  ring

/-- Note 035, the row is nonnegative for `0 <= r <= 4` and `a >= 0`. -/
theorem row_nonneg_035 (r a : Real) (hr0 : 0 ≤ r) (hr4 : r ≤ 4) (ha : 0 ≤ a) :
    0 ≤ (2 * r * (4 - r) + (28 - 3 * r) * a) / 96 := by
  have h1 : 0 ≤ r * (4 - r) := mul_nonneg hr0 (by linarith)
  have h2 : 0 ≤ (28 - 3 * r) * a := mul_nonneg (by linarith) ha
  apply div_nonneg _ (by norm_num)
  nlinarith

/-- Note 035, the numeric table for `r = 0..4`: `(w, t)` and the constant `2 r (4-r)/96`. -/
theorem table_035 :
    (20 - 0 : Real) / 48 = 5 / 12 ∧ (16 - 0 : Real) / 48 = 1 / 3 ∧
    (20 - 1 : Real) / 48 = 19 / 48 ∧ (16 - 1 : Real) / 48 = 5 / 16 ∧
    (20 - 2 : Real) / 48 = 3 / 8 ∧ (16 - 2 : Real) / 48 = 7 / 24 ∧
    (20 - 3 : Real) / 48 = 17 / 48 ∧ (16 - 3 : Real) / 48 = 13 / 48 ∧
    (20 - 4 : Real) / 48 = 1 / 3 ∧ (16 - 4 : Real) / 48 = 1 / 4 ∧
    2 * 1 * (4 - 1 : Real) / 96 = 1 / 16 ∧ 2 * 2 * (4 - 2 : Real) / 96 = 1 / 12 ∧
    2 * 3 * (4 - 3 : Real) / 96 = 1 / 16 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Note 035, the side bounds: `w <= 2/5` for `r >= 1`, `t <= 1/3` for `r >= 0`, hence
`5(1-w) >= 3`, `3(1-t) >= 2`, and the `A = 3` total `5(1-w) + 3(1-t) + 1 >= 6`. -/
theorem bounds_035 (r : Real) (hr : 1 ≤ r) :
    (20 - r) / 48 ≤ 2 / 5 ∧ (16 - r) / 48 ≤ 1 / 3 ∧ 3 ≤ 5 * (1 - (20 - r) / 48) ∧
      2 ≤ 3 * (1 - (16 - r) / 48) ∧
      6 ≤ 5 * (1 - (20 - r) / 48) + 3 * (1 - (16 - r) / 48) + 1 := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> linarith

/-- Note 033, the abstract tail exponents at `(m, p, Y) = (28, 50, 14) k`: amplitude `27k`, mass
`-12k` gives `4 * 27 - 12 = 96`. Below `27k - h` the second moment gives `2(27k - h) + 42k =
96k - 2h`. -/
theorem fourth_033 (k h : Real) :
    4 * (27 * k) - 12 * k = 96 * k ∧ 2 * (27 * k - h) + 42 * k = 96 * k - 2 * h := by
  constructor <;> ring

/-- Note 033, above `27k + h` take `D = 2k + h/2` with `0 < h <= k`: the tail exponent
`max (98k - D) (92k + D)` equals `96k - h/2`, a saving of `h/2`. -/
theorem tail_033 (k h : Real) (h0 : 0 < h) (hh : h ≤ k) :
    max (98 * k - (2 * k + h / 2)) (92 * k + (2 * k + h / 2)) = 96 * k - h / 2 := by
  have e1 : 98 * k - (2 * k + h / 2) = 96 * k - h / 2 := by ring
  rw [e1]
  apply max_eq_left
  linarith

/-- Note 033, for `D < 2k` the first tail term exceeds `96k`, for `D >= 2k` the second is at least
`94k`. -/
theorem tail_cases_033 (k D : Real) :
    (D < 2 * k → 96 * k < 98 * k - D) ∧ (2 * k ≤ D → 94 * k ≤ 92 * k + D) := by
  constructor <;> intro h <;> linarith

/-- Note 036, at `(R, Y) = (22, 14) k` the zero term costs `8k + D`, which exceeds the dangerous
`10k` exactly when `D > 2k`. -/
theorem zero_term_036 (k D : Real) :
    (22 * k - 14 * k = 8 * k) ∧ (10 * k < 8 * k + D ↔ 2 * k < D) := by
  constructor
  · ring
  · constructor <;> intro h <;> linarith

/-- Note 037, clean chart `p = 50k`, `M = 28k`, `Y = 14k`: `v = p - Y = 36k`, `2v + M = 2p`, and the
digit tests need `2v + M - 2 = 100k - 2`. -/
theorem chart_037 (k : Real) :
    50 * k - 14 * k = 36 * k ∧ 2 * (36 * k) + 28 * k = 2 * (50 * k) ∧
      2 * (36 * k) + 28 * k - 2 = 100 * k - 2 := by
  refine ⟨?_, ?_, ?_⟩ <;> ring

/-- Notes 037 and 038, the raw fourth exponents: middle `68k + 16k + 11k = 95k`, both tails at `D = 3k`
cost `max (98k - 3k) (92k + 3k) = 95k`, and `95k < 96k` for `k > 0`. -/
theorem fourth_037 (k : Real) (hk : 0 < k) :
    68 * k + 16 * k + 11 * k = 95 * k ∧ max (98 * k - 3 * k) (92 * k + 3 * k) = 95 * k ∧
      95 * k < 96 * k := by
  refine ⟨by ring, ?_, by linarith⟩
  have e1 : 98 * k - 3 * k = 95 * k := by ring
  have e2 : 92 * k + 3 * k = 95 * k := by ring
  rw [e1, e2, max_self]

/-- Note 038, the full-support exponent `v + t - 2M <= 2 (v - M)` iff `t <= v`. -/
theorem support_038 (v t M : Real) : v + t - 2 * M ≤ 2 * (v - M) ↔ t ≤ v := by
  constructor <;> intro h <;> linarith

/-- Notes 033 and 037, the spike mass convention: amplitude `27k` with fourth exponent `E` gives mass
exponent `E - 108k`. At `E = 96k` this is `-12k` (033). At `E = 95k` it is `-13k`, not `-14k`. -/
theorem spike_mass_037 (k : Real) :
    96 * k - 4 * (27 * k) = -(12 * k) ∧ 95 * k - 4 * (27 * k) = -(13 * k) := by
  constructor <;> ring

/-- Note 044, loaded example in k units: `B = 6, G = 2, K = 1, x = 0` gives `T = (B + 2G + 2K)/3 = 4`,
`D = T - G - K - x = 1`, `3 + D = 5 - D = 4`, and `4B/3 = 8`. -/
theorem loaded_044 :
    ((6 : Real) + 2 * 2 + 2 * 1) / 3 = 4 ∧ ((6 : Real) + 2 * 2 + 2 * 1) / 3 - 2 - 1 - 0 = 1 ∧
      3 + (1 : Real) = 4 ∧ 5 - (1 : Real) = 4 ∧ 4 * (6 : Real) / 3 = 8 := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Note 044, the paired and nonzero savings `3 + D` and `5 - D` cannot both exceed `4`, so no `D`
gives a saving above `4`. -/
theorem no_gain_044 (D : Real) : min (3 + D) (5 - D) ≤ 4 := by
  rcases le_total D 1 with h | h
  · exact le_trans (min_le_left _ _) (by linarith)
  · exact le_trans (min_le_right _ _) (by linarith)

/-- Note 041, `A = M + Y - p/2 - h - d/2 - l + s`, `v = p - Y + l - e`, `N = n - W - e + s` with
`n = M - h - d`: `A + v - N = p/2 + d/2 + W`. -/
theorem price_041 (M Y p h d l s e W : Real) :
    (M + Y - p / 2 - h - d / 2 - l + s) + (p - Y + l - e) - ((M - h - d) - W - e + s) =
      p / 2 + d / 2 + W := by
  ring

/-- Note 043, with `delta = 1_{c > 0}`, `v = p - Y + l - e - delta`, `N = n - e + s`:
`A + v - N = p/2 + d/2 - delta`, so `p/2 + d/2 + O(1)`. -/
theorem price_043 (M Y p h d l s e delta : Real) :
    (M + Y - p / 2 - h - d / 2 - l + s) + (p - Y + l - e - delta) - ((M - h - d) - e + s) =
      p / 2 + d / 2 - delta := by
  ring

/-- Note 040, the `A = 2` row minima minus `4`: `155/36 - 4 = 11/36`, `25/6 - 4 = 1/6`,
`77/18 - 4 = 5/18`, `13/3 - 4 = 1/3`, and the LP ceilings `4/3, 16/11, 39/25, 29/18, 8/5`
all at least `4/3`. -/
theorem lantern_040 :
    (155 / 36 - 4 : Real) = 11 / 36 ∧ (25 / 6 - 4 : Real) = 1 / 6 ∧ (77 / 18 - 4 : Real) = 5 / 18 ∧
      (13 / 3 - 4 : Real) = 1 / 3 ∧ (4 / 3 : Real) ≤ 16 / 11 ∧ (4 / 3 : Real) ≤ 39 / 25 ∧
      (4 / 3 : Real) ≤ 29 / 18 ∧ (4 / 3 : Real) ≤ 8 / 5 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Note 040, the level at `n = 20` is `22/51`, and the chart `M + Y + p + D` at `D = 3k` is `95k`
while `M + Y + p + 2D` is `98k`. -/
theorem n20_040 (k : Real) :
    (9 * (20 : Real) - 4) / (3 * (7 * 20 - 4)) = 22 / 51 ∧
      28 * k + 14 * k + 50 * k + 3 * k = 95 * k ∧ 28 * k + 14 * k + 50 * k + 2 * (3 * k) = 98 * k := by
  refine ⟨by norm_num, by ring, by ring⟩

/-- Note 047, the cubic mass bound: `N >= 3^{10k}` gives `N^{-3} <= 3^{-30k}`, and `-30k + 16k =
-14k`. The raw amplitude is `17k + 10k = 27k`, and the uniform fourth bound gives `95k - 108k =
-13k` (so the `-14k` needs the cubic). -/
theorem cubic_mass_047 (k : Real) :
    -(30 * k) + 16 * k = -(14 * k) ∧ 17 * k + 10 * k = 27 * k ∧
      95 * k - 4 * (27 * k) = -(13 * k) := by
  refine ⟨?_, ?_, ?_⟩ <;> ring

/-- Note 047, the two-entry case: `2v + h - 2M - 2h = 2(v - M) - h`. -/
theorem two_entry_047 (v h M : Real) : 2 * v + h - 2 * M - 2 * h = 2 * (v - M) - h := by
  ring

/-- Note 048, the local series identity `(1-Y)/(1-XY) = sum (XY)^n (1-Y)` in truncated form:
`(sum_{n<N} (XY)^n (1-Y)) (1 - XY) = (1 - Y)(1 - (XY)^N)`. -/
theorem local_series_048 (X Y : Real) (N : Nat) :
    (∑ n ∈ Finset.range N, (X * Y) ^ n * (1 - Y)) * (1 - X * Y) = (1 - Y) * (1 - (X * Y) ^ N) := by
  rw [← Finset.sum_mul]
  have h := geom_sum_mul_neg (X * Y) N
  calc (∑ n ∈ Finset.range N, (X * Y) ^ n) * (1 - Y) * (1 - X * Y)
      = ((∑ n ∈ Finset.range N, (X * Y) ^ n) * (1 - X * Y)) * (1 - Y) := by ring
    _ = (1 - Y) * (1 - (X * Y) ^ N) := by rw [h]; ring

/-- Note 048, shortenings `(1 + n, n + eps)` are `n (1,1) + (1,0)` or `n (1,1) + (1,1)`, and the charge
`a + 3b` for shortenings `(a + b, b)` gains `b` against `a + 4b`. -/
theorem charge_048 (a b : Real) (n : Nat) :
    (1 + (n : Real), (n : Real) + 0) = ((n : Real) * 1 + 1, (n : Real) * 1 + 0) ∧
      (1 + (n : Real), (n : Real) + 1) = ((n : Real) * 1 + 1, (n : Real) * 1 + 1) ∧
      (a + 4 * b) - (a + 3 * b) = b := by
  refine ⟨?_, ?_, by ring⟩
  · exact Prod.ext (by ring) (by ring)
  · exact Prod.ext (by ring) (by ring)

/-- Note 050, `n = 24`: level `(9n-4)/(3(7n-4)) = 53/123`, `B = m/4 - eta = 5 eta` at `m = 24 eta`,
and four vertices at `2B/5` give `8B/5 = 8 eta`. -/
theorem level_050 (m η : Real) (hm : m = 24 * η) :
    (9 * (24 : Real) - 4) / (3 * (7 * 24 - 4)) = 53 / 123 ∧ m / 4 - η = 5 * η ∧
      4 * (2 * (m / 4 - η) / 5) = 8 * η := by
  subst hm
  refine ⟨by norm_num, by ring, by ring⟩

/-- Note 050, direct failure: `X = G + x`, `G = 2e + 3Z`, `T = (B + G + P)/2 + R` and
`X + H + 2 d0 < T` give `x + H + 2 d0 + e - R + 3Z/2 < (B + P)/2`. -/
theorem direct_failure_050 (B G P R X x H d0 e Z : Real) (hG : G = 2 * e + 3 * Z) (hX : X = G + x)
    (h : X + H + 2 * d0 < (B + G + P) / 2 + R) :
    x + H + 2 * d0 + e - R + 3 * Z / 2 < (B + P) / 2 := by
  subst hX hG
  linarith

/-- Note 050, with `P <= H` and the failure inequality, `H < B`. -/
theorem H_lt_B_050 (B P H x d0 e R Z : Real) (hx : 0 ≤ x) (hd : 0 ≤ d0) (hZ : 0 ≤ Z) (hR : R ≤ e)
    (hP : P ≤ H) (h : x + H + 2 * d0 + e - R + 3 * Z / 2 < (B + P) / 2) : H < B := by
  linarith

/-- Note 050, `2T - B - H <= G + 2R` when `P <= H`, `T = (B + G + P)/2 + R`. -/
theorem two_T_050 (B G P H R : Real) (hP : P ≤ H) :
    2 * ((B + G + P) / 2 + R) - B - H ≤ G + 2 * R := by
  linarith

/-- Note 050, each right side of the three tests dominates `G + 2R`, where `G = 2e + 3Z`,
`R = (3 F1 + F3)/4`, `F = F1 + F3`, `F1 <= Z <= e`, `F <= e`, `F1, F3 >= 0`. -/
theorem tests_050 (e Z F1 F3 : Real) (h1 : 0 ≤ F1) (h3 : 0 ≤ F3) (hZ : F1 ≤ Z) (hZe : Z ≤ e)
    (hF : F1 + F3 ≤ e) :
    (2 * e + 3 * Z) + 2 * ((3 * F1 + F3) / 4) ≤ 2 * e + 6 * Z + 2 * (F1 + F3) ∧
      (2 * e + 3 * Z) + 2 * ((3 * F1 + F3) / 4) ≤ 3 * e + 4 * Z ∧
      (2 * e + 3 * Z) + 2 * ((3 * F1 + F3) / 4) ≤ 4 * e + 2 * Z + (F1 + F3) := by
  refine ⟨?_, ?_, ?_⟩ <;> linarith

/-- Note 050, literal local payment `.6 (2e + 3z + q) + .8 R >= 1.2 e + 1.8 z + .5` for `q >= 1`,
`R >= 0`. -/
theorem payment_050 (e z q R : Real) (hq : 1 ≤ q) (hR : 0 ≤ R) :
    (6 / 10) * (2 * e + 3 * z + q) + (8 / 10) * R ≥ (12 / 10) * e + (18 / 10) * z + 1 / 2 := by
  linarith

end ConferenceNotes.Round13.Island1
