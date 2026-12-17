import Mathlib

/-!
# Conference 2, Round 10, Island 1 (scribe: quorum-trellis)

Finite-difference "flashlights" for a trade (room notes 005, 006).
-/

namespace Conf2Round10Island1Quorum

/-- Two directions: the square flashlight sees `2uv` (note 006). -/
theorem square_flashlight (n u v : ℤ) :
    n ^ 2 + (n + u + v) ^ 2 - (n + u) ^ 2 - (n + v) ^ 2 = 2 * u * v := by ring

/-- Zero-sum residue tables: the plain sum sees nothing. -/
theorem linear_flashlight (n u v : ℤ) :
    n + (n + u + v) - (n + u) - (n + v) = 0 := by ring

/-- Three directions: squares go dark, cubes see `6uvw` (note 006). -/
theorem cube_flashlight (n u v w : ℤ) :
    (n + u + v + w) ^ 3 - (n + u + v) ^ 3 - (n + u + w) ^ 3 - (n + v + w) ^ 3
      + (n + u) ^ 3 + (n + v) ^ 3 + (n + w) ^ 3 - n ^ 3 = 6 * u * v * w := by ring

/-- Three directions: the square signal vanishes identically. -/
theorem square_dark_in_three (n u v w : ℤ) :
    (n + u + v + w) ^ 2 - (n + u + v) ^ 2 - (n + u + w) ^ 2 - (n + v + w) ^ 2
      + (n + u) ^ 2 + (n + v) ^ 2 + (n + w) ^ 2 - n ^ 2 = 0 := by ring

/-- Divisibility: if `f ∣ u` and `g ∣ v` then `2 f g ∣` the square signal. -/
theorem signal_divisible (n u v f g : ℤ) (hf : f ∣ u) (hg : g ∣ v) :
    2 * (f * g) ∣ n ^ 2 + (n + u + v) ^ 2 - (n + u) ^ 2 - (n + v) ^ 2 := by
  rw [square_flashlight]
  obtain ⟨a, rfl⟩ := hf
  obtain ⟨b, rfl⟩ := hg
  exact ⟨a * b, by ring⟩


/-! ## Note 009: budget and greedy split for fixed shifts below 1/4 -/

/-- The two box capacities multiply to `Y = X^(1/2 - 6η)`. -/
theorem budget_Y (η : ℚ) : (1 / 3 - 3 * η) + (1 / 6 - 3 * η) = 1 / 2 - 6 * η := by ring

/-- Type II margin `J = M/(D R^2)` is at least `X^(8η)` when `M = X^(2/3)`,
`D ≤ X^(1/3-2η)`, `R ≤ X^(1/6-3η)`. -/
theorem J_margin (η : ℚ) :
    2 / 3 - (1 / 3 - 2 * η) - 2 * (1 / 6 - 3 * η) = 8 * η := by ring

/-- Margin `N/D ≥ X^(2η)` for `N = X^(1/3)`, `D ≤ X^(1/3-2η)`. -/
theorem ND_margin (η : ℚ) : 1 / 3 - (1 / 3 - 2 * η) = 2 * η := by ring

/-- For every fixed `0 < δ < 1/4` there is `η ∈ (0, .005)` with `2δ < 1/2 - 6η`. -/
theorem eta_exists (δ : ℚ) (hδ : δ < 1 / 4) :
    ∃ η : ℚ, 0 < η ∧ η < 5 / 1000 ∧ 2 * δ < 1 / 2 - 6 * η := by
  refine ⟨min (5 / 2000) ((1 / 4 - δ) / 6), lt_min (by norm_num) (by linarith),
    lt_of_le_of_lt (min_le_left _ _) (by norm_num), ?_⟩
  have := min_le_right (5 / 2000 : ℚ) ((1 / 4 - δ) / 6)
  linarith

/-- The Rosser condition `log Y / log z > 2` is `2δ < 1/2 - 6η`, for `δ > 0`. -/
theorem rosser_ratio (δ η : ℚ) (hδ : 0 < δ) (h : 2 * δ < 1 / 2 - 6 * η) :
    2 < (1 / 2 - 6 * η) / δ := by
  rw [lt_div_iff₀ hδ]; linarith

/-- The first prime fits the first box: `δ < 1/4`, `η < .005` give `δ < 1/3 - 3η`. -/
theorem first_prime_fits (δ η : ℚ) (hδ : δ < 1 / 4) (hη : η < 5 / 1000) :
    δ < 1 / 3 - 3 * η := by linarith

/-- Greedy allocation: if the next prime `p` fits neither box then the whole
prefix product times `p^2` exceeds `A R`, the capacity of `Y`. -/
theorem greedy_contradiction (a b p A R : ℝ) (hA : 0 ≤ A) (hR : 0 ≤ R)
    (h1 : A < a * p) (h2 : R < b * p) : A * R < (a * b) * p ^ 2 := by
  calc A * R < (a * p) * (b * p) := mul_lt_mul'' h1 h2 hA hR
    _ = (a * b) * p ^ 2 := by ring

/-- Rosser test reduction at an even index: if `q ≥ p` then
`P q^3 ≥ P q p^2`, so the test at `i-1` implies the capacity test at `i`. -/
theorem rosser_even_step (P p q Y : ℝ) (hP : 0 ≤ P) (hp : 0 ≤ p) (hpq : p ≤ q)
    (h : P * q ^ 3 < Y) : P * q * p ^ 2 < Y := by
  have : p ^ 2 ≤ q ^ 2 := by nlinarith
  have h2 : P * q * p ^ 2 ≤ P * q * q ^ 2 := by
    apply mul_le_mul_of_nonneg_left this
    have : 0 ≤ q := le_trans hp hpq
    positivity
  nlinarith

/-! ## Note 012: band arithmetic for fixed shifts below .235 -/

/-- Two large centers in `(max(.35, 2δ), .47)` force the third exponent into `(.06, .3)`. -/
theorem third_band (a b : ℚ) (ha : 7 / 20 < a) (hb : 7 / 20 < b)
    (ha' : a < 47 / 100) (hb' : b < 47 / 100) :
    6 / 100 < 1 - a - b ∧ 1 - a - b < 3 / 10 := by
  constructor <;> linarith

/-- Every pair on a triple exceeds `.53` in combined exponent. -/
theorem pairs_exceed (a b : ℚ) (ha : 7 / 20 < a) (hb : 7 / 20 < b)
    (ha' : a < 47 / 100) (hb' : b < 47 / 100) :
    53 / 100 < a + b ∧ 53 / 100 < a + (1 - a - b) ∧ 53 / 100 < b + (1 - a - b) := by
  refine ⟨?_, ?_, ?_⟩ <;> linarith

/-- Centers above `2δ` and below `.47` exist iff `δ < .235`. -/
theorem centers_exist_iff (δ : ℚ) :
    (∃ c : ℚ, max (7 / 20) (2 * δ) < c ∧ c < 47 / 100) ↔ δ < 47 / 200 := by
  constructor
  · rintro ⟨c, h1, h2⟩
    have := lt_of_le_of_lt (le_max_right _ _) h1
    linarith
  · intro h
    refine ⟨(max (7 / 20) (2 * δ) + 47 / 100) / 2, ?_, ?_⟩ <;>
      · have : max (7 / 20) (2 * δ) < 47 / 100 := max_lt (by norm_num) (by linarith)
        linarith

/-! ## Note 016: the triangle swap -/

/-- Visible census of a multiset of divisor sizes at level `V`. -/
def census (V : ℕ) (m : Multiset ℕ) : Multiset ℕ := m.filter (fun s => s ≤ V)

/-- Triangle swap: three semiprimes `(N - q_i, q_i)` and one triple `(q1, q2, q3)` with
`q1 + q2 + q3 = N` and each `q_i < N - V` have the same visible census. -/
theorem triangle_swap_census (N V q1 q2 q3 : ℕ) (hsum : q1 + q2 + q3 = N)
    (h1 : q1 < N - V) (h2 : q2 < N - V) (h3 : q3 < N - V) :
    census V {N - q1, q1, N - q2, q2, N - q3, q3}
      = census V {q1, q2, q3, q1 + q2, q1 + q3, q2 + q3} := by
  unfold census
  have e1 : ¬ (N - q1 ≤ V) := by omega
  have e2 : ¬ (N - q2 ≤ V) := by omega
  have e3 : ¬ (N - q3 ≤ V) := by omega
  have f1 : ¬ (q1 + q2 ≤ V) := by omega
  have f2 : ¬ (q1 + q3 ≤ V) := by omega
  have f3 : ¬ (q2 + q3 ≤ V) := by omega
  simp only [Multiset.insert_eq_cons, Multiset.filter_cons, Multiset.filter_singleton,
    e1, e2, e3, f1, f2, f3, ite_false, Multiset.empty_eq_zero, add_zero, zero_add]

/-- The 17-grid witness at level 9 (note 016). -/
theorem witness_17 :
    census 9 {10, 7, 10, 7, 14, 3} = census 9 {7, 7, 3, 14, 10, 10} := by decide

/-- The 23-grid witness at level 12 (note 016). -/
theorem witness_23 :
    census 12 {19, 4, 14, 9, 13, 10} = census 12 {10, 9, 4, 19, 14, 13} := by decide

/-- A triangle with all sides below `N - V` exists iff `N ≤ 3 (N - V - 1)`, `N ≥ 3`. -/
theorem triangle_exists (N V : ℕ) (hN : 3 ≤ N) (h : N ≤ 3 * (N - V - 1)) :
    ∃ q1 q2 q3 : ℕ, 0 < q1 ∧ 0 < q2 ∧ 0 < q3 ∧ q1 + q2 + q3 = N ∧
      q1 < N - V ∧ q2 < N - V ∧ q3 < N - V := by
  refine ⟨(N + 2) / 3, (N - (N + 2) / 3 + 1) / 2, N - (N + 2) / 3 - (N - (N + 2) / 3 + 1) / 2,
    ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> omega

/-- Conversely, three positive sides below `N - V` summing to `N` force `N < 3 (N - V)`. -/
theorem triangle_necessary (N V q1 q2 q3 : ℕ) (hsum : q1 + q2 + q3 = N)
    (h1 : q1 < N - V) (h2 : q2 < N - V) (h3 : q3 < N - V) : N < 3 * (N - V) := by omega

/-! ## Notes 021 and 022: circuits and the 4/7 gap -/

/-- Note 021: `N = 10, V = 5`. `2(4,3,3) + (2,8)` against `(4,4,2) + 4 (3,7)`
have the same visible census. -/
theorem circuit_021 :
    census 5 ({4, 3, 3, 4, 3, 3, 2, 8} : Multiset ℕ) = census 5 {4, 4, 2, 3, 7, 3, 7, 3, 7, 3, 7} := by
  decide

/-- Note 021: the visible pair sums `7, 7, 6` and `8, 6, 6` all exceed `V = 5`. -/
theorem circuit_021_pairs : 5 < 4 + 3 ∧ 5 < 3 + 3 ∧ 5 < 4 + 4 ∧ 5 < 4 + 2 ∧ 5 < 2 + 4 := by
  decide

/-- Note 021: row counts `2 + 2 prime rows = 3 + 2` on the left against `5` on the right,
prime surplus `2 / 5`. -/
theorem circuit_021_rows : 3 + 2 = 5 ∧ (2 : ℚ) / 5 = 2 / 5 := by norm_num

/-- Note 022: `N = 30, V = 15`. `3 (9,10,11) + 4 (30)` against
`(10,10,10) + 3 (9,21) + 3 (11,19)` have the same visible census. -/
theorem circuit_022 :
    census 15 ({9, 10, 11, 9, 10, 11, 9, 10, 11, 30, 30, 30, 30} : Multiset ℕ)
      = census 15 {10, 10, 10, 9, 21, 9, 21, 9, 21, 11, 19, 11, 19, 11, 19} := by
  decide

/-- Note 022: all pair sums of `9, 10, 11` exceed `V = 15`. -/
theorem circuit_022_pairs : 15 < 9 + 10 ∧ 15 < 9 + 11 ∧ 15 < 10 + 11 ∧ 15 < 10 + 10 := by
  decide

/-- Note 022: row counts are `3 + 4 = 7` on the left, `1 + 3 + 3 = 7` on the right,
prime surplus `4 / 7`. -/
theorem circuit_022_rows : 3 + 4 = 1 + 3 + 3 ∧ (4 : ℚ) / 7 = 4 / 7 := by norm_num

/-- Note 022: the surplus bound `2 (p - n) / (3 p - 2 n) ≤ 4 / 7` for `n ≤ p ≤ 3 n`. -/
theorem surplus_le_four_sevenths (n p : ℚ) (hn : 0 < n) (hp : p ≤ 3 * n) (hnp : n ≤ p) :
    2 * (p - n) / (3 * p - 2 * n) ≤ 4 / 7 := by
  have hd : 0 < 3 * p - 2 * n := by linarith
  rw [div_le_iff₀ hd]; linarith

/-- Note 022: the bound is attained at `p = 3 n`. -/
theorem surplus_attained (n : ℚ) (hn : 0 < n) :
    2 * (3 * n - n) / (3 * (3 * n) - 2 * n) = 4 / 7 := by
  have : 3 * (3 * n) - 2 * n ≠ 0 := by intro h; linarith
  field_simp; ring

/-! ## Note 024: the delay kernel -/

/-- Orthogonality `<I_θ, g> = 0`: with `C = 2a + 2a^2` the first three Taylor coefficients
`(1, -2a, 2a^2 - 2a)` of `I_θ` (up to `e^{-a}`) pair with `(1, 2a/C, 1/C)` to zero. -/
theorem delay_orthogonality (a C : ℚ) (hCdef : C = 2 * a + 2 * a ^ 2) (hC : C ≠ 0) :
    1 + (-2 * a) * (2 * a / C) + (2 * a ^ 2 - 2 * a) * (1 / C) = 0 := by
  field_simp
  rw [hCdef]
  ring

/-- The pairing `<1, g> = 1` needs only that `z^2 I_θ` has no constant term, and the
parameters of note 024 give `C = 2a + 2a^2` with `a = 3.5 * .529`. -/
theorem delay_parameters : (7 / 2 : ℚ) * (529 / 1000) = 3703 / 2000 := by norm_num

/-- With `a = 1.8515`, `C = 2a + 2a^2` exceeds `10.55`. -/
theorem delay_C_lower : (10.55 : ℚ) < 2 * (3703 / 2000) + 2 * (3703 / 2000) ^ 2 := by norm_num

/-- The score range: `|<H, g>| < .493 < 1/2` gives `1 < F < 3`. -/
theorem delay_score_range (x : ℚ) (h : |x| < 493 / 1000) : 1 < 2 * (1 - x) ∧ 2 * (1 - x) < 3 := by
  rw [abs_lt] at h
  constructor <;> linarith

/-! ## Notes 027 and 028: log exponents at the endpoint (`R = L^C`, `h = 1/L`) -/

/-- Note 028: shared-side overlaps cost `R^3 L^-16 = (M h^4) * (R / L^4)` in log exponent. -/
theorem overlap_six (C : ℚ) : (3 * C - 16) = (2 * C - 12) + (C - 4) := by ring

/-- Note 028: shared-vertex overlaps cost `R^4 L^-18 = (M h^4) * (R^2 / L^6)`. -/
theorem overlap_seven (C : ℚ) : (4 * C - 18) = (2 * C - 12) + (2 * C - 6) := by ring

/-- Note 028: both overlap ratios are `o(1)` for every `C < 3`, in particular `C ≤ 2`. -/
theorem overlap_negligible (C : ℚ) (hC : C ≤ 2) : C - 4 < 0 ∧ 2 * C - 6 < 0 := by
  constructor <;> linarith

/-- Note 027: the target size `M h^4 = X L^(2C - 12)` for `M = X L^(2C - 8)`, `h = L^-1`. -/
theorem target_size (C : ℚ) : (2 * C - 8) - 4 = 2 * C - 12 := by ring

/-- Note 027: the error `M h^3 L^(-C + ε)` is `o(M h^4)` iff `-C + ε < -1`,
so `ε` can be chosen for every `C > 1`. -/
theorem third_tag_error (C : ℚ) (hC : 1 < C) :
    ∃ ε : ℚ, 0 < ε ∧ -C + ε < -1 := ⟨(C - 1) / 2, by linarith, by linarith⟩

/-- Note 027: the three narrow centers `1.10, 1.14, 1.19` have all pair products above `1`
(so pairs exceed `X^(2/3)`) and triple product inside `[1.45, 1.55]`. -/
theorem third_tag_geometry :
    1 < (1.10 : ℚ) * 1.14 ∧ 1 < (1.10 : ℚ) * 1.19 ∧ 1 < (1.14 : ℚ) * 1.19 ∧
    1.45 < (1.10 : ℚ) * 1.14 * 1.19 ∧ (1.10 : ℚ) * 1.14 * 1.19 < 1.55 := by norm_num

/-- Note 027: with relative radius `.002 / 1.10` on the smallest tag, the triple range
`[(1.098)(1.138)(1.188), (1.102)(1.142)(1.192)]` stays inside `[1.45, 1.55]`. -/
theorem third_tag_range :
    1.45 < (1.098 : ℚ) * 1.138 * 1.188 ∧ (1.102 : ℚ) * 1.142 * 1.192 < 1.55 := by norm_num

/-! ## Note 035: the 022 witness is a circuit -/

/-- The relation system on the support `(9,10,11)`, `(10,10,10)`, `(9,21)`, `(11,19)` and the
prime row has a one-dimensional solution space spanned by `(3, 1, 3, 3, 4)`. -/
theorem circuit_022_kernel (a b c d e : ℚ)
    (h10 : a = 3 * b) (h9 : a = c) (h11 : a = d) (hrow : a + e = b + c + d) :
    a = 3 * b ∧ c = 3 * b ∧ d = 3 * b ∧ e = 4 * b := by
  refine ⟨h10, ?_, ?_, ?_⟩ <;> linarith

/-- Every coordinate of the kernel is nonzero when `b ≠ 0`, so no proper subsupport carries a
relation. -/
theorem circuit_022_nonzero (b : ℚ) (hb : b ≠ 0) :
    3 * b ≠ 0 ∧ 4 * b ≠ 0 := by
  constructor <;> intro h <;> apply hb <;> linarith

/-! ## Note 042: the 87/112 ceiling constants -/

/-- `G = (4/5) F + (52/25) w` with `F ≤ 3`, `w ≤ 1` is at most `112/25`. -/
theorem universal_upper (F w : ℚ) (hF : F ≤ 3) (hw : w ≤ 1) :
    4 / 5 * F + 52 / 25 * w ≤ 112 / 25 := by linarith

/-- The matching ceiling: `1 - 25/112 = 87/112`. -/
theorem universal_ceiling : (1 : ℚ) - 25 / 112 = 87 / 112 := by norm_num

end Conf2Round10Island1Quorum
