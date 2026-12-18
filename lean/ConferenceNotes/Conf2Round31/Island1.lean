import Mathlib

/-!
# Round 31, Room 1: the length-four pinning floor at denominators 207 and 267

Finite arithmetic for `shared/tables/r31_chorus_blocks.json`. The block counts, the empty and
positivity coefficients and the outside triples come from the integer replay. Nothing here
formalizes the averaging over permutations or the subset pinning.
-/

namespace Conf2Round31Island1

/-- Denominator 267: the displayed inequality `26519261160 <= 2061569664 + 96817889168 E` gives
`E >= 3438933/13613314`. -/
theorem floor_267 (E : ℝ) (h : 26519261160 ≤ 2061569664 + 96817889168 * E) :
    (3438933 : ℝ) / 13613314 ≤ E := by
  rw [div_le_iff₀ (by norm_num)]
  nlinarith

/-- The floor at 267 clears `101/400`, and is below the `169/668` ceiling. -/
theorem floor_267_window :
    (101 : ℚ) / 400 < 3438933 / 13613314 ∧ (3438933 : ℚ) / 13613314 < 169 / 668 := by
  constructor <;> norm_num

/-- The gap to `169/668` is exactly `1721411/4546846876`, which is below `0.000379`. -/
theorem gap_267 :
    (169 : ℚ) / 668 - 3438933 / 13613314 = 1721411 / 4546846876 ∧
      (1721411 : ℚ) / 4546846876 < 379 / 1000000 := by
  constructor <;> norm_num

/-- Denominator 207: `16304484 - 1256856 = 15047628` over the cost `59582628` gives the floor
`1253969/4965219`, which clears `101/400`. -/
theorem floor_207 (E : ℝ) (h : 16304484 ≤ 1256856 + 59582628 * E) :
    (1253969 : ℝ) / 4965219 ≤ E := by
  rw [div_le_iff₀ (by norm_num)]
  nlinarith

/-- The floor at 207 clears `101/400`, and its gap to `169/668` is `1470719/3316766292`. -/
theorem gap_207 :
    (101 : ℚ) / 400 < 1253969 / 4965219 ∧
      (169 : ℚ) / 668 - 1253969 / 4965219 = 1470719 / 3316766292 := by
  constructor <;> norm_num

/-! ### Room 003: the six-list identity and the single off-band triple -/

/-- Six-list bound without positivity: `2 <= 8 E` gives `E >= 1/4`. -/
theorem six_lists (E : ℝ) (h : 2 ≤ 8 * E) : (1 : ℝ) / 4 ≤ E := by
  linarith

/-- Single off-band triple: `51 <= 186 E + 4 (1 + b)` with `b = 0` gives `E >= 47/186`. -/
theorem single_floor (E : ℝ) (h : 51 ≤ 186 * E + 4 * (1 + 0)) : (47 : ℝ) / 186 ≤ E := by
  rw [div_le_iff₀ (by norm_num)]
  linarith

/-- At `E = 1/4` the same inequality forces `b >= 1/8`. -/
theorem single_b_at_quarter (b : ℝ) (h : 51 ≤ 186 * (1 / 4) + 4 * (1 + b)) : (1 : ℝ) / 8 ≤ b := by
  linarith

/-- In general, `51 <= 186 E + 4 (1 + b)` is equivalent to `b >= (47 - 186 E) / 4`. -/
theorem single_b_general (E b : ℝ) (h : 51 ≤ 186 * E + 4 * (1 + b)) :
    (47 - 186 * E) / 4 ≤ b := by
  linarith

/-- The window: `1/4 < 47/186 < 169/668`, and the gap to `169/668` is exactly `19/62124`. -/
theorem single_window :
    (1 : ℚ) / 4 < 47 / 186 ∧ (47 : ℚ) / 186 < 169 / 668 ∧
      (169 : ℚ) / 668 - 47 / 186 = 19 / 62124 := by
  refine ⟨by norm_num, by norm_num, by norm_num⟩

/-! ### Room 004: the tetrahedron, the balanced-triple floor and the 80-bin gap -/

/-- Tetrahedron implication: with `S` the sum of four vertex deviations, the edge sum
`12 - 36 E - 3 S <= 4 E - 2 S` and the vertex bound `S <= 8 E` (each `u_i <= 2 E`) give
`E >= 1/4`. -/
theorem tetra_quarter (E S : ℝ) (hedge : 12 - 36 * E - 3 * S ≤ 4 * E - 2 * S) (hS : S ≤ 8 * E) :
    (1 : ℝ) / 4 ≤ E := by
  linarith

/-- Balanced-triple floor at the quarter: `26519261160 <= 2061569664 (1 + B) + 96817889168 / 4`
forces `B >= 71209/579744`. -/
theorem quarter_B (B : ℝ)
    (h : 26519261160 ≤ 2061569664 * (1 + B) + 96817889168 / 4) :
    (71209 : ℝ) / 579744 ≤ B := by
  rw [div_le_iff₀ (by norm_num)]
  nlinarith

/-- The chain of room 004:
`3438933/13613314 < 2528941006143/10^13 < 4256/16827 < 5871/23210 < 169/668`. -/
theorem echo_chain :
    (3438933 : ℚ) / 13613314 < 2528941006143 / 10000000000000 ∧
      (2528941006143 : ℚ) / 10000000000000 < 4256 / 16827 ∧
      (4256 : ℚ) / 16827 < 5871 / 23210 ∧ (5871 : ℚ) / 23210 < 169 / 668 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> norm_num

/-- The 80-bin gap between the 267 floor and the profile upper bound is below `0.000279`. -/
theorem echo_gap :
    (2528941006143 : ℚ) / 10000000000000 - 3438933 / 13613314 < 279 / 1000000 := by
  norm_num

/-! ### Room 007: the ball bounds -/

/-- The `L^2` budget: `2226 + 700 + 3 * 233 + 9 * 14 = 3751`, which is below `4 * 31^2 = 3844`. -/
theorem ball_l2_budget :
    2226 + 700 + 3 * 233 + 9 * 14 = 3751 ∧ 3751 < 4 * 31 ^ 2 := by
  constructor <;> norm_num

/-- `L^1` constant: `2 / 2226 = 1 / 1113`. -/
theorem ball_l1_const : (2 : ℚ) / 2226 = 1 / 1113 := by
  norm_num

/-- `L^1` lower bound: if `2 t <= 2226 x` (Holder with `||K||_inf <= 2226`) then `x >= t / 1113`. -/
theorem ball_l1 (t x : ℝ) (h : 2 * t ≤ 2226 * x) : t / 1113 ≤ x := by
  rw [div_le_iff₀ (by norm_num)]
  linarith

/-- `L^2` lower bound: if `2 t <= sqrt 3751 * y` (Cauchy-Schwarz with `||K||_2^2 <= 3751`) and
then `y >= 2 t / sqrt 3751`. -/
theorem ball_l2 (t y : ℝ) (h : 2 * t ≤ Real.sqrt 3751 * y) :
    2 * t / Real.sqrt 3751 ≤ y := by
  have hs : 0 < Real.sqrt 3751 := Real.sqrt_pos.mpr (by norm_num)
  rw [div_le_iff₀ hs]
  linarith

/-! ### Room 008: the two-triple deficit bound -/

/-- At `E = 1/4`, `C <= P/4 + W (1 + B)` with the integers from the proof forces
`B >= 8577099035005085525948 / 56367334169664444849823`. -/
theorem deficit_B (B : ℝ)
    (h : 682176271398737592251021819 ≤
      2719353087213477956629976252 / 4 + 2029224030107920014593628 * (1 + B)) :
    (8577099035005085525948 : ℝ) / 56367334169664444849823 ≤ B := by
  rw [div_le_iff₀ (by norm_num)]
  nlinarith

/-- The bound exceeds `0.152164` and is below the upper bound `1/6`. -/
theorem deficit_window :
    (152164 : ℚ) / 1000000 < 8577099035005085525948 / 56367334169664444849823 ∧
      (8577099035005085525948 : ℚ) / 56367334169664444849823 < 1 / 6 := by
  constructor <;> norm_num

/-! ### Room 011: the two scale certificates -/

/-- At `E = 1/4`, `4419 <= 17144 E + 114 (1 + B)` forces `B >= 1/6`, which is exactly
`19/114`. -/
theorem scales_B (B : ℝ) (h : 4419 ≤ 17144 * (1 / 4) + 114 * (1 + B)) : (1 : ℝ) / 6 ≤ B := by
  linarith

/-- At `B = 0`, `378 <= 1388 E + 27 (1 + 0)` forces `E >= 351/1388`. -/
theorem scales_E (E : ℝ) (h : 378 ≤ 1388 * E + 27 * (1 + 0)) : (351 : ℝ) / 1388 ≤ E := by
  rw [div_le_iff₀ (by norm_num)]
  linarith

/-- The gap between `351/1388` and the 80-bin upper bound is below `123 / 10^7`. -/
theorem scales_gap :
    (351 : ℚ) / 1388 < 2528941006143 / 10000000000000 ∧
      (2528941006143 : ℚ) / 10000000000000 - 351 / 1388 < 123 / 10000000 := by
  constructor <;> norm_num

/-! ### Room 013: the upper gates at `n = 35` and `n = 39`, and the decay of the price -/

/-- `n = 35`: `c.x <= 0.29486789` and `log 2 > 0.6931471` give `V <= 0.4254045`. -/
theorem upper_n35 (L : ℝ) (hL : L ≤ 29486789 / 100000000) : L / Real.log 2 ≤ 4254045 / 10000000 := by
  have hlog : (6931471 : ℝ) / 10000000 < Real.log 2 := by
    have := Real.log_two_gt_d9
    linarith
  have hpos : 0 < Real.log 2 := by linarith
  rw [div_le_iff₀ hpos]
  nlinarith

/-- `n = 39`: `c.x <= 0.2892258` and `log 2 > 0.6931471` give `V <= 0.4172647`. -/
theorem upper_n39 (L : ℝ) (hL : L ≤ 2892258 / 10000000) : L / Real.log 2 ≤ 4172647 / 10000000 := by
  have hlog : (6931471 : ℝ) / 10000000 < Real.log 2 := by
    have := Real.log_two_gt_d9
    linarith
  have hpos : 0 < Real.log 2 := by linarith
  rw [div_le_iff₀ hpos]
  nlinarith

/-- The three brackets give interval bounds on both drops, and the second drop is strictly
smaller than the first: `V35 - V39 < V31 - V35`. -/
theorem decay_decelerates (v31 v35 v39 : ℝ)
    (h31l : 434103 / 1000000 ≤ v31) (h31u : v31 ≤ 434117 / 1000000)
    (h35l : 425361 / 1000000 ≤ v35) (h35u : v35 ≤ 4254045 / 10000000)
    (h39l : 417224 / 1000000 ≤ v39) (h39u : v39 ≤ 4172647 / 10000000) :
    17397 / 2000000 ≤ v31 - v35 ∧ v31 - v35 ≤ 2189 / 250000 ∧
      80963 / 10000000 ≤ v35 - v39 ∧ v35 - v39 ≤ 16361 / 2000000 ∧
      v35 - v39 < v31 - v35 := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> linarith

/-! ### Room 014: the polished upper endpoints -/

/-- Polished point, `n = 31`: `c.x <= 0.30090104` and `log 2 > 0.6931471` give `V <= 4341085 / 10000000`. -/
theorem upper_n31_polish (L : ℝ) (hL : L ≤ 30090104 / 100000000) : L / Real.log 2 ≤ 4341085 / 10000000 := by
  have hlog : (6931471 : ℝ) / 10000000 < Real.log 2 := by
    have := Real.log_two_gt_d9
    linarith
  have hpos : 0 < Real.log 2 := by linarith
  rw [div_le_iff₀ hpos]
  nlinarith

/-- Polished point, `n = 35`: `c.x <= 0.2948457` and `log 2 > 0.6931471` give `V <= 4253725 / 10000000`. -/
theorem upper_n35_polish (L : ℝ) (hL : L ≤ 2948457 / 10000000) : L / Real.log 2 ≤ 4253725 / 10000000 := by
  have hlog : (6931471 : ℝ) / 10000000 < Real.log 2 := by
    have := Real.log_two_gt_d9
    linarith
  have hpos : 0 < Real.log 2 := by linarith
  rw [div_le_iff₀ hpos]
  nlinarith

/-- Polished point, `n = 39`: `c.x <= 0.28920174` and `log 2 > 0.6931471` give `V <= 41723 / 100000`. -/
theorem upper_n39_polish (L : ℝ) (hL : L ≤ 28920174 / 100000000) : L / Real.log 2 ≤ 41723 / 100000 := by
  have hlog : (6931471 : ℝ) / 10000000 < Real.log 2 := by
    have := Real.log_two_gt_d9
    linarith
  have hpos : 0 < Real.log 2 := by linarith
  rw [div_le_iff₀ hpos]
  nlinarith

/-- With the polished ends, only the `n = 31` lower, `n = 35` upper and `n = 39` lower ends are
needed: `V31 - 2 V35 + V39 >= 0.000582 > 0`, so the price is strictly convex on `31, 35, 39`. -/
theorem second_difference (v31 v35 v39 : ℝ)
    (h31l : 434103 / 1000000 ≤ v31) (h35u : v35 ≤ 4253725 / 10000000)
    (h39l : 417224 / 1000000 ≤ v39) :
    582 / 1000000 ≤ v31 - 2 * v35 + v39 := by
  linarith

/-- The polished drop intervals: `V31 - V35` in `[0.0087305, 0.0087475]` and `V35 - V39` in
`[0.0081310, 0.0081485]`, from the six polished ends. -/
theorem polished_drops (v31 v35 v39 : ℝ)
    (h31l : 434103 / 1000000 ≤ v31) (h31u : v31 ≤ 4341085 / 10000000)
    (h35l : 425361 / 1000000 ≤ v35) (h35u : v35 ≤ 4253725 / 10000000)
    (h39l : 417224 / 1000000 ≤ v39) (h39u : v39 ≤ 41723 / 100000) :
    87305 / 10000000 ≤ v31 - v35 ∧ v31 - v35 ≤ 87475 / 10000000 ∧
      81310 / 10000000 ≤ v35 - v39 ∧ v35 - v39 ≤ 81485 / 10000000 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith

/-! ### Room 018: the mesh minima -/

/-- The strict ordering of the affine minima: `351/1388 < E_160 < E_120 < E_80 < E_40 < ...`
with `E_40 = 5871/23210`. -/
theorem mesh_chain :
    (351 : ℚ) / 1388 < 8851622960 / 35002130829 ∧
      (8851622960 : ℚ) / 35002130829 < 271965001 / 1075427966 ∧
      (271965001 : ℚ) / 1075427966 < 680690 / 2691601 ∧
      (680690 : ℚ) / 2691601 < 5871 / 23210 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> norm_num

/-- The mesh-160 gap is exactly `304747501/48582957590652`, which is below `0.00000628`. -/
theorem mesh_gap :
    (8851622960 : ℚ) / 35002130829 - 351 / 1388 = 304747501 / 48582957590652 ∧
      (304747501 : ℚ) / 48582957590652 < 628 / 100000000 := by
  constructor <;> norm_num

/-- Denominator 80 certificate: with both negative allowances zero the bound is `1688/6675`,
and `E = 351/1388` with `b_A = 0` forces `b_B ≥ 19/2776`. -/
theorem strip_80 (E bA bB : ℝ)
    (h : (5064 : ℝ) ≤ 20025 * E + 388 * bA + 6 * bB) :
    (bA = 0 → bB = 0 → (1688 : ℝ) / 6675 ≤ E) ∧
      (E = 351 / 1388 → bA = 0 → (19 : ℝ) / 2776 ≤ bB) := by
  refine ⟨?_, ?_⟩
  · intro ha hb
    subst ha; subst hb
    linarith
  · intro hE ha
    subst hE; subst ha
    linarith

/-- Denominator 160 certificate: nonnegativity gives `E ≥ 4959006/19609729`. -/
theorem strip_160 (E : ℝ) (h : (5345524 : ℝ) ≤ 19609729 * E + 386518) :
    (4959006 : ℝ) / 19609729 ≤ E := by
  rw [div_le_iff₀ (by norm_num)]
  linarith

/-- The strip chain: `351/1388 < 1688/6675 < 4959006/19609729 < 8851622960/35002130829`. -/
theorem strip_chain :
    (351 : ℚ) / 1388 < 1688 / 6675 ∧ (1688 : ℚ) / 6675 < 4959006 / 19609729 ∧
      (4959006 : ℚ) / 19609729 < 8851622960 / 35002130829 := by
  refine ⟨?_, ?_, ?_⟩ <;> norm_num

/-- The strip gap is exactly `2150661981866/686382299979235341`, below `0.00000314`. -/
theorem strip_gap :
    (8851622960 : ℚ) / 35002130829 - 4959006 / 19609729 = 2150661981866 / 686382299979235341 ∧
      (2150661981866 : ℚ) / 686382299979235341 < 314 / 100000000 := by
  constructor <;> norm_num

/-- Shared lower gate: `L ≥ ℓ > 0` and `claim * 0.6931472 ≤ ℓ` give `claim ≤ L / log 2`. -/
theorem mcrit_gate (L ℓ claim : ℝ) (hL : ℓ ≤ L) (hℓ : claim * (6931472 / 10000000) ≤ ℓ)
    (hc : 0 ≤ claim) : claim ≤ L / Real.log 2 := by
  have hlog : Real.log 2 < (6931472 : ℝ) / 10000000 := by
    have := Real.log_two_lt_d9; linarith
  have hpos : 0 < Real.log 2 := Real.log_pos (by norm_num)
  rw [le_div_iff₀ hpos]
  nlinarith

/-- n = 31, cap 57: `L = 0.001178798` gives `V ≥ 0.0017`. -/
theorem mcrit_n31 (L : ℝ) (hL : (1178797 : ℝ) / 10 ^ 9 ≤ L) :
    (17 : ℝ) / 10000 ≤ L / Real.log 2 :=
  mcrit_gate L _ _ hL (by norm_num) (by norm_num)

/-- n = 35, cap 65: `L = 0.000413789` gives `V ≥ 0.000596`. -/
theorem mcrit_n35 (L : ℝ) (hL : (413788 : ℝ) / 10 ^ 9 ≤ L) :
    (596 : ℝ) / 1000000 ≤ L / Real.log 2 :=
  mcrit_gate L _ _ hL (by norm_num) (by norm_num)

/-- n = 39, cap 72: `L = 0.001424804` gives `V ≥ 0.002055`. -/
theorem mcrit_n39 (L : ℝ) (hL : (1424803 : ℝ) / 10 ^ 9 ≤ L) :
    (2055 : ℝ) / 1000000 ≤ L / Real.log 2 :=
  mcrit_gate L _ _ hL (by norm_num) (by norm_num)

/-- The ratios `M/n` at the three certified caps: the n = 31 ratio is below `1.84`
(it is `57/31 = 1.8387...`), and all three exceed `1.838`. -/
theorem mcrit_ratios :
    (57 : ℚ) / 31 < 184 / 100 ∧ (1838 : ℚ) / 1000 < 57 / 31 ∧
      (1838 : ℚ) / 1000 < 65 / 35 ∧ (1838 : ℚ) / 1000 < 72 / 39 ∧
      (184 : ℚ) / 100 < 65 / 35 ∧ (184 : ℚ) / 100 < 72 / 39 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Pool charge constant: `Σ_{k=2}^6 (1-1/k)/k = 3451/3600`, and the worst replayed loss
`279531/70400` is below `4`. -/
theorem pool_constants :
    (∑ k ∈ Finset.Icc (2 : ℕ) 6, (1 - 1 / (k : ℚ)) / k) = 3451 / 3600 ∧
      (279531 : ℚ) / 70400 < 4 ∧ (4 : ℚ) - 279531 / 70400 = 2069 / 70400 := by
  refine ⟨?_, ?_, ?_⟩
  · simp [Finset.sum_Icc_succ_top]; norm_num
  · norm_num
  · norm_num

/-- Zero-price upper gate: `c.x ≤ 5.5e-8` gives `V ≤ 1e-7` (cap 58 at n = 31, cap 66 at n = 35). -/
theorem mcrit_upper (L : ℝ) (hL : L ≤ 55 / 10 ^ 9) : L / Real.log 2 ≤ (1 : ℝ) / 10 ^ 7 := by
  have hlog : (6931471 : ℝ) / 10000000 < Real.log 2 := by
    have := Real.log_two_gt_d9; linarith
  have hpos : 0 < Real.log 2 := by linarith
  rw [div_le_iff₀ hpos]; nlinarith

/-- Both-sided zero-price brackets: the lower claims at 57 and 65 sit below the upper claim
`1e-7` at 58 and 66 with positive room, and the cap-ratio bounds `58/31`, `66/35`. -/
theorem mcrit_two_sided :
    (1 : ℚ) / 10 ^ 7 < 17 / 10000 ∧ (1 : ℚ) / 10 ^ 7 < 596 / 1000000 ∧
      (58 : ℚ) / 31 < 1872 / 1000 ∧ (1870 : ℚ) / 1000 < 58 / 31 ∧
      (66 : ℚ) / 35 < 1886 / 1000 ∧ (1885 : ℚ) / 1000 < 66 / 35 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

/-- Sharp odd-grid family `n = 10k+3`, `t = 3k+1`, `r = n-t`, `N = 10tr-n`, `s = t(3r-1)`:
`10t - 3n = 1`, `10N = 21n² - 6n - 1`, `10s - 3N = -1`. -/
theorem limit_family (k : ℤ) :
    let n := 10 * k + 3
    let t := 3 * k + 1
    let r := n - t
    let N := 10 * t * r - n
    let s := t * (3 * r - 1)
    10 * t - 3 * n = 1 ∧ 10 * N = 21 * n ^ 2 - 6 * n - 1 ∧ 10 * s - 3 * N = -1 := by
  intro n t r N s
  simp only [n, t, r, N, s]
  refine ⟨by ring, by ring, by ring⟩

/-- The first member `k = 1`: `n = 13`, `N = 347`, and `4/13` goes to `104/347`, across `3/10`. -/
theorem limit_k1 : (3 : ℚ) / 10 < 4 / 13 ∧ (104 : ℚ) / 347 < 3 / 10 := by
  constructor <;> norm_num

/-- The 320-bin interval has width below `277/10^8`. -/
theorem refine_320 :
    (252887752765 : ℚ) / 1000000000016 - 4959006 / 19609729 < 277 / 100000000 := by
  norm_num

/-- n = 39, cap 74: `c.x = 5.8e-8` (printed) is at most `6e-8`, so `V ≤ 1e-7`. -/
theorem mcrit_upper_n39 (L : ℝ) (hL : L ≤ 60 / 10 ^ 9) : L / Real.log 2 ≤ (1 : ℝ) / 10 ^ 7 := by
  have hlog : (6931471 : ℝ) / 10000000 < Real.log 2 := by
    have := Real.log_two_gt_d9; linarith
  have hpos : 0 < Real.log 2 := by linarith
  rw [div_le_iff₀ hpos]; nlinarith

/-- n = 39, cap 73: `L = 0.000009538` (printed, minus 1e-9) gives `V ≥ 1.3e-5`. -/
theorem mcrit_n39_m73 (L : ℝ) (hL : (9537 : ℝ) / 10 ^ 9 ≤ L) :
    (13 : ℝ) / 1000000 ≤ L / Real.log 2 :=
  mcrit_gate L _ _ hL (by norm_num) (by norm_num)

/-- The three zero-price brackets are `(2n-5, 2n-4]`; the left and right ends as integers. -/
theorem mcrit_two_n_law :
    (2 * 31 - 5 : ℕ) = 57 ∧ (2 * 31 - 4 : ℕ) = 58 ∧ (2 * 35 - 5 : ℕ) = 65 ∧
      (2 * 35 - 4 : ℕ) = 66 ∧ (2 * 39 - 5 : ℕ) = 73 ∧ (2 * 39 - 4 : ℕ) = 74 := by
  decide

end Conf2Round31Island1
