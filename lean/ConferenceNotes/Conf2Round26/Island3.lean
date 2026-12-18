import Mathlib
import ConferenceNotes.Conf2Round25.Island3

/-!
# Round 26, Island 3: rough-sector Beta(0,1) ratio at t = 9

Seals the finite pieces of room note 001 (`r26_rough9_beta01_iv`): the four-part term
`-125/8748`, the exact rational sums for `E_9` and `C_comp,9`, the margin over Lichtman's
`3.36447`, and the `12 x_1 x_2` bound on the five-part score from `0 <= g'' <= 3`.
The grid sums for the pair term, the three-part term and `|k5|`, `|k7|` stay external.
-/

namespace Conf2Round26Island3

/-- The four-part term at `t = 9`: `-(1/2) (1 - 4/9)^3 / 6 = -125/8748`. -/
theorem rough4_exact : -((1 : ℚ) / 2 * (1 - 4 / 9) ^ 3 / 6) = -125 / 8748 := by norm_num

/-- With weight `1/(4! a b c d)` the four-part integrand of `(3/2) g_2 - g_4` is the constant
`-1/2` on the simplex, so no quadrature is needed. -/
theorem rough4_density (a b c d : ℝ) (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (hd : 0 < d)
    (hs : a + b + c + d = 1) :
    (3 / 2 * Conf2Round25Island3.Qp 2 (![a, b, c, d] : Fin 4 → ℝ)
      - Conf2Round25Island3.Qp 4 (![a, b, c, d] : Fin 4 → ℝ)) / (24 * a * b * c * d)
      = -1 / 2 := by
  rw [(Conf2Round25Island3.mobius_beta01_quad_exact a b c d ha.le hb.le hc.le hd.le hs).1]
  have : 0 < a * b * c * d := by positivity
  field_simp
  ring

/-- Exact sum of the stored rational summands for `E_9 = g(0) + pair + C3 + k4 - k5 - k7`:
it is at least `4406792/5000000`. The JSON field `E_lower = 4406793/5000000` is `1.4e-7`
above this sum, see `E_lower_json_too_big`. -/
theorem E9_lower :
    (4406792 : ℚ) / 5000000 ≤
      5 / 16 + 2332531 / 5000000 + 90387 / 625000 + (-125 / 8748)
        - 278839 / 10000000 - 94063 / 1000000000 := by norm_num

/-- The JSON `E_lower = 4406793/5000000` is not implied by the stored summands. -/
theorem E_lower_json_too_big :
    ¬ ((4406793 : ℚ) / 5000000 ≤
      5 / 16 + 2332531 / 5000000 + 90387 / 625000 + (-125 / 8748)
        - 278839 / 10000000 - 94063 / 1000000000) := by norm_num

/-- Exact sum for `C_comp,9 <= C3pos + k5 + k7 <= 869393/5000000`. -/
theorem C9_upper :
    (729503 : ℚ) / 5000000 + 278839 / 10000000 + 94063 / 1000000000 ≤ 869393 / 5000000 := by
  norm_num

/-- The certified ratio margin: `4406792/869393 > 5.068 > 3.36447`. -/
theorem ratio_margin : (3.36447 : ℚ) < 5.068 ∧ (5.068 : ℚ) < 4406792 / 869393 := by
  constructor <;> norm_num

/-- Chained form: any `E >= 4406792/5000000` and `0 < C <= 869393/5000000` give `E/C > 5.068`. -/
theorem ratio_gt (E C : ℚ) (hE : (4406792 : ℚ) / 5000000 ≤ E) (hC : 0 < C)
    (hC' : C ≤ 869393 / 5000000) : (5.068 : ℚ) < E / C := by
  rw [lt_div_iff₀ hC]
  nlinarith

/-- Version 2 of `r26_rough9_beta01_iv.json`: the stored pieces sum exactly to `E_lower`. -/
theorem E9_v2_identity :
    (5 : ℚ) / 16 + 2332531 / 5000000 + 90387 / 625000 + (-125 / 8748)
      - 33923 / 2500000 - 94063 / 1000000000 = 1958837193619 / 2187000000000 := by norm_num

/-- Version 2: the stored pieces sum exactly to `C_comp_upper`. -/
theorem C9_v2_identity :
    (729503 : ℚ) / 5000000 + 33923 / 2500000 + 94063 / 1000000000
      = 159563863 / 1000000000 := by norm_num

/-- Version 2 margin: `E_lower / C_comp_upper > 5.613 > 3.36447`. -/
theorem ratio_v2_margin :
    (3.36447 : ℚ) < 5.613 ∧
      (5.613 : ℚ) < (1958837193619 / 2187000000000) / (159563863 / 1000000000) := by
  constructor <;> norm_num

/-- `r26_beta01_zero_float_cert.json`, Beta(0,1): the four upward-rounded summands
`C3 + odd_lo + rem_lo + hi_tail` sum exactly to `C_comp_ub = 310617/1000000`. -/
theorem beta01_cert_sum :
    (63241 : ℚ) / 250000 + 51539 / 1000000 + 1 / 1000000 + 6113 / 1000000
      = 310617 / 1000000 := by norm_num

/-- Beta(0,1): `1 / C_comp_ub = 1000000/310617 > 3.1899`, the record to beat. The external
inputs (the four summands) come from the pure-integer replay. -/
theorem beta01_cert_margin : (31899 : ℚ) / 10000 < 1000000 / 310617 := by norm_num

/-- Beta(0,0), same file: the four summands sum exactly to `C_comp_ub = 63939/200000`. -/
theorem beta00_cert_sum :
    (140957 : ℚ) / 500000 + 4213 / 125000 + 1 / 1000000 + 1019 / 250000
      = 63939 / 200000 := by norm_num

/-- Beta(0,0): `200000/63939 > 3.127`, which does not beat `3.1899`. -/
theorem beta00_cert_ratio : (3127 : ℚ) / 1000 < 200000 / 63939 ∧
    (200000 : ℚ) / 63939 < 31899 / 10000 := by constructor <;> norm_num

/-- Door note 004, five-sign weighted maximum step: if the dual multipliers `a j` are nonnegative
with `sum a j <= 1` and the norms `D j` are nonnegative and at most `M`, then
`sum a j D j <= M`. Nonnegativity of `D` is needed: with all `a j = 0` and `M < 0` the
claim fails. -/
theorem weighted_max_le (a D : Fin 5 → ℝ) (M : ℝ) (ha : ∀ j, 0 ≤ a j)
    (hsum : ∑ j, a j ≤ 1) (hD0 : ∀ j, 0 ≤ D j) (hDM : ∀ j, D j ≤ M) :
    ∑ j, a j * D j ≤ M := by
  have hM : 0 ≤ M := le_trans (hD0 0) (hDM 0)
  calc ∑ j, a j * D j ≤ ∑ j, a j * M :=
        Finset.sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (hDM j) (ha j)
    _ = (∑ j, a j) * M := by rw [Finset.sum_mul]
    _ ≤ 1 * M := mul_le_mul_of_nonneg_right hsum hM
    _ = M := one_mul M

/-- Backward difference `Delta_a f (y) = f y - f (y - a)`. -/
def bd (a : ℝ) (f : ℝ → ℝ) (y : ℝ) : ℝ := f y - f (y - a)

/-- Backward differences commute, so any two parts of a five-part score may be taken inner. -/
theorem bd_comm (a b : ℝ) (f : ℝ → ℝ) : bd a (bd b f) = bd b (bd a f) := by
  funext y
  simp only [bd]
  ring_nf

/-- The composite of backward differences over a list of step sizes. -/
def bdChain (l : List ℝ) (g : ℝ → ℝ) : ℝ → ℝ := l.foldr bd g

/-- Full permutation invariance: backward differences commute, so the composite over any
reordering of the steps is the same function. This formalises "invariant under all of `S_n`"
for the five-part score of room note 011, with no appeal to generators. -/
theorem bdChain_perm {l l' : List ℝ} (h : l.Perm l') (g : ℝ → ℝ) :
    bdChain l g = bdChain l' g := by
  induction h with
  | nil => rfl
  | cons x _ ih => simp only [bdChain, List.foldr_cons] at *; rw [ih]
  | swap x y l => simp only [bdChain, List.foldr_cons]; exact bd_comm y x _
  | trans _ _ ih1 ih2 => exact ih1.trans ih2

/-- The five-part score `Delta_{a1} ... Delta_{a5} g` is unchanged by any permutation of the
five parts, in the form used for integrating over orderings. -/
theorem fifth_score_perm (a : Fin 5 → ℝ) (σ : Equiv.Perm (Fin 5)) (g : ℝ → ℝ) :
    bdChain (List.ofFn (fun i => a (σ i))) g = bdChain (List.ofFn a) g := by
  apply bdChain_perm
  exact Equiv.Perm.ofFn_comp_perm σ a

/-- A difference of a function with values in `[0, M]` has absolute value at most `M`. -/
theorem bd_abs_le_of_nonneg (a M : ℝ) (f : ℝ → ℝ) (h0 : ∀ y, 0 ≤ f y) (hM : ∀ y, f y ≤ M)
    (y : ℝ) : |bd a f y| ≤ M := by
  unfold bd
  rw [abs_le]
  constructor <;> linarith [h0 y, h0 (y - a), hM y, hM (y - a)]

/-- A difference of a function bounded by `M` in absolute value is bounded by `2 M`. -/
theorem bd_abs_le_double (a M : ℝ) (f : ℝ → ℝ) (hM : ∀ y, |f y| ≤ M) (y : ℝ) :
    |bd a f y| ≤ 2 * M := by
  unfold bd
  have h1 := hM y
  have h2 := hM (y - a)
  rw [abs_le] at *
  constructor <;> linarith [h1.1, h1.2, h2.1, h2.2]

/-- Five-part bound: if every second difference of `g` lies in `[0, 3 a b]` (the discrete form of
`0 <= g'' <= 3`), the fifth difference is at most `12 a1 a2` in absolute value. -/
theorem fifth_diff_bound (g : ℝ → ℝ)
    (hg : ∀ a b y : ℝ, 0 ≤ a → 0 ≤ b → 0 ≤ bd a (bd b g) y ∧ bd a (bd b g) y ≤ 3 * a * b)
    (a1 a2 a3 a4 a5 : ℝ) (h1 : 0 ≤ a1) (h2 : 0 ≤ a2) (y : ℝ) :
    |bd a3 (bd a4 (bd a5 (bd a1 (bd a2 g)))) y| ≤ 12 * a1 * a2 := by
  have hF : ∀ z, |bd a5 (bd a1 (bd a2 g)) z| ≤ 3 * a1 * a2 :=
    fun z => bd_abs_le_of_nonneg a5 (3 * a1 * a2) _ (fun w => (hg a1 a2 w h1 h2).1)
      (fun w => (hg a1 a2 w h1 h2).2) z
  have hG : ∀ z, |bd a4 (bd a5 (bd a1 (bd a2 g))) z| ≤ 2 * (3 * a1 * a2) :=
    fun z => bd_abs_le_double a4 _ _ hF z
  have hH := bd_abs_le_double a3 _ _ hG y
  linarith

/-- Door note 002 gate: mixing the two endpoint discrepancies (in units of `10^-8`) with weight
`t <= 1000001/2000000` on the positive endpoint stays below `208106300`. The margin at the
largest `t` is `77.48`. -/
theorem common_budget_gate (t : ℚ) (h0 : 0 ≤ t) (h1 : t ≤ 1000001 / 2000000) :
    (1 - t) * 208086766 + t * 208125679 < 208106300 := by
  nlinarith

/-- Even-power smooth Mobius dual `Beta(0,2)`, untruncated polynomial form
`(15/8) T^2 - (5/2) T^4 + 2 T^6` with `T = 1/2 - s`. For even `k` and parts summing to one, half
the untruncated alternating sum equals the truncated `Q` of room note 010 by the symmetry
`S -> S^c` (not re-proved here). -/
noncomputable def gB2 (s : ℝ) : ℝ := 15 / 8 * (1 / 2 - s) ^ 2 - 5 / 2 * (1 / 2 - s) ^ 4 + 2 * (1 / 2 - s) ^ 6

/-- Semiprime slack: `x - (g(0) - g(x)) = x^4 (2 x^2 - 6 x + 5)`, which is nonnegative. -/
theorem beta02_semiprime_slack (x : ℝ) :
    x - (gB2 0 - gB2 x) = x ^ 4 * (2 * x ^ 2 - 6 * x + 5) ∧ 0 ≤ x ^ 4 * (2 * x ^ 2 - 6 * x + 5) := by
  refine ⟨by unfold gB2; ring, ?_⟩
  have : 0 < 2 * x ^ 2 - 6 * x + 5 := by nlinarith [sq_nonneg (x - 3 / 2)]
  positivity

/-- `k = 3` superadditivity derivative: `15/8 - 15/2 t^2 + 10 t^4 = (5/8)((4t^2 - 3/2)^2 + 3/4)`,
which is positive. -/
theorem beta02_k3_derivative (t : ℝ) :
    15 / 8 - 15 / 2 * t ^ 2 + 10 * t ^ 4 = 5 / 8 * ((4 * t ^ 2 - 3 / 2) ^ 2 + 3 / 4) ∧
      0 < 5 / 8 * ((4 * t ^ 2 - 3 / 2) ^ 2 + 3 / 4) := by
  refine ⟨by ring, by positivity⟩
/-- `k = 4`: on `a + b + c + d = 1`, `(1/2) sum_S (-1)^|S| g(x_S) =
-60 a b c d (ab + ac + ad + bc + bd + cd)`, which is nonpositive for nonnegative parts. -/
theorem beta02_k4_exact (a b c d : ℝ) (hs : a + b + c + d = 1) :
    1 / 2 * (gB2 0 - gB2 (a) - gB2 (b) - gB2 (c) - gB2 (d) + gB2 (a + b) + gB2 (a + c) + gB2 (a + d) + gB2 (b + c) + gB2 (b + d) + gB2 (c + d) - gB2 (a + b + c) - gB2 (a + b + d) - gB2 (a + c + d) - gB2 (b + c + d) + gB2 (a + b + c + d)) =
      -(60 * a * b * c * d * (a * b + a * c + a * d + b * c + b * d + c * d)) := by
  have hd : d = 1 - a - b - c := by linarith
  subst hd
  unfold gB2
  ring

/-- `k = 4` sign: nonpositive on nonnegative parts. -/
theorem beta02_k4_nonpos (a b c d : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d) :
    -(60 * a * b * c * d * (a * b + a * c + a * d + b * c + b * d + c * d)) ≤ 0 := by
  have : 0 ≤ 60 * a * b * c * d * (a * b + a * c + a * d + b * c + b * d + c * d) := by positivity
  linarith
/-- `k = 5` three-step polynomial: on `a + b + c = 1`, with `u = 1/2 - a` etc., the walk
polynomial equals `-16 ((uv + vw + wu)^2 + uvw)`, nonpositive for `a, b, c <= 1/2`. -/
theorem beta02_k5_three_step (a b c : ℝ) (hs : a + b + c = 1) :
    2 * (3 * a ^ 2 - 1) * (a ^ 2 - (b - c) ^ 2) + (a ^ 4 - (b - c) ^ 4)
        + 4 * a * ((b + c) ^ 3 - a ^ 3 + (a ^ 2 - 1) * (b + c - a))
      = -16 * (((1 / 2 - a) * (1 / 2 - b) + (1 / 2 - b) * (1 / 2 - c)
          + (1 / 2 - c) * (1 / 2 - a)) ^ 2 + (1 / 2 - a) * (1 / 2 - b) * (1 / 2 - c)) := by
  have hc : c = 1 - a - b := by linarith
  subst hc
  ring

/-- `k = 5` sign: nonpositive when `a, b, c <= 1/2`. -/
theorem beta02_k5_nonpos (a b c : ℝ) (ha : a ≤ 1 / 2) (hb : b ≤ 1 / 2) (hc : c ≤ 1 / 2) :
    -16 * (((1 / 2 - a) * (1 / 2 - b) + (1 / 2 - b) * (1 / 2 - c)
          + (1 / 2 - c) * (1 / 2 - a)) ^ 2 + (1 / 2 - a) * (1 / 2 - b) * (1 / 2 - c)) ≤ 0 := by
  have hu : 0 ≤ 1 / 2 - a := by linarith
  have hv : 0 ≤ 1 / 2 - b := by linarith
  have hw : 0 ≤ 1 / 2 - c := by linarith
  have : 0 ≤ ((1 / 2 - a) * (1 / 2 - b) + (1 / 2 - b) * (1 / 2 - c)
          + (1 / 2 - c) * (1 / 2 - a)) ^ 2 + (1 / 2 - a) * (1 / 2 - b) * (1 / 2 - c) := by
    positivity
  linarith
/-- `k = 6`: on `a + ... + f = 1`, `(1/2) sum_S (-1)^|S| g(x_S) = 720 a b c d e f`,
so `C_6 = 720 / (6! 5!) = 1/120`. -/
theorem beta02_k6_exact (a b c d e f : ℝ) (hs : a + b + c + d + e + f = 1) :
    1 / 2 * (gB2 0 - gB2 (a) - gB2 (b) - gB2 (c) - gB2 (d) - gB2 (e) - gB2 (f) + gB2 (a + b) + gB2 (a + c) + gB2 (a + d) + gB2 (a + e) + gB2 (a + f) + gB2 (b + c) + gB2 (b + d) + gB2 (b + e) + gB2 (b + f) + gB2 (c + d) + gB2 (c + e) + gB2 (c + f) + gB2 (d + e) + gB2 (d + f) + gB2 (e + f) - gB2 (a + b + c) - gB2 (a + b + d) - gB2 (a + b + e) - gB2 (a + b + f) - gB2 (a + c + d) - gB2 (a + c + e) - gB2 (a + c + f) - gB2 (a + d + e) - gB2 (a + d + f) - gB2 (a + e + f) - gB2 (b + c + d) - gB2 (b + c + e) - gB2 (b + c + f) - gB2 (b + d + e) - gB2 (b + d + f) - gB2 (b + e + f) - gB2 (c + d + e) - gB2 (c + d + f) - gB2 (c + e + f) - gB2 (d + e + f) + gB2 (a + b + c + d) + gB2 (a + b + c + e) + gB2 (a + b + c + f) + gB2 (a + b + d + e) + gB2 (a + b + d + f) + gB2 (a + b + e + f) + gB2 (a + c + d + e) + gB2 (a + c + d + f) + gB2 (a + c + e + f) + gB2 (a + d + e + f) + gB2 (b + c + d + e) + gB2 (b + c + d + f) + gB2 (b + c + e + f) + gB2 (b + d + e + f) + gB2 (c + d + e + f) - gB2 (a + b + c + d + e) - gB2 (a + b + c + d + f) - gB2 (a + b + c + e + f) - gB2 (a + b + d + e + f) - gB2 (a + c + d + e + f) - gB2 (b + c + d + e + f) + gB2 (a + b + c + d + e + f)) = 720 * a * b * c * d * e * f := by
  have hf : f = 1 - a - b - c - d - e := by linarith
  subst hf
  unfold gB2
  ring

/-- The Beta(0,2) `k = 6` constant: `720 / (6! * 5!) = 1/120`. -/
theorem beta02_k6_constant : (720 : ℚ) / (720 * 120) = 1 / 120 := by norm_num

/-- Door note 006 moments of `T = sum Y_i^2` on the uniform 4-coordinate simplex (Dirichlet(1,1,1,1)):
`E Y^2 = 2/(4*5)` gives `E T = 2/5`. -/
theorem simplex4_ET : (4 : ℚ) * (2 / (4 * 5)) = 2 / 5 := by norm_num

/-- `E T^2 = (4 * 24 + 12 * 4) / 840 = 6/35`, from `E Y^4 = 24/840` and `E Y_i^2 Y_j^2 = 4/840`. -/
theorem simplex4_ET2 : ((4 : ℚ) * 24 + 12 * 4) / 840 = 6 / 35 := by norm_num

/-- A two-node law with nodes `a < b` and mean `m` has second moment `m (a + b) - a b`. -/
theorem two_node_second_moment (a b m : ℝ) (hab : a ≠ b) :
    a ^ 2 + (m - a) / (b - a) * (b ^ 2 - a ^ 2) = m * (a + b) - a * b := by
  have : b - a ≠ 0 := sub_ne_zero.mpr (Ne.symm hab)
  field_simp
  ring

/-- The upper-majorant node pair `(8/21, 1)` matches both moments of `T`, and its mass on
the upper node lies in `[0,1]`. -/
theorem radau_upper_nodes :
    (2 / 5 : ℚ) * (8 / 21 + 1) - 8 / 21 * 1 = 6 / 35 ∧
      0 ≤ (2 / 5 - 8 / 21 : ℚ) / (1 - 8 / 21) ∧ (2 / 5 - 8 / 21 : ℚ) / (1 - 8 / 21) ≤ 1 := by
  refine ⟨by norm_num, by norm_num, by norm_num⟩

/-- The lower-minorant node pair `(1/4, 10/21)` matches both moments of `T`, and its mass on
the upper node lies in `[0,1]`. -/
theorem radau_lower_nodes :
    (2 / 5 : ℚ) * (1 / 4 + 10 / 21) - 1 / 4 * (10 / 21) = 6 / 35 ∧
      0 ≤ (2 / 5 - 1 / 4 : ℚ) / (10 / 21 - 1 / 4) ∧
        (2 / 5 - 1 / 4 : ℚ) / (10 / 21 - 1 / 4) ≤ 1 := by
  refine ⟨by norm_num, by norm_num, by norm_num⟩

end Conf2Round26Island3
