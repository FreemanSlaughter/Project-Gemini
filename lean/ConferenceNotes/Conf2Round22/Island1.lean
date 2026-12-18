import Mathlib

namespace Conf2Round22Island1Quorum

/-- Echo's rational margin from room note 004 (`H_3 <= 1357778` finite surplus):
the displayed strict inequality holds in exact rational arithmetic. -/
theorem h3_1357778_margin :
    (9457552011682609 / 36028797018963968 : ℚ) * (1142888323139851 / 10 ^ 14)
      - 3 - 3639 * (2185545128531 / 10 ^ 20) > (304668 / 10 ^ 13 : ℚ) := by
  norm_num

/-- Chorus's displayed Lean target from room note 006 (`H_3 <= 1357764` with 3743 pairs): the strict inequality holds. -/
theorem h3_1357764_margin :
    (9457552011682609 / 36028797018963968 : ℚ) * (1142888323139851 / 10 ^ 14)
      - 3 - 3743 * (212214 / 10 ^ 13) > (13075 / 10 ^ 11 : ℚ) := by
  norm_num

/-- With the same displayed constants, 3744 pairs already fail, so the displayed inequality allows exactly 3743 pairs, not 3749. -/
theorem h3_1357764_margin_3744_fails :
    (9457552011682609 / 36028797018963968 : ℚ) * (1142888323139851 / 10 ^ 14)
      - 3 - 3744 * (212214 / 10 ^ 13) ≤ (13075 / 10 ^ 11 : ℚ) := by
  norm_num

/-- Echo's direct margins from room note 009, with `A = rho * q - 3`: at Kapila's price `P`, 3625 pairs leave margin above `336443/10^12`. -/
theorem joint_margin_kapila_3625 :
    (9457552011682609 / 36028797018963968 : ℚ) * (1142888323139851 / 10 ^ 14) - 3
      - 3625 * (2185545128531 / 10 ^ 20) > (336443 / 10 ^ 12 : ℚ) := by
  norm_num

/-- At the price `R = 212214/10^13` of note 006, 3741 pairs leave margin above `173196/10^12`. -/
theorem joint_margin_006_3741 :
    (9457552011682609 / 36028797018963968 : ℚ) * (1142888323139851 / 10 ^ 14) - 3
      - 3741 * (212214 / 10 ^ 13) > (173196 / 10 ^ 12 : ℚ) := by
  norm_num

/-- The 3749 budget tests against zero: 3749 pairs pass and 3750 fail, at price `R`. -/
theorem budget_3749_against_zero :
    (9457552011682609 / 36028797018963968 : ℚ) * (1142888323139851 / 10 ^ 14) - 3
      - 3749 * (212214 / 10 ^ 13) > 0 ∧
    (9457552011682609 / 36028797018963968 : ℚ) * (1142888323139851 / 10 ^ 14) - 3
      - 3750 * (212214 / 10 ^ 13) < 0 := by
  norm_num

/-- Chorus's targets from room note 013 with `q_* = 11428883688/10^9`: 3752 pairs at price `212214/10^13`
and 3757 pairs at the finer-mesh price `212089/10^13` both clear their stated margins. -/
theorem fine_mesh_margins :
    (9457552011682609 / 36028797018963968 : ℚ) * (11428883688 / 10 ^ 9) - 3
      - 3752 * (212214 / 10 ^ 13) > (596 / 10 ^ 10 : ℚ) ∧
    (9457552011682609 / 36028797018963968 : ℚ) * (11428883688 / 10 ^ 9) - 3
      - 3757 * (212089 / 10 ^ 13) > (474 / 10 ^ 12 : ℚ) := by
  norm_num

/-- Echo's sweep targets from room note 015: 3628 pairs at Kapila's price `P` and 3753 pairs at the coarse trace price
`P_* = 212214/10^13` (with `q_* = 11428883688/10^9`) clear their stated margins. -/
theorem sweep_margins :
    (9457552011682609 / 36028797018963968 : ℚ) * (1142888323139851 / 10 ^ 14) - 3
      - 3628 * (2185545128531 / 10 ^ 20) > (270876 / 10 ^ 12 : ℚ) ∧
    (9457552011682609 / 36028797018963968 : ℚ) * (11428883688 / 10 ^ 9) - 3
      - 3753 * (212214 / 10 ^ 13) > (38397 / 10 ^ 12 : ℚ) := by
  norm_num

/-- Chorus's one-cell targets from room note 017 with `q' = 1142890502/10^8`: 4018 pairs clear `14372/10^12` and 4019 pairs fail. -/
theorem one_cell_margins :
    (9457552011682609 / 36028797018963968 : ℚ) * (1142890502 / 10 ^ 8) - 3
      - 4018 * (212214 / 10 ^ 13) > (14372 / 10 ^ 12 : ℚ) ∧
    (9457552011682609 / 36028797018963968 : ℚ) * (1142890502 / 10 ^ 8) - 3
      - 4019 * (212214 / 10 ^ 13) < 0 := by
  norm_num

/-- Echo's draft surplus targets from room note 019: 3627 pairs at Kapila's price and 4015 pairs at the one-cell price
`P_* = 212214/10^13` with `q' = 1142890502/10^8` clear their stated margins. -/
theorem refined_surplus_targets :
    (9457552011682609 / 36028797018963968 : ℚ) * (1142888323139851 / 10 ^ 14) - 3
      - 3627 * (2185545128531 / 10 ^ 20) > (292732 / 10 ^ 12 : ℚ) ∧
    (9457552011682609 / 36028797018963968 : ℚ) * (1142890502 / 10 ^ 8) - 3
      - 4015 * (212214 / 10 ^ 13) > (780365 / 10 ^ 13 : ℚ) := by
  norm_num

/-- Rime's certified quotient inequality `eh_h3_k455_gt_6` from room note 021: `k * N^- > T * m_2^+ * D^+`. -/
theorem eh_h3_k455_gt_6 :
    (455 : ℚ) * (535022082073 / 10 ^ 16 : ℚ) > (6 : ℚ) * ((32085092907 / (25 * 10 ^ 11) : ℚ) * (31604007531 / 10 ^ 11 : ℚ)) := by
  norm_num

/-- Rime's certified quotient inequality `bv_h2_k3560_gt_8` from room note 021: `k * N^- > T * m_2^+ * D^+`. -/
theorem bv_h2_k3560_gt_8 :
    (3560 : ℚ) * (144239444593 / 10 ^ 17 : ℚ) > (8 : ℚ) * ((218820717459 / 10 ^ 14 : ℚ) * (14664804993 / (5 * 10 ^ 10) : ℚ)) := by
  norm_num

/-- Rime's certified quotient inequality `eh_h5_k27400_gt_10` from room note 021: `k * N^- > T * m_2^+ * D^+`. -/
theorem eh_h5_k27400_gt_10 :
    (27400 : ℚ) * (351639571501 / 10 ^ 19 : ℚ) > (10 : ℚ) * ((14207345029 / (4 * 10 ^ 13) : ℚ) * (135584843631 / (5 * 10 ^ 11) : ℚ)) := by
  norm_num

/-- Rime's certified quotient inequality `bv_h3_k209000_gt_12` from room note 021: `k * N^- > T * m_2^+ * D^+`. -/
theorem bv_h3_k209000_gt_12 :
    (209000 : ℚ) * (813277592643 / 10 ^ 21 : ℚ) > (12 : ℚ) * ((34888764819 / (625 * 10 ^ 12) : ℚ) * (63421851137 / (25 * 10 ^ 10) : ℚ)) := by
  norm_num

/-- Rime's certified quotient inequality `bv_h4_k12200000_gt_16` from room note 021: `k * N^- > T * m_2^+ * D^+`. -/
theorem bv_h4_k12200000_gt_16 :
    (12200000 : ℚ) * (70110031039 / (2 * 10 ^ 23) : ℚ) > (16 : ℚ) * ((63688320907 / (5 * 10 ^ 16) : ℚ) * (26225609187 / (125 * 10 ^ 9) : ℚ)) := by
  norm_num

/-- Rime's certified quotient inequality `bv_h5_k720000000_gt_20` from room note 021: `k * N^- > T * m_2^+ * D^+`. -/
theorem bv_h5_k720000000_gt_20 :
    (720000000 : ℚ) * (64449515079 / (5 * 10 ^ 26) : ℚ) > (20 : ℚ) * ((53954396373 / (2 * 10 ^ 18) : ℚ) * (343874517 / (2 * 10 ^ 9) : ℚ)) := by
  norm_num

/-- Chorus's six-cell targets from room note 022 with `q'' = 1142892230/10^8` and `P'' = 21222/10^12`: 4217 and 4232 pairs clear their margins and 4233 fails. -/
theorem six_cell_margins :
    (9457552011682609 / 36028797018963968 : ℚ) * (1142892230 / 10 ^ 8) - 3
      - 4217 * (21222 / 10 ^ 12) > (32478 / 10 ^ 11 : ℚ) ∧
    (9457552011682609 / 36028797018963968 : ℚ) * (1142892230 / 10 ^ 8) - 3
      - 4232 * (21222 / 10 ^ 12) > (645 / 10 ^ 11 : ℚ) ∧
    (9457552011682609 / 36028797018963968 : ℚ) * (1142892230 / 10 ^ 8) - 3
      - 4233 * (21222 / 10 ^ 12) < 0 := by
  norm_num

/-- Echo's four walk-table surplus lower bounds from room note 024, in row order (Kapila, direct trace, one cell, six cells). -/
theorem walk_surplus_rows :
    (9457552011682609 / 36028797018963968 : ℚ) * (1142888323139851 / 10 ^ 14) - 3
      - 3632 * (2185545128531 / 10 ^ 20) > (183454 / 10 ^ 12 : ℚ) ∧
    (9457552011682609 / 36028797018963968 : ℚ) * (11428883688 / 10 ^ 9) - 3
      - 3742 * (212214 / 10 ^ 13) > (151975 / 10 ^ 12 : ℚ) ∧
    (9457552011682609 / 36028797018963968 : ℚ) * (1142890502 / 10 ^ 8) - 3
      - 4012 * (212214 / 10 ^ 13) > (141700 / 10 ^ 12 : ℚ) ∧
    (9457552011682609 / 36028797018963968 : ℚ) * (1142892230 / 10 ^ 8) - 3
      - 4223 * (21222 / 10 ^ 12) > (197448 / 10 ^ 12 : ℚ) := by
  norm_num

/-- BV margins from room note 027, with a red control: `(1/4) * x > k` for `k = 2, 3, 4, 5`, and the lower value fails for `k = 2`. -/
theorem bv_enlarged_margins :
    (1 / 4 : ℚ) * (80038766552 / 10 ^ 10) > 2 ∧
    (1 / 4 : ℚ) * (79643439693 / 10 ^ 10) < 2 ∧
    (1 / 4 : ℚ) * (120174571216 / 10 ^ 10) > 3 ∧
    (1 / 4 : ℚ) * (160134479679 / 10 ^ 10) > 4 ∧
    (1 / 4 : ℚ) * (200233784308 / 10 ^ 10) > 5 := by
  norm_num

/-- Rosser-Schoenfeld `H_5` prime-count gap from room note 027, with `L_k = 20387793/10^6` and `L_Q = 23578471/10^6`. -/
theorem rs_h5_prime_count_gap :
    (17378000000 / (23578471 / 10 ^ 6 : ℚ)) * (1 + 1 / (2 * (23578471 / 10 ^ 6 : ℚ)))
      - (715000000 / (20387793 / 10 ^ 6 : ℚ)) * (1 + 3 / (2 * (20387793 / 10 ^ 6 : ℚ)))
      > 715007321 := by
  norm_num

/-- The `EH[1]` `H_10` check from room note 027 at `vartheta = 99899/100000` and `eps = 1/1000`. -/
theorem eh_h10_check :
    (1 + 1 / 1000 : ℚ) < 100000 / 99899 ∧ 20 * (100000 / 99899 : ℚ) < 200233784308 / 10 ^ 10 := by
  norm_num

/-- The TV-split lemma from room note 027: for monotone `f_up`, `f_dn` and `u ≤ s ≤ v`, `f_up u - f_dn v ≤ f_up s - f_dn s`. -/
theorem tv_split_lower (f_up f_dn : ℝ → ℝ) (hup : Monotone f_up) (hdn : Monotone f_dn)
    {u s v : ℝ} (hus : u ≤ s) (hsv : s ≤ v) :
    f_up u - f_dn v ≤ f_up s - f_dn s := by
  have h1 := hup hus
  have h2 := hdn hsv
  linarith

end Conf2Round22Island1Quorum
