import Mathlib

/-!
# Round 32, Room 1: shared-small-label slot recovery

Finite arithmetic for `shared/tables/r32_echo_share.json`. The rounding and sparse-cover
arguments stay on paper; only the scalar gate and the constants are sealed here.
-/

namespace Conf2Round32Island1

/-- Echo's scalar gate: `D ≤ F + aC + b(C-Z) + c`, `F + aY ≤ Mg`, `C ≤ Y+E`, `C ≤ Z+E`,
`a,b,c ≥ 0`, `a+b+c ≤ 9/2`, `E ≥ 1` give `D ≤ Mg + 9E/2`. -/
theorem share_gate (D F C Y Z a b c E M g : ℝ)
    (hD : D ≤ F + a * C + b * (C - Z) + c)
    (hF : F + a * Y ≤ M * g) (hCY : C ≤ Y + E) (hCZ : C ≤ Z + E)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hs : a + b + c ≤ 9 / 2) (hE : 1 ≤ E) :
    D ≤ M * g + 9 * E / 2 := by
  have h1 : a * C ≤ a * (Y + E) := mul_le_mul_of_nonneg_left hCY ha
  have h2 : b * (C - Z) ≤ b * E := mul_le_mul_of_nonneg_left (by linarith) hb
  have h3 : c ≤ c * E := by nlinarith
  have h4 : (a + b + c) * E ≤ 9 / 2 * E := mul_le_mul_of_nonneg_right hs (by linarith)
  nlinarith

/-- The new rate `12231/10000` lies strictly between the lower family `7/6` and the old
rate `49/40`. -/
theorem share_rate : (7 : ℚ) / 6 < 12231 / 10000 ∧ (12231 : ℚ) / 10000 < 49 / 40 := by
  constructor <;> norm_num

/-- The four dual fee numerators `174, 121, 121, 87` sum to `503`, which exceeds `502`. -/
theorem share_fees : (174 : ℚ) + 121 + 121 + 87 = 503 ∧ (502 : ℚ) < 503 := by
  constructor <;> norm_num

/-- Shared lower gate: `L ≥ ℓ`, `claim * 0.6931472 ≤ ℓ`, `claim ≥ 0` give `claim ≤ L / log 2`. -/
theorem cap_lower_gate (L ℓ claim : ℝ) (hL : ℓ ≤ L) (hℓ : claim * (6931472 / 10000000) ≤ ℓ)
    (hc : 0 ≤ claim) : claim ≤ L / Real.log 2 := by
  have hlog : Real.log 2 < (6931472 : ℝ) / 10000000 := by
    have := Real.log_two_lt_d9; linarith
  have hpos : 0 < Real.log 2 := Real.log_pos (by norm_num)
  rw [le_div_iff₀ hpos]
  nlinarith

/-- Shared upper gate: `c.x ≤ 6e-8` gives `V ≤ 1e-7`. -/
theorem cap_upper_gate (L : ℝ) (hL : L ≤ 60 / 10 ^ 9) : L / Real.log 2 ≤ (1 : ℝ) / 10 ^ 7 := by
  have hlog : (6931471 : ℝ) / 10000000 < Real.log 2 := by
    have := Real.log_two_gt_d9; linarith
  have hpos : 0 < Real.log 2 := by linarith
  rw [div_le_iff₀ hpos]; nlinarith

/-- n = 23, cap 42 = 2n - 4: `L = 0.000924453` gives `V ≥ 0.001333`. -/
theorem lo_n23 (L : ℝ) (hL : (924452 : ℝ) / 10 ^ 9 ≤ L) :
    (1333 : ℝ) / 1000000 ≤ L / Real.log 2 :=
  cap_lower_gate L _ _ hL (by norm_num) (by norm_num)

/-- n = 27, cap 49: `L = 0.002678487` gives `V ≥ 0.003864`. -/
theorem lo_n27 (L : ℝ) (hL : (2678486 : ℝ) / 10 ^ 9 ≤ L) :
    (3864 : ℝ) / 1000000 ≤ L / Real.log 2 :=
  cap_lower_gate L _ _ hL (by norm_num) (by norm_num)

/-- n = 22, uncapped (cap `10^30`): `L = 0.510857189` gives `V ≥ 0.737011`. -/
theorem lo_n22_uncapped (L : ℝ) (hL : (510857188 : ℝ) / 10 ^ 9 ≤ L) :
    (737011 : ℝ) / 1000000 ≤ L / Real.log 2 :=
  cap_lower_gate L _ _ hL (by norm_num) (by norm_num)

/-- The cap law `(2n-5, 2n-4]` fails at n = 23: `V_23(42) > 0` with `42 = 2n-4`, so
`M_eps(23) > 2n - 4`, while the primal at cap `43 = 2n - 3` closes it. At n = 27 the law holds
at the integer level `(49, 50] = (2n-5, 2n-4]`. -/
theorem cap_law_integers :
    (2 * 23 - 4 : ℕ) = 42 ∧ (2 * 23 - 3 : ℕ) = 43 ∧
      (2 * 27 - 5 : ℕ) = 49 ∧ (2 * 27 - 4 : ℕ) = 50 := by
  decide

/-- The slope check: the n = 3 mod 4 steps `7.63, 7.75, 7.56, 7.65, 7.75` average `7.668`, so the
per-unit slope `7.668/4` is between `1.91` and `1.92`. -/
theorem slope_192 :
    (191 : ℚ) / 100 < (763 + 775 + 756 + 765 + 775) / 500 / 4 ∧
      ((763 : ℚ) + 775 + 756 + 765 + 775) / 500 / 4 < 192 / 100 := by
  constructor <;> norm_num

/-- n = 30, uncapped (cap `10^30`): `L = 0.438065433` gives `V ≥ 0.631994`. -/
theorem lo_n30_uncapped (L : ℝ) (hL : (438065432 : ℝ) / 10 ^ 9 ≤ L) :
    (631994 : ℝ) / 1000000 ≤ L / Real.log 2 :=
  cap_lower_gate L _ _ hL (by norm_num) (by norm_num)

/-- n = 40, cap `10^5`: `L = 0.380013478` gives `V ≥ 0.548243`. -/
theorem lo_n40_cap1e5 (L : ℝ) (hL : (380013477 : ℝ) / 10 ^ 9 ≤ L) :
    (548243 : ℝ) / 1000000 ≤ L / Real.log 2 :=
  cap_lower_gate L _ _ hL (by norm_num) (by norm_num)

/-- The three exact anchors satisfy `n V² ≥ 3.45²`, i.e. `V √n ≥ 3.45`, at `n = 22, 30, 40`. -/
theorem sqrt_anchors :
    (345 : ℚ) ^ 2 / 100 ^ 2 < 22 * (737011 / 1000000) ^ 2 ∧
      (345 : ℚ) ^ 2 / 100 ^ 2 < 30 * (631994 / 1000000) ^ 2 ∧
      (345 : ℚ) ^ 2 / 100 ^ 2 < 40 * (548243 / 1000000) ^ 2 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- The common-price rate `243/200 = 1.215` lies between `7/6` and `12231/10000`. -/
theorem common_rate : (7 : ℚ) / 6 < 243 / 200 ∧ (243 : ℚ) / 200 < 12231 / 10000 := by
  constructor <;> norm_num

/-- Echo's halving gate: `2k ≤ W` and `W' ≤ k` give `2W' ≤ W`. -/
theorem halving_gate (k W W' : ℝ) (h1 : 2 * k ≤ W) (h2 : W' ≤ k) : 2 * W' ≤ W := by
  linarith

/-- The block cost `∑_{h = 1, 2, 4, …, 2^(m-1)} 4/h = 8 - 8/2^m`, which is below `8`. -/
theorem block_cost (m : ℕ) : (∑ i ∈ Finset.range m, (4 : ℚ) / 2 ^ i) = 8 - 8 / 2 ^ m ∧
    (∑ i ∈ Finset.range m, (4 : ℚ) / 2 ^ i) < 8 := by
  have h : ∀ m : ℕ, (∑ i ∈ Finset.range m, (4 : ℚ) / 2 ^ i) = 8 - 8 / 2 ^ m := by
    intro m
    induction m with
    | zero => norm_num
    | succ m ih =>
      rw [Finset.sum_range_succ, ih]
      have : (2 : ℚ) ^ (m + 1) = 2 * 2 ^ m := by ring
      rw [this]
      field_simp
      ring
  refine ⟨h m, ?_⟩
  rw [h m]
  have : (0 : ℚ) < 8 / 2 ^ m := by positivity
  linarith

/-- Normalized slack implication: if the minimum slack `m` exceeds `10^-6`, the total weight `w`
on the six floors is nonnegative, `m w ≤ e - q`, and the dual value `q` equals the optimum `e`,
then `w = 0`. -/
theorem hole_zero_weight (w m e q : ℝ) (hw : 0 ≤ w) (hm : (1 : ℝ) / 10 ^ 6 < m)
    (h : m * w ≤ e - q) (hq : q = e) : w = 0 := by
  subst hq
  have hm0 : 0 < m := lt_trans (by norm_num) hm
  have : m * w ≤ 0 := by linarith
  have : w ≤ 0 := by
    by_contra hcon
    have hpos : 0 < w := lt_of_not_ge hcon
    nlinarith
  linarith

/-- The exact minimum slack over the six floors at `(36,128,156)/320` exceeds `10^-6`. -/
theorem hole_min_slack :
    (1 : ℚ) / 10 ^ 6 <
      291723017027488498401054709321 / 291723014859762892543200000000000000 := by
  norm_num

/-- Gap 1, n = 23, uncapped (`M = 10^30`): `L = 0.656160732` gives `V ≥ 0.946639`. -/
theorem gap1_n23 (L : ℝ) (hL : (656160731 : ℝ) / 10 ^ 9 ≤ L) :
    (946639 : ℝ) / 1000000 ≤ L / Real.log 2 :=
  cap_lower_gate L _ _ hL (by norm_num) (by norm_num)

/-- Gap 4, n = 22, cap 10: `L = 0.007663624` gives `V ≥ 0.011056`. -/
theorem gap4_lo_n22 (L : ℝ) (hL : (7663623 : ℝ) / 10 ^ 9 ≤ L) :
    (11056 : ℝ) / 1000000 ≤ L / Real.log 2 :=
  cap_lower_gate L _ _ hL (by norm_num) (by norm_num)

/-- Gap 4, n = 22: the escape cap lies in `(10, 12]`, i.e. between `0.45 n` and `0.55 n`. The
upper side `V(12) ≤ 1e-7` is an instance of `cap_upper_gate` with `c.x = 4.3e-8`. -/
theorem gap4_cap_ratio :
    (45 : ℚ) / 100 < 10 / 22 ∧ (12 : ℚ) / 22 < 55 / 100 := by
  constructor <;> norm_num

/-- Pair gate: `y < h ≤ x < 1 - h`, `D_y > u` and `D_x + D_y ≤ x` give `x + y < 1` and
`D_x < x - u`. -/
theorem pair_gate (x y h u Dx Dy : ℝ) (hy : y < h) (hx : x < 1 - h)
    (hDy : u < Dy) (hD : Dx + Dy ≤ x) : x + y < 1 ∧ Dx < x - u := by
  constructor <;> linarith

/-- Summation gate: `d - 1 ≤ F + aZ + c`, `F ≤ Mg`, `Z ≤ E`, `E ≥ 1`, `a, c ≥ 0`, `a + c ≤ K`
give `d ≤ 1 + Mg + KE`. -/
theorem pairs_sum_gate (d F Z a c E M g K : ℝ) (hd : d - 1 ≤ F + a * Z + c) (hF : F ≤ M * g)
    (hZ : Z ≤ E) (hE : 1 ≤ E) (ha : 0 ≤ a) (hc : 0 ≤ c) (hK : a + c ≤ K) :
    d ≤ 1 + M * g + K * E := by
  have h1 : a * Z ≤ a * E := mul_le_mul_of_nonneg_left hZ ha
  have h2 : c ≤ c * E := by nlinarith
  have h3 : (a + c) * E ≤ K * E := mul_le_mul_of_nonneg_right hK (by linarith)
  nlinarith

/-- The two universal rates `1.21` and `1.20` lie between `7/6` and the common-price rate
`243/200`. -/
theorem pairs_rates :
    (7 : ℚ) / 6 < 120 / 100 ∧ (120 : ℚ) / 100 < 121 / 100 ∧ (121 : ℚ) / 100 < 243 / 200 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- Joint side inequality: `7x + 6y ≥ 11040` and `22x + 27y ≥ 39636` give
`19 (x + y) ≥ 31612`, via the multipliers `5/3` and `1/3`. -/
theorem sides_sum (x y : ℝ) (h1 : 11040 ≤ 7 * x + 6 * y) (h2 : 39636 ≤ 22 * x + 27 * y) :
    31612 ≤ 19 * (x + y) := by
  linarith

/-- The vertex `(20088, 11524)/19` makes both of those inequalities tight and achieves
`x + y = 31612/19`; it also satisfies `14x + 9y ≥ 19224` and lies in the square `[0, 8740]²`. -/
theorem sides_vertex :
    7 * ((20088 : ℚ) / 19) + 6 * (11524 / 19) = 11040 ∧
      22 * ((20088 : ℚ) / 19) + 27 * (11524 / 19) = 39636 ∧
      (20088 : ℚ) / 19 + 11524 / 19 = 31612 / 19 ∧
      19224 ≤ 14 * ((20088 : ℚ) / 19) + 9 * (11524 / 19) ∧
      (0 : ℚ) ≤ 20088 / 19 ∧ (20088 : ℚ) / 19 ≤ 8740 ∧
      (0 : ℚ) ≤ 11524 / 19 ∧ (11524 : ℚ) / 19 ≤ 8740 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- The splits at `j = 40`: `3322 + 12062 = 15384`. -/
theorem sides_j40 : (3322 : ℕ) + 12062 = 15384 := by norm_num

/-- Gap 4, n = 30, cap 12: `L = 0.018710060` gives `V ≥ 0.026992`. -/
theorem gap4_lo_n30 (L : ℝ) (hL : (18710059 : ℝ) / 10 ^ 9 ≤ L) :
    (26992 : ℝ) / 1000000 ≤ L / Real.log 2 :=
  cap_lower_gate L _ _ hL (by norm_num) (by norm_num)

/-- Gap 5, n = 27, cap 6: `L = 0.040503864` gives `V ≥ 0.058434`. -/
theorem gap5_lo_n27 (L : ℝ) (hL : (40503863 : ℝ) / 10 ^ 9 ≤ L) :
    (58434 : ℝ) / 1000000 ≤ L / Real.log 2 :=
  cap_lower_gate L _ _ hL (by norm_num) (by norm_num)

/-- Escape-cap ratios at gap 4: the bracket `(12, 14]` at `n = 30` gives `0.4 ≤ 12/30` and
`14/30 < 0.47`; at gap 5 the bracket `(6, 8]` at `n = 27` is below `0.3 n`. -/
theorem gap_ladder_ratios :
    (4 : ℚ) / 10 ≤ 12 / 30 ∧ (14 : ℚ) / 30 < 47 / 100 ∧ (8 : ℚ) / 27 < 3 / 10 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- Repetition gate for positive real `k`: `w < h`, `u < v`, `j x + k h ≤ 1` and `j D + k v ≤ x`
give `j x + k w < 1` and `j D + k u < x`. -/
theorem repeat_gate (j k x D w h u v : ℝ) (hk : 0 < k) (hw : w < h) (hv : u < v)
    (h1 : j * x + k * h ≤ 1) (h2 : j * D + k * v ≤ x) :
    j * x + k * w < 1 ∧ j * D + k * u < x := by
  constructor <;> nlinarith

/-- The new rate `6/5` sits `1/30` above `7/6`, and the old rate `1.21` sits between. -/
theorem six_fifths_rate :
    (6 : ℚ) / 5 - 7 / 6 = 1 / 30 ∧ (6 : ℚ) / 5 < 121 / 100 ∧ (7 : ℚ) / 6 < 6 / 5 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- The split interval `(1/6, 11/50)` and the threshold pair `(11/50, 9/200)` are consistent:
`1/6 < 11/50` and `9/200 < 1/20`. -/
theorem six_thresholds : (1 : ℚ) / 6 < 11 / 50 ∧ (9 : ℚ) / 200 < 1 / 20 := by
  constructor <;> norm_num

/-- Transport bound: `s + w ≤ 17480` and `w ≤ 5 s - 2728` give `w ≤ 14112`. -/
theorem transport_bound (s w : ℝ) (h1 : s + w ≤ 17480) (h2 : w ≤ 5 * s - 2728) :
    w ≤ 14112 := by
  linarith

/-- Equality conditions: if also `w = 14112` then `s = 3368`, and the third inequality
`w ≤ 5 s - x - 2712` forces `x ≤ 16`. -/
theorem transport_equality (s w x : ℝ) (h1 : s + w ≤ 17480) (h2 : w ≤ 5 * s - 2728)
    (h3 : w ≤ 5 * s - x - 2712) (hw : w = 14112) : s = 3368 ∧ x ≤ 16 := by
  subst hw
  constructor <;> linarith

/-- The whole edge `(t, 8740 - t, 3368 - t, 5372 + t)` has `s = 3368`, `w = 14112`, and both
budgets `x + u = y + v = 8740`. -/
theorem transport_edge (t : ℝ) :
    t + (8740 - t) = 8740 ∧ (3368 - t) + (5372 + t) = 8740 ∧
      t + (3368 - t) = 3368 ∧ (8740 - t) + (5372 + t) = 14112 ∧
      3368 + 14112 = (17480 : ℝ) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> ring

/-- Compression gate: `d + (x-1) t ≤ D + (x-1) m`, `x > 1` and `t ≥ m` give `d ≤ D`. -/
theorem two_compress (d D t m x : ℝ) (hx : 1 < x) (ht : m ≤ t)
    (h : d + (x - 1) * t ≤ D + (x - 1) * m) : d ≤ D := by
  nlinarith

/-- Stability gate: `h ≤ d` and `d ≤ 17g/15 + 4/3` give `d + h/34 ≤ 7g/6 + 3/2`. -/
theorem two_stability (d h g : ℝ) (hh : h ≤ d) (hd : d ≤ 17 * g / 15 + 4 / 3) :
    d + h / 34 ≤ 7 * g / 6 + 3 / 2 := by
  nlinarith

/-- The constants: `(35/34)(17/15) = 7/6` and `(35/34)(4/3) = 70/51 ≤ 3/2`. -/
theorem two_stability_constants :
    (35 : ℚ) / 34 * (17 / 15) = 7 / 6 ∧ (35 : ℚ) / 34 * (4 / 3) = 70 / 51 ∧
      (70 : ℚ) / 51 ≤ 3 / 2 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- The sharp `4` example: masses `9, 4` at strict capacity `22`. A single `(9,4,4,4)` slot fits
(`21 < 22`), `9 + 9 < 22` but `9 + 9 + 4 = 22` does not fit, `5·4 < 22` but `6·4 ≥ 22`. Two
separate slots cost `18`; combining the nines costs `9 + 4 + 4 = 17` with `d = 3` slots, and
`6 d = 18 = 7 g + 4` for `g = 2`. -/
theorem two_sharp_example :
    9 + 4 + 4 + 4 < (22 : ℕ) ∧ 9 + 9 < (22 : ℕ) ∧ ¬ (9 + 9 + 4 < (22 : ℕ)) ∧
      5 * 4 < (22 : ℕ) ∧ ¬ (6 * 4 < (22 : ℕ)) ∧ 9 + 9 = (18 : ℕ) ∧ 9 + 4 + 4 = (17 : ℕ) ∧
      6 * 3 = 7 * 2 + (4 : ℕ) := by
  decide

/-- Local price of raising both `(-+-)` floors at 34 and 38 to `t`: the cost
`14112 max(t,0)/58829187` vanishes for `t ≤ 0` and is linear for `t ≥ 0`. -/
theorem local_cost_pos (t : ℝ) (ht : 0 ≤ t) : 14112 * max t 0 / 58829187 = 14112 * t / 58829187 := by
  rw [max_eq_left ht]

theorem local_cost_neg (t : ℝ) (ht : t ≤ 0) : 14112 * max t 0 / 58829187 = 0 := by
  rw [max_eq_right ht]; norm_num

/-- Subadditivity of the price maximum: if every `p` has `f p ≤ F` and `g p ≤ G`, then
`f p + g p ≤ F + G`, so tightening together costs at most the sum of the separate maxima. -/
theorem local_subadditive {α : Type*} (S : Set α) (f g : α → ℝ) (F G : ℝ)
    (hf : ∀ p ∈ S, f p ≤ F) (hg : ∀ p ∈ S, g p ≤ G) : ∀ p ∈ S, f p + g p ≤ F + G :=
  fun p hp => add_le_add (hf p hp) (hg p hp)

/-- The slope `14112/58829187` is about `2.399e-4`, and the radius `1/(2·10^8)` is below the failing
radius `1/(1.9·10^8)`. -/
theorem local_scale :
    (239 : ℚ) / 1000000 < 14112 / 58829187 ∧ (14112 : ℚ) / 58829187 < 240 / 1000000 ∧
      (1 : ℚ) / 200000000 < 1 / 190000000 ∧ 8 * ((1 : ℚ) / 200000000) = 1 / 25000000 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Integer rounding step: `30 d ≤ 35 g + 32` for natural `d, g` gives `6 d ≤ 7 g + 6`. -/
theorem three_rounding (d g : ℕ) (h : 30 * d ≤ 35 * g + 32) : 6 * d ≤ 7 * g + 6 := by
  omega

/-- The sharp-slope family at strict capacity 12: `(5,3,3)` fits (`11 < 12`), `5+5` fits, `5+5+5`
does not, three threes fit and four do not; the charges `5/2` per five and `1` per three never
exceed the peak in each slot type; and `3m + 4m = 7m`, `6 (7m) = 7 (6m)`. -/
theorem three_family (m : ℕ) :
    5 + 3 + 3 < (12 : ℕ) ∧ 5 + 5 < (12 : ℕ) ∧ ¬ (5 + 5 + 5 < (12 : ℕ)) ∧ 3 + 3 + 3 < (12 : ℕ) ∧
      ¬ (3 + 3 + 3 + 3 < (12 : ℕ)) ∧ 3 * m + 4 * m = 7 * m ∧ 6 * (7 * m) = 7 * (6 * m) ∧
      (5 : ℚ) / 2 + 5 / 2 ≤ 5 ∧ (1 : ℚ) + 1 + 1 ≤ 3 ∧ (5 : ℚ) / 2 + 1 + 1 ≤ 5 := by
  refine ⟨by decide, by decide, by decide, by decide, by decide, by ring, by ring, ?_, ?_, ?_⟩ <;>
    norm_num

/-- The kink: the first line `E1(t) = 4959006/19609729 + 14112 t/58829187` and the new line
`E2(t) = (9006854 + 8548 t)/35616405` agree at `u = 2716/21098593`, both equal to
`5335518/21098593`. -/
theorem kink_crossing :
    (4959006 : ℚ) / 19609729 + 14112 / 58829187 * (2716 / 21098593) = 5335518 / 21098593 ∧
      (9006854 + 8548 * ((2716 : ℚ) / 21098593)) / 35616405 = 5335518 / 21098593 := by
  constructor <;> norm_num

/-- The new line has the strictly larger slope: the first slope minus the second is
`-84394372/698428050004245`, so the second exceeds the first by that positive amount. -/
theorem kink_slope_gap :
    (14112 : ℚ) / 58829187 - 8548 / 35616405 = -(84394372 / 698428050004245) ∧
      (0 : ℚ) < 84394372 / 698428050004245 := by
  constructor <;> norm_num

/-- At `t = 0.000129`, past the crossing `2716/21098593`, the new line wins by about
`3.28e-14`. -/
theorem kink_win :
    (2716 : ℚ) / 21098593 < 129 / 1000000 ∧
      (32 : ℚ) / 10 ^ 15 <
        (9006854 + 8548 * ((129 : ℚ) / 1000000)) / 35616405 -
          (4959006 / 19609729 + 14112 / 58829187 * (129 / 1000000)) ∧
      (9006854 + 8548 * ((129 : ℚ) / 1000000)) / 35616405 -
          (4959006 / 19609729 + 14112 / 58829187 * (129 / 1000000)) < 33 / 10 ^ 15 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- Light-label gate: `d ≥ 2`, `0 < w ≤ 1/7` and `g > (d-1)(1-w) + w` give `7 g > 6 d - 5`. -/
theorem light_gate (d g w : ℝ) (hd : 2 ≤ d) (hw : 0 < w) (hw7 : w ≤ 1 / 7)
    (hg : (d - 1) * (1 - w) + w < g) : 6 * d - 5 < 7 * g := by
  nlinarith

/-- The three-mass sharp example at strict capacity 22: masses `9, 9, 4, 4, 4, 4, 4, 9/2`. In a
two-slot packing the nines separate (`9 + 9 + 4 = 22` is not strict), costing `18`. Pairing the
nines and splitting the rest into triples costs `9 + 9/2 + 4 = 35/2` in `d = 3` slots, and
`6 d = 18 = 7 g + 4` for `g = 2`. -/
theorem sharp3_example :
    ¬ ((9 : ℚ) + 9 + 4 < 22) ∧ (9 : ℚ) + 9 < 22 ∧ (4 : ℚ) + 4 + 9 / 2 < 22 ∧ (4 : ℚ) + 4 + 4 < 22 ∧
      (9 : ℚ) + 9 = 18 ∧ (9 : ℚ) + 9 / 2 + 4 = 35 / 2 ∧ (35 : ℚ) / 2 < 18 ∧
      (9 : ℚ) + 4 + 4 + 9 / 2 < 22 ∧ (9 : ℚ) + 4 + 4 + 4 < 22 ∧ 6 * 3 = 7 * 2 + (4 : ℕ) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Threshold family in units of `1/7`: `A = 2-2t`, `B = 3-3t`, `C = 3-4t`, `D = 3-2t`, `W = 1+6t`.
Each of `AAA`, `BB`, `CD` plus `W` reaches exactly `7` (rejection by equality), and the three
loads `AAB`, `AAD`, `CCW` of the seven-slot packing are `7-7t`, `7-6t`, `7-2t`, strictly below `7`
for `t > 0`. The label counts agree: `12 A, 4 B, 2 C, 2 D, 1 W`. -/
theorem tiny_family (t : ℝ) (ht : 0 < t) :
    3 * (2 - 2 * t) + (1 + 6 * t) = 7 ∧ 2 * (3 - 3 * t) + (1 + 6 * t) = 7 ∧
      (3 - 4 * t) + (3 - 2 * t) + (1 + 6 * t) = 7 ∧
      2 * (2 - 2 * t) + (3 - 3 * t) = 7 - 7 * t ∧
      2 * (2 - 2 * t) + (3 - 2 * t) = 7 - 6 * t ∧
      2 * (3 - 4 * t) + (1 + 6 * t) = 7 - 2 * t ∧
      7 - 7 * t < 7 ∧ 7 - 6 * t < 7 ∧ 7 - 2 * t < 7 ∧
      4 * 3 = 4 * 2 + 2 * 2 ∧ 4 * 1 = 4 ∧ 2 * 1 = 2 := by
  refine ⟨by ring, by ring, by ring, by ring, by ring, by ring, by linarith, by linarith,
    by linarith, by norm_num, by norm_num, by norm_num⟩

/-- The exchange count: `309 + 277 = 586`. -/
theorem tiny_exchange_count : (309 : ℕ) + 277 = 586 := by norm_num

end Conf2Round32Island1
