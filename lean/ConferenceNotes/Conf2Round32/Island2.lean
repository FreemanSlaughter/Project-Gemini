import Mathlib

namespace Conf2Round32.Island2

/-- The triple-moment density difference `D(b, s, x)` from the `r32_cross` exchange. -/
def tripleD (b s x : ℝ) : ℝ :=
  -12 * ((1 - b - s) * b * s + (1 - s + 2 * b) * x * (s - x))

/-- The mixed difference of `D` in `b` and `x` equals `-24 u h (s - 2x - h)`. Every term that
depends on only one of `b` and `x` cancels. -/
theorem tripleD_mixed_difference (b s x u h : ℝ) :
    tripleD (b + u) s (x + h) - tripleD (b + u) s x - tripleD b s (x + h) + tripleD b s x
      = -24 * u * h * (s - 2 * x - h) := by
  unfold tripleD
  ring

/-- The mixed difference is strictly negative for `u, h > 0` and `2x + h < s`. -/
theorem tripleD_mixed_difference_neg (b s x u h : ℝ) (hu : 0 < u) (hh : 0 < h)
    (hs : 2 * x + h < s) :
    tripleD (b + u) s (x + h) - tripleD (b + u) s x - tripleD b s (x + h) + tripleD b s x < 0 := by
  rw [tripleD_mixed_difference]
  have h1 : 0 < s - 2 * x - h := by linarith
  have h2 : 0 < u * h * (s - 2 * x - h) := by positivity
  nlinarith

/-- The two scalar comparisons requested in `r32_cross`: `5/27 < 41509/156250` and
`10/27 < 11137/15625`. -/
theorem r32_cross_scalar_gates :
    (5 / 27 : ℚ) < 41509 / 156250 ∧ (10 / 27 : ℚ) < 11137 / 15625 := by
  norm_num

/-- The scalar targets of `r32_touch`: the auxiliary-density budget `3 (2/7) < 1`, the box mass
`8 * 2 * 50000 * (2 w) / 27 = 8/27` for `w = 1/200000`, and `81/25 + 512001/2000000 < 4`. -/
theorem r32_touch_budget_gates :
    3 * ((2 : ℚ) / 7) < 1 ∧ 8 * 2 * 50000 * (2 * ((1 : ℚ) / 200000)) / 27 = 8 / 27 ∧
    (81 : ℚ) / 25 + 512001 / 2000000 < 4 := by
  norm_num

/-- The strict descent gain in `r32_touch`: with `d = 1/20000` and `w = d/10`, the quantity
`1000 w^3 * 24 d * (2 d) * (3 d - 2 w)` equals `21 / 10^25`. -/
theorem r32_touch_gain :
    let d : ℚ := 1 / 20000
    let w : ℚ := d / 10
    1000 * w ^ 3 * (24 * d) * (2 * d) * (3 * d - 2 * w) = 21 / 10 ^ 25 := by
  norm_num

/-- Red control: with five dyadic bins instead of seven the bound becomes `t p(t) <= 2/5`, and
`3 (2/5) >= 1`, so the removal budget fails, as the note says. -/
theorem r32_touch_five_bins_fail : ¬ (3 * ((2 : ℚ) / 5) < 1) := by
  norm_num

/-- The weight `w(x) = 4 x (1 - x)` used in the `r32_upair` price argument. -/
def upairW (x : ℝ) : ℝ := 4 * x * (1 - x)

/-- The star-triangle identity: `w x + w y + w z - w (1 - x - y - z) = 8 (x y + x z + y z)`. -/
theorem upairW_identity (x y z : ℝ) :
    upairW x + upairW y + upairW z - upairW (1 - x - y - z) = 8 * (x * y + x * z + y * z) := by
  unfold upairW
  ring

/-- The price rollup of `r32_upair` in units of `10^-15`: the four prices sum to
`695839189866835`, so the total is `0.695839189866835`, below `0.696`. -/
theorem r32_upair_price_rollup :
    (179203668483765 + 200176527335594 + 255759661541248 + 60699332506228 : ℕ) = 695839189866835 ∧
    (695839189866835 : ℚ) / 10 ^ 15 < 696 / 1000 := by
  norm_num

/-- The floor implications: from `U + 4P/3 > 989/375`, `U <= 2` gives `P > 239/500`, and `P = 0`
forces `U > 989/375 > 2.637`. -/
theorem r32_upair_floors (U P : ℝ) (h : (989 / 375 : ℝ) < U + 4 * P / 3) :
    (U ≤ 2 → (239 / 500 : ℝ) < P) ∧ (P = 0 → (2.637 : ℝ) < U) := by
  constructor
  · intro hU; linarith
  · intro hP; subst hP; norm_num at h ⊢; linarith

/-- The coefficient cancellation in `r32_five`: a share lying in `d` of the `r` pairs above half has
coefficient `-1 + (4 - d) - (r - d) = 3 - r`, independent of `d`. -/
theorem r32_five_coefficient (r d : ℤ) : -1 + (4 - d) - (r - d) = 3 - r := by
  ring

/-- The six-price sum of `r32_five` is below `10471/10000`. -/
theorem r32_five_price_sum :
    (52353856647998869 : ℚ) / 50000000000000000 < 10471 / 10000 := by
  norm_num

/-- The floor of `r32_five`: from `U - 2 - (61/50)(1 - P) > -10471/10000` it follows that
`U + 61 P / 50 > 2.1729`, and `U <= 2` gives `P > 1729/12200`. -/
theorem r32_five_floor (U P : ℝ) (h : U - 2 - (61 / 50) * (1 - P) > -(10471 / 10000)) :
    (21729 / 10000 : ℝ) < U + 61 * P / 50 ∧ (U ≤ 2 → (1729 / 12200 : ℝ) < P) := by
  constructor
  · linarith
  · intro hU; linarith

/-- Red controls for `r32_five`: the earlier red `140428766294621/125000000000000` exceeds `87/125`,
and the `(24, 96)` red `63119120405262619/50000000000000000` exceeds `10471/10000`. -/
theorem r32_five_red_controls :
    (87 : ℚ) / 125 < 140428766294621 / 125000000000000 ∧
    (10471 : ℚ) / 10000 < 63119120405262619 / 50000000000000000 := by
  norm_num

/-- The `r32_bins` height gates, in units of `10^-8`: the four upper endpoints of the height
intervals are below `3`, so a prime-free density on the first five consecutive odd modes fits
under cap `3`, and the first lower endpoint exceeds the red value `2.946125`. -/
theorem r32_bins_height_gates :
    (294612568 : ℚ) / 10 ^ 8 < 3 ∧ (39945466 : ℚ) / 10 ^ 8 < 3 ∧
    (188064716 : ℚ) / 10 ^ 8 < 3 ∧ (177955994 : ℚ) / 10 ^ 8 < 3 ∧
    (2946125 : ℚ) / 10 ^ 6 < 294612567 / 10 ^ 8 ∧ (294612568 : ℚ) / 10 ^ 8 < 2946126 / 10 ^ 6 := by
  norm_num

/-- The cubic sign-sum identity from `r32_inkcross`: the alternating sum over the signs of `e`,
`u`, `h` of `(d ± e ± u ± h)^3` equals `48 e u h`. -/
theorem inkcross_cubic_signsum (d e u h : ℝ) :
    (d + e + u + h) ^ 3 - (d - e + u + h) ^ 3 - (d + e - u + h) ^ 3 - (d + e + u - h) ^ 3
      + (d - e - u + h) ^ 3 + (d - e + u - h) ^ 3 + (d + e - u - h) ^ 3
      - (d - e - u - h) ^ 3 = 48 * e * u * h := by
  ring

/-- The seven-price sum of `r32_seven` is below `15/16`, and the width-`1/12` red value
`1483391751080127/10^15` exceeds `15/16`. -/
theorem r32_seven_price_sum :
    (5827046315223869021284504973 : ℚ) / 6250000000000000000000000000 < 15 / 16 ∧
    (15 : ℚ) / 16 < 1483391751080127 / 1000000000000000 := by
  norm_num

/-- The floor of `r32_seven`: from `U - 2 - 5 (1 - P) / 4 > -15/16` it follows that
`U + 5 P / 4 > 37/16`, and `U <= 2` gives `P > 1/4`. -/
theorem r32_seven_floor (U P : ℝ) (h : U - 2 - 5 * (1 - P) / 4 > -(15 / 16)) :
    (37 / 16 : ℝ) < U + 5 * P / 4 ∧ (U ≤ 2 → (1 / 4 : ℝ) < P) := by
  constructor
  · linarith
  · intro hU; linarith

/-- The three price sums of `r32_eleven`, in millionths: `888382`, `1054589` and `1209825`, which
lie below the budgets `889000`, `1055000` and `1210000`. -/
theorem r32_eleven_price_sums :
    (398946 + 10 + 255112 + 234314 : ℕ) = 888382 ∧ 888382 < 889000 ∧
    (398946 + 10 + 255112 + 234314 + 166207 : ℕ) = 1054589 ∧ 1054589 < 1055000 ∧
    (398946 + 10 + 255112 + 234314 + 166207 + 155236 : ℕ) = 1209825 ∧ 1209825 < 1210000 := by
  norm_num

/-- The floors of `r32_eleven`: from `U - 2 - 5 (1 - P) / 4 > -D` and `U <= 2` it follows that
`P > 1 - 4 D / 5`. For `D = 0.889`, `1.055`, `1.21` this gives `P > 0.2888`, `0.156`, `0.032`. -/
theorem r32_eleven_floors (U P D : ℝ) (h : U - 2 - 5 * (1 - P) / 4 > -D) (hU : U ≤ 2) :
    1 - 4 * D / 5 < P := by
  linarith

/-- The three instances of the floor for the budgets `889/1000`, `1055/1000` and `121/100`. -/
theorem r32_eleven_floor_values :
    1 - 4 * ((889 : ℚ) / 1000) / 5 = 2888 / 10000 ∧ 1 - 4 * ((1055 : ℚ) / 1000) / 5 = 156 / 1000 ∧
    1 - 4 * ((121 : ℚ) / 100) / 5 = 32 / 1000 := by
  norm_num

/-- The two-bit variance identity: `(x^2 + y^2 - x y) / 4 - (x^2 + y^2) / 8 = (x - y)^2 / 8`. -/
theorem r32_eleven_variance (x y : ℝ) :
    (x ^ 2 + y ^ 2 - x * y) / 4 - (x ^ 2 + y ^ 2) / 8 = (x - y) ^ 2 / 8 := by
  ring

/-- The successive price sums of `r32_thirteen` in millionths: `808339`, `957172`, `1097629` and
`1234385`, below the budgets `810000`, `960000`, `1100000` and `1240000`. -/
theorem r32_thirteen_price_sums :
    (369211 + 234836 + 204292 : ℕ) = 808339 ∧ 808339 < 810000 ∧
    (369211 + 234836 + 204292 + 148833 : ℕ) = 957172 ∧ 957172 < 960000 ∧
    (369211 + 234836 + 204292 + 148833 + 140457 : ℕ) = 1097629 ∧ 1097629 < 1100000 ∧
    (369211 + 234836 + 204292 + 148833 + 140457 + 136756 : ℕ) = 1234385 ∧ 1234385 < 1240000 := by
  norm_num

/-- The four floor values of `r32_thirteen`: with budgets `0.81`, `0.96`, `1.1`, `1.24` the floor
`1 - 4 D / 5` is `0.352`, `0.232`, `0.12`, `0.008`. -/
theorem r32_thirteen_floor_values :
    1 - 4 * ((81 : ℚ) / 100) / 5 = 352 / 1000 ∧ 1 - 4 * ((96 : ℚ) / 100) / 5 = 232 / 1000 ∧
    1 - 4 * ((11 : ℚ) / 10) / 5 = 12 / 100 ∧ 1 - 4 * ((124 : ℚ) / 100) / 5 = 8 / 1000 := by
  norm_num

/-- Red controls for `r32_thirteen`: the `015` red `2796004452497003873953342595437/(9 * 10^30)`
exceeds `0.297`, and the new red margin is negative. -/
theorem r32_thirteen_red_controls :
    (297 : ℚ) / 1000 < 2796004452497003873953342595437 / (9 * 10 ^ 30) ∧
    (-24898262459143089133428366541196285483 : ℚ) / 13500000000000000000000000000000000000000 < 0 := by
  norm_num

/-- The `r32_wave` ten-mode height gates, in units of `10^-8`: all nine upper endpoints are below
`3.970864`, and the first lower endpoint `397086370` exceeds the red value `3.970863`. -/
theorem r32_wave_j10_gates :
    (397086371 : ℚ) / 10 ^ 8 < 3970864 / 10 ^ 6 ∧ (359423536 : ℚ) / 10 ^ 8 < 3970864 / 10 ^ 6 ∧
    (54682341 : ℚ) / 10 ^ 8 < 3970864 / 10 ^ 6 ∧ (171116205 : ℚ) / 10 ^ 8 < 3970864 / 10 ^ 6 ∧
    (393231235 : ℚ) / 10 ^ 8 < 3970864 / 10 ^ 6 ∧ (363369840 : ℚ) / 10 ^ 8 < 3970864 / 10 ^ 6 ∧
    (194286138 : ℚ) / 10 ^ 8 < 3970864 / 10 ^ 6 ∧ (241018213 : ℚ) / 10 ^ 8 < 3970864 / 10 ^ 6 ∧
    (229712259 : ℚ) / 10 ^ 8 < 3970864 / 10 ^ 6 ∧
    (3970863 : ℚ) / 10 ^ 6 < 397086370 / 10 ^ 8 := by
  norm_num

/-- The scalar perturbation implication: for real `n`, `b`, `h`, `r` with `n b < 1`, if
`r <= b (1 + h + n r)` then `r <= b (1 + h) / (1 - n b)`. -/
theorem scalar_perturbation (n b h r : ℝ)
    (hnb : n * b < 1) (hrb : r ≤ b * (1 + h + n * r)) :
    r ≤ b * (1 + h) / (1 - n * b) := by
  have hpos : 0 < 1 - n * b := by linarith
  rw [le_div_iff₀ hpos]
  nlinarith

/-- The ladder of sufficient zero-prime caps in `r32_wave` for `J = 5, ..., 11` is strictly
increasing, the first ten lie below cap `4`, and the `J = 11` value `4.202308` lies above it. -/
theorem r32_wave_cap_ladder :
    (2926058 : ℚ) / 10 ^ 6 < 3100995 / 10 ^ 6 ∧ (3100995 : ℚ) / 10 ^ 6 < 3336586 / 10 ^ 6 ∧
    (3336586 : ℚ) / 10 ^ 6 < 3532731 / 10 ^ 6 ∧ (3532731 : ℚ) / 10 ^ 6 < 3754239 / 10 ^ 6 ∧
    (3754239 : ℚ) / 10 ^ 6 < 3970864 / 10 ^ 6 ∧ (3970864 : ℚ) / 10 ^ 6 < 4 ∧
    (4 : ℚ) < 4202308 / 10 ^ 6 := by
  norm_num

/-- The `r32_oddspan` sufficient caps for `D = 7, 9, 11, 13, 15` are strictly increasing and all
below `2.31`. -/
theorem r32_oddspan_ladder :
    (1712187 : ℚ) / 10 ^ 6 < 1897519 / 10 ^ 6 ∧ (1897519 : ℚ) / 10 ^ 6 < 2063030 / 10 ^ 6 ∧
    (2063030 : ℚ) / 10 ^ 6 < 2190112 / 10 ^ 6 ∧ (2190112 : ℚ) / 10 ^ 6 < 2301165 / 10 ^ 6 ∧
    (2301165 : ℚ) / 10 ^ 6 < 231 / 100 := by
  norm_num

/-- The cumulative savings of `r32_overlap` applied to the `r32_thirteen` sums, in millionths:
`806475`, `952611`, `1090366`, `1224551`, below `807000`, `954000`, `1092000`, `1225000`. -/
theorem r32_overlap_price_sums :
    (808339 - 1864 : ℕ) = 806475 ∧ 806475 < 807000 ∧ (957172 - 4561 : ℕ) = 952611 ∧ 952611 < 954000 ∧
    (1097629 - 7263 : ℕ) = 1090366 ∧ 1090366 < 1092000 ∧
    (1234385 - 9834 : ℕ) = 1224551 ∧ 1224551 < 1225000 := by
  norm_num

/-- The floor values of `r32_overlap`: with budgets `0.807`, `0.954`, `1.092`, `1.225` the floor
`1 - 4 D / 5` is `0.3544`, `0.2368`, `0.1264`, `0.02`. -/
theorem r32_overlap_floor_values :
    1 - 4 * ((807 : ℚ) / 1000) / 5 = 3544 / 10000 ∧ 1 - 4 * ((954 : ℚ) / 1000) / 5 = 2368 / 10000 ∧
    1 - 4 * ((1092 : ℚ) / 1000) / 5 = 1264 / 10000 ∧ 1 - 4 * ((1225 : ℚ) / 1000) / 5 = 2 / 100 := by
  norm_num

/-- The scalar min identity: for `L t = max t (-3 t)` and `p, q >= 0`,
`L p + L (-q) - L (p - q) = 4 min p q`. -/
theorem r32_overlap_min_identity (p q : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q) :
    max p (-3 * p) + max (-q) (-3 * -q) - max (p - q) (-3 * (p - q)) = 4 * min p q := by
  rcases le_total p q with h | h
  · rw [min_eq_left h, max_eq_left (by linarith), max_eq_right (by linarith),
      max_eq_right (by linarith)]
    ring
  · rw [min_eq_right h, max_eq_left (by linarith), max_eq_right (by linarith),
      max_eq_left (by linarith)]
    ring

/-- The `r32_inkrates` budget at `M = 4` and `N = 64`: `9 M N^(-3/2) = 9/128`, since
`64^(3/2) = 512`. -/
theorem r32_inkrates_budget : 9 * (4 : ℚ) / 512 = 9 / 128 := by
  norm_num

/-- At cap four and `N = 64`, `2 M N^(sqrt 2 - 7/2)` is below `1/720`. -/
theorem r32_inkband_example :
    2 * (4 : ℝ) * (64 : ℝ) ^ (Real.sqrt 2 - 7 / 2) < 1 / 720 := by
  have hs : Real.sqrt 2 ≤ 17 / 12 := by
    rw [Real.sqrt_le_left (by norm_num)]; norm_num
  have h64 : (64 : ℝ) = 2 ^ (6 : ℝ) := by norm_num
  have h1 : (64 : ℝ) ^ (Real.sqrt 2 - 7 / 2) = (2 : ℝ) ^ (6 * (Real.sqrt 2 - 7 / 2)) := by
    rw [h64, ← Real.rpow_mul (by norm_num)]
  have h2 : (2 : ℝ) ^ (6 * (Real.sqrt 2 - 7 / 2)) ≤ (2 : ℝ) ^ (-(25 : ℝ) / 2) := by
    apply Real.rpow_le_rpow_of_exponent_le (by norm_num)
    linarith
  have h3 : ((2 : ℝ) ^ (-(25 : ℝ) / 2)) ^ 2 = 1 / 2 ^ 25 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
    norm_num
  have hpos : 0 < (2 : ℝ) ^ (-(25 : ℝ) / 2) := by positivity
  rw [h1]
  have h4 : ((2 : ℝ) ^ (-(25 : ℝ) / 2)) < 1 / 5760 := by
    by_contra hcon
    replace hcon := not_lt.mp hcon
    have : (1 / 5760 : ℝ) ^ 2 ≤ ((2 : ℝ) ^ (-(25 : ℝ) / 2)) ^ 2 := by
      apply pow_le_pow_left₀ (by norm_num) hcon
    rw [h3] at this
    norm_num at this
  nlinarith

/-- The tail and low-mode gates of `r32_inkband` and the sufficient comparison `512 * 1.414 > 720`. -/
theorem r32_inkband_scalar_gates :
    (21103512309 : ℚ) / 11312000000 < 187 / 100 ∧ (1 : ℚ) / 25 + 187 / 100 < 2 ∧
    (720 : ℚ) < 512 * (1414 / 1000) := by
  norm_num

/-- The scalar comparisons of `r32_noisyrates`: `8 / (1 - 5/144) < 9`, `77 < 12463/160 < 78`, and
`450069975531/4040000000 + 1/16 < 112`. -/
theorem r32_noisyrates_scalar_gates :
    (8 : ℚ) / (1 - 5 / 144) < 9 ∧ (77 : ℚ) < 12463 / 160 ∧ (12463 : ℚ) / 160 < 78 ∧
    (450069975531 : ℚ) / 4040000000 + 1 / 16 < 112 := by
  norm_num

/-- The density budgets of `r32_quiet`: `4/7 < 1` and `27/56 < 1`. -/
theorem r32_quiet_budgets : (4 : ℚ) / 7 < 1 ∧ (27 : ℚ) / 56 < 1 := by
  norm_num

/-- The partial-fraction identity of `r32_quiet`: for `m >= 7`,
`(4 / (m^2 - 16) - 4 / (m^2 - 4)) / 8 = 6 / ((m^2 - 4) (m^2 - 16))`. -/
theorem r32_quiet_partial_fraction (m : ℝ) (hm : 7 ≤ m) :
    (4 / (m ^ 2 - 16) - 4 / (m ^ 2 - 4)) / 8 = 6 / ((m ^ 2 - 4) * (m ^ 2 - 16)) := by
  have h1 : m ^ 2 - 4 ≠ 0 := by nlinarith
  have h2 : m ^ 2 - 16 ≠ 0 := by nlinarith
  field_simp
  ring

/-- The `r32_cellcs` rollup: the seven absolute integral bounds, in millionths, sum to
`7439507922`; adding the signed integral `1434` (in whole units) and halving gives
`C = 4436753961 / 10^6`. -/
theorem r32_cellcs_rollup :
    (2736473029 + 3217994157 + 1233686068 + 225361349 + 24457655 + 1499129 + 36535 : ℕ)
      = 7439507922 ∧
    ((7439507922 : ℚ) / 10 ^ 6 + 1434) / 2 = 4436753961 / 10 ^ 6 := by
  norm_num

/-- The bracket gates of `r32_cellcs`: `2.253674 < 9999 / C < 2.26`, and `(9999 - 2 C) / 8565 >
0.131405` at cap two, for `C = 4436753961 / 10^6`. -/
theorem r32_cellcs_gates :
    (2253674 : ℚ) / 10 ^ 6 < 9999 / (4436753961 / 10 ^ 6) ∧
    (9999 : ℚ) / (4436753961 / 10 ^ 6) < 226 / 100 ∧
    (131405 : ℚ) / 10 ^ 6 < (9999 - 2 * (4436753961 / 10 ^ 6)) / 8565 := by
  norm_num

/-- The scalar checks of `r32_sharpcube`: `19652/39375 < 1/2` and
`1/6200 < 343/2097152 < 1/6000`. -/
theorem r32_sharpcube_scalar_gates :
    (19652 : ℚ) / 39375 < 1 / 2 ∧ (1 : ℚ) / 6200 < 343 / 2097152 ∧
    (343 : ℚ) / 2097152 < 1 / 6000 := by
  norm_num

/-- The decay gate of `r32_inkaxis`: `3 (68/25)^12 (14.8/135)^6 < 0.9`, and the power-five variant
exceeds `0.9`. Here `14.8/135 = 74/675`. -/
theorem r32_inkaxis_decay_gate :
    3 * ((68 : ℚ) / 25) ^ 12 * (74 / 675) ^ 6 < 9 / 10 ∧
    (9 : ℚ) / 10 < 3 * ((68 : ℚ) / 25) ^ 12 * (74 / 675) ^ 5 := by
  norm_num

/-- The scalar checks of `r32_lastlog`: the triple and quadruple density costs `33/64` and `1/8`
sum to `41/64 < 1`, and the scaled matrix row bound satisfies `60500/7637 < 9`. -/
theorem r32_lastlog_scalar_gates :
    (33 : ℚ) / 64 + 1 / 8 = 41 / 64 ∧ (41 : ℚ) / 64 < 1 ∧ (60500 : ℚ) / 7637 < 9 := by
  norm_num

end Conf2Round32.Island2
