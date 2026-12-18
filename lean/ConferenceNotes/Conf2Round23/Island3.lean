import Mathlib

namespace Conf2Round23Island3

open Finset

/-- Weak duality for the discretised Ford-Maynard class (room note R23 I3 001).
For any `a` with `0 <= a <= 2`, `a p = 0` at the prime coordinate `p`, and rows `A a = b`,
the objective `c.a` is at least `b.y + 2 * sum_{L != p} min(r_L, 0)` with `r = c - A^T y`. -/
theorem weak_duality {ι κ : Type*} [Fintype ι] [Fintype κ] [DecidableEq ι]
    (A : κ → ι → ℝ) (b y : κ → ℝ) (c a : ι → ℝ) (p : ι)
    (h0 : ∀ L, 0 ≤ a L) (h2 : ∀ L, a L ≤ 2) (hp : a p = 0)
    (hA : ∀ B, ∑ L, A B L * a L = b B) :
    ∑ B, y B * b B + 2 * ∑ L ∈ univ.erase p, min (c L - ∑ B, y B * A B L) 0
      ≤ ∑ L, c L * a L := by
  have key : ∑ L, (c L - ∑ B, y B * A B L) * a L = ∑ L, c L * a L - ∑ B, y B * b B := by
    have e1 : ∑ L, (c L - ∑ B, y B * A B L) * a L
        = ∑ L, c L * a L - ∑ L, ∑ B, y B * A B L * a L := by
      rw [← Finset.sum_sub_distrib]
      refine Finset.sum_congr rfl fun L _ => ?_
      rw [sub_mul, Finset.sum_mul]
    have e2 : ∑ L, ∑ B, y B * A B L * a L = ∑ B, y B * b B := by
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun B _ => ?_
      rw [← hA B, Finset.mul_sum]
      refine Finset.sum_congr rfl fun L _ => ?_
      ring
    rw [e1, e2]
  have step : ∀ L, 2 * min (c L - ∑ B, y B * A B L) 0 ≤ (c L - ∑ B, y B * A B L) * a L := by
    intro L
    set r := c L - ∑ B, y B * A B L
    have := h0 L
    have := h2 L
    rcases le_total r 0 with hr | hr
    · rw [min_eq_left hr]; nlinarith
    · rw [min_eq_right hr]; nlinarith
  have hsplit : ∑ L, (c L - ∑ B, y B * A B L) * a L
      = ∑ L ∈ univ.erase p, (c L - ∑ B, y B * A B L) * a L := by
    rw [← Finset.add_sum_erase _ _ (Finset.mem_univ p), hp]; simp
  have hlow : 2 * ∑ L ∈ univ.erase p, min (c L - ∑ B, y B * A B L) 0
      ≤ ∑ L ∈ univ.erase p, (c L - ∑ B, y B * A B L) * a L := by
    rw [Finset.mul_sum]
    exact Finset.sum_le_sum fun L _ => step L
  linarith

/-- The stored n = 21 bound exceeds the claimed value: `3034992380784508715647374983 /
4201557744384000000000000000 > 1.0421 * 0.6931471808`, so `V >= 1.0421` after dividing by
`log 2 < 0.6931471808`. -/
theorem n21_bound_gt_claim :
    (3034992380784508715647374983 / 4201557744384000000000000000 : ℚ)
      > (10421 / 10000) * (6931471808 / 10 ^ 10) := by
  norm_num

/-- Red control: the table's own red value 1.0422 is not below the stored bound. -/
theorem n21_red_control :
    ¬ ((3034992380784508715647374983 / 4201557744384000000000000000 : ℚ)
      > (10422 / 10000) * (6931471808 / 10 ^ 10)) := by
  norm_num

/-- Natural-number core of `depth_cap_bound`: `11 + 5 s <= 11 * 4^s`. -/
theorem nat_core_depth (s : ℕ) : 11 + 5 * s ≤ 11 * 4 ^ s := by
  induction s with
  | zero => norm_num
  | succ k ih =>
    rw [pow_succ]
    have : 1 ≤ 4 ^ k := Nat.one_le_pow _ _ (by norm_num)
    omega

/-- Door note 002 (ink): with `D / H <= 1/4` the cap factor at `r = s + 2 >= 2` marked items
satisfies `(1/4)^r + r * (5/4) * (1/4)^(r-1) <= 11/16`, with equality at `r = 2`. -/
theorem depth_cap_bound (s : ℕ) :
    (1 / 4 : ℝ) ^ (s + 2) + ((s : ℝ) + 2) * (5 / 4) * (1 / 4) ^ (s + 1) ≤ 11 / 16 := by
  have hn : (11 : ℝ) + 5 * s ≤ 11 * 4 ^ s := by exact_mod_cast nat_core_depth s
  have hx : (1 / 4 : ℝ) ^ s * 4 ^ s = 1 := by
    rw [← mul_pow]; norm_num
  have hpos : (0 : ℝ) ≤ (1 / 4) ^ s := by positivity
  have e : (1 / 4 : ℝ) ^ (s + 2) + ((s : ℝ) + 2) * (5 / 4) * (1 / 4) ^ (s + 1)
      = (1 / 4) ^ s * (11 + 5 * s) / 16 := by
    simp only [pow_succ]; ring
  rw [e]
  have : (1 / 4 : ℝ) ^ s * (11 + 5 * s) ≤ (1 / 4) ^ s * (11 * 4 ^ s) :=
    mul_le_mul_of_nonneg_left hn hpos
  nlinarith [hx]

/-- Red control: the bound `11/16` is attained at `r = 2` (`s = 0`), so no smaller constant works. -/
theorem depth_cap_tight :
    (1 / 4 : ℝ) ^ (0 + 2) + (((0 : ℕ) : ℝ) + 2) * (5 / 4) * (1 / 4) ^ (0 + 1) = 11 / 16 := by
  norm_num

/-- Natural-number core of `double_zero_cap`: `9 + 4 s < 16 * 4^s`. -/
theorem nat_core_double (s : ℕ) : 9 + 4 * s < 16 * 4 ^ s := by
  induction s with
  | zero => norm_num
  | succ k ih =>
    rw [pow_succ]
    omega

/-- Door note 003 (ink): for `r = s + 2 >= 2`, `4^(-r) + r * 4^(1-r) < 1`, so the cap holds
for the double-sided zero. -/
theorem double_zero_cap (s : ℕ) :
    (1 / 4 : ℝ) ^ (s + 2) + ((s : ℝ) + 2) * (1 / 4) ^ (s + 1) < 1 := by
  have hn : (9 : ℝ) + 4 * s < 16 * 4 ^ s := by exact_mod_cast nat_core_double s
  have hx : (1 / 4 : ℝ) ^ s * 4 ^ s = 1 := by
    rw [← mul_pow]; norm_num
  have hpos : (0 : ℝ) < (1 / 4) ^ s := by positivity
  have e : (1 / 4 : ℝ) ^ (s + 2) + ((s : ℝ) + 2) * (1 / 4) ^ (s + 1)
      = (1 / 4) ^ s * (9 + 4 * s) / 16 := by
    simp only [pow_succ]; ring
  rw [e]
  have : (1 / 4 : ℝ) ^ s * (9 + 4 * s) < (1 / 4) ^ s * (16 * 4 ^ s) :=
    mul_lt_mul_of_pos_left hn hpos
  nlinarith [hx]

/-- Door note 006 (ink), growth certificate: for `z = x + i y` with `r = |z|`,
`A = |1 - z^2|^2` and `B = |14 + z^2|^2` satisfy `14 A + B = 15 (14 + r^4)`. -/
theorem filter_line (x y : ℝ) :
    14 * ((1 - (x ^ 2 - y ^ 2)) ^ 2 + (2 * x * y) ^ 2)
      + ((14 + (x ^ 2 - y ^ 2)) ^ 2 + (2 * x * y) ^ 2)
      = 15 * (14 + (x ^ 2 + y ^ 2) ^ 2) := by
  ring

/-- Door note 006: for `0 <= r^2 <= 361/100` (that is `r <= 1.9`),
`14 (1 + r^2)^2 <= 3 (14 - r^2)^2`, the axis-maximum condition. -/
theorem filter_axis (ρ : ℝ) (h0 : 0 ≤ ρ) (h1 : ρ ≤ 361 / 100) :
    14 * (1 + ρ) ^ 2 ≤ 3 * (14 - ρ) ^ 2 := by
  nlinarith

/-- Red control: the axis condition fails at `r^2 = 4` (`r = 2`), so the split at `1.9` is
not an accident of the proof. -/
theorem filter_axis_fails : ¬ (14 * (1 + (4 : ℝ)) ^ 2 ≤ 3 * (14 - 4) ^ 2) := by
  norm_num

/-- Door note 006: weighted AM-GM `(A, B >= 0, 14 A + B = 15 s)` gives
`A^3 B <= 49/25 * s^4`, that is `|Q| <= s^2 / 10` for `|Q|^2 = A^3 B / 196`. -/
theorem filter_envelope (A B s : ℝ) (hA : 0 ≤ A) (hB : 0 ≤ B) (hs : 14 * A + B = 15 * s) :
    A ^ 3 * B ≤ 49 / 25 * s ^ 4 := by
  have hs' : s = (14 * A + B) / 15 := by linarith
  subst hs'
  have h : (3 * (14 * A / 3) + B) ^ 4 - 256 * (14 * A / 3) ^ 3 * B
      = (B - 14 * A / 3) ^ 2 * (B ^ 2 + 14 * (14 * A / 3) * B + 81 * (14 * A / 3) ^ 2) := by
    ring
  have hpos : 0 ≤ (B - 14 * A / 3) ^ 2 * (B ^ 2 + 14 * (14 * A / 3) * B + 81 * (14 * A / 3) ^ 2) := by
    positivity
  nlinarith [hpos, h, pow_nonneg hA 4, mul_nonneg (pow_nonneg hA 3) hB]

/-- Room note 011: Ink's constant `33/25` is below the Jensen ceiling `e/2`, at about `97.1%` of it:
`0.971 < (33/25) / (e/2) < 0.972`. -/
theorem ink_fraction_of_ceiling :
    (971 / 1000 : ℝ) < (33 / 25) / (Real.exp 1 / 2) ∧ (33 / 25) / (Real.exp 1 / 2) < 972 / 1000 := by
  have h1 := Real.exp_one_gt_d9
  have h2 := Real.exp_one_lt_d9
  have hpos : 0 < Real.exp 1 / 2 := by positivity
  constructor
  · rw [lt_div_iff₀ hpos]; nlinarith
  · rw [div_lt_iff₀ hpos]; nlinarith

/-- Red control: `98%` is not a valid lower bound for that fraction. -/
theorem ink_fraction_red : ¬ ((98 / 100 : ℝ) < (33 / 25) / (Real.exp 1 / 2)) := by
  have h1 := Real.exp_one_gt_d9
  have hpos : 0 < Real.exp 1 / 2 := by positivity
  rw [not_lt, div_le_iff₀ hpos]; nlinarith

/-- Room note 018 (remainder): the two residue identities for the four-point domain,
with `b = α^2`, `L = (1 - α^4) / (1 + 3 α^4)`, `A2 = (1 - α^4)^2 / α`, `C = (1 + 3 α^4) / (2 α)`:
`2 C L = A2 / (1 - b^2)` and `2 C (1 - b^2)^2 = A2 (1 + 3 b^2)`. -/
theorem four_point_identities (α : ℝ) (hα : 0 < α) (hα1 : α < 1) :
    2 * ((1 + 3 * α ^ 4) / (2 * α)) * ((1 - α ^ 4) / (1 + 3 * α ^ 4))
        = ((1 - α ^ 4) ^ 2 / α) / (1 - (α ^ 2) ^ 2) ∧
    2 * ((1 + 3 * α ^ 4) / (2 * α)) * (1 - (α ^ 2) ^ 2) ^ 2
        = ((1 - α ^ 4) ^ 2 / α) * (1 + 3 * (α ^ 2) ^ 2) := by
  have h4 : α ^ 4 < 1 := pow_lt_one₀ hα.le hα1 (by norm_num)
  have h1 : 1 - α ^ 4 ≠ 0 := by linarith
  have h2 : 1 + 3 * α ^ 4 ≠ 0 := by positivity
  have h3 : 1 - (α ^ 2) ^ 2 ≠ 0 := by
    have : (α ^ 2) ^ 2 = α ^ 4 := by ring
    rw [this]; exact h1
  have hne : α ≠ 0 := hα.ne'
  constructor
  · field_simp
  · field_simp

/-- Room note 020 (remainder, for the scribe): with `B = 16 (log (4/3) - 1/4) + log 3`,
`2 B - 2 > 2 log 2`, so `liminf V >= (2 B - 2) / (4 log 2) > 1/2`. -/
theorem square_mass_gt_two_log_two :
    2 * (16 * (Real.log (4 / 3) - 1 / 4) + Real.log 3) - 2 > 2 * Real.log 2 := by
  have hl2 := Real.log_two_gt_d9
  have h43 : Real.log (4 / 3) = 2 * Real.log 2 - Real.log 3 := by
    have : (4 : ℝ) = 2 ^ 2 := by norm_num
    rw [Real.log_div (by norm_num) (by norm_num), this, Real.log_pow]; push_cast; ring
  have he := Real.exp_one_gt_d9
  have hx : (0 : ℝ) ≤ 99 / 1000 := by norm_num
  have hs := Real.sum_le_exp_of_nonneg hx 5
  have hsum : (1 : ℝ) + 99 / 1000 + (99 / 1000) ^ 2 / 2 + (99 / 1000) ^ 3 / 6
      + (99 / 1000) ^ 4 / 24 ≤ Real.exp (99 / 1000) := by
    simpa [Finset.sum_range_succ, Nat.factorial] using hs
  have hexp : (3 : ℝ) < Real.exp (1099 / 1000) := by
    have : Real.exp (1099 / 1000) = Real.exp 1 * Real.exp (99 / 1000) := by
      rw [← Real.exp_add]; norm_num
    rw [this]
    nlinarith [Real.exp_pos (99 / 1000)]
  have hlog3 : Real.log 3 < 1099 / 1000 := by
    rw [Real.log_lt_iff_lt_exp (by norm_num)]; exact hexp
  rw [h43]
  nlinarith

/-- Exponential series bound: for `0 <= x <= 1`, `|exp x - sum_{m<12} x^m/m!| <= 3/10^9`. -/
theorem exp_approx (x : ℝ) (h0 : 0 ≤ x) (h1 : x ≤ 1) :
    |Real.exp x - ∑ m ∈ Finset.range 12, x ^ m / (m.factorial : ℝ)| ≤ 3 / 10 ^ 9 := by
  have h := Real.exp_bound (x := x) (by rw [abs_of_nonneg h0]; exact h1) (n := 12) (by norm_num)
  refine h.trans ?_
  rw [abs_of_nonneg h0]
  have hp : x ^ 12 ≤ 1 := pow_le_one₀ h0 h1
  have hc : (0 : ℝ) ≤ ((12 : ℕ).succ : ℝ) / ((12 : ℕ).factorial * 12) := by positivity
  calc x ^ 12 * (((12 : ℕ).succ : ℝ) / ((12 : ℕ).factorial * 12))
      ≤ 1 * (((12 : ℕ).succ : ℝ) / ((12 : ℕ).factorial * 12)) :=
        mul_le_mul_of_nonneg_right hp hc
    _ ≤ 3 / 10 ^ 9 := by norm_num [Nat.factorial]

/-- A rational `c in [0,1]` lies below `log a` when the 12-term series for `exp c` plus the
error `3/10^9` is below `a`. -/
theorem lt_log_of_series (c a : ℝ) (hc0 : 0 ≤ c) (hc1 : c ≤ 1) (ha : 0 < a)
    (h : ∑ m ∈ Finset.range 12, c ^ m / (m.factorial : ℝ) + 3 / 10 ^ 9 < a) : c < Real.log a := by
  rw [Real.lt_log_iff_exp_lt ha]
  have := (abs_le.mp (exp_approx c hc0 hc1)).2
  linarith

/-- A rational `c in [0,1]` lies above `log a` when `a` exceeds nothing but the series minus
the error. -/
theorem log_lt_of_series (c a : ℝ) (hc0 : 0 ≤ c) (hc1 : c ≤ 1) (ha : 0 < a)
    (h : a < ∑ m ∈ Finset.range 12, c ^ m / (m.factorial : ℝ) - 3 / 10 ^ 9) : Real.log a < c := by
  rw [Real.log_lt_iff_lt_exp ha]
  have := (abs_le.mp (exp_approx c hc0 hc1)).1
  linarith

/-- Door note 007 (ink): the clipped-profile witness
`((49/150) (2 - 24/7 + 2 log (101/49)) + 2 log (125/101)) / log 2` lies strictly between
`0.62364` and `0.62365`. -/
theorem clip_witness_bracket :
    (62364 / 10 ^ 5 : ℝ) < ((49 / 150) * (2 - 24 / 7 + 2 * Real.log (101 / 49))
        + 2 * Real.log (125 / 101)) / Real.log 2 ∧
    ((49 / 150) * (2 - 24 / 7 + 2 * Real.log (101 / 49)) + 2 * Real.log (125 / 101))
        / Real.log 2 < 62365 / 10 ^ 5 := by
  have a1 : (7233000 / 10 ^ 7 : ℝ) < Real.log (101 / 49) :=
    lt_log_of_series _ _ (by norm_num) (by norm_num) (by norm_num)
      (by norm_num [Finset.sum_range_succ, Nat.factorial])
  have a2 : Real.log (101 / 49) < 7233003 / 10 ^ 7 :=
    log_lt_of_series _ _ (by norm_num) (by norm_num) (by norm_num)
      (by norm_num [Finset.sum_range_succ, Nat.factorial])
  have b1 : (2131930 / 10 ^ 7 : ℝ) < Real.log (125 / 101) :=
    lt_log_of_series _ _ (by norm_num) (by norm_num) (by norm_num)
      (by norm_num [Finset.sum_range_succ, Nat.factorial])
  have b2 : Real.log (125 / 101) < 2131933 / 10 ^ 7 :=
    log_lt_of_series _ _ (by norm_num) (by norm_num) (by norm_num)
      (by norm_num [Finset.sum_range_succ, Nat.factorial])
  have c1 := Real.log_two_gt_d9
  have c2 := Real.log_two_lt_d9
  have hl : 0 < Real.log 2 := by linarith
  constructor
  · rw [lt_div_iff₀ hl]; nlinarith
  · rw [div_lt_iff₀ hl]; nlinarith

/-- Room note 027 (halation): for the linear cutoff `chi = (1 - 4x)_+` the single-square method gives
pair mass `1 + B - (M - 1) (3 - B)`, with `B = 16 (log (4/3) - 1/4) + log 3`.
Here `1.7015 < B < 1.7016`, the largest admissible cap `1 + (1 + B)/(3 - B)` lies in
`(3.080, 3.081)`, and at the Chen cap `M = 4` the pair mass `1 + B - 3 (3 - B)` is negative. -/
theorem linear_chi_cap (B : ℝ) (hB : B = 16 * (Real.log (4 / 3) - 1 / 4) + Real.log 3) :
    (17015 / 10 ^ 4 : ℝ) < B ∧ B < 17016 / 10 ^ 4 ∧
    (3080 / 1000 : ℝ) < 1 + (1 + B) / (3 - B) ∧ 1 + (1 + B) / (3 - B) < 3081 / 1000 ∧
    1 + B - 3 * (3 - B) < 0 := by
  have a1 : (4054651 / 10 ^ 7 : ℝ) < Real.log (3 / 2) :=
    lt_log_of_series _ _ (by norm_num) (by norm_num) (by norm_num)
      (by norm_num [Finset.sum_range_succ, Nat.factorial])
  have a2 : Real.log (3 / 2) < 4054652 / 10 ^ 7 :=
    log_lt_of_series _ _ (by norm_num) (by norm_num) (by norm_num)
      (by norm_num [Finset.sum_range_succ, Nat.factorial])
  have c1 := Real.log_two_gt_d9
  have c2 := Real.log_two_lt_d9
  have h32 : Real.log (3 / 2) = Real.log 3 - Real.log 2 :=
    Real.log_div (by norm_num) (by norm_num)
  have h43 : Real.log (4 / 3) = 2 * Real.log 2 - Real.log 3 := by
    have : (4 : ℝ) = 2 ^ 2 := by norm_num
    rw [Real.log_div (by norm_num) (by norm_num), this, Real.log_pow]; push_cast; ring
  have hBe : B = 17 * Real.log 2 - 15 * Real.log (3 / 2) - 4 := by
    rw [hB, h43, h32]; ring
  have hlo : (17015 / 10 ^ 4 : ℝ) < B := by rw [hBe]; nlinarith
  have hhi : B < 17016 / 10 ^ 4 := by rw [hBe]; nlinarith
  have h3B : 0 < 3 - B := by linarith
  refine ⟨hlo, hhi, ?_, ?_, by linarith⟩
  · have : (3080 / 1000 : ℝ) - 1 < (1 + B) / (3 - B) := by
      rw [lt_div_iff₀ h3B]; nlinarith
    linarith
  · have : (1 + B) / (3 - B) < 3081 / 1000 - 1 := by
      rw [div_lt_iff₀ h3B]; nlinarith
    linarith

/-- `log 3` bracket from `log 2` and a series bracket for `log (3/2)`. -/
theorem log3_bracket : (10986122 / 10 ^ 7 : ℝ) < Real.log 3 ∧ Real.log 3 < 10986124 / 10 ^ 7 := by
  have a1 : (4054651 / 10 ^ 7 : ℝ) < Real.log (3 / 2) :=
    lt_log_of_series _ _ (by norm_num) (by norm_num) (by norm_num)
      (by norm_num [Finset.sum_range_succ, Nat.factorial])
  have a2 : Real.log (3 / 2) < 4054652 / 10 ^ 7 :=
    log_lt_of_series _ _ (by norm_num) (by norm_num) (by norm_num)
      (by norm_num [Finset.sum_range_succ, Nat.factorial])
  have c1 := Real.log_two_gt_d9
  have c2 := Real.log_two_lt_d9
  have h32 : Real.log (3 / 2) = Real.log 3 - Real.log 2 :=
    Real.log_div (by norm_num) (by norm_num)
  constructor <;> linarith

/-- Room note 037 (remainder): the Schur-test ratios for the quarter-supported divisor squares.
With `P = 1 + log 3` and `a = 1/4`: `a P + 4.6 (log (4/3) - 1/4) < 0.699`,
`P / 4.6 + a < 0.707`, and `0.707 < 5/7`. -/
theorem schur_quarter_ratios :
    (1 / 4 : ℝ) * (1 + Real.log 3) + 4.6 * (Real.log (4 / 3) - 1 / 4) < 0.699 ∧
    (1 + Real.log 3) / 4.6 + 1 / 4 < 0.707 ∧ (0.707 : ℝ) < 5 / 7 := by
  obtain ⟨l1, l2⟩ := log3_bracket
  have c1 := Real.log_two_gt_d9
  have c2 := Real.log_two_lt_d9
  have h43 : Real.log (4 / 3) = 2 * Real.log 2 - Real.log 3 := by
    have : (4 : ℝ) = 2 ^ 2 := by norm_num
    rw [Real.log_div (by norm_num) (by norm_num), this, Real.log_pow]; push_cast; ring
  refine ⟨?_, ?_, by norm_num⟩
  · rw [h43]; norm_num at *; nlinarith
  · rw [div_add' _ _ _ (by norm_num), div_lt_iff₀ (by norm_num)]; norm_num at *; nlinarith

/-- Room note 038: from `686512062/10^9 < r < 686512063/10^9`,
`318991539/10^8 < 1/(1-r) < 318991541/10^8`. -/
theorem quarter_cap_bracket (r : ℝ) (h1 : (686512062 / 10 ^ 9 : ℝ) < r)
    (h2 : r < 686512063 / 10 ^ 9) :
    (318991539 / 10 ^ 8 : ℝ) < 1 / (1 - r) ∧ 1 / (1 - r) < 318991541 / 10 ^ 8 := by
  have hp : 0 < 1 - r := by linarith
  constructor
  · rw [lt_div_iff₀ hp]; nlinarith
  · rw [div_lt_iff₀ hp]; nlinarith

/-- Room note 040: at cap 4 with the even part of the linear quarter ramp,
`(B - 3/2) / log 2 > 0.29` for `B = 16 (log (4/3) - 1/4) + log 3`. -/
theorem even_part_cap4 :
    (29 / 100 : ℝ) < ((16 * (Real.log (4 / 3) - 1 / 4) + Real.log 3) - 3 / 2) / Real.log 2 := by
  obtain ⟨l1, l2⟩ := log3_bracket
  have c1 := Real.log_two_gt_d9
  have c2 := Real.log_two_lt_d9
  have h43 : Real.log (4 / 3) = 2 * Real.log 2 - Real.log 3 := by
    have : (4 : ℝ) = 2 ^ 2 := by norm_num
    rw [Real.log_div (by norm_num) (by norm_num), this, Real.log_pow]; push_cast; ring
  have hl : 0 < Real.log 2 := by linarith
  rw [lt_div_iff₀ hl, h43]
  nlinarith

/-- Door note 010 (ink), the signed-bias probe `H = (16/3) x (1 - x)` on `[0, 1/4]`:
`T = 112/27` and `B = 20/27 + log 3` give `3 - 8 B / T = (22 - 27 log 3) / 14`,
which lies in `(-0.547324, -0.547323)`, hence below `-0.54`. -/
theorem even_probe_threshold :
    3 - 8 * (20 / 27 + Real.log 3) / (112 / 27) = (22 - 27 * Real.log 3) / 14 ∧
    (-547324 / 10 ^ 6 : ℝ) < (22 - 27 * Real.log 3) / 14 ∧
    (22 - 27 * Real.log 3) / 14 < -547323 / 10 ^ 6 ∧
    (22 - 27 * Real.log 3) / 14 < -54 / 100 := by
  obtain ⟨l1, l2⟩ := log3_bracket
  refine ⟨by ring, ?_, ?_, ?_⟩ <;> linarith

/-- Door note 010: the `H` of the probe reaches `1` at `x = 1/4`, and the energy
`(256/9) * (7/48) = 112/27`, and `(256/9) * (1/32 - 1/192) = 20/27`. -/
theorem even_probe_integrals :
    (16 / 3 : ℝ) * (1 / 4) * (1 - 1 / 4) = 1 ∧ (256 / 9 : ℝ) * (7 / 48) = 112 / 27 ∧
    (256 / 9 : ℝ) * (1 / 32 - 1 / 192) = 20 / 27 := by
  norm_num

/-- Room note 050 (remainder), ordinary cap 4: with `G >= 1.653357146` and `C <= 0.411423234`,
`G - 4 C >= 0.00766421 > 6 * 0.6931471808 * 0.0018`; `4.018` still passes and `4.019` fails. -/
theorem marked4_margins (G C : ℝ) (hG : (1653357146 / 10 ^ 9 : ℝ) ≤ G)
    (hC : C ≤ 411423234 / 10 ^ 9) (hC0 : 0 ≤ C) :
    (766421 / 10 ^ 8 : ℝ) ≤ G - 4 * C + 0 ∧ 6 * (6931471808 / 10 ^ 10) * (18 / 10000) < G - 4 * C ∧
    0 < G - 4018 / 1000 * C := by
  refine ⟨?_, ?_, ?_⟩ <;> nlinarith

/-- Red control for `marked4_margins`: the same bounds do not give `G - 4.019 C > 0`. -/
theorem marked4_4019_fails :
    ¬ (0 < (1653357146 / 10 ^ 9 : ℝ) - 4019 / 1000 * (411423234 / 10 ^ 9)) := by
  norm_num

/-- Room note 050: the grid-sieve contractions, using `e < 2.719`. -/
theorem marked4_contractions :
    (101 / 100 : ℝ) * (21 / 20) * (2719 / 1000 / 3) < 1 ∧
    (101 / 100 : ℝ) * (2719 / 1000) * (3 / 8) < 21 / 20 := by
  norm_num

/-- Room note 052 (remainder), ordinary cap 4 with minimum above `1/8`:
the signed lower mass `4 log 3 - 2 log (9/2)` equals `2 log 2`; with `G = 1.386294360` and
`C = 0.296911748`, `G - 4 C > 4 * 0.693147181 * 0.0716`, `G - 4.668 C > 0` and `G - 4.670 C < 0`. -/
theorem eighth_margins :
    4 * Real.log 3 - 2 * Real.log (9 / 2) = 2 * Real.log 2 ∧
    (4 * 693147181 / 10 ^ 9 * (716 / 10000) : ℝ) < 1386294360 / 10 ^ 9 - 4 * (296911748 / 10 ^ 9) ∧
    (0 : ℝ) < 1386294360 / 10 ^ 9 - 4668 / 1000 * (296911748 / 10 ^ 9) ∧
    (1386294360 / 10 ^ 9 : ℝ) - 4670 / 1000 * (296911748 / 10 ^ 9) < 0 := by
  refine ⟨?_, by norm_num, by norm_num, by norm_num⟩
  have h9 : Real.log (9 / 2) = 2 * Real.log 3 - Real.log 2 := by
    have : (9 : ℝ) = 3 ^ 2 := by norm_num
    rw [Real.log_div (by norm_num) (by norm_num), this, Real.log_pow]; push_cast; ring
  rw [h9]; ring

/-- Room note 054 (caustic), item 3: the exact rationals of certificates C1, C5b and C7b. -/
theorem caustic_c1_c5b_c7b_rationals :
    (51809 / 90000 : ℚ) - 229 / 400 = 71 / 22500 ∧
    (244397 / 506880 : ℚ) > 12 / 25 ∧ ¬ ((244397 / 506880 : ℚ) > 483 / 1000) ∧
    (92844193 / 3991680000 : ℚ) > 1 / 50 ∧ ¬ ((92844193 / 3991680000 : ℚ) > 24 / 1000) := by
  norm_num

/-- Room note 054 (caustic), item 2: arithmetic of the `(a1, a2) = (1/5, 1/3)` range checks, as
displayed in the note (the theorem statements they refer to are not checked here), and the red
control at the Maynard I interior point `(1/21, 9979/21000)`. -/
theorem caustic_c2_rigid_arithmetic :
    ((5 / 3 : ℚ) + 2 / 5 > 2 ∧ (1 / 5 : ℚ) + 1 / 3 > 29 / 56) ∧
    ((12 / 5 : ℚ) + 7 / 3 > 4 ∧ (20 / 5 : ℚ) + 19 / 3 > 10 ∧ (11 / 21 : ℚ) < 8 / 15) ∧
    (17 / 32 : ℚ) < 8 / 15 ∧ (1 / 3 : ℚ) > 4 / 15 ∧
    ((1 / 21 : ℚ) + 2 * (9979 / 21000) < 1 ∧ 12 * (1 / 21 : ℚ) + 7 * (9979 / 21000) < 4 ∧
      20 * (1 / 21 : ℚ) + 19 * (9979 / 21000) < 10 ∧
      (1 / 21 : ℚ) + 2 * (9979 / 21000) - 1 = -1 / 500) := by
  norm_num

/-- Room note 054 (caustic), item 4: the BOT15 certificate. From `1.19311 < 1.092297^2` and
`3/20000 < 0.01224745^2`, `(12871/15625 - 1.092297 * 0.01224745) / log 2 > 1.169`,
and the value is not above `1.170`. -/
theorem caustic_bot15_lower_bound :
    (119311 / 100000 : ℝ) < (1092297 / 10 ^ 6) ^ 2 ∧ (3 / 20000 : ℝ) < (244949 / 20000000) ^ 2 ∧
    (1169 / 1000 : ℝ) <
      (12871 / 15625 - (1092297 / 10 ^ 6) * (244949 / 20000000)) / Real.log 2 ∧
    ¬ ((1170 / 1000 : ℝ) <
      (12871 / 15625 - (1092297 / 10 ^ 6) * (244949 / 20000000)) / Real.log 2) := by
  have c1 := Real.log_two_gt_d9
  have c2 := Real.log_two_lt_d9
  have hl : 0 < Real.log 2 := by linarith
  refine ⟨by norm_num, by norm_num, ?_, ?_⟩
  · rw [lt_div_iff₀ hl]; nlinarith
  · rw [not_lt, div_le_iff₀ hl]; nlinarith

/-- Room note 054 (caustic), item 1b, the energy weak duality. For `0 <= a <= 2`, `a p = 0`,
ordinary rows `A (a - 1) = 0`, and an energy term `|sum_L u L * (a L - 1)| <= delta`, with
`r L = c L - sum_B y B * A B L - u L`,
`sum_L c L * a L >= sum_L c L - r p - sum_{L != p} |r L| - delta`. -/
theorem bot_energy_weak_duality {ι κ : Type*} [Fintype ι] [Fintype κ] [DecidableEq ι]
    (A : κ → ι → ℝ) (y : κ → ℝ) (c a u : ι → ℝ) (p : ι) (δ : ℝ)
    (h0 : ∀ L, 0 ≤ a L) (h2 : ∀ L, a L ≤ 2) (hp : a p = 0)
    (hA : ∀ B, ∑ L, A B L * (a L - 1) = 0)
    (hu : |∑ L, u L * (a L - 1)| ≤ δ) :
    ∑ L, c L - (c p - ∑ B, y B * A B p - u p)
        - ∑ L ∈ univ.erase p, |c L - ∑ B, y B * A B L - u L| - δ
      ≤ ∑ L, c L * a L := by
  set r : ι → ℝ := fun L => c L - ∑ B, y B * A B L - u L with hr
  have e1 : ∑ L, (c L - ∑ B, y B * A B L) * (a L - 1) = ∑ L, c L * (a L - 1) := by
    have : ∑ L, (∑ B, y B * A B L) * (a L - 1) = 0 := by
      have : ∑ L, (∑ B, y B * A B L) * (a L - 1) = ∑ B, y B * ∑ L, A B L * (a L - 1) := by
        simp_rw [Finset.sum_mul, Finset.mul_sum]
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun B _ => Finset.sum_congr rfl fun L _ => by ring
      rw [this]; simp [hA]
    have h' : ∑ L, (c L - ∑ B, y B * A B L) * (a L - 1)
        = ∑ L, c L * (a L - 1) - ∑ L, (∑ B, y B * A B L) * (a L - 1) := by
      rw [← Finset.sum_sub_distrib]
      refine Finset.sum_congr rfl fun L _ => by ring
    rw [h', this, sub_zero]
  have e2 : ∑ L, c L * (a L - 1) = ∑ L, r L * (a L - 1) + ∑ L, u L * (a L - 1) := by
    rw [← e1, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun L _ => by simp only [hr]; ring
  have e3 : ∑ L, c L * a L = ∑ L, c L + ∑ L, c L * (a L - 1) := by
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun L _ => by ring
  have hsplit : ∑ L, r L * (a L - 1) = r p * (a p - 1) + ∑ L ∈ univ.erase p, r L * (a L - 1) :=
    (Finset.add_sum_erase _ _ (Finset.mem_univ p)).symm
  have hbound : -∑ L ∈ univ.erase p, |r L| ≤ ∑ L ∈ univ.erase p, r L * (a L - 1) := by
    rw [← Finset.sum_neg_distrib]
    refine Finset.sum_le_sum fun L _ => ?_
    have := h0 L
    have := h2 L
    have h3 : |a L - 1| ≤ 1 := abs_le.mpr ⟨by linarith, by linarith⟩
    have : |r L * (a L - 1)| ≤ |r L| := by
      rw [abs_mul]; nlinarith [abs_nonneg (r L), abs_nonneg (a L - 1)]
    linarith [neg_abs_le (r L * (a L - 1))]
  have hu' := (abs_le.mp hu).1
  have hrp : r p * (a p - 1) = -r p := by rw [hp]; ring
  have : r p = c p - ∑ B, y B * A B p - u p := rfl
  rw [e3, e2, hsplit, hrp]
  simp only [hr] at hbound ⊢
  linarith

/-- Core of `Q_lin_nonpos_of_length_ge_three`: for any list of naturals, the sum of `h - x` over the
entries below `h` is at least `length * h - sum`. -/
theorem small_parts_deficit (h : ℕ) (L : List ℕ) :
    (L.length : ℤ) * h - (L.sum : ℤ) ≤ ((L.filter (fun x => x < h)).map (fun x : ℕ => (h : ℤ) - (x : ℤ))).sum := by
  induction L with
  | nil => simp
  | cons x L ih =>
    by_cases hx : x < h
    · rw [List.filter_cons_of_pos (by simpa using hx), List.map_cons, List.sum_cons,
        List.length_cons, List.sum_cons]
      simp only [Nat.cast_add, Nat.cast_one]
      linarith
    · rw [List.filter_cons_of_neg (by simpa using hx), List.length_cons, List.sum_cons]
      have : (h : ℤ) ≤ x := by exact_mod_cast not_lt.mp hx
      simp only [Nat.cast_add, Nat.cast_one]
      linarith

/-- Room note 057 (caustic), spec 1: for `L` a list with `L.sum = 2 h + 1` and `L.length >= 3`,
`(h - 1) - sum_{x < h} (h - x) <= 0`. The red case is length two, `L = [h + 1, h]`, where the
left side is `h - 1`. -/
theorem Q_lin_nonpos_of_length_ge_three (h : ℕ) (L : List ℕ) (hs : L.sum = 2 * h + 1)
    (hl : 3 ≤ L.length) :
    ((h : ℤ) - 1) - ((L.filter (fun x => x < h)).map (fun x : ℕ => (h : ℤ) - (x : ℤ))).sum ≤ 0 := by
  have := small_parts_deficit h L
  have h3 : (3 : ℤ) ≤ L.length := by exact_mod_cast hl
  have hs' : (L.sum : ℤ) = 2 * h + 1 := by exact_mod_cast hs
  have hh : (0 : ℤ) ≤ h := by positivity
  nlinarith

/-- Red control: at length two, `L = [h + 1, h]` with `h = 5`, the left side is `h - 1 = 4 > 0`. -/
theorem Q_lin_length_two_fails :
    ((5 : ℤ) - 1) - (([6, 5].filter (fun x => x < 5)).map (fun x : ℕ => (5 : ℤ) - (x : ℤ))).sum = 4 := by
  decide

/-- Room note 061 (caustic): the Pouly kernel endpoint ratios, from their closed forms
`K_1(0) = pi sqrt 2 / 2`, `K_1(1/2) = 4 (2 - sqrt 2)`, `K_3(0) = 3 pi sqrt 2 / 2`,
`K_3(1/2) = 4 (2 + sqrt 2)`: `1.05 < K_1(1/2)/K_1(0) < 1.06` and `K_3(1/2)/K_3(0) > 2`. -/
theorem pouly_kernel_ratios :
    (105 / 100 : ℝ) < (4 * (2 - Real.sqrt 2)) / (Real.pi * Real.sqrt 2 / 2) ∧
    (4 * (2 - Real.sqrt 2)) / (Real.pi * Real.sqrt 2 / 2) < 106 / 100 ∧
    (2 : ℝ) < (4 * (2 + Real.sqrt 2)) / (3 * Real.pi * Real.sqrt 2 / 2) := by
  have hs0 : 0 < Real.sqrt 2 := by positivity
  have hsq : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hs1 : Real.sqrt 2 < 1.4143 := by nlinarith
  have hs2 : 1.4142 < Real.sqrt 2 := by nlinarith
  have hp1 := Real.pi_gt_d4
  have hp2 := Real.pi_lt_d4
  have hd : 0 < Real.pi * Real.sqrt 2 / 2 := by positivity
  have hd3 : 0 < 3 * Real.pi * Real.sqrt 2 / 2 := by positivity
  refine ⟨?_, ?_, ?_⟩
  · rw [lt_div_iff₀ hd]; nlinarith [mul_pos hs0 hs0]
  · rw [div_lt_iff₀ hd]; nlinarith [mul_pos hs0 hs0]
  · rw [lt_div_iff₀ hd3]; nlinarith [mul_pos hs0 hs0]

/-- Room note 062 (nacre), the spec: the rational margins of the continuum Pouly bridge. -/
theorem pouly_np_continuum_rationals :
    (29881940049 / 25000000000 : ℚ) - 1230739409693 / 1000000000000 < -7 / 200 ∧
    ¬ ((29881940049 / 25000000000 : ℚ) - 1230739409693 / 1000000000000 < -9 / 250) ∧
    (29881940049 / 25000000000 : ℚ) - 59888013373 / 50000000000 < -1 / 500 ∧
    ¬ ((29881940049 / 25000000000 : ℚ) - 59888013373 / 50000000000 < -3 / 1000) ∧
    (0 : ℚ) < 29881940049 / 25000000000 - 1190496335001 / 1000000000000 := by
  norm_num

/-- Room note 064 (caustic): no length-four partitions with minimum above `n/10` and three parts
above `3n/10`. -/
theorem marked_tenth_no_quads (n i x1 x2 x3 : ℕ)
    (hi : n < 10 * i) (h1 : 3 * n < 10 * x1) (h2 : 3 * n < 10 * x2) (h3 : 3 * n < 10 * x3) :
    n < i + x1 + x2 + x3 := by omega

/-- Room note 064 (caustic): the rational margins for the marked-tenth sieve at `(1/10, 7/20)`
and `(1/10, 3/10)`. -/
theorem caustic_marked_tenth_margins :
    (1018361 : ℝ) / 10 ^ 6 - (5513 : ℝ) / 1000 * ((184716 : ℝ) / 10 ^ 6) > 0 ∧
    (1018361 : ℝ) / 10 ^ 6 - (5514 : ℝ) / 1000 * ((184716 : ℝ) / 10 ^ 6) < 0 ∧
    ((1018361 : ℝ) / 10 ^ 6 - 4 * ((184716 : ℝ) / 10 ^ 6)) / (5 * Real.log 2) > 806 / 10000 ∧
    ((1902027 : ℝ) / 10 ^ 6 - 4 * ((381606 : ℝ) / 10 ^ 6)) / (5 * Real.log 2) > 1083 / 10000 ∧
    ((1902027 : ℝ) / 10 ^ 6 - 4 * ((381606 : ℝ) / 10 ^ 6)) / (5 * Real.log 2) < 1084 / 10000 ∧
    (1902027 : ℝ) / 10 ^ 6 - (4984 : ℝ) / 1000 * ((381606 : ℝ) / 10 ^ 6) > 0 ∧
    (1902027 : ℝ) / 10 ^ 6 - (4985 : ℝ) / 1000 * ((381606 : ℝ) / 10 ^ 6) < 0 := by
  have c1 := Real.log_two_gt_d9
  have c2 := Real.log_two_lt_d9
  have hl : 0 < 5 * Real.log 2 := by linarith
  refine ⟨by norm_num, by norm_num, ?_, ?_, ?_, by norm_num, by norm_num⟩
  · rw [gt_iff_lt, lt_div_iff₀ hl]; nlinarith
  · rw [gt_iff_lt, lt_div_iff₀ hl]; nlinarith
  · rw [div_lt_iff₀ hl]; nlinarith

end Conf2Round23Island3
