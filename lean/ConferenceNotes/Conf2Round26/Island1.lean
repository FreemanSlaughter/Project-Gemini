import Mathlib

/-!
# Round 26, Island 1 (Quorum-Trellis)

Finite rational gates only.  External inputs are stated in each docstring.
-/

namespace Conf2Round26Island1Quorum

/-- Echo's six-factor gates (R26 room note 001, `r26_six`): the five rational inequalities, and
the total negative charge exceeds `.0009007`, hence `.0008516598`.  Cell enumeration and the
integer realization are external. -/
theorem six_factor_gates :
    (67 : ℚ) / 10 * (272 / 1000) < 185 / 100 ∧ (185 : ℚ) / 100 < 69 / 10 * (2711 / 10000) ∧
    (67 : ℚ) / 10 * (19 / 1000) < 15 / 100 ∧
    2 * ((14 : ℚ) / 8) * (272 / 1000) * (11 / 10) ^ 2 / 12 < 1 / 10 ∧
    (9007 : ℚ) / 10 ^ 7 < 185 / 100 * (18735 / 10 ^ 8) + 67 / 10 * (8271 / 10 ^ 8) ∧
    (8516598 : ℚ) / 10 ^ 10 < 9007 / 10 ^ 7 := by
  norm_num

/-- Echo's 18-cell gates (R26 room note 003): the ten-cell charge exceeds the tightened CB25 009
value and the old ceiling, and the three reserve products stay below `(1/5, 9/5, 9/5)`.
The cell enumeration and the reserve integrals are external. -/
theorem eighteen_cell_gates :
    (8516598 : ℚ) / 10 ^ 10 <
      (14 : ℚ) / 100 - 400863402 / 10 ^ 10 - 99059496291 / 10 ^ 12 ∧
    (14 : ℚ) / 100 - 400863402 / 10 ^ 10 - 99059496291 / 10 ^ 12 = 854163509 / 10 ^ 12 ∧
    (854163509 : ℚ) / 10 ^ 12 < 43353563847 / 50000000000000 ∧
    (32 : ℚ) / 5 * (22 / 1000) < 1 / 5 ∧ (32 : ℚ) / 5 * (385 / 10000) < 9 / 5 ∧
    (32 : ℚ) / 5 * (275 / 1000) < 9 / 5 := by
  norm_num

/-- Chorus's net-test gates (R26 room note 006). Net charge stays above `.000895`, hence above
`.000854163509`.  The law, the replay script and the integrals are external. -/
theorem net_test_gates :
    (1816527 : ℚ) / 10 ^ 6 < 185 / 100 ∧
    (185 : ℚ) / 100 < 67 / 10 * (271 / 1000) + 185 / 100 * (156 / 1000) ∧
    67 / 10 * (1 / 10) + 185 / 100 * (52 / 100 + (14 / 8) * (158 / 1000) * (14 / 10) ^ 2 / 12)
      < (173 : ℚ) / 100 ∧
    (895 : ℚ) / 10 ^ 6 <
      90075 / 10 ^ 8 - 185 / 100 * (285 / 10 ^ 8 + 18 / 10 ^ 9) ∧
    (854163509 : ℚ) / 10 ^ 12 < 895 / 10 ^ 6 := by
  norm_num

/-- Echo's joint-sign rational end (R26 room note 008). -/
theorem joint_sign_rational_end :
    ((1 : ℚ) + 997840 + 12572781 + 637692) / 10 ^ 10 = 14208314 / 10 ^ 10 ∧
    ((1 : ℚ) + 997840 + 12572781 + 637692) / 10 ^ 10 < 16738492 / 10 ^ 10 := by
  norm_num

/-- Coefficient step as printed: `|q-u-v+c| <= 12` holds on the stated boxes. -/
theorem second_difference_bound (c q u v : ℝ) (hc : -3 ≤ c ∧ c ≤ 1) (hq : -3 ≤ q ∧ q ≤ 1)
    (hu : -1 ≤ u ∧ u ≤ 3) (hv : -1 ≤ v ∧ v ≤ 3) : |q - u - v + c| ≤ 12 := by
  rw [abs_le]; constructor <;> linarith [hc.1, hc.2, hq.1, hq.2, hu.1, hu.2, hv.1, hv.2]

/-- Missing-hypothesis catch: with `c in [-3,1]` and `u in [-1,3]` the first difference is only
bounded by `6`, and `6` is attained.  With `c in [-1,3]` the stated bound `4` holds. -/
theorem first_difference_bound :
    (∀ c u : ℝ, -3 ≤ c → c ≤ 1 → -1 ≤ u → u ≤ 3 → |u - c| ≤ 6) ∧
    (|(3 : ℝ) - (-3)| = 6) ∧
    (∀ c u : ℝ, -1 ≤ c → c ≤ 3 → -1 ≤ u → u ≤ 3 → |u - c| ≤ 4) := by
  refine ⟨?_, by norm_num [abs_of_pos], ?_⟩
  · intro c u h1 h2 h3 h4; rw [abs_le]; constructor <;> linarith
  · intro c u h1 h2 h3 h4; rw [abs_le]; constructor <;> linarith

/-- Echo's cubic-order scalar targets (R26 room note 010). -/
theorem cubic_order_scalars (x : ℝ) :
    (1 + x) * (1 - x) ^ 2 = 1 - x - x ^ 2 + x ^ 3 ∧
    (5011586441055453181031634207123 : ℚ) / 12500000000000000000000000000000000000 <
      (2 / 3125) ^ 2 ∧
    (1 : ℚ) + 498920 + 4190927 + 1998102 + 72157 + 6400000 = 13160107 ∧
    (13160107 : ℚ) < 16738492 := by
  refine ⟨by ring, by norm_num, by norm_num, by norm_num⟩

/-- Chorus's reference-price gates (R26 room note 011): the shortfall and the 5.571 cap. -/
theorem reference_price_gates :
    (14 : ℚ) / 100 - 400863402 / 10 ^ 10 - 99767258769 / 10 ^ 12 = 146401031 / 10 ^ 12 ∧
    (14 : ℚ) / 100 - 99767258769 / 10 ^ 12 = 40232741231 / 10 ^ 12 ∧
    (400863402 : ℚ) / 10 ^ 10 < 40232741231 / 10 ^ 12 ∧
    4571 / 1000 * (188104964 / 10 ^ 12) <
      (14 : ℚ) / 100 - 400863402 / 10 ^ 10 - 99053773573 / 10 ^ 12 ∧
    (14 : ℚ) / 100 - 400863402 / 10 ^ 10 - 99053773573 / 10 ^ 12 <
      4572 / 1000 * (188104964 / 10 ^ 12) := by
  norm_num

/-- Chorus's rebate gates (R26 room note 014). -/
theorem rebate_gates :
    (4 : ℚ) * (393083957 / 10 ^ 10) > 15 / 100 ∧ (15 : ℚ) / 100 > 67 / 10 * (19 / 1000) ∧
    (4 : ℚ) * (4 / 100) < 148 / 525 ∧
    max (max (17613889 / 12000000 : ℚ) (181652666945 / 10 ^ 11)) (183725494859 / 10 ^ 11)
      < 185 / 100 ∧
    (99766003022 : ℚ) / 10 ^ 12 + 4 * (40011263 / 10 ^ 12) + 400863402 / 10 ^ 10
      = 140012388274 / 10 ^ 12 ∧
    (99927437289 : ℚ) / 10 ^ 12 + 4 / 100 < 14 / 100 ∧
    (99926048074 : ℚ) / 10 ^ 12 - (14 / 100 - 400863402 / 10 ^ 10) = 12388274 / 10 ^ 12 ∧
    (14 : ℚ) / 100 - 99927437289 / 10 ^ 12 = 40072562711 / 10 ^ 12 := by
  refine ⟨by norm_num, by norm_num, by norm_num, ?_, by norm_num, by norm_num, by norm_num,
    by norm_num⟩
  rw [max_lt_iff, max_lt_iff]
  refine ⟨⟨by norm_num, by norm_num⟩, by norm_num⟩

/-- Corrected joint-sign total (R26 room note 016) and the visible-part numerator sum. -/
theorem visible_strip_totals :
    ((1 : ℚ) + 1496760 + 12572781 + 637692) / 10 ^ 10 = 14707234 / 10 ^ 10 ∧
    (14707234 : ℚ) / 10 ^ 10 < 16738492 / 10 ^ 10 ∧
    (1423542644 + 119989456 + 22522258 + 3369657 + 268844 + 13498 + 4216 + 11390 + 28333 +
      65287 + 139797 + 278485 + 513216 + 864507 + 1280390 + 1334136 + 646290 + 1 : ℚ) =
      1574872405 ∧ (1574872405 : ℚ) < 1673849200 := by
  norm_num

/-- Toggle gate: `.561461 (2/125) b + .000010 < .01 b` for real `b >= .99`. -/
theorem toggle_gate (b : ℝ) (hb : 0.99 ≤ b) :
    0.561461 * (2 / 125) * b + 0.00001 < 0.01 * b := by
  nlinarith

/-- Rime's Contract B (R26 note 017): the `H_8` rational gate. External: `Q_lo`, `L_ub`
enclosures and the Rosser-Schoenfeld prime counts. -/
theorem h8_rational_gate :
    let w : ℚ := 29153 / 2500000
    let d : ℚ := 1 / 60000
    let ρ : ℚ := 654153 / 2500000
    ρ = 1 / 4 + w ∧ 600 * w + 180 * d < 7 ∧ 320 * w + 90 * d < 4 ∧ 68 * w + 14 * d < 1 ∧
    280 * w + 20 * d < 4 ∧
    8 < ρ * (383237763 / 12500000 - 1039 / 50000000) ∧
    ρ * (383237763 / 12500000 - 1039 / 50000000) < 8 + 1 / 20 ∧
    ρ * (3053610357 / 100000000) < 8 ∧
    (1203 * 10 ^ 12 - 34 * 10 ^ 12 - 2 : ℤ) = 1168999999999998 := by
  norm_num

/-- Rime's Contract A (R26 note 017): the rational and power gates of the `c_0 < 34` chain.
The real `exp` and `log` links to these powers are external to this theorem. -/
theorem c0_chain_rational_gates :
    (24091 : ℚ) / 31250 + 11 / 125000 + 162063 / 10 ^ 6 = 933063 / 10 ^ 6 ∧
    (44360 / 44359 : ℚ) * (933063 / 10 ^ 6 + 93461 / 10 ^ 6 + 232943 / 250000 + 92313 / 200000) /
      (420489 / 500000) ≤ 1438751 / 500000 ∧
    ((304899 : ℚ) / 125000) ^ 12 < 44360 ∧
    10000 < (1 + (107 : ℚ) / 120 + ((107 : ℚ) / 120) ^ 2 / 2 + ((107 : ℚ) / 120) ^ 3 / 6) ^ 12 ∧
    ((2053151 : ℚ) / 10 ^ 6) ^ 4 ≤ 355397 / 20000 ∧
    3 * (173287 / 250000 : ℚ) + 629339 / 10 ^ 6 = 2708783 / 10 ^ 6 ∧
    1 + (1 / (5438751 / 500000 : ℚ)) * (1 + (3 / 2) / (5438751 / 500000)) <
      (69 / 50) / (1 + (2708783 / 10 ^ 6) / (5438751 / 500000)) ∧
    (69 / 50 : ℚ) * (10001 / 10000) * (355397 / 20000) *
      (1 + (1438751 / 500000 + 1 / 10000) / 8) < 34 := by
  norm_num

/-- Chorus's width-integral scalar gates (R26 room note 018). -/
theorem width_gates :
    let P : ℚ := 99053773573 / 10 ^ 12
    let N : ℚ := 188104964 / 10 ^ 12
    (40379805 : ℚ) / 10 ^ 9 < 14 / 100 - P - 3 * N ∧
    14 / 100 - P - 3 * N = 40381911535 / 10 ^ 12 ∧
    (14 : ℚ) / 100 - P - 3 * N < 40382878 / 10 ^ 9 ∧
    4919 / 1000 * N < 14 / 100 - P - 40020915 / 10 ^ 9 ∧
    14 / 100 - P - 40020915 / 10 ^ 9 < 4920 / 1000 * N ∧
    (40072562711 : ℚ) / 10 ^ 12 - 40020915 / 10 ^ 9 = 51647711 / 10 ^ 12 := by
  norm_num

/-- Derivative sign for the width integral: `2r - (3a-1)p/a - 2q < 0` when `a > 1`, `r > 0`,
`p >= r`, `q >= 0`. -/
theorem width_derivative_sign (a r p q : ℝ) (ha : 1 < a) (hr : 0 < r) (hp : r ≤ p) (hq : 0 ≤ q) :
    2 * r - (3 * a - 1) * p / a - 2 * q < 0 := by
  have ha0 : 0 < a := by linarith
  have h1 : (3 * a - 1) * p / a = 3 * p - p / a := by field_simp
  have h2 : p / a < p := by
    rw [div_lt_iff₀ ha0]; nlinarith
  rw [h1]
  nlinarith

/-- Chorus's +19.97 gates (R26 room note 021 and 022). -/
theorem plus1997_and_full_gates :
    (1997 : ℚ) / 100 * (926351885 / 10 ^ 10) < 185 / 100 ∧
    (185 : ℚ) / 100 < 20 * (926351885 / 10 ^ 10) ∧
    20 * (4 / 100 : ℚ) < 1 ∧
    1 < (185 : ℚ) / 100 * (173 / 100) * (1 / (424 / 100) + 1 / 7) ∧
    (9231614963 : ℚ) / 6000000000 < 154 / 100 ∧ (154 : ℚ) / 100 < 181652666945 / 10 ^ 11 ∧
    (181652666945 : ℚ) / 10 ^ 11 < 185 / 100 ∧
    (985 : ℚ) / 1000 * (40020915 / 10 ^ 9) < 394330499699 / 10 ^ 13 ∧
    (394330499699 : ℚ) / 10 ^ 13 < 3943497205589 / 10 ^ 14 ∧
    (3943497205589 : ℚ) / 10 ^ 14 =
      14 / 100 - 99766003022 / 10 ^ 12 - 1997 / 100 * (40011263 / 10 ^ 12) ∧
    (3943497205589 : ℚ) / 10 ^ 14 < 40020915 / 10 ^ 9 ∧
    (39161580796 : ℚ) + 99248309708 = 138409890504 ∧ (138409890504 : ℚ) < 140000000000 ∧
    (14 : ℚ) / 100 - 138409890504 / 10 ^ 12 = 1590109496 / 10 ^ 12 ∧
    (561461 : ℚ) / 10 ^ 6 / 63 + 4 / 10 ^ 6 < 9 / 1000 := by
  norm_num

/-- Echo's label-transfer gates (R26 room note 028). -/
theorem label_transfer_gates :
    (1 : ℚ) / 16 ^ 2 * (8 / 7) = 1 / 224 ∧ (1 : ℚ) / 256 < 1 / 224 ∧
    (40020915000 : ℚ) + 99053773573 + 188104964 = 139262793537 ∧
    (139262793537 : ℚ) < 140000000000 := by
  norm_num

/-- Chorus's two divisor windows (R26 room note 030): admissibility inequalities of both rows. -/
theorem divisor_windows :
    -- row 1: u in (.499, .515], delta = .0151, f = .031
    (515 : ℚ) / 1000 < 1 / 2 + 151 / 10000 ∧
    (1 : ℚ) / 10000 < (1 - 42 * (151 / 10000)) / 4 ∧
    min (1 / 10 - 7 * (151 / 10000) / 5) (1 / 2 - 19 * (151 / 10000)) - 1 / 10000
      = 7876 / 100000 ∧
    (31 : ℚ) / 1000 < 499 / 1000 - 7 / 15 ∧
    (303 : ℚ) / 10000 < 31 / 1000 ∧ 31 / 1000 + (1 : ℚ) / 70 < 7876 / 100000 ∧
    -- row 2: u in (.515, .5231], delta = .02311, f = .0464
    (5231 : ℚ) / 10000 < 1 / 2 + 2311 / 100000 ∧
    (1 : ℚ) / 10000 < (1 - 42 * (2311 / 100000)) / 4 ∧
    min (1 / 10 - 7 * (2311 / 100000) / 5) (1 / 2 - 19 * (2311 / 100000)) - 1 / 10000
      = 6081 / 100000 ∧
    (464 : ℚ) / 10000 < 515 / 1000 - 7 / 15 ∧
    (4632 : ℚ) / 100000 < 464 / 10000 ∧ 464 / 10000 + (1 : ℚ) / 70 < 6081 / 100000 ∧
    -- the final margin
    (40381911535 : ℚ) / 10 ^ 12 - 39824 / 10 ^ 6 = 557911535 / 10 ^ 12 ∧
    (0 : ℚ) < 557911535 / 10 ^ 12 := by
  norm_num

/-- Rime's `delta = 1/7` continuum gate bundle (R26 room note 032): the eight pointwise gates
(nine inequalities) and the integral gate `< -1/2` with the red value `-11/20` still below it.
The `g`-enclosures, trig brackets and Lebesgue sums are external inputs. -/
theorem continuum_d17_synergy_gates :
    let g17 : ℚ := 139617 / 500000
    let g16 : ℚ := 158919 / 500000
    let g15 : ℚ := 1839 / 5000
    let g14 : ℚ := 216773 / 500000
    let g27 : ℚ := 473553 / 10 ^ 6
    let g13 : ℚ := 517639 / 10 ^ 6
    let g37 : ℚ := 57321 / 10 ^ 5
    let g12 : ℚ := 585787 / 10 ^ 6
    let c4 : ℚ := 11589 / 500000
    let nc6 : ℚ := 317 / 10 ^ 6
    0 < 2 * (4 / 5) - 3 * g13 ∧ c4 < -(4 / 5) + 3 * g17 + 1 / 5 ∧
    c4 < -(2 / 5) - g12 / 2 + 3 * g17 + 1 / 10 ∧ c4 < 3 * g17 - g12 ∧ c4 < 2 * g17 ∧
    2 * g14 < 4 / 5 + 1 / 5 ∧ 0 < -6 * (4 / 5) + 3 * (g37 + 4 * g17) ∧
    0 < -10 * (4 / 5) + 10 * (1 / 5) + 4 * (g27 + 5 * g17) ∧
    0 < -15 * (4 / 5) + 35 * (1 / 5) + 35 * g17 ∧
    -(4 / 5) + 3 * g16 + 1 / 5 = 176757 / 500000 ∧ 2 * g14 = 216773 / 250000 ∧
    -2 * (4 / 5) + 4 * (1 / 5) + 7 * g15 = 8873 / 5000 ∧
    -10 * (4 / 5) + 10 * (1 / 5) + 24 * g16 + nc6 = 1628429 / 10 ^ 6 ∧
    -(4 / 5 : ℚ) + 18707 / 250000 + 4463 / 10 ^ 6 * (176757 / 500000) +
      105983 / 500000 * (216773 / 250000) + 18163 / 10 ^ 6 * (8873 / 5000) +
      1 / 14400 * (1628429 / 10 ^ 6) < -1 / 2 ∧
    (-11 / 20 : ℚ) < -(4 / 5) + 18707 / 250000 + 4463 / 10 ^ 6 * (176757 / 500000) +
      105983 / 500000 * (216773 / 250000) + 18163 / 10 ^ 6 * (8873 / 5000) +
      1 / 14400 * (1628429 / 10 ^ 6) := by
  intro g17 g16 g15 g14 g27 g13 g37 g12 c4 nc6
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num [g17, g16, g15, g14, g27, g13, g37, g12, c4, nc6]

/-- Echo's tensor gates (R26 room note 033). -/
theorem tensor_gates :
    (1 + (21 : ℚ) / 15) ^ 2 = 144 / 25 ∧ (144 : ℚ) / 25 < 5919 / 1000 ∧
    (5919 : ℚ) / 1000 < (1 + 19 / 13) ^ 2 ∧
    (14 : ℚ) / 100 - 40020915 / 10 ^ 9 - 99053773573 / 10 ^ 12 - (119 / 25) * (188104964 / 10 ^ 12)
      = 748294959 / 25000000000000 := by
  norm_num

/-- Echo's support scalar steps (R26 room note 033). -/
theorem support_scalar_steps :
    (∀ s i : ℝ, 0 ≤ i → i ≤ s → 2 * (s - i) ≤ 2 * s - i) ∧
    (∀ m : ℝ, 0 ≤ m → 3 * (1 + 17 * m ^ 2) ^ 2 ≤ 867 * (m + 1) ^ 4) := by
  refine ⟨fun s i hi _ => by linarith, fun m hm => ?_⟩
  have h : 1 + 17 * m ^ 2 ≤ 17 * (m + 1) ^ 2 := by nlinarith
  have h0 : 0 ≤ 1 + 17 * m ^ 2 := by positivity
  have h2 := pow_le_pow_left₀ h0 h 2
  nlinarith [h2]

/-- Chorus's polygon constraints at `A = 1/21`, `B = 10/21 - xi` (R26 room note 034). -/
theorem polygon_constraints (ξ : ℚ) (h0 : 0 < ξ) (h1 : ξ < 1 / 105) :
    7 / 15 < 10 / 21 - ξ ∧ 1 / 21 + 2 * (10 / 21 - ξ) < 1 ∧
    12 * (1 / 21) + 7 * (10 / 21 - ξ) < 4 ∧ 20 * (1 / 21) + 19 * (10 / 21 - ξ) < 10 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith

/-- For arbitrary `A, B`, the first and third upper constraints give `21 (A + B) < 11`,
which excludes `.524`; and the numerical gate separating 68.910 from 68.909. -/
theorem polygon_exclusion (A B : ℚ) (h1 : A + 2 * B < 1) (h3 : 20 * A + 19 * B < 10) :
    21 * (A + B) < 11 ∧ A + B < 524 / 1000 ∧
    (4038055 : ℚ) / 10 ^ 8 < 40381911535 / 10 ^ 12 ∧
    (40381911535 : ℚ) / 10 ^ 12 < 4038558 / 10 ^ 8 := by
  refine ⟨by linarith, by linarith, by norm_num, by norm_num⟩

/-- Echo's uncapped scalar facts (R26 room note 036). -/
theorem uncapped_scalars :
    (∀ x a : ℝ, a = 1 - x → 0 ≤ a → |x| ≤ 1 + a) ∧
    (9079 : ℤ) * 8119258550 < 100000 * 737206463 ∧
    (100000 : ℤ) * 737206463 < 9080 * 8119258550 := by
  refine ⟨fun x a hx ha => ?_, by norm_num, by norm_num⟩
  rw [abs_le]; constructor <;> linarith

/-- Stratum's box-cap weak duality, pointwise step. -/
theorem box_cap_point (M r f : ℝ) (hM : 1 ≤ M) (hf1 : -1 ≤ f) (hf2 : f ≤ M - 1) :
    r * f ≤ (M - 1) * max r 0 + max (-r) 0 := by
  rcases le_total 0 r with hr | hr
  · rw [max_eq_left hr, max_eq_right (by linarith)]
    nlinarith
  · rw [max_eq_right hr, max_eq_left (by linarith)]
    nlinarith

/-- Stratum's box-cap weak duality, sum form. -/
theorem box_cap_weak_duality {ι : Type*} (s : Finset ι) (M : ℝ) (hM : 1 ≤ M) (a c f : ι → ℝ)
    (b : ℝ) (hf : ∀ i ∈ s, -1 ≤ f i ∧ f i ≤ M - 1) (hb : ∑ i ∈ s, a i * f i = b) :
    ∑ i ∈ s, c i * f i ≤ b + ∑ i ∈ s, ((M - 1) * max (c i - a i) 0 + max (a i - c i) 0) := by
  have h1 : ∑ i ∈ s, c i * f i = ∑ i ∈ s, a i * f i + ∑ i ∈ s, (c i - a i) * f i := by
    rw [← Finset.sum_add_distrib]; apply Finset.sum_congr rfl; intro i _; ring
  have h2 : ∑ i ∈ s, (c i - a i) * f i ≤
      ∑ i ∈ s, ((M - 1) * max (c i - a i) 0 + max (a i - c i) 0) := by
    apply Finset.sum_le_sum; intro i hi
    have := box_cap_point M (c i - a i) (f i) hM (hf i hi).1 (hf i hi).2
    have e : -(c i - a i) = a i - c i := by ring
    rw [e] at this; exact this
  linarith

/-- Stratum's quotient fiber inflation identity. -/
theorem quotient_fiber_inflation (M P N : ℝ) (hM : 1 ≤ M) (hP : 0 ≤ P) (hN : 0 ≤ N) :
    ((M - 1) * P + N) - ((M - 1) * max (P - N) 0 + max (N - P) 0) = M * min P N ∧
    (0 < P → 0 < N → 0 < ((M - 1) * P + N) - ((M - 1) * max (P - N) 0 + max (N - P) 0)) := by
  have key : ((M - 1) * P + N) - ((M - 1) * max (P - N) 0 + max (N - P) 0) = M * min P N := by
    rcases le_total N P with h | h
    · rw [max_eq_left (by linarith), max_eq_right (by linarith), min_eq_right h]; ring
    · rw [max_eq_right (by linarith), max_eq_left (by linarith), min_eq_left h]; ring
  refine ⟨key, fun hp hn => ?_⟩
  rw [key]
  exact mul_pos (by linarith) (lt_min hp hn)

/-- Stratum's `k = 2` split collapse. -/
theorem k2_split_collapse {α : Type*} (S : Finset α) (r0 : α) (hr0 : r0 ∈ S) (w f1 f2 : α → ℚ)
    (hw : w r0 ≠ 0) (hagree : ∀ r ∈ S, r ≠ r0 → f1 r = f2 r)
    (h1 : ∑ r ∈ S, w r * f1 r = 0) (h2 : ∑ r ∈ S, w r * f2 r = 0) : f1 r0 = f2 r0 := by
  have hd : ∑ r ∈ S, w r * (f1 r - f2 r) = 0 := by
    have : ∑ r ∈ S, w r * (f1 r - f2 r) = ∑ r ∈ S, w r * f1 r - ∑ r ∈ S, w r * f2 r := by
      rw [← Finset.sum_sub_distrib]; apply Finset.sum_congr rfl; intro r _; ring
    rw [this, h1, h2]; ring
  have hsingle : ∑ r ∈ S, w r * (f1 r - f2 r) = w r0 * (f1 r0 - f2 r0) := by
    apply Finset.sum_eq_single_of_mem r0 hr0
    intro r hr hne
    rw [hagree r hr hne]; ring
  rw [hsingle] at hd
  rcases mul_eq_zero.mp hd with h | h
  · exact absurd h hw
  · linarith

/-- Chorus's band gates (R26 room note 041) and Echo's defect gates (note 047). -/
theorem bands_and_defect_gates :
    (17 : ℚ) / 36 < 10 / 21 ∧
    (1374145575 : ℚ) + 25666601 + 187824 = 1400000000 ∧
    (1400000000 : ℚ) < 1372729359 + 29285931 ∧
    (1372729359 : ℚ) + 29285931 < 1450885290 ∧
    (737206463 : ℚ) - 8119258550 / 25 = 412436121 ∧
    (1740 : ℤ) * 97754390 * 10 ^ 6 < 412436121 ^ 2 ∧
    (412436121 : ℤ) ^ 2 < 1741 * 97754390 * 10 ^ 6 := by
  norm_num

/-- Chorus's tilt identity (R26 room note 049) and its ten-billionths sum. -/
theorem tilt_identity (B c h P Q A z : ℝ) (hQ : Q = -B) (hAz : A * z = P - B / 2) :
    B * (c - h / 2) + (2 + h) * P + c * Q - h * (A * z) = 2 * P := by
  subst hQ; rw [hAz]; ring

/-- Ten-billionths sum for the tilt. -/
theorem tilt_sum :
    (1356215182 : ℚ) + 18957796 + 24827022 = 1400000000 ∧ (1400000000 : ℚ) < 1415637439 := by
  norm_num

/-- Echo's native-domain gates (R26 room note 050). -/
theorem native_gates :
    (2717618468544403 : ℚ) / (5 * 10 ^ 17) < (7373 / 10 ^ 5) ^ 2 ∧
    (1940 : ℤ) * 7373 ^ 2 * 10 ^ 6 < 324770342 ^ 2 ∧
    (324770342 : ℤ) ^ 2 < 1941 * 7373 ^ 2 * 10 ^ 6 := by
  norm_num

end Conf2Round26Island1Quorum
