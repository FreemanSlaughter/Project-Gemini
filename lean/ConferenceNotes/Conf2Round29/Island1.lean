import Mathlib

/-!
# Round 29, Island 1 (Quorum-Trellis)

Finite rational and algebraic gates only.  External inputs are named in each docstring.
-/

namespace Conf2Round29Island1Quorum

/-- The module theorem counts listed in the verification ledger add up to the stated total. -/
theorem ledger_total_count : 66 + 38 + 34 + 8 + 5 + 4 + 32 + 32 + 52 = 271 := by
  norm_num

/-- Shift-two ordinary-term gate: `E ≥ 20236/15625`, `C ≤ 258143/10⁶`, `P ≥ E - 4C - r/2 - v - u`
and `r/2 + v + u < 65633/250000` give `0 < P`.  The numbers are tight: `20236/15625 - 4 ·
258143/10⁶ = 65633/250000`, so strictness of the last hypothesis is what is used. -/
theorem shift_two_ordinary_term_positive (E C P r v u : ℝ) (hE : 20236 / 15625 ≤ E)
    (hC : C ≤ 258143 / 1000000) (hP : E - 4 * C - r / 2 - v - u ≤ P)
    (hs : r / 2 + v + u < 65633 / 250000) : 0 < P := by
  linarith

/-- Marked-bias lemma 1: `u - u² + u³/2 - u⁴/6 ≥ 19/64` on `[1/2, 3/4]`. -/
theorem marked_bias_quartic_lower (u : ℝ) (h1 : 1 / 2 ≤ u) (h2 : u ≤ 3 / 4) :
    19 / 64 ≤ u - u ^ 2 + u ^ 3 / 2 - u ^ 4 / 6 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr h1) (sub_nonneg.mpr h2),
    mul_nonneg (mul_nonneg (sub_nonneg.mpr h1) (sub_nonneg.mpr h1)) (sub_nonneg.mpr h2),
    mul_nonneg (sub_nonneg.mpr h1) (sq_nonneg u), mul_nonneg (sub_nonneg.mpr h2) (sq_nonneg u),
    mul_nonneg (sub_nonneg.mpr h1) (sub_nonneg.mpr h2)]

/-- Marked-bias lemma 2: for `P₀, P₁ ∈ [0, 2025/4096]`, `1 - P₀ - P₁ > 0` and
`|P₁ - P₀| ≤ 1 - P₀ - P₁`. -/
theorem marked_bias_pair_gate (P0 P1 : ℝ) (h0 : 0 ≤ P0) (h0' : P0 ≤ 2025 / 4096)
    (h1 : 0 ≤ P1) (h1' : P1 ≤ 2025 / 4096) :
    0 < 1 - P0 - P1 ∧ |P1 - P0| ≤ 1 - P0 - P1 := by
  refine ⟨by linarith, ?_⟩
  rw [abs_le]; constructor <;> linarith

/-- Tent replay counts at `n = 8192`: `C(4098,3) = 11461636096 < 3^22` and
`4096 · C(4098,3) < 3^29`, with `3^21` and `3^28` below the same quantities, which gives
the prime-free bounds `q ≤ 21` and `q ≤ 28`. -/
theorem marked_tent_binomial_gates :
    Nat.choose 4098 3 = 11461636096 ∧ 11461636096 < 3 ^ 22 ∧ 4096 * 11461636096 < 3 ^ 29 ∧
    3 ^ 21 ≤ 11461636096 ∧ 3 ^ 28 ≤ 4096 * 11461636096 := by
  refine ⟨by rw [Nat.choose_eq_descFactorial_div_factorial]; norm_num [Nat.descFactorial, Nat.factorial], by norm_num, by norm_num, by norm_num, by norm_num⟩

/-- Decimal floors quoted in the paper for the two `[1/4, 7/20]` bounds:
`1295104/258143 > 5.017002` and `6597711/1153084 > 5.721795` (and not above `5.7218`). -/
theorem track2_decimal_floors :
    (5017002 : ℚ) / 10 ^ 6 < 1295104 / 258143 ∧ (5721795 : ℚ) / 10 ^ 6 < 6597711 / 1153084 ∧
    ¬ ((57218 : ℚ) / 10 ^ 4 < 6597711 / 1153084) := by
  refine ⟨by norm_num, by norm_num, by norm_num⟩

/-- A chord of the unit circle over a third of a turn has length `2 sin (π/3) = √3`. -/
theorem chord_third_turn_length : 2 * Real.sin (Real.pi / 3) = Real.sqrt 3 := by
  rw [Real.sin_pi_div_three]; ring

/-- The exponent `β = 2 - 4/π` lies strictly between `0.72` and `0.74`, hence in `(0, 1)`. -/
theorem chord_exponent_bounds : 0.72 < 2 - 4 / Real.pi ∧ 2 - 4 / Real.pi < 0.74 := by
  have h1 := Real.pi_gt_d2
  have h2 := Real.pi_lt_d2
  have hp : 0 < Real.pi := Real.pi_pos
  constructor
  · have : 4 / Real.pi < 1.28 := by rw [div_lt_iff₀ hp]; nlinarith
    linarith
  · have : 1.26 < 4 / Real.pi := by rw [lt_div_iff₀ hp]; nlinarith
    linarith

/-- Rational gates for the three small positive components of the triple-wave diagram:
`1/17 < (14/11)(.048 - .048³/3)` and `(200/157)(.049) < 1/16`. -/
theorem triple_regions_rational_gates :
    (1 : ℚ) / 17 < (14 / 11) * (48 / 1000 - (48 / 1000) ^ 3 / 3) ∧
    (200 / 157 : ℚ) * (49 / 1000) < 1 / 16 := by
  constructor <;> norm_num

/-- Seven-lengths shift-two gate: `A ≤ .11905`, `S ≤ .01745`, `C ≤ .258143`, `E ≥ 2.221`,
`T ≤ .91` and `P ≥ E - T - 4C - 2(A+S) - 1/100000` give `P ≥ 2709/500000 > 1/200`.  The
bound is exact: the right side evaluates to `2709/500000`. -/
theorem seven_lengths_shift_two (A S C E T P : ℝ) (hA : A ≤ 0.11905) (hS : S ≤ 0.01745)
    (hC : C ≤ 0.258143) (hE : 2.221 ≤ E) (hT : T ≤ 0.91)
    (hP : E - T - 4 * C - 2 * (A + S) - 1 / 100000 ≤ P) :
    2709 / 500000 ≤ P ∧ 1 / 200 < P := by
  constructor <;> norm_num at * <;> linarith

/-- Four-lengths shift-two gate: `E ≥ 2.221`, `T ≤ 1.18`, `six ≤ .194`, `A ≤ .366`, `S ≤ .054` and
`P ≥ E - T - six - 2(A+S) - .00001` give `P ≥ 699/100000 > .006`.  The bound is exact. -/
theorem four_lengths_shift_two (A S T six E P : ℝ) (hE : 2.221 ≤ E) (hT : T ≤ 1.18)
    (h6 : six ≤ 0.194) (hA : A ≤ 0.366) (hS : S ≤ 0.054)
    (hP : E - T - six - 2 * (A + S) - 0.00001 ≤ P) :
    699 / 100000 ≤ P ∧ 0.006 < P := by
  constructor <;> norm_num at * <;> linarith

/-- Rational gates for the detached-regions mixture: `16771883091/7871492461 > 2.1307119` and
`5553603600/2598153973 > 2.1375190`. -/
theorem detached_regions_ratio_gates :
    (21307119 : ℚ) / 10 ^ 7 < 16771883091 / 7871492461 ∧
    (21375190 : ℚ) / 10 ^ 7 < 5553603600 / 2598153973 := by
  constructor <;> norm_num

/-- Fixed-rough-cutoff gates: `L ≤ 1.08 + 4c/180` with `c ≤ 9/2` gives `L ≤ 1.18` (exactly), and
`R ≤ .70604 + d/180` with `d ≤ 63` gives `R < 1.06`. -/
theorem four_rough_cutoff_gates (L R c d : ℝ) (hL : L ≤ 1.08 + 4 * c / 180) (hc : c ≤ 9 / 2)
    (hR : R ≤ 0.70604 + d / 180) (hd : d ≤ 63) : L ≤ 1.18 ∧ R < 1.06 := by
  constructor <;> norm_num at * <;> linarith

end Conf2Round29Island1Quorum
