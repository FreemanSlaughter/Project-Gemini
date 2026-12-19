import Mathlib

/-!
# Round 36, Room 1: finite statements from the room notes

## Main statements

* `gap_inequality`, `site_inequality`: the two `scribe` lines of note 004 (boundary repair).
* `boundary_example_20002`: the row `20002` attains `Q + 9 = 10H - 3n`.
* `three_tap_multiplier_min`: the multiplier $4c(1+c)^2$ of note 004's filter is at least
  $-16/27$ on $[-1,1]$, with equality at $c = -1/3$.
-/

namespace Conf2Round36Island1

/-- Note 004's gap weights: $K(1,2,3) = (7,4,1)$ and $K(g) = 0$ for $g \ge 4$. -/
def gapWeight : ℕ → ℕ
  | 1 => 7
  | 2 => 4
  | 3 => 1
  | _ => 0

/-- Note 004, first scribe line: for positive integers $a, b, g$,
$K(g)ab + 3g \ge \min(a,2) + \min(b,2) + 8$. Proof: $\min(a,2) + \min(b,2) \le a + b \le ab + 1$,
which settles $g \le 3$, and $3g \ge 12$ for $g \ge 4$. -/
theorem gap_inequality (a b g : ℕ) (ha : 1 ≤ a) (hb : 1 ≤ b) (hg : 1 ≤ g) :
    min a 2 + min b 2 + 8 ≤ gapWeight g * a * b + 3 * g := by
  have hab : a + b ≤ a * b + 1 := by nlinarith
  have h1 : min a 2 ≤ a := min_le_left _ _
  have h2 : min b 2 ≤ b := min_le_left _ _
  have h3 : min a 2 ≤ 2 := min_le_right _ _
  have h4 : min b 2 ≤ 2 := min_le_right _ _
  have hab1 : 1 ≤ a * b := Nat.one_le_iff_ne_zero.mpr (by positivity)
  rcases (by omega : g = 1 ∨ g = 2 ∨ g = 3 ∨ 4 ≤ g) with h | h | h | h
  · subst h; simp only [gapWeight]; nlinarith
  · subst h; simp only [gapWeight]; nlinarith
  · subst h; simp only [gapWeight]; nlinarith
  · have : gapWeight g = 0 := by
      match g, h with
      | g + 4, _ => rfl
    rw [this]; omega

/-- Note 004, second scribe line: for every natural $d$,
$4d(d-1) + 2\min(d,2) + 8\cdot[d>0] \ge 10d$ (stated without truncated subtraction as
$4d^2 + 2\min(d,2) + 8[d>0] \ge 14d$). -/
theorem site_inequality (d : ℕ) :
    14 * d ≤ 4 * d ^ 2 + 2 * min d 2 + 8 * (if 0 < d then 1 else 0) := by
  rcases (by omega : d = 0 ∨ d = 1 ∨ d = 2 ∨ 3 ≤ d) with h | h | h | h
  · subst h; simp
  · subst h; simp
  · subst h; simp
  · have hm : min d 2 = 2 := min_eq_right (by omega)
    rw [hm, if_pos (by omega)]
    nlinarith

/-- Note 004's equality case: the row `20002` has $n = 5$, $H = 4$, $F = 4$ and
$C_1 = C_2 = C_3 = 0$, so $Q = 16$ and $Q + 9 = 10H - 3n = 25$. -/
theorem boundary_example_20002 :
    let d : Fin 5 → ℕ := ![2, 0, 0, 0, 2]
    let H := ∑ i, d i
    let F := ∑ i, d i * (d i - 1)
    let C : ℕ → ℕ := fun j => ∑ i : Fin 5, ∑ k : Fin 5, if (k : ℕ) = i + j then d i * d k else 0
    4 * F + 7 * C 1 + 4 * C 2 + C 3 + 9 = 10 * H - 3 * 5 := by
  decide

/-- Note 004's three-tap multiplier: for $-1 \le c \le 1$, $4c(1+c)^2 \ge -16/27$, since
$4c(1+c)^2 + 16/27 = 4(c + 1/3)^2(c + 4/3) \ge 0$. -/
theorem three_tap_multiplier_min (c : ℝ) (hc : -1 ≤ c) :
    -16 / 27 ≤ 4 * c * (1 + c) ^ 2 := by
  nlinarith [mul_nonneg (sq_nonneg (c + 1 / 3)) (by linarith : (0 : ℝ) ≤ c + 4 / 3)]

/-- The minimum of note 004's multiplier is attained at $c = -1/3$. -/
theorem three_tap_multiplier_at : 4 * (-1 / 3 : ℝ) * (1 + -1 / 3) ^ 2 = -16 / 27 := by
  norm_num

/-! ### Note 002: the exchange bound -/

/-- Note 002's competitor bound: with $K = 31/20$, $\langle 1\rangle \le 1$ and
$\langle t\rangle \le 4/3$, one has $3K + \langle t\rangle/2 + \langle 1\rangle/12 \le 27/5$. -/
theorem exchange_competitor (T1 Tt : ℝ) (h1 : T1 ≤ 1) (ht : Tt ≤ 4 / 3) :
    3 * (31 / 20) + Tt / 2 + T1 / 12 ≤ 27 / 5 := by
  linarith

/-- Note 002's multiplier bound: if $K < D \le (27/5)A - K(A+B)$ with $K = 31/20$, $A, B \ge 0$,
then $A > 0$ and $(A + B + 1)/A < 7/2$ (indeed $< 27/(5K) = 108/31$). -/
theorem exchange_multipliers (A B D : ℝ) (hB : 0 ≤ B) (hD1 : 31 / 20 < D)
    (hD2 : D ≤ 27 / 5 * A - 31 / 20 * (A + B)) :
    0 < A ∧ (A + B + 1) / A < 7 / 2 := by
  have hA : 0 < A := by nlinarith
  refine ⟨hA, ?_⟩
  rw [div_lt_iff₀ hA]
  nlinarith

/-! ### Note 005: two small marks exclude twin deletion at 37/25 -/

/-- Note 005, row `n = 16`: base $+$ gain $=$ floor, and the floor is positive. -/
theorem marks_floor_n16 :
    (-2166938217581 : ℚ) / 254828851200000 + 2313 / 243200 =
      256660190419 / 254828851200000 ∧
    (0 : ℚ) < 256660190419 / 254828851200000 := by
  norm_num

/-- Note 005, row `n = 20`: base $+$ gain $=$ floor, and the floor is positive. -/
theorem marks_floor_n20 :
    (-1843529507477113 : ℚ) / 400148356608000000 + 109 / 12000 =
      1791151398378887 / 400148356608000000 ∧
    (0 : ℚ) < 1791151398378887 / 400148356608000000 := by
  norm_num

/-- Note 005, row `n = 24`: base $+$ gain $=$ floor, and the floor is positive. -/
theorem marks_floor_n24 :
    (-1412025195043383789629 : ℚ) / 571860019395624960000000 + 9797 / 1252800 =
      3059967629045806610371 / 571860019395624960000000 ∧
    (0 : ℚ) < 3059967629045806610371 / 571860019395624960000000 := by
  norm_num

/-- Note 005, row `n = 28`: base $+$ gain $=$ floor, and the floor is positive. -/
theorem marks_floor_n28 :
    (-48431885091030823274176477 : ℚ) / 20164573056330281779200000000 + 241 / 33320 =
      97416317387228417685823523 / 20164573056330281779200000000 ∧
    (0 : ℚ) < 97416317387228417685823523 / 20164573056330281779200000000 := by
  norm_num

/-- Note 005, row `n = 32`: base $+$ gain $=$ floor, and the floor is positive. -/
theorem marks_floor_n32 :
    (-173198777735160031982401608952537 : ℚ) / 68247350389178324461633536000000000 + 10687 / 1896960 =
      211289790083428000196177591047463 / 68247350389178324461633536000000000 ∧
    (0 : ℚ) < 211289790083428000196177591047463 / 68247350389178324461633536000000000 := by
  norm_num

/-! ### Note 006: the alternating frequency -/

/-- Note 006's run identity:
$L(L^2+2) + 2m(m^2-1) - (3m^2+3)L = (L-m-1)(L-m+1)(L+2m)$. -/
theorem run_identity (L m : ℤ) :
    L * (L ^ 2 + 2) + 2 * m * (m ^ 2 - 1) - (3 * m ^ 2 + 3) * L =
      (L - m - 1) * (L - m + 1) * (L + 2 * m) := by
  ring

/-- Note 006's scribe line: for integers $L \ge 1$ and even $m \ge 2$, with $b = 3L$ for even
$L$ and $b = 0$ otherwise, $L(L^2+2) + b + 2m(m^2-1) \ge (3m^2+3)L$. Off $L = m$ the identity's
right side is nonnegative since $(L-m)^2 \ge 1$; at $L = m$ (even) the bonus $3m$ pays the
deficit exactly. -/
theorem run_inequality (L m : ℤ) (hL : 1 ≤ L) (hm : 2 ≤ m) (hme : Even m) :
    (3 * m ^ 2 + 3) * L ≤ L * (L ^ 2 + 2) + (if Even L then 3 * L else 0) + 2 * m * (m ^ 2 - 1) := by
  have hid := run_identity L m
  by_cases hLm : L = m
  · subst hLm
    rw [if_pos hme]
    nlinarith
  · have hsq : 1 ≤ (L - m) ^ 2 := by
      have : L - m ≠ 0 := sub_ne_zero.mpr hLm
      have h1 : 0 < |L - m| := abs_pos.mpr this
      nlinarith [sq_abs (L - m)]
    have hb : (0 : ℤ) ≤ (if Even L then 3 * L else 0) := by
      split_ifs <;> linarith
    have hprod : 0 ≤ (L - m - 1) * (L - m + 1) * (L + 2 * m) := by
      have : (L - m - 1) * (L - m + 1) = (L - m) ^ 2 - 1 := by ring
      rw [this]
      exact mul_nonneg (by linarith) (by linarith)
    linarith

/-! ### Note 010: wavelets with zero energy, and the gap accounting -/

/-- The energy of note 010 on a direction `v` supported on six seats (zero-padded):
$\sum_i (4v_i^2 + 7v_iv_{i+1} + 4v_iv_{i+2} + v_iv_{i+3})$. -/
def energy6 (v : Fin 6 → ℤ) : ℤ :=
  ∑ i : Fin 6, (4 * v i ^ 2 +
    7 * (if h : (i : ℕ) + 1 < 6 then v i * v ⟨i + 1, h⟩ else 0) +
    4 * (if h : (i : ℕ) + 2 < 6 then v i * v ⟨i + 2, h⟩ else 0) +
    (if h : (i : ℕ) + 3 < 6 then v i * v ⟨i + 3, h⟩ else 0))

/-- Note 010's two zero-energy wavelets: $(1,-2,1)$ and $(1,-1,0,1,-1)$ have energy $0$. -/
theorem wavelets_zero_energy :
    energy6 ![1, -2, 1, 0, 0, 0] = 0 ∧ energy6 ![1, -1, 0, 1, -1, 0] = 0 := by
  decide

/-- Note 010, first scribe line: with $P_2(a,x) = 2(a^2+x^2) + 4ax - 15(a+x) + 30$ and
$k(a,b) = 15/8 + 15b/4 - ab - b^2/8$, $P_2(a,x) + bx - k(a,b) = 2(x + a + (b-15)/4)^2$. -/
theorem double_single_square (a b x : ℝ) :
    (2 * (a ^ 2 + x ^ 2) + 4 * a * x - 15 * (a + x) + 30) + b * x -
      (15 / 8 + 15 * b / 4 - a * b - b ^ 2 / 8) = 2 * (x + a + (b - 15) / 4) ^ 2 := by
  ring

/-- Note 010, second scribe line: with $P_1(a,b) = 2(a^2+b^2) + 7ab - 15(a+b) + 15$,
$P_1(a,b) + k(a,b) + k(b,a) = 15(a+b-3)^2/8 + 5ab/4 + 15/8$. -/
theorem double_two_k (a b : ℝ) :
    (2 * (a ^ 2 + b ^ 2) + 7 * a * b - 15 * (a + b) + 15) +
      (15 / 8 + 15 * b / 4 - a * b - b ^ 2 / 8) + (15 / 8 + 15 * a / 4 - b * a - a ^ 2 / 8) =
      15 * (a + b - 3) ^ 2 / 8 + 5 * a * b / 4 + 15 / 8 := by
  ring

/-! ### Note 011: the wobbling row and the local exclusion -/

/-- Note 011's row `03214`: per seat, $F = 4$, $C_1 = 12/5$, $C_2 = 23/5$ (cyclic sums $20, 12, 23$
over the period $5$). -/
theorem row_03214 :
    let d : Fin 5 → ℕ := ![0, 3, 2, 1, 4]
    (∑ i, d i * (d i - 1)) = 20 ∧ (∑ i : Fin 5, d i * d (i + 1)) = 12 ∧
      (∑ i : Fin 5, d i * d (i + 2)) = 23 := by
  decide

/-- Note 011's saving at $r = 2$, $\beta = 9/10$: $(1 - r\beta)/(2r+1) = -4/25$. -/
theorem row_03214_saving : (1 - 2 * (9 / 10 : ℚ)) / (2 * 2 + 1) = -4 / 25 := by norm_num

/-- Note 011's local move $v = (1,-3,4,-3,1)$: $\sum v_i^2 = 36$, $\sum v_iv_{i+1} = -30$,
$\sum v_iv_{i+2} = 17$, so its quadratic cost is $36A - 30B + 17$, negative when
$30B > 36A + 17$, and $-2/5$ at $A = 21/10$, $B = 31/10$. -/
theorem local_move_cost (A B : ℝ) (h : 36 * A + 17 < 30 * B) :
    (1 : ℤ) ^ 2 + (-3) ^ 2 + 4 ^ 2 + (-3) ^ 2 + 1 ^ 2 = 36 ∧
    (1 : ℤ) * (-3) + (-3) * 4 + 4 * (-3) + (-3) * 1 = -30 ∧
    (1 : ℤ) * 4 + (-3) * (-3) + 4 * 1 = 17 ∧
    36 * A - 30 * B + 17 < 0 ∧ 36 * (21 / 10 : ℝ) - 30 * (31 / 10) + 17 = -2 / 5 := by
  refine ⟨by norm_num, by norm_num, by norm_num, by linarith, by norm_num⟩

/-! ### Note 012: the shared-mean local gap -/

/-- Note 012's scalar step: for $a,b>0$ with $a+b\le 12/5$ and $e,f\ge0$ with $e+f\ge 4z\ge0$,
$e^2/(4a) + f^2/(4b) \ge (5/3)z^2$. Equality at $a=b=6/5$, $e=f=2z$. -/
theorem shared_mean_gap (a b e f z : ℝ) (ha : 0 < a) (hb : 0 < b) (hab : a + b ≤ 12 / 5)
    (he : 0 ≤ e) (hf : 0 ≤ f) (hz : 0 ≤ z) (hef : 4 * z ≤ e + f) :
    5 / 3 * z ^ 2 ≤ e ^ 2 / (4 * a) + f ^ 2 / (4 * b) := by
  have hS : 0 ≤ e ^ 2 * b + f ^ 2 * a := by positivity
  have h1 : (e + f) ^ 2 * (a * b) ≤ (e ^ 2 * b + f ^ 2 * a) * (a + b) := by
    nlinarith [sq_nonneg (e * b - f * a)]
  have h2 : 16 * z ^ 2 * (a * b) ≤ (e + f) ^ 2 * (a * b) := by
    have : 16 * z ^ 2 ≤ (e + f) ^ 2 := by nlinarith
    exact mul_le_mul_of_nonneg_right this (by positivity)
  have h3 : (e ^ 2 * b + f ^ 2 * a) * (a + b) ≤ (e ^ 2 * b + f ^ 2 * a) * (12 / 5) :=
    mul_le_mul_of_nonneg_left hab hS
  rw [div_add_div _ _ (by positivity) (by positivity), le_div_iff₀ (by positivity)]
  nlinarith

/-! ### Note 013: the exact integer price for all means -/

/-- The cyclic row energy of note 013, summed over one period:
$\sum_i (4d_i(d_i-1) + 7d_id_{i+1} + 4d_id_{i+2} + d_id_{i+3} + 4d_i)$. -/
def rowEnergy {n : ℕ} [NeZero n] (d : Fin n → ℕ) : ℕ :=
  ∑ i, (4 * (d i * (d i - 1)) + 7 * (d i * d (i + 1)) + 4 * (d i * d (i + 2)) +
    d i * d (i + 3) + 4 * d i)

/-- Note 013's seven-seat row `1100200` has period energy $35$ (so $E = 5$ at mean $4/7$), against
the demand $16\cdot 4 - 4\cdot 7 = 36$ of the high-mean rule continued to $k=1$. -/
theorem row_1100200 :
    rowEnergy (![1, 1, 0, 0, 2, 0, 0] : Fin 7 → ℕ) = 35 ∧ (35 : ℤ) < 16 * 4 - 4 * 7 := by
  refine ⟨by decide, by norm_num⟩

/-- Note 013's table rows `1000`, `100`, and `(k,0,0)`, `(k,0,0,k+1,0,0)` at $k = 2, 3$:
period energies $4, 5, 20, 64, 45, 124$, i.e. $E = 1, 5/3, 5k^2/3, (10k^2+10k+4)/6$. -/
theorem table_rows :
    rowEnergy (![1, 0, 0, 0] : Fin 4 → ℕ) = 4 ∧ rowEnergy (![1, 0, 0] : Fin 3 → ℕ) = 5 ∧
    rowEnergy (![2, 0, 0] : Fin 3 → ℕ) = 20 ∧ rowEnergy (![2, 0, 0, 3, 0, 0] : Fin 6 → ℕ) = 64 ∧
    rowEnergy (![3, 0, 0] : Fin 3 → ℕ) = 45 ∧
    rowEnergy (![3, 0, 0, 4, 0, 0] : Fin 6 → ℕ) = 124 := by
  decide

/-- Note 013's lines $\lambda = 10s$, $D = 5s^2/3 - 4/15$ pass through both neighbouring table
points: $s = k + 2/5$ joins $(k/3, 5k^2/3)$ to $((2k+1)/6, (10k^2+10k+4)/6)$, and $s = k+3/5$
joins the latter to $((k+1)/3, 5(k+1)^2/3)$. -/
theorem slope_lines (k : ℝ) :
    let L := fun (s t : ℝ) => 10 * s * t - (5 * s ^ 2 / 3 - 4 / 15)
    L (k + 2 / 5) (k / 3) = 5 * k ^ 2 / 3 ∧
    L (k + 2 / 5) ((2 * k + 1) / 6) = (10 * k ^ 2 + 10 * k + 4) / 6 ∧
    L (k + 3 / 5) ((2 * k + 1) / 6) = (10 * k ^ 2 + 10 * k + 4) / 6 ∧
    L (k + 3 / 5) ((k + 1) / 3) = 5 * (k + 1) ^ 2 / 3 := by
  refine ⟨by ring, by ring, by ring, by ring⟩

/-- Note 013, slope four at $(\lambda, D) = (35/2, 5)$: $P_1(1,1) = -3/2$, and the gap-three
charges for 11, 12, 22 are $5/2, 3/4, 0$. -/
theorem slope_four_charges :
    let P := fun (K g a b : ℚ) => 2 * (a ^ 2 + b ^ 2) + K * a * b - 35 / 2 * (a + b) / 2 + 5 * g
    P 7 1 1 1 = -3 / 2 ∧ P 1 3 1 1 = 5 / 2 ∧ P 1 3 1 2 = 3 / 4 ∧ P 1 3 2 2 = 0 := by
  norm_num

/-- Note 013, first scribe line: for $s \ge 17/5$,
$59z^2/16 - 35sz/4 + 65s^2/12 - 28/15 \ge 40s^2/177 - 28/15 > 0$. -/
theorem two_h_total (z s : ℝ) (hs : 17 / 5 ≤ s) :
    40 * s ^ 2 / 177 - 28 / 15 ≤ 59 * z ^ 2 / 16 - 35 * s * z / 4 + 65 * s ^ 2 / 12 - 28 / 15 ∧
    0 < 40 * s ^ 2 / 177 - 28 / 15 := by
  constructor
  · nlinarith [sq_nonneg (z - 70 * s / 59)]
  · nlinarith

/-- Note 013, second scribe line:
$2a^2 + ab - 5av + 15v^2/4 = a^2/3 + ab + 15(v - 2a/3)^2/4$. -/
theorem one_j_one_h (a b v : ℝ) :
    2 * a ^ 2 + a * b - 5 * a * v + 15 * v ^ 2 / 4 =
      a ^ 2 / 3 + a * b + 15 * (v - 2 * a / 3) ^ 2 / 4 := by
  ring

/-! ### Note 014: the middle-seat box and its sharp onset -/

/-- Note 014's scribe line: for integers $a,b,c \ge 0$, $k \ge 1$ and $e = a + 2b + c - k$,
$(4b-k)e \le (k+1)e^2 + e$. The slack is $(k-1)e(e-1)$ when $e > 0$ and $(k+1)e(e+1)$ when
$e \le 0$. -/
theorem middle_seat_box (a b c k e : ℤ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hk : 1 ≤ k)
    (he : e = a + 2 * b + c - k) : (4 * b - k) * e ≤ (k + 1) * e ^ 2 + e := by
  rcases le_or_gt e 0 with h | h
  · have hee : 0 ≤ e * (e + 1) := by
      rcases (show e = 0 ∨ e ≤ -1 by omega) with h' | h'
      · simp [h']
      · nlinarith
    nlinarith [mul_nonneg (by linarith : (0 : ℤ) ≤ k + 1) hee, mul_nonneg hb (by linarith : (0 : ℤ) ≤ -e)]
  · have hee : 0 ≤ e * (e - 1) := mul_nonneg (by linarith) (by omega)
    nlinarith [mul_nonneg (by linarith : (0 : ℤ) ≤ k - 1) hee, mul_nonneg (by linarith : (0 : ℤ) ≤ a + c) h.le]

/-- Cyclic period sums $(\sum d(d-1), \sum d_id_{i+1}, \sum d_id_{i+2}, \sum d_i)$. -/
def periodSums {n : ℕ} [NeZero n] (d : Fin n → ℕ) : ℕ × ℕ × ℕ × ℕ :=
  (∑ i, d i * (d i - 1), ∑ i, d i * d (i + 1), ∑ i, d i * d (i + 2), ∑ i, d i)

/-- Note 014's rows: the onset row `50330`, and the two waves of lengths $11$ and $9$ at $k=9$
(`5,0,4,1,3,2,2,3,1,4,0` and `0,4,1,3,2,2,3,1,4`). -/
theorem onset_rows :
    periodSums (![5, 0, 3, 3, 0] : Fin 5 → ℕ) = (32, 9, 30, 11) ∧
    periodSums (![5, 0, 4, 1, 3, 2, 2, 3, 1, 4, 0] : Fin 11 → ℕ) = (60, 30, 80, 25) ∧
    periodSums (![0, 4, 1, 3, 2, 2, 3, 1, 4] : Fin 9 → ℕ) = (40, 30, 56, 20) := by
  decide

/-- Note 014's tried-to-break, from the period sums of `onset_rows`: at mean $9/4$ the $5:11$
mixture of `50330` and the length-$11$ wave ties the wave mixture ($9:11$ of lengths $9$, $11$)
at $\beta = 2/5$ and beats it by exactly $3/32$ at $\beta = 9/10$. -/
theorem onset_saving :
    let P := fun (β F C1 C2 : ℚ) => (3 - β) * F + (4 - β) * C1 + C2
    let mixA := fun β => 5 / 16 * P β (32 / 5) (9 / 5) 6 + 11 / 16 * P β (60 / 11) (30 / 11) (80 / 11)
    let mixL := fun β => 9 / 20 * P β (40 / 9) (30 / 9) (56 / 9) + 11 / 20 * P β (60 / 11) (30 / 11) (80 / 11)
    (5 / 16 * (11 / 5 : ℚ) + 11 / 16 * (25 / 11) = 9 / 4) ∧ (9 / 20 * (20 / 9 : ℚ) + 11 / 20 * (25 / 11) = 9 / 4) ∧
    mixA (2 / 5) = mixL (2 / 5) ∧ mixA (9 / 10) - mixL (9 / 10) = -3 / 32 := by
  norm_num

/-! ### Note 015: the quarter-square ceiling -/

/-- Note 015's scribe: with $W = 3$, $S_1 = 4 - T \ge 0$, $S_2 \le \kappa W$ and
$S_1^2 \le W S_2$, we get $T \ge 4 - 3\sqrt\kappa$ (zero at $\kappa = 16/9$). -/
theorem quarter_square_ceiling (T S1 S2 κ : ℝ) (hS1 : S1 = 4 - T) (h0 : 0 ≤ S1)
    (hS2 : S2 ≤ κ * 3) (hCS : S1 ^ 2 ≤ 3 * S2) (hκ : 0 ≤ κ) : 4 - 3 * Real.sqrt κ ≤ T := by
  have hs := Real.sq_sqrt hκ
  have hs0 := Real.sqrt_nonneg κ
  nlinarith [sq_nonneg (S1 - 3 * Real.sqrt κ)]

/-- At $\kappa = 16/9$ the ceiling bound is exactly zero. -/
theorem quarter_square_ceiling_zero : 4 - 3 * Real.sqrt (16 / 9) = 0 := by
  rw [show (16 / 9 : ℝ) = (4 / 3) ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]; norm_num

/-! ### Note 017: the permanent mark correction -/

/-- Note 017's first scribe line: on $t \in [0.126, 0.128]$, $r = 10$ is least with
$r(r+1)t^2 \ge 1.48$: $90t^2 < 37/25 \le 110t^2$. -/
theorem eighth_band_r (t : ℝ) (h1 : 126 / 1000 ≤ t) (h2 : t ≤ 128 / 1000) :
    90 * t ^ 2 < 37 / 25 ∧ 37 / 25 ≤ 110 * t ^ 2 := by
  constructor <;> nlinarith

/-- Note 017's second scribe line: on $t \in [0.126, 0.128]$,
$11/2 - 10t(0.072) - 2/(1/2 - t) > 3/100$ (margin $0.0015$ at $t = 0.128$). -/
theorem eighth_band_shortfall (t : ℝ) (h1 : 126 / 1000 ≤ t) (h2 : t ≤ 128 / 1000) :
    3 / 100 < 11 / 2 - 10 * t * (72 / 1000) - 2 / (1 / 2 - t) := by
  have hpos : 0 < 1 / 2 - t := by linarith
  have : 2 / (1 / 2 - t) ≤ 2 / (372 / 1000) :=
    div_le_div_of_nonneg_left (by norm_num) (by norm_num) (by linarith)
  have : 2 / (372 / 1000 : ℝ) < 5377 / 1000 := by norm_num
  nlinarith

/-- Note 017's numerical chain: the excluded-strip cost $4(.003)\cdot8(1/2!+1/3!) = .064$, the
four-small-part density bound $< .008$, and the final constant
$(.006)^2(.03)(.002)/(10\cdot .128) = 1.6875\cdot10^{-9}$. -/
theorem eighth_constants :
    4 * (3 / 1000 : ℚ) * 8 * (1 / 2 + 1 / 6) = 64 / 1000 ∧
    (128 / 1000 : ℚ) ^ 3 / (6 * 24 * (125 / 1000) * (247 / 1000) * (25 / 100) ^ 2) < 8 / 1000 ∧
    (6 / 1000 : ℚ) ^ 2 * (3 / 100) * (2 / 1000) / (10 * (128 / 1000)) = 16875 / 10 ^ 13 := by
  norm_num

/-- Note 017's addendum against the $16/9$ ceiling: the band mass
$(.002/.128)[(4/3)(.55/.128 - .072) - 2/.372] > .004$ (margin $1.3\cdot10^{-5}$),
$\nu(G) \le 8(.002/.126) < .13$, and $.006^2\cdot.004^2/(3\cdot.13) > 1.4\cdot10^{-9}$. -/
theorem eighth_addendum :
    4 / 1000 < (2 / 1000 / (128 / 1000) : ℚ) *
      (4 / 3 * (55 / 100 / (128 / 1000) - 72 / 1000) - 2 / (372 / 1000)) ∧
    8 * (2 / 1000 / (126 / 1000) : ℚ) < 13 / 100 ∧
    (14 : ℚ) / 10 ^ 10 < (6 / 1000) ^ 2 * (4 / 1000) ^ 2 / (3 * (13 / 100)) := by
  norm_num

/-- Note 017's finite window: at $M = 10^{11}$ and $\kappa = 16/9 + 10^{-9}$,
$(\kappa + 2/M)(1+2/M)/(1-2/M) < \kappa + 12/M < 16/9 + 1.4\cdot10^{-9}$. -/
theorem eighth_finite_window :
    let M : ℚ := 10 ^ 11
    let κ : ℚ := 16 / 9 + 1 / 10 ^ 9
    (κ + 2 / M) * (1 + 2 / M) / (1 - 2 / M) < κ + 12 / M ∧ κ + 12 / M < 16 / 9 + 14 / 10 ^ 10 := by
  norm_num

/-! ### Note 018: the remaining rounding thresholds -/

/-- Four times the middle-seat slack of note 018 at seat `i`:
$4D_i = (k+1)e_i^2 + e_i - (4d_i - k)e_i$ with $e_i = d_{i-1} + 2d_i + d_{i+1} - k$. -/
def slack4 {n : ℕ} [NeZero n] (k : ℤ) (d : Fin n → ℤ) (i : Fin n) : ℤ :=
  let e := d (i - 1) + 2 * d i + d (i + 1) - k
  (k + 1) * e ^ 2 + e - (4 * d i - k) * e

/-- The cyclic sum $\sum (q_i - r)(q_i - r - 1)$ with $q_i = d_i + d_{i+1}$. -/
def stairR {n : ℕ} [NeZero n] (r : ℤ) (d : Fin n → ℤ) : ℤ :=
  ∑ i, (d i + d (i + 1) - r) * (d i + d (i + 1) - r - 1)

/-- Note 018's tried-to-break rows: `30120210` at $k=5$ and `40230320` at $k=7$ both have total
slack $\sum D = 2$ (so $\sum 4D = 8$), but $\sum R = 4 = 2M$ and $8 = 2M$ respectively. -/
theorem staircase_rows :
    (∑ i, slack4 5 (![3, 0, 1, 2, 0, 2, 1, 0] : Fin 8 → ℤ) i) = 8 ∧
    stairR 2 (![3, 0, 1, 2, 0, 2, 1, 0] : Fin 8 → ℤ) = 4 ∧
    (∑ i, slack4 7 (![4, 0, 2, 3, 0, 3, 2, 0] : Fin 8 → ℤ) i) = 8 ∧
    stairR 3 (![4, 0, 2, 3, 0, 3, 2, 0] : Fin 8 → ℤ) = 8 := by
  decide

/-- Note 018's prices $\beta_* = \frac4{k+1}(1 + 1/M)$ for $k = 3,5,7,9,11,13$ (with $M = \infty$
at $k = 3, 9$): $1, 1, 5/8, 2/5, 7/18, 9/28$. -/
theorem staircase_prices :
    (4 / 4 : ℚ) = 1 ∧ 4 / 6 * (1 + 1 / 2 : ℚ) = 1 ∧ 4 / 8 * (1 + 1 / 4 : ℚ) = 5 / 8 ∧
    (4 / 10 : ℚ) = 2 / 5 ∧ 4 / 12 * (1 + 1 / 6 : ℚ) = 7 / 18 ∧ 4 / 14 * (1 + 1 / 8 : ℚ) = 9 / 28 := by
  norm_num

/-- Note 018's paid-seat bills. With one C delivery the bill equals $4(M+1)$ exactly in both
residue classes. Without one, $w + k \le 4(M+1)$ at $|e| = 1$, and $w + 3k \le 8(M+1)$ when
$D \ge 2$ (using $w \le k + 2$). -/
theorem staircase_bills (j : ℚ) (hj : 0 ≤ j) :
    (let k := 6 * j + 5; k + 3 * k / 2 - (2 * j + 1) + k / 2 - 2 = 4 * ((4 * j + 2) + 1)) ∧
    (let k := 6 * j + 1; k + 2 + 3 * k / 2 - 2 * j + k / 2 - 1 = 4 * (4 * j + 1)) ∧
    (let k := 6 * j + 5; (k + 2) + k ≤ 4 * ((4 * j + 2) + 1) ∧ (k + 2) + 3 * k ≤ 8 * ((4 * j + 2) + 1)) ∧
    (let k := 6 * j + 1; (k + 2) + k ≤ 4 * (4 * j + 1) ∧ (k + 2) + 3 * k ≤ 8 * (4 * j + 1)) := by
  refine ⟨by ring, by ring, ⟨by linarith, by linarith⟩, ⟨by linarith, by linarith⟩⟩

/-- Note 018, the case $|e| \ge 2$, $k \ge 7$: $5(k-1)E(E-1) \ge (k+1)E^2 + E + 3k$ for $E \ge 2$. -/
theorem staircase_big_error (k E : ℝ) (hk : 7 ≤ k) (hE : 2 ≤ E) :
    (k + 1) * E ^ 2 + E + 3 * k ≤ 5 * (k - 1) * E * (E - 1) := by
  nlinarith [mul_nonneg (by linarith : (0 : ℝ) ≤ k - 7) (by linarith : (0 : ℝ) ≤ E - 2),
    mul_nonneg (by linarith : (0 : ℝ) ≤ E - 2) (by linarith : (0 : ℝ) ≤ E - 2),
    mul_nonneg (mul_nonneg (by linarith : (0 : ℝ) ≤ k - 7) (by linarith : (0 : ℝ) ≤ E - 2))
      (by linarith : (0 : ℝ) ≤ E - 2)]

/-! ### Note 021: periods 13 and 15 at the new prices -/

/-- Note 021's scribe line: at $h = .76$, $z = .0743$, $(z^2/h)(1.28) \le .0093$ (margin
$2.3\cdot10^{-6}$) and $2z - (z^2/h)/.64 \ge .137$. -/
theorem trace_scribe :
    ((743 / 10000 : ℚ) ^ 2 / (76 / 100)) * (128 / 100) ≤ 93 / 10000 ∧
    137 / 1000 ≤ 2 * (743 / 10000 : ℚ) - ((743 / 10000) ^ 2 / (76 / 100)) / (64 / 100) := by
  norm_num

/-- Note 021's endpoint step: for $L \ge 7$, $1 + 1/L + .16(1 - 1/L) \le 1.28$ (equality at
$L = 7$), so $\sum b_j^2 \le 1.28Z + V/.64$. -/
theorem trace_endpoint (L : ℝ) (hL : 7 ≤ L) : 1 + 1 / L + 16 / 100 * (1 - 1 / L) ≤ 128 / 100 := by
  have : 1 / L ≤ 1 / 7 := one_div_le_one_div_of_le (by norm_num) hL
  nlinarith

/-- Note 021's trace estimate, assembled: from $V^2 \le DS$ and $S \le 1.28Z + V/.64$ (all
nonnegative), $.137V \le .76D + .0093Z$. -/
theorem trace_estimate (D Z V S : ℝ) (hD : 0 ≤ D) (hZ : 0 ≤ Z) (hV : 0 ≤ V) (hS : 0 ≤ S)
    (hVS : V ^ 2 ≤ D * S) (hSZ : S ≤ 128 / 100 * Z + V / (64 / 100)) :
    137 / 1000 * V ≤ 76 / 100 * D + 93 / 10000 * Z := by
  set h : ℝ := 76 / 100
  set z : ℝ := 743 / 10000
  have hX : 0 ≤ h ^ 2 * D + z ^ 2 * S := by positivity
  have hsq : (2 * h * z * V) ^ 2 ≤ (h ^ 2 * D + z ^ 2 * S) ^ 2 := by
    have := mul_le_mul_of_nonneg_left hVS (by positivity : (0 : ℝ) ≤ 4 * h ^ 2 * z ^ 2)
    nlinarith [sq_nonneg (h ^ 2 * D - z ^ 2 * S)]
  have hAM : 2 * h * z * V ≤ h ^ 2 * D + z ^ 2 * S := by
    nlinarith [sq_nonneg (2 * h * z * V + (h ^ 2 * D + z ^ 2 * S))]
  simp only [h, z] at hAM
  linarith

/-- Note 021's length-14 tie: with $p_L = 1/L + a(L^2+2)/48$ and $c = (p_{15} - p_{13})195/28$,
$p_{13} + c/13 = p_{14} + a/16 = p_{15} - c/15$ identically in $a$, and $0 < c < .0043$ on
$a \in [.00930, .00931]$. -/
theorem trace_tie (a : ℝ) :
    let p := fun L : ℝ => 1 / L + a * (L ^ 2 + 2) / 48
    let c := (p 15 - p 13) * 195 / 28
    p 13 + c / 13 = p 14 + a / 16 ∧ p 15 - c / 15 = p 14 + a / 16 ∧
    (93 / 10000 ≤ a → a ≤ 931 / 100000 → 0 < c ∧ c < 43 / 10000) := by
  refine ⟨by ring, by ring, fun h1 h2 => ⟨by nlinarith, by nlinarith⟩⟩

/-- Negative parts of note 021's interior brackets at $a = .00930$, $\beta = .137$. -/
def negBracket (L : ℕ) : ℚ :=
  ∑ i ∈ Finset.Ico 2 L, max 0 (137 / 1000 - 93 / 20000 * ((i : ℚ) * (L + 1 - i) - L / 2))

/-- Note 021's table: for $L = 3, \ldots, 10$ the sums are at most
$.126, .237, .330, .400, .441, .450, .422, .352$. -/
theorem trace_neg_table :
    negBracket 3 ≤ 126 / 1000 ∧ negBracket 4 ≤ 237 / 1000 ∧ negBracket 5 ≤ 330 / 1000 ∧
    negBracket 6 ≤ 400 / 1000 ∧ negBracket 7 ≤ 441 / 1000 ∧ negBracket 8 ≤ 450 / 1000 ∧
    negBracket 9 ≤ 422 / 1000 ∧ negBracket 10 ≤ 352 / 1000 := by
  simp only [negBracket, Finset.sum_Ico_eq_sum_range, Finset.sum_range_succ, Finset.sum_range_zero]
  norm_num

/-! ### Note 023: one law for every long window -/

/-- Note 023's scribe line: for $\mu \ge 2$, $s \ge \mu$, $r > 0$ with
$r(r-1) < s^2 \le r(r+1)$ and $0 \le z \le 4$, $-3 \le s/r + \mu(1 - s/r)z \le 3$. -/
theorem projection_bracket (μ s r z : ℝ) (hμ : 2 ≤ μ) (hs : μ ≤ s) (hr : 0 < r)
    (h1 : r * (r - 1) < s ^ 2) (h2 : s ^ 2 ≤ r * (r + 1)) (hz0 : 0 ≤ z) (hz4 : z ≤ 4) :
    -3 ≤ s / r + μ * (1 - s / r) * z ∧ s / r + μ * (1 - s / r) * z ≤ 3 := by
  have key : s / r + μ * (1 - s / r) * z = (s + μ * (r - s) * z) / r := by field_simp
  rw [key, le_div_iff₀ hr, div_le_iff₀ hr]
  have hs0 : 0 < s := by linarith
  have hr1 : 3 / 2 ≤ r := by nlinarith
  rcases le_or_gt s r with hsr | hsr
  · -- $s \le r$: the correction is nonnegative and at most $4s(r-s) \le 3r - s$
    have hA : μ * (r - s) * z ≤ 4 * s * (r - s) := by
      have : 0 ≤ r - s := by linarith
      nlinarith [mul_nonneg (mul_nonneg (by linarith : (0:ℝ) ≤ μ) this) (by linarith : (0:ℝ) ≤ 4 - z),
        mul_nonneg (by linarith : (0:ℝ) ≤ s - μ) this]
    have hB : 4 * s * (r - s) * (r + s) ≤ (3 * r - s) * (r + s) := by nlinarith
    have hC : 4 * s * (r - s) ≤ 3 * r - s := le_of_mul_le_mul_right hB (by linarith)
    constructor
    · nlinarith [mul_nonneg (mul_nonneg (by linarith : (0:ℝ) ≤ μ) (by linarith : (0:ℝ) ≤ r - s)) hz0]
    · linarith
  · -- $s > r$: the correction is nonpositive and at least $-4s(s-r) \ge -(3r + s)$
    have hA : -(4 * s * (s - r)) ≤ μ * (r - s) * z := by
      have : 0 ≤ s - r := by linarith
      nlinarith [mul_nonneg (mul_nonneg (by linarith : (0:ℝ) ≤ μ) this) (by linarith : (0:ℝ) ≤ 4 - z),
        mul_nonneg (by linarith : (0:ℝ) ≤ s - μ) this]
    have hB : 4 * s * (s - r) * (r + s) ≤ (3 * r + s) * (r + s) := by nlinarith
    have hC : 4 * s * (s - r) ≤ 3 * r + s := le_of_mul_le_mul_right hB (by linarith)
    constructor
    · linarith
    · nlinarith [mul_nonneg (mul_nonneg (by linarith : (0:ℝ) ≤ μ) (by linarith : (0:ℝ) ≤ s - r)) hz0]

/-- Note 023, second half, at $M = 65536$, $a = .028$: the first integral
$a^2[(.60 - 128a/9)/15 + (.438 - 32a/3)/26] > .00001474$, the second costs
$.944/M + 3(3\cdot10^{-7}/8 + 1/M^2) < .00001452$, and their difference exceeds $10^{-7}$. -/
theorem sixteenth_doubling :
    let a : ℚ := 28 / 1000
    let M : ℚ := 65536
    1474 / 10 ^ 8 < a ^ 2 * ((60 / 100 - 128 * a / 9) / 15 + (438 / 1000 - 32 * a / 3) / 26) ∧
    944 / 1000 / M + 3 * (3 / 10 ^ 7 / 8 + 1 / M ^ 2) < 1452 / 10 ^ 8 ∧
    (1 : ℚ) / 10 ^ 7 < 1474 / 10 ^ 8 - 1452 / 10 ^ 8 := by
  norm_num

/-- Note 023's two analytic inputs: $1/4 + \log 2 < .944$, and
$\sqrt{16/9 + 10^{-7}} \le 4/3 + 3\cdot10^{-7}/8$. -/
theorem sixteenth_inputs :
    1 / 4 + Real.log 2 < 944 / 1000 ∧
    Real.sqrt (16 / 9 + 1 / 10 ^ 7) ≤ 4 / 3 + 3 / 10 ^ 7 / 8 := by
  constructor
  · have := Real.log_two_lt_d9; linarith
  · rw [Real.sqrt_le_left (by norm_num)]; norm_num

/-! ### Note 024: eighteen seats -/

/-- Note 024's corner at $t = 1/6$: with $(201, -188, 155)$ and the 020 prices,
$10^{14}(201A - 188B + 155) = 515536010532679$; and the floor excess at $83/18$ exceeds $.011$. -/
theorem eighteen_corner :
    (10 : ℚ) ^ 14 * (201 * (286773101283071 / 10 ^ 14) - 188 * (386307751847684 / 10 ^ 14) + 155) =
      515536010532679 ∧ (11 : ℚ) / 1000 < 240774999173 / 21875000000000 := by
  norm_num

/-! ### Note 026: the exact pooled minimum forces eighteen seats -/

/-- Note 026's word for $\lambda = (1^{14}, 2, 4)$: period $18$, cyclic sums
$(\sum d(d-1), \sum d_id_{i+1}, \sum d_id_{i+2}, \sum d) = (878, 492, 933, 115)$, i.e.
$(t, F, C_1, C_2) = (115/18, 439/9, 82/3, 311/6)$; $115/18$ is in lowest terms. -/
theorem eighteen_word :
    periodSums (![12, 1, 11, 3, 8, 7, 4, 10, 2, 11, 2, 10, 4, 7, 8, 3, 11, 1] : Fin 18 → ℕ) =
      (878, 492, 933, 115) ∧ Nat.gcd 115 18 = 1 := by
  decide

/-! ### Note 025: the soft cutoff -/

/-- Note 025's scribe line at $a = 13/1000$:
$(.60 - (4/3)(32a/3))^2 > 1.42\cdot10^{-6}\cdot45(32/a + 225)$ (margin about $0.4\%$). -/
theorem soft_cutoff_variance :
    let a : ℚ := 13 / 1000
    142 / 10 ^ 8 * 45 * (32 / a + 225) < (60 / 100 - 4 / 3 * (32 * a / 3)) ^ 2 := by
  norm_num

/-- Note 025's endpoint checks on $t \in \{7/60, 1/8\}$, $b = 1/2 - t$: the odd benchmark
$2/b + (b - 3t)^2/(6t^3) \le 5.335$, and the deficit $(4/3)(4.6 - .015/t - .008) - 5.335 > .60$. -/
theorem soft_cutoff_endpoints :
    (let t : ℚ := 7 / 60; 2 / (1 / 2 - t) + (1 / 2 - t - 3 * t) ^ 2 / (6 * t ^ 3) ≤ 5335 / 1000 ∧
      60 / 100 < 4 / 3 * (46 / 10 - 15 / 1000 / t - 8 / 1000) - 5335 / 1000) ∧
    (let t : ℚ := 1 / 8; 2 / (1 / 2 - t) + (1 / 2 - t - 3 * t) ^ 2 / (6 * t ^ 3) ≤ 5335 / 1000 ∧
      60 / 100 < 4 / 3 * (46 / 10 - 15 / 1000 / t - 8 / 1000) - 5335 / 1000) := by
  norm_num

/-- Note 025's finite length at $M = 2\cdot10^6$, $\delta = 7\cdot10^{-7}$, $X = 1.4\cdot10^{-6}$,
with $\sqrt X \le .00119$:
$X - \delta - (2/M)(X + \tfrac83\sqrt X + \delta) - (1 + 2/M)\frac4{3M} > 0$. -/
theorem soft_cutoff_finite (r : ℝ) (hr : r ≤ 119 / 100000) :
    let M : ℝ := 2 * 10 ^ 6
    let X : ℝ := 14 / 10 ^ 7
    let δ : ℝ := 7 / 10 ^ 7
    0 < X - δ - 2 / M * (X + 8 / 3 * r + δ) - (1 + 2 / M) * (4 / (3 * M)) := by
  norm_num; linarith

/-- $\sqrt{1.4\cdot10^{-6}} \le .00119$. -/
theorem soft_cutoff_sqrt : Real.sqrt (14 / 10 ^ 7) ≤ 119 / 100000 := by
  rw [Real.sqrt_le_left (by norm_num)]; norm_num

/-! ### Note 028: compulsory cycles -/

/-- Note 028's tried-to-break constant: $18819330637/8336424096000000000 > 2.2574\cdot10^{-9}$. -/
theorem walls_excess : (22574 : ℚ) / 10 ^ 13 < 18819330637 / 8336424096000000000 := by norm_num

/-! ### Note 030: even hit counts -/

/-- Note 030's scribe identity: with $H = l + r$, $b = l - r$, $s = x + y$, $e = b - x + y$,
$4(-(1+\lambda)(x(l-x) + y(r-y)) + 3(xr + yl) + \lambda xy)
 = (2+3\lambda)s^2 - 2(\lambda-2)Hs - (\lambda+6)b^2 + 4be + (\lambda+2)e^2$. -/
theorem fold_four_positions (l r x y lam : ℝ) :
    4 * (-(1 + lam) * (x * (l - x) + y * (r - y)) + 3 * (x * r + y * l) + lam * x * y) =
      (2 + 3 * lam) * (x + y) ^ 2 - 2 * (lam - 2) * (l + r) * (x + y) - (lam + 6) * (l - r) ^ 2 +
        4 * (l - r) * ((l - r) - x + y) + (lam + 2) * ((l - r) - x + y) ^ 2 := by
  ring

/-! ### Note 034: the price of forgetting the phase -/

/-- Note 034's scribe lines: for $L \ge 1.2\cdot10^6$, $S \le 1.8771$, $D \ge 2.1427$,
$0 \le B \le 3.864$: $(L-1)(1.55 - .655/L) + 2S \le (L+1)1.55$ (margin $7.9\cdot10^{-4}$) and
$(L-2)(D + .655B/L) + 4S < (L+2)(D + 1.47/L)$ (margin $1.5\cdot10^{-3}$). -/
theorem reset_budgets (L S D B : ℝ) (hL : 1200000 ≤ L) (hS : S ≤ 18771 / 10000)
    (hD : 21427 / 10000 ≤ D) (hB0 : 0 ≤ B) (hB : B ≤ 3864 / 1000) :
    (L - 1) * (155 / 100 - 655 / 1000 / L) + 2 * S ≤ (L + 1) * (155 / 100) ∧
    (L - 2) * (D + 655 / 1000 * B / L) + 4 * S < (L + 2) * (D + 147 / 100 / L) := by
  have hL0 : 0 < L := by linarith
  have hinv : 0 < 1 / L := by positivity
  have e1 : (L - 1) * (155 / 100 - 655 / 1000 / L) = 155 / 100 * L - 155 / 100 - 655 / 1000 + 655 / 1000 * (1 / L) := by
    field_simp; ring
  have e2 : (L - 2) * (D + 655 / 1000 * B / L) = L * D - 2 * D + 655 / 1000 * B - 1310 / 1000 * B * (1 / L) := by
    field_simp; ring
  have e3 : (L + 2) * (D + 147 / 100 / L) = L * D + 2 * D + 147 / 100 + 294 / 100 * (1 / L) := by
    field_simp; ring
  have hsmall : 1 / L ≤ 1 / 1200000 := one_div_le_one_div_of_le (by norm_num) hL
  rw [e1, e2, e3]
  constructor
  · nlinarith
  · nlinarith [mul_nonneg hB0 hinv.le]

/-! ### Note 036: the nine-seat wave inside the eighteen-seat word -/

/-- Note 036's tried-to-break on 026's compulsory word: $d_j - d_{j+9} = (-1)^j$ for all $j$, so
every odd Fourier index of the word sits at index nine. -/
theorem eighteen_half_alternation :
    let d : Fin 18 → ℤ := ![12, 1, 11, 3, 8, 7, 4, 10, 2, 11, 2, 10, 4, 7, 8, 3, 11, 1]
    ∀ j : Fin 9, d ⟨j, by omega⟩ - d ⟨j + 9, by omega⟩ = (-1) ^ (j : ℕ) := by
  decide

/-! ### Note 038: lags three to five -/

/-- Cyclic lag sum $\sum_i d_i d_{i+k}$ over one period. -/
def lagSum {n : ℕ} [NeZero n] (d : Fin n → ℕ) (k : ℕ) : ℕ :=
  ∑ i : Fin n, d i * d ⟨(i + k) % n, Nat.mod_lt _ (NeZero.pos n)⟩

/-- Note 038's tried-to-break: per seat, `01011` has lags 3, 4, 5 equal to $(2/5, 1/5, 3/5)$;
`01` has $(0, 1/2, 0)$; `011` has $(2/3, 1/3, 1/3)$. Against the $2/5 : 3/5$ time-matched mixture
the changes are $(0, -1/5, 2/5)$: one unit of lag four trades for two of lag five. -/
theorem lag_trade :
    (lagSum (![0, 1, 0, 1, 1] : Fin 5 → ℕ) 3, lagSum (![0, 1, 0, 1, 1] : Fin 5 → ℕ) 4,
      lagSum (![0, 1, 0, 1, 1] : Fin 5 → ℕ) 5) = (2, 1, 3) ∧
    (lagSum (![0, 1] : Fin 2 → ℕ) 3, lagSum (![0, 1] : Fin 2 → ℕ) 4,
      lagSum (![0, 1] : Fin 2 → ℕ) 5) = (0, 1, 0) ∧
    (lagSum (![0, 1, 1] : Fin 3 → ℕ) 3, lagSum (![0, 1, 1] : Fin 3 → ℕ) 4,
      lagSum (![0, 1, 1] : Fin 3 → ℕ) 5) = (2, 1, 1) ∧
    ((2 : ℚ) / 5 - (2 / 5 * 0 + 3 / 5 * (2 / 3)), (1 : ℚ) / 5 - (2 / 5 * (1 / 2) + 3 / 5 * (1 / 3)),
      (3 : ℚ) / 5 - (2 / 5 * 0 + 3 / 5 * (1 / 3))) = (0, -1 / 5, 2 / 5) := by
  refine ⟨by decide, by decide, by decide, by norm_num⟩

/-! ### Note 044: the cosine rule -/

/-- Note 044's scribe identity: for $k \ne 0$,
$(1-e)(x-k-1)^2 + e(1-1/k)(x-k)^2 = x^2 - 2(k+1)x + (k+1)^2 + e(4x - 2k - x^2/k - (k+1))$. -/
theorem cosine_square (x k e : ℝ) (hk : 2 ≤ k) :
    (1 - e) * (x - k - 1) ^ 2 + e * (1 - 1 / k) * (x - k) ^ 2 =
      x ^ 2 - 2 * (k + 1) * x + (k + 1) ^ 2 + e * (4 * x - 2 * k - x ^ 2 / k - (k + 1)) := by
  have : k ≠ 0 := by positivity
  field_simp
  ring

/-! ### Note 046: integer rows at three blocks -/

/-- Note 046's first scribe line: integers $x,y,z \ge -1$ give $(x+y+z)(x+2y+z) \ge 0$. The lower
endpoint matters: $(-2, 2, -1)$ gives $-1$. -/
theorem integer_three_blocks (x y z : ℤ) (hx : -1 ≤ x) (hy : -1 ≤ y) (hz : -1 ≤ z) :
    0 ≤ (x + y + z) * (x + 2 * y + z) := by
  rcases (show x + y + z ≤ -1 ∨ x + y + z = 0 ∨ 1 ≤ x + y + z by omega) with h | h | h
  · exact mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  · rw [h]; simp
  · exact mul_nonneg (by omega) (by omega)

/-- The lower endpoint in `integer_three_blocks` is needed: $(-2,2,-1)$ gives $-1$. -/
theorem integer_three_blocks_sharp : ((-2) + 2 + (-1) : ℤ) * ((-2) + 2 * 2 + (-1)) = -1 := by norm_num

/-- Note 046's second scribe line: on $u \in [0, 1/2]$, $\max(0, 3u - 1) \le 2u^2$ (tight at
$u = 1/2$). -/
theorem integer_arc (u : ℝ) (h0 : 0 ≤ u) (h1 : u ≤ 1 / 2) : max 0 (3 * u - 1) ≤ 2 * u ^ 2 := by
  rw [max_le_iff]
  exact ⟨by positivity, by nlinarith [mul_nonneg (by linarith : (0:ℝ) ≤ 1 - 2 * u) (by linarith : (0:ℝ) ≤ 1 - u)]⟩

/-! ### Note 047: a sharp diagonal -/

/-- Note 047's scribe identity: for $a > 0$,
$(a+1-b)\left((1-b)(z-a)^2/a + b(z-a-1)^2/(a+1)\right) - b(1-b) = ((a+1-b)z - a(a+1))^2/(a(a+1))$. -/
theorem cluster_identity (a b z : ℝ) (ha : 0 < a) :
    (a + 1 - b) * ((1 - b) * (z - a) ^ 2 / a + b * (z - a - 1) ^ 2 / (a + 1)) - b * (1 - b) =
      ((a + 1 - b) * z - a * (a + 1)) ^ 2 / (a * (a + 1)) := by
  have h1 : a ≠ 0 := ha.ne'
  have h2 : a + 1 ≠ 0 := by positivity
  field_simp
  ring

/-! ### Note 050: the spacing-30 lottery breaks at 50/9 -/

/-- Note 050's algebra: with $m = l + b$, $\rho = 2lb/m$, $p = (l+1)/2$: the threshold
$\rho \le 1 \iff m(2l-1) \le 2l^2$; the diagonal $m(l - \rho/2)/l^2 = 1$; $b(2l - \rho) = l\rho$;
and $2(p-\rho)(2l-\rho) - (l-\rho)(4p-3\rho) = \rho(1-\rho)$. -/
theorem thirty_algebra (l b : ℝ) (hl : 3 ≤ l) (hb : 0 < b) :
    let m := l + b
    let ρ := 2 * l * b / m
    let p := (l + 1) / 2
    (ρ ≤ 1 ↔ m * (2 * l - 1) ≤ 2 * l ^ 2) ∧ m * (l - ρ / 2) / l ^ 2 = 1 ∧
      b * (2 * l - ρ) = l * ρ ∧
      2 * (p - ρ) * (2 * l - ρ) - (l - ρ) * (4 * p - 3 * ρ) = ρ * (1 - ρ) := by
  intro m ρ p
  have hm : 0 < m := by simp only [m]; linarith
  have hl0 : l ≠ 0 := by positivity
  refine ⟨?_, ?_, ?_, ?_⟩
  · simp only [ρ, div_le_one hm, m]; constructor <;> intro h <;> nlinarith
  · simp only [ρ, m]; field_simp; ring
  · simp only [ρ, m]; field_simp; ring
  · simp only [p]; ring

/-- Note 050's end bill: for $\rho > 0$, $q = p - \rho > 0$, $l \ge 0$ and any real $x$,
$\rho(x/2 - l)^2 + q\max(0, x-l)^2 \ge l^2\rho q/(4p - 3\rho)$. -/
theorem thirty_end_bill (x l ρ p : ℝ) (hl : 0 ≤ l) (hρ : 0 < ρ) (hq : 0 < p - ρ) :
    l ^ 2 * ρ * (p - ρ) / (4 * p - 3 * ρ) ≤ ρ * (x / 2 - l) ^ 2 + (p - ρ) * max 0 (x - l) ^ 2 := by
  have hden : 0 < 4 * p - 3 * ρ := by linarith
  rw [div_le_iff₀ hden]
  rcases le_or_gt x l with h | h
  · rw [max_eq_left (by linarith)]
    have : l ^ 2 / 4 ≤ (x / 2 - l) ^ 2 := by nlinarith
    nlinarith [mul_le_mul_of_nonneg_left this hρ.le, mul_nonneg hρ.le (sq_nonneg l)]
  · rw [max_eq_right (by linarith)]
    set y := x - l
    have hx : x / 2 - l = (y - l) / 2 := by simp only [y]; ring
    rw [hx]
    nlinarith [sq_nonneg ((ρ + 4 * (p - ρ)) * y - ρ * l), mul_pos hρ hq]

/-- Note 050's diagonal change: with $c = 1 + \epsilon^2(u-1)$, $d = 1 + \epsilon^2(2u-1)$,
$u = l/(l+1) - t$, $v = 2u + st$,
$1 + \epsilon^2(v-1) - d - m[1 - c - (d-c)/l] = \epsilon^2 t[s - m(l+1)/l]$. -/
theorem thirty_diagonal_change (l m s t ε : ℝ) (hl : 0 < l) :
    let u := l / (l + 1) - t
    let v := 2 * u + s * t
    let c := 1 + ε ^ 2 * (u - 1)
    let d := 1 + ε ^ 2 * (2 * u - 1)
    1 + ε ^ 2 * (v - 1) - d - m * (1 - c - (d - c) / l) = ε ^ 2 * t * (s - m * (l + 1) / l) := by
  intro u v c d
  have : l + 1 ≠ 0 := by positivity
  simp only [u, v, c, d]; field_simp; ring

/-- Note 050's tried-to-break at $l = 5$, $t = 1/1000$: the scalar test
$(1-u)((l-1)/(v-u) + 2/v)$ exceeds $1$ by exactly $16/6310119$ at $s = 20/3$ and is below $1$ at
$s = 27/4$; the threshold is $2l^2/(2l-1) = 50/9$; and the losing horizons $m = 17/3, 35/6, 6$ lie
above $45/8$ (where $6m/5 > 27/4$), while $m = 11/2, 16/3$ lie below $50/9$. -/
theorem thirty_scalar_test :
    let T := fun s : ℚ => (1 - (5 / 6 - 1 / 1000)) *
      (4 / ((2 * (5 / 6 - 1 / 1000) + s / 1000) - (5 / 6 - 1 / 1000)) +
        2 / (2 * (5 / 6 - 1 / 1000) + s / 1000))
    T (20 / 3) - 1 = 16 / 6310119 ∧ T (27 / 4) < 1 ∧ (2 * 5 ^ 2 / (2 * 5 - 1) : ℚ) = 50 / 9 ∧
    (45 / 8 : ℚ) < 17 / 3 ∧ (45 / 8 : ℚ) < 35 / 6 ∧ (45 / 8 : ℚ) < 6 ∧
    (11 / 2 : ℚ) < 50 / 9 ∧ (16 / 3 : ℚ) < 50 / 9 ∧ 6 / 5 * (45 / 8 : ℚ) = 27 / 4 := by
  norm_num

/-! ### Note 056: integer waves cost order 1/k -/

/-- Note 056's scribe line, **with $D \ge 2$**: integers $I \ge 0$, $H$ with $2I \le 2D + H$ give
$2HI \le DH(H+1)$. (The application has $D = lk \ge 3$.) -/
theorem wave_pointwise (D I H : ℤ) (hD : 2 ≤ D) (hI : 0 ≤ I) (h : 2 * I ≤ 2 * D + H) :
    2 * H * I ≤ D * H * (H + 1) := by
  rcases (show H ≤ -1 ∨ H = 0 ∨ H = 1 ∨ 2 ≤ H by omega) with hH | hH | hH | hH
  · nlinarith [mul_nonneg (by linarith : (0:ℤ) ≤ -H) hI,
      mul_nonneg (by linarith : (0:ℤ) ≤ D) (mul_nonneg (by linarith : (0:ℤ) ≤ -H) (by linarith : (0:ℤ) ≤ -H - 1))]
  · subst hH; simp
  · subst hH; omega
  · have h1 : 2 * D + H ≤ D * (H + 1) := by nlinarith
    nlinarith [mul_le_mul_of_nonneg_left h ((by linarith : (0:ℤ) ≤ H)),
      mul_le_mul_of_nonneg_left h1 ((by linarith : (0:ℤ) ≤ H))]

/-- The scribe line as posted (hypothesis $D \ge 1$) is false at $D = 1$: $(D, I, H) = (1, 2, 2)$
has $2I = 4 \le 2D + H = 4$ but $2HI = 8 > 6 = DH(H+1)$. -/
theorem wave_pointwise_D1_fails :
    ¬ ∀ D I H : ℤ, 1 ≤ D → 0 ≤ I → 2 * I ≤ 2 * D + H → 2 * H * I ≤ D * H * (H + 1) := by
  intro h
  have := h 1 2 2 (by norm_num) (by norm_num) (by norm_num)
  norm_num at this

/-- Note 056's tried-to-breaks: fractional $H = -1/2$ at $D = 2$, $I = 0$ breaks the bound, and
the upper constant $(8p^2 - 2p)/(8p^2 + D - 1)$ at $p = 1$, $D = 6$ is $6/13$. -/
theorem wave_checks :
    ¬ (2 * (-1 / 2 : ℚ) * 0 ≤ 2 * (-1 / 2) * (-1 / 2 + 1)) ∧
    ((8 * 1 ^ 2 - 2 * 1) / (8 * 1 ^ 2 + 6 - 1) : ℚ) = 6 / 13 := by
  norm_num

end Conf2Round36Island1
