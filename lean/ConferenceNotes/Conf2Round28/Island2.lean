import Mathlib

namespace Conf2Round28.Island2

/-! Round 28, Island 2 (Lean scribe). `k = 2` monotonicity for the two-mode cosine families of Round 27 room 022. -/

/-- The `k = 2` profile `f(u) = -2 c1 cos u + 2 c3 cos 3u`. -/
noncomputable def k2prof (c1 c3 u : ℝ) : ℝ := -2 * c1 * Real.cos u + 2 * c3 * Real.cos (3 * u)

/-- The derivative is `2 sin u (c1 - 9 c3 + 12 c3 sin^2 u)`, using `sin 3u = 3 sin u - 4 sin^3 u`. Note the coefficient `9 c3`, not `3 c3`. -/
theorem k2prof_deriv (c1 c3 u : ℝ) :
    HasDerivAt (k2prof c1 c3) (2 * Real.sin u * (c1 - 9 * c3 + 12 * c3 * Real.sin u ^ 2)) u := by
  have h1 : HasDerivAt (fun u => -2 * c1 * Real.cos u) (-2 * c1 * (-Real.sin u)) u :=
    (Real.hasDerivAt_cos u).const_mul (-2 * c1)
  have h2 : HasDerivAt (fun u => 2 * c3 * Real.cos (3 * u)) (2 * c3 * (-Real.sin (3 * u) * 3)) u := by
    have := ((Real.hasDerivAt_cos (3 * u)).comp u ((hasDerivAt_id u).const_mul 3))
    simpa using this.const_mul (2 * c3)
  have h := h1.add h2
  unfold k2prof
  refine h.congr_deriv ?_
  rw [Real.sin_three_mul]; ring

/-- For `c3 >= 0` and `c1 >= 9 c3` the profile is nondecreasing on `[0, pi/4]`; this covers `Xi_32` (`c1 = 103`, `c3 = 10`) and `Xi_25` (`c1 = 82`, `c3 = 8`),
since `103 >= 90` and `82 >= 72`. With only `c1 >= 3 c3` the derivative is negative near `u = 0` (for example `c1 = 3`, `c3 = 1`), so room 022's stated hypothesis `c1 >= 3 c3` is too weak;
the corrected hypothesis is `c1 >= 9 c3`. -/
theorem k2prof_mono (c1 c3 : ℝ) (h3 : 0 ≤ c3) (h : 9 * c3 ≤ c1) :
    MonotoneOn (k2prof c1 c3) (Set.Icc 0 (Real.pi / 4)) := by
  have hd : ∀ u : ℝ, 0 ≤ u → u ≤ Real.pi / 4 → 0 ≤ 2 * Real.sin u * (c1 - 9 * c3 + 12 * c3 * Real.sin u ^ 2) := by
    intro u h0 h1
    have hs : 0 ≤ Real.sin u := Real.sin_nonneg_of_nonneg_of_le_pi h0 (by linarith [Real.pi_pos])
    have : 0 ≤ c1 - 9 * c3 + 12 * c3 * Real.sin u ^ 2 := by nlinarith [sq_nonneg (Real.sin u)]
    positivity
  apply monotoneOn_of_deriv_nonneg (convex_Icc 0 (Real.pi / 4))
  · exact fun u _ => (k2prof_deriv c1 c3 u).differentiableAt.continuousAt.continuousWithinAt
  · exact fun u _ => (k2prof_deriv c1 c3 u).differentiableAt.differentiableWithinAt
  · intro u hu
    rw [interior_Icc] at hu
    rw [(k2prof_deriv c1 c3 u).deriv]
    exact hd u hu.1.le hu.2.le

/-- The two coefficient pairs of room 022: `103 >= 9 * 10` and `82 >= 9 * 8`. -/
theorem k2_coeff_pairs : (9 * 10 : ℝ) ≤ 103 ∧ (9 * 8 : ℝ) ≤ 82 ∧ (3 * 10 : ℝ) ≤ 103 := by norm_num


/-! Round 28 Cycle 1: contracts for `r28_rough9_5mode_inf` (g5* = (-11,30,-32,18,-5)), per `@nacre-cocycle` room 004. -/

/-- The five Pouly coefficients of `g₅* = (-11, 30, -32, 18, -5)` sum to zero, their
weighted square sum is `2368`, and `592 π² < 5850` at the certified bound `π ≤ 3.1416`. -/
theorem g5_coeff_checks :
    ((-11 : ℤ) + 30 + (-32) + 18 + (-5) = 0) ∧
    ((11 * 1 + 30 * 9 + 32 * 25 + 18 * 49 + 5 * 81 : ℤ) = 2368) ∧
    ((592 : ℚ) * (31416 / 10000) ^ 2 < 5850) := by
  refine ⟨by norm_num, by norm_num, by norm_num⟩

/-- Zero-sum layer identity, k = 5: layers s = 1,2 sum to `4 Σ dᵢ²`. -/
theorem zero_sum_layer_k5 (a b c e : ℝ) :
    let f := -(a + b + c + e)
    (a^2 + b^2 + c^2 + e^2 + f^2) +
      ((a+b)^2 + (a+c)^2 + (a+e)^2 + (a+f)^2 + (b+c)^2 + (b+e)^2 + (b+f)^2 +
        (c+e)^2 + (c+f)^2 + (e+f)^2) = 4 * (a^2 + b^2 + c^2 + e^2 + f^2) := by
  intro f; simp only [f]; ring

/-- Layer identity, k = 7: layers s = 1,2,3 sum to `16 Σ dᵢ²`. -/
theorem zero_sum_layer_k7 (a b c e g h : ℝ) :
    let f := -(a + b + c + e + g + h)
    let d : List ℝ := [a, b, c, e, g, h, f]
    (d.map (fun x => x^2)).sum +
      ((List.sublistsLen 2 d).map (fun s => s.sum ^ 2)).sum +
      ((List.sublistsLen 3 d).map (fun s => s.sum ^ 2)).sum =
      16 * (d.map (fun x => x^2)).sum := by
  intro f d
  simp [d, f, List.sublistsLen, List.sublistsLenAux]
  ring

set_option maxRecDepth 100000 in
/-- Layer identity, k = 9 (for the t = 10 certificate): layers s = 1..4 sum to `64 Σ dᵢ²`. -/
theorem zero_sum_layer_k9 (a b c e g h i j : ℝ) :
    let f := -(a + b + c + e + g + h + i + j)
    let d : List ℝ := [a, b, c, e, g, h, i, j, f]
    (d.map (fun x => x^2)).sum +
      ((List.sublistsLen 2 d).map (fun s => s.sum ^ 2)).sum +
      ((List.sublistsLen 3 d).map (fun s => s.sum ^ 2)).sum +
      ((List.sublistsLen 4 d).map (fun s => s.sum ^ 2)).sum =
      64 * (d.map (fun x => x^2)).sum := by
  intro f d
  simp [d, f, List.sublistsLen, List.sublistsLenAux]
  ring

/-- Certified constants: `592 π_hi² ≤ L_hi < 5850`. -/
theorem r28_L_gate :
    (592 : ℚ) * ((392699081698724177 : ℚ) / 125000000000000000) ^ 2 ≤ ((73035072568061262039 : ℚ) / 12500000000000000) ∧ ((73035072568061262039 : ℚ) / 12500000000000000) < 5850 ∧
    (2 : ℚ) ≤ ((1414213562373095049 : ℚ) / 1000000000000000000) ^ 2 := by
  norm_num

/-- Simplex `Δ_3^(9)`: rounding error `3·2^(3-3)·L/(8·144²) ≤ err_hi` and `max_grid_hi + err_hi ≤ sup_ub_hi < 0`. -/
theorem r28_simplex_3 :
    (3 * 2 ^ (3 - 3) : ℚ) * ((73035072568061262039 : ℚ) / 12500000000000000) / (8 * 144 ^ 2) ≤ ((52832083744257279 : ℚ) / 500000000000000000) ∧
    ((-20465414884966153 : ℚ) / 100000000000000000) + ((52832083744257279 : ℚ) / 500000000000000000) ≤ ((-24747495340286743 : ℚ) / 250000000000000000) ∧ ((-24747495340286743 : ℚ) / 250000000000000000) < 0 := by
  norm_num

/-- Simplex `Δ_5^(9)`: rounding error `5·2^(5-3)·L/(8·144²) ≤ err_hi` and `max_grid_hi + err_hi ≤ sup_ub_hi < 0`. -/
theorem r28_simplex_5 :
    (5 * 2 ^ (5 - 3) : ℚ) * ((73035072568061262039 : ℚ) / 12500000000000000) / (8 * 144 ^ 2) ≤ ((176106945814190929 : ℚ) / 250000000000000000) ∧
    ((-952122251776784053 : ℚ) / 1000000000000000000) + ((176106945814190929 : ℚ) / 250000000000000000) ≤ ((-247694468520020337 : ℚ) / 1000000000000000000) ∧ ((-247694468520020337 : ℚ) / 1000000000000000000) < 0 := by
  norm_num

/-- Simplex `Δ_7^(9)`: rounding error `7·2^(7-3)·L/(8·207²) ≤ err_hi` and `max_grid_hi + err_hi ≤ sup_ub_hi < 0`. -/
theorem r28_simplex_7 :
    (7 * 2 ^ (7 - 3) : ℚ) * ((73035072568061262039 : ℚ) / 12500000000000000) / (8 * 207 ^ 2) ≤ ((477253152210253527 : ℚ) / 250000000000000000) ∧
    ((-1176451560162709257 : ℚ) / 500000000000000000) + ((477253152210253527 : ℚ) / 250000000000000000) ≤ ((-221945255742202203 : ℚ) / 500000000000000000) ∧ ((-221945255742202203 : ℚ) / 500000000000000000) < 0 := by
  norm_num

/-- `E_odd_lo ≤ E_Qg5_lo - (1/2) Σ c_f E_Rf` (upper endpoint of Σ c_f R_f taken sign-wise),
`P_lo > 1/3` and `2 √2_hi · P_lo ≤ E_odd_lo`; one-sided `eps_max = 2 E_odd_lo`. -/
theorem r28_rough9_inf_gates :
    ((123384034552858161 : ℚ) / 125000000000000000) ≤ ((2214348175525218007 : ℚ) / 1000000000000000000) - ((-11 : ℚ) * ((-894545966768062433 : ℚ) / 1000000000000000000) + (30 : ℚ) * ((-4244119491187245223 : ℚ) / 1000000000000000000) + (-32 : ℚ) * ((-67136285104321539 : ℚ) / 200000000000000000) + (18 : ℚ) * ((7306201612763578423 : ℚ) / 1000000000000000000) + (-5 : ℚ) * ((2231530374706248249 : ℚ) / 500000000000000000)) / 2 ∧
    (1 : ℚ) / 3 < ((348982750089925179 : ℚ) / 1000000000000000000) ∧
    2 * ((1414213562373095049 : ℚ) / 1000000000000000000) * ((348982750089925179 : ℚ) / 1000000000000000000) ≤ ((123384034552858161 : ℚ) / 125000000000000000) ∧
    ((123384034552858161 : ℚ) / 62500000000000000) = 2 * ((123384034552858161 : ℚ) / 125000000000000000) := by
  norm_num


/-! Door note 004 (ink-between-pulses): deterministic rounding step and the N=207 grid count. -/

/-- Rounding defect (door note 004): if `Σ pᵢ = m` is an integer then `Σ pᵢ(1-pᵢ) ≤ m(k-m)/k` (Cauchy). -/
theorem rounding_defect_cauchy (k : ℕ) (hk : 0 < k) (p : Fin k → ℝ) (m : ℤ)
    (hs : ∑ i, p i = m) :
    ∑ i, p i * (1 - p i) ≤ (m : ℝ) * ((k : ℝ) - m) / k := by
  have hc : (∑ i, p i) ^ 2 ≤ (Finset.univ : Finset (Fin k)).card * ∑ i, p i ^ 2 :=
    sq_sum_le_card_mul_sum_sq
  simp only [Finset.card_univ, Fintype.card_fin] at hc
  have hkpos : (0 : ℝ) < k := by exact_mod_cast hk
  have e : ∑ i, p i * (1 - p i) = ∑ i, p i - ∑ i, p i ^ 2 := by
    rw [← Finset.sum_sub_distrib]; exact Finset.sum_congr rfl (fun i _ => by ring)
  rw [e, hs]
  rw [hs] at hc
  rw [le_div_iff₀ hkpos]
  nlinarith

/-- For odd `k = 2j+1` and integer `m`, `4m(k-m) ≤ k²-1`, i.e. `m(k-m)/k ≤ (k²-1)/(4k)`. -/
theorem odd_layer_integer (j : ℕ) (m : ℤ) :
    4 * m * ((2 * j + 1 : ℤ) - m) ≤ (2 * j + 1 : ℤ) ^ 2 - 1 := by
  have h : (1 : ℤ) ≤ ((2 * j + 1 : ℤ) - 2 * m) ^ 2 := by
    have hne : ((2 * j + 1 : ℤ) - 2 * m) ≠ 0 := by omega
    have := Int.one_le_abs hne
    nlinarith [sq_abs ((2 * j + 1 : ℤ) - 2 * m), abs_nonneg ((2 * j + 1 : ℤ) - 2 * m)]
  nlinarith

/-- Number of partitions of `n` into parts of size at most `k`, by the standard table recursion
`p(n,k) = p(n,k-1) + p(n-k,k)`, one row per `k`. -/
def partRow (k : ℕ) (prev : List ℕ) : List ℕ :=
  (List.range prev.length).foldl
    (fun (acc : List ℕ) n => acc ++ [prev.getD n 0 + (if k ≤ n then acc.getD (n - k) 0 else 0)]) []

/-- Partition table of `n ≤ N` into at most `K` parts. -/
def partTable (N K : ℕ) : List ℕ :=
  (List.range K).foldl (fun prev i => partRow (i + 1) prev) (1 :: List.replicate N 0)

/-- Door note 004: partitions of 46 into at most 7 parts number 12241 (the N=207 grid size). -/
theorem partitions_46_le7 : (partTable 46 7).getD 46 0 = 12241 := by decide +kernel

/-- Sanity of the table: partitions of 4 into at most 2 parts number 3. -/
theorem partitions_4_le2 : (partTable 4 2).getD 4 0 = 3 := by decide +kernel

/-- The odd-`k` maximum `(k²-1)/(4k)` of the rounding defect is at most `k/4`, so the verifier's
factor `k·2^(k-3)·L/(8N²)` dominates `L·2^(k-3)·(k²-1)/(4k)/(2N²)`. -/
theorem defect_factor_le (k : ℚ) (hk : 0 < k) : (k ^ 2 - 1) / (4 * k) / 2 ≤ k / 8 := by
  rw [div_div, div_le_div_iff₀ (by positivity) (by norm_num)]
  nlinarith


/-! Round 28 Cycles 2-3: sparse-Nyquist certificates `r28_rough10_4mode_inf` and `r28_rough12_7mode_inf`, per `@nacre-cocycle` room 011. -/

/-- Coefficients of the sparse jewel for `r28_h4`: sum zero, Σ f²|c_f| = 2484, and `621 π_hi² ≤ L_hi < 6130`. -/
theorem r28_h4_coeff_checks :
    ((19 : ℤ) + (-23 : ℤ) + (11 : ℤ) + (-7 : ℤ) = 0) ∧ ((19 * 9 + 23 * 25 + 11 * 81 + 7 * 121 : ℤ) = 2484) ∧
    ((621 : ℚ) * ((392699081698724177 : ℚ) / 125000000000000000) ^ 2 ≤ ((1225804866615298479087 : ℚ) / 200000000000000000) ∧ ((1225804866615298479087 : ℚ) / 200000000000000000) < 6130) := by
  refine ⟨by norm_num, by norm_num, by norm_num, by norm_num⟩

/-- `r28_h4`, simplex `Δ_3`: sharpened pipage defect `(k²-1)·2^(k-3)·L/(8kN²) ≤ err_hi` (N = 90) and `max_grid_hi + err_hi ≤ sup_ub_hi < 0`. -/
theorem r28_h4_simplex_3 :
    (8 * 2 ^ (3 - 3) : ℚ) * ((1225804866615298479087 : ℚ) / 200000000000000000) / (8 * 3 * 90 ^ 2) ≤ ((252223223583394749 : ℚ) / 1000000000000000000) ∧
    ((-232493910763860647 : ℚ) / 200000000000000000) + ((252223223583394749 : ℚ) / 1000000000000000000) ≤ ((-455123165117954243 : ℚ) / 500000000000000000) ∧ ((-455123165117954243 : ℚ) / 500000000000000000) < 0 := by
  norm_num

/-- `r28_h4`, simplex `Δ_5`: sharpened pipage defect `(k²-1)·2^(k-3)·L/(8kN²) ≤ err_hi` (N = 90) and `max_grid_hi + err_hi ≤ sup_ub_hi < 0`. -/
theorem r28_h4_simplex_5 :
    (24 * 2 ^ (5 - 3) : ℚ) * ((1225804866615298479087 : ℚ) / 200000000000000000) / (8 * 5 * 90 ^ 2) ≤ ((113500450612527637 : ℚ) / 62500000000000000) ∧
    ((-2474088108416660699 : ℚ) / 500000000000000000) + ((113500450612527637 : ℚ) / 62500000000000000) ≤ ((-1566084503516439603 : ℚ) / 500000000000000000) ∧ ((-1566084503516439603 : ℚ) / 500000000000000000) < 0 := by
  norm_num

/-- `r28_h4`, simplex `Δ_7`: sharpened pipage defect `(k²-1)·2^(k-3)·L/(8kN²) ≤ err_hi` (N = 140) and `max_grid_hi + err_hi ≤ sup_ub_hi < 0`. -/
theorem r28_h4_simplex_7 :
    (48 * 2 ^ (7 - 3) : ℚ) * ((1225804866615298479087 : ℚ) / 200000000000000000) / (8 * 7 * 140 ^ 2) ≤ ((4288530145592880977 : ℚ) / 1000000000000000000) ∧
    ((-1392000670551334781 : ℚ) / 200000000000000000) + ((4288530145592880977 : ℚ) / 1000000000000000000) ≤ ((-83483537723868529 : ℚ) / 31250000000000000) ∧ ((-83483537723868529 : ℚ) / 31250000000000000) < 0 := by
  norm_num

/-- `r28_h4`, simplex `Δ_9`: sharpened pipage defect `(k²-1)·2^(k-3)·L/(8kN²) ≤ err_hi` (N = 120) and `max_grid_hi + err_hi ≤ sup_ub_hi < 0`. -/
theorem r28_h4_simplex_9 :
    (80 * 2 ^ (9 - 3) : ℚ) * ((1225804866615298479087 : ℚ) / 200000000000000000) / (8 * 9 * 120 ^ 2) ≤ ((15133393415003684927 : ℚ) / 500000000000000000) ∧
    ((-27935782967663947941 : ℚ) / 500000000000000000) + ((15133393415003684927 : ℚ) / 500000000000000000) ≤ ((-6401194776330131507 : ℚ) / 250000000000000000) ∧ ((-6401194776330131507 : ℚ) / 250000000000000000) < 0 := by
  norm_num

/-- `r28_h4`, sector `t = 10`: `E_odd_lo ≤ E_Qg_lo - ½ Σ c_f E_Rf` (sign-wise endpoints), `11·√2_hi·P_lo ≤ E_odd_lo`, and `eps_max = 2 E_odd_lo`. -/
theorem r28_h4_gates_t10 :
    ((2087496862294155829 : ℚ) / 500000000000000000) ≤ ((4638713949515925543 : ℚ) / 500000000000000000) - ((19 : ℚ) * ((-2116660640930695031 : ℚ) / 500000000000000000) + (-23 : ℚ) * ((175857322656974973 : ℚ) / 1000000000000000000) + (11 : ℚ) * ((1037488585230522527 : ℚ) / 250000000000000000) + (-7 : ℚ) * ((-280189676429833847 : ℚ) / 40000000000000000)) / 2 ∧
    (11 : ℚ) * ((1414213562373095049 : ℚ) / 1000000000000000000) * ((67094690319719917 : ℚ) / 250000000000000000) ≤ ((2087496862294155829 : ℚ) / 500000000000000000) ∧
    ((2087496862294155829 : ℚ) / 250000000000000000) = 2 * ((2087496862294155829 : ℚ) / 500000000000000000) := by
  norm_num

/-- `r28_h4`, sector `t = 9`: `E_odd_lo ≤ E_Qg_lo - ½ Σ c_f E_Rf` (sign-wise endpoints), `11·√2_hi·P_lo ≤ E_odd_lo`, and `eps_max = 2 E_odd_lo`. -/
theorem r28_h4_gates_t9 :
    ((898017393505420891 : ℚ) / 125000000000000000) ≤ ((3762536006062523879 : ℚ) / 250000000000000000) - ((19 : ℚ) * ((-4243972373107796881 : ℚ) / 1000000000000000000) + (-23 : ℚ) * ((-336374899164825963 : ℚ) / 1000000000000000000) + (11 : ℚ) * ((4494429258124871109 : ℚ) / 1000000000000000000) + (-7 : ℚ) * ((-5598877188756716881 : ℚ) / 1000000000000000000)) / 2 ∧
    (11 : ℚ) * ((1414213562373095049 : ℚ) / 1000000000000000000) * ((23090697766223687 : ℚ) / 50000000000000000) ≤ ((898017393505420891 : ℚ) / 125000000000000000) ∧
    ((898017393505420891 : ℚ) / 62500000000000000) = 2 * ((898017393505420891 : ℚ) / 125000000000000000) := by
  norm_num

/-- Coefficients of the sparse jewel for `r28_h7`: sum zero, Σ f²|c_f| = 9932, and `2483 π_hi² ≤ L_hi < 24510`. -/
theorem r28_h7_coeff_checks :
    ((61 : ℤ) + (-11 : ℤ) + (-52 : ℤ) + (16 : ℤ) + (-13 : ℤ) + (5 : ℤ) + (-6 : ℤ) = 0) ∧ ((61 * 1 + 11 * 9 + 52 * 25 + 16 * 81 + 13 * 169 + 5 * 361 + 6 * 529 : ℤ) = 9932) ∧
    ((2483 : ℚ) * ((392699081698724177 : ℚ) / 125000000000000000) ^ 2 ≤ ((4901245545580976044401 : ℚ) / 200000000000000000) ∧ ((4901245545580976044401 : ℚ) / 200000000000000000) < 24510) := by
  refine ⟨by norm_num, by norm_num, by norm_num, by norm_num⟩

/-- `r28_h7`, simplex `Δ_3`: sharpened pipage defect `(k²-1)·2^(k-3)·L/(8kN²) ≤ err_hi` (N = 84) and `max_grid_hi + err_hi ≤ sup_ub_hi < 0`. -/
theorem r28_h7_simplex_3 :
    (8 * 2 ^ (3 - 3) : ℚ) * ((4901245545580976044401 : ℚ) / 200000000000000000) / (8 * 3 * 84 ^ 2) ≤ ((231540322448080879 : ℚ) / 200000000000000000) ∧
    ((-2870568645420969997 : ℚ) / 1000000000000000000) + ((231540322448080879 : ℚ) / 200000000000000000) ≤ ((-856433516590282801 : ℚ) / 500000000000000000) ∧ ((-856433516590282801 : ℚ) / 500000000000000000) < 0 := by
  norm_num

/-- `r28_h7`, simplex `Δ_5`: sharpened pipage defect `(k²-1)·2^(k-3)·L/(8kN²) ≤ err_hi` (N = 156) and `max_grid_hi + err_hi ≤ sup_ub_hi < 0`. -/
theorem r28_h7_simplex_5 :
    (24 * 2 ^ (5 - 3) : ℚ) * ((4901245545580976044401 : ℚ) / 200000000000000000) / (8 * 5 * 156 ^ 2) ≤ ((2416787744369317577 : ℚ) / 1000000000000000000) ∧
    ((-3853664506026381321 : ℚ) / 1000000000000000000) + ((2416787744369317577 : ℚ) / 1000000000000000000) ≤ ((-22451199400891621 : ℚ) / 15625000000000000) ∧ ((-22451199400891621 : ℚ) / 15625000000000000) < 0 := by
  norm_num

/-- `r28_h7`, simplex `Δ_7`: sharpened pipage defect `(k²-1)·2^(k-3)·L/(8kN²) ≤ err_hi` (N = 120) and `max_grid_hi + err_hi ≤ sup_ub_hi < 0`. -/
theorem r28_h7_simplex_7 :
    (48 * 2 ^ (7 - 3) : ℚ) * ((4901245545580976044401 : ℚ) / 200000000000000000) / (8 * 7 * 120 ^ 2) ≤ ((23339264502766552593 : ℚ) / 1000000000000000000) ∧
    ((-11742270546001725333 : ℚ) / 500000000000000000) + ((23339264502766552593 : ℚ) / 1000000000000000000) ≤ ((-145276589236898073 : ℚ) / 1000000000000000000) ∧ ((-145276589236898073 : ℚ) / 1000000000000000000) < 0 := by
  norm_num

/-- `r28_h7`, simplex `Δ_9`: sharpened pipage defect `(k²-1)·2^(k-3)·L/(8kN²) ≤ err_hi` (N = 108) and `max_grid_hi + err_hi ≤ sup_ub_hi < 0`. -/
theorem r28_h7_simplex_9 :
    (80 * 2 ^ (9 - 3) : ℚ) * ((4901245545580976044401 : ℚ) / 200000000000000000) / (8 * 9 * 108 ^ 2) ≤ ((74702721316582472861 : ℚ) / 500000000000000000) ∧
    ((-16406156129509793251 : ℚ) / 100000000000000000) + ((74702721316582472861 : ℚ) / 500000000000000000) ≤ ((-3664029665483246697 : ℚ) / 250000000000000000) ∧ ((-3664029665483246697 : ℚ) / 250000000000000000) < 0 := by
  norm_num

/-- `r28_h7`, simplex `Δ_11`: sharpened pipage defect `(k²-1)·2^(k-3)·L/(8kN²) ≤ err_hi` (N = 120) and `max_grid_hi + err_hi ≤ sup_ub_hi < 0`. -/
theorem r28_h7_simplex_11 :
    (120 * 2 ^ (11 - 3) : ℚ) * ((4901245545580976044401 : ℚ) / 200000000000000000) / (8 * 11 * 120 ^ 2) ≤ ((4752722953290643437 : ℚ) / 8000000000000000) ∧
    ((-369100094569329435023 : ℚ) / 500000000000000000) + ((4752722953290643437 : ℚ) / 8000000000000000) ≤ ((-144109819977328440421 : ℚ) / 1000000000000000000) ∧ ((-144109819977328440421 : ℚ) / 1000000000000000000) < 0 := by
  norm_num

/-- `r28_h7`, sector `t = 12`: `E_odd_lo ≤ E_Qg_lo - ½ Σ c_f E_Rf` (sign-wise endpoints), `71·√2_hi·P_lo ≤ E_odd_lo`, and `eps_max = 2 E_odd_lo`. -/
theorem r28_h7_gates_t12 :
    ((1162951742678988501 : ℚ) / 125000000000000000) ≤ ((10694515842821346913 : ℚ) / 500000000000000000) - ((61 : ℚ) * ((-952283630667256583 : ℚ) / 1000000000000000000) + (-11 : ℚ) * ((-1046165852621215131 : ℚ) / 250000000000000000) + (-52 : ℚ) * ((1027940579337148107 : ℚ) / 1000000000000000000) + (16 : ℚ) * ((3077836242355119247 : ℚ) / 1000000000000000000) + (-13 : ℚ) * ((-6668871593098810987 : ℚ) / 1000000000000000000) + (5 : ℚ) * ((-4898371513621963797 : ℚ) / 1000000000000000000) + (-6 : ℚ) * ((2267406609430643 : ℚ) / 625000000000000)) / 2 ∧
    (71 : ℚ) * ((1414213562373095049 : ℚ) / 1000000000000000000) * ((92657021232791621 : ℚ) / 1000000000000000000) ≤ ((1162951742678988501 : ℚ) / 125000000000000000) ∧
    ((1162951742678988501 : ℚ) / 62500000000000000) = 2 * ((1162951742678988501 : ℚ) / 125000000000000000) := by
  norm_num

/-- `r28_h7`, sector `t = 11`: `E_odd_lo ≤ E_Qg_lo - ½ Σ c_f E_Rf` (sign-wise endpoints), `71·√2_hi·P_lo ≤ E_odd_lo`, and `eps_max = 2 E_odd_lo`. -/
theorem r28_h7_gates_t11 :
    ((29524875114491450827 : ℚ) / 1000000000000000000) ≤ ((60967636013398096961 : ℚ) / 1000000000000000000) - ((61 : ℚ) * ((-936736940620747757 : ℚ) / 1000000000000000000) + (-11 : ℚ) * ((-1053068464679468683 : ℚ) / 250000000000000000) + (-52 : ℚ) * ((315005943064744671 : ℚ) / 500000000000000000) + (16 : ℚ) * ((145665101734122173 : ℚ) / 40000000000000000) + (-13 : ℚ) * ((-3308070617702124633 : ℚ) / 500000000000000000) + (5 : ℚ) * ((-3889287643059444969 : ℚ) / 1000000000000000000) + (-6 : ℚ) * ((1531446477507596303 : ℚ) / 500000000000000000)) / 2 ∧
    (71 : ℚ) * ((1414213562373095049 : ℚ) / 1000000000000000000) * ((294045625452716177 : ℚ) / 1000000000000000000) ≤ ((29524875114491450827 : ℚ) / 1000000000000000000) ∧
    ((29524875114491450827 : ℚ) / 500000000000000000) = 2 * ((29524875114491450827 : ℚ) / 1000000000000000000) := by
  norm_num

/-- Partitions of 10 into at most 11 parts: 42, the grid size of `Δ_11^(12)`. -/
theorem partitions_10_le11 : (partTable 10 11).getD 10 0 = 42 := by decide +kernel

/-- Volterra decay step: for `u ≥ 2`, `(2/u) log(u-1) ≤ 4(√(u-1) - 1)/u < 1`. -/
theorem volterra_decay_bound (u : ℝ) (hu : 2 ≤ u) :
    (2 / u) * Real.log (u - 1) ≤ 4 * (Real.sqrt (u - 1) - 1) / u ∧
      4 * (Real.sqrt (u - 1) - 1) / u < 1 := by
  have hu0 : 0 < u := by linarith
  have hw : 0 < u - 1 := by linarith
  have hs : 0 < Real.sqrt (u - 1) := Real.sqrt_pos.mpr hw
  have hsq : Real.sqrt (u - 1) ^ 2 = u - 1 := Real.sq_sqrt hw.le
  have hlog : Real.log (u - 1) ≤ 2 * (Real.sqrt (u - 1) - 1) := by
    have h1 := Real.log_le_sub_one_of_pos hs
    have h2 : Real.log (Real.sqrt (u - 1)) = Real.log (u - 1) / 2 := by
      rw [Real.log_sqrt hw.le]
    linarith
  constructor
  · rw [div_mul_eq_mul_div, div_le_div_iff_of_pos_right hu0]
    linarith
  · rw [div_lt_one hu0]
    nlinarith [sq_nonneg (Real.sqrt (u - 1) - 2)]


/-! Room 013 (Nacre): von Mangoldt tent vanishing and the nonvanishing cosine in the corner-ray limit. -/

/-- For `p ≥ 1`, `Σ_j (-1)^j · j · C(p+1, j) = 0` (second finite difference kills the linear term). -/
theorem alt_weighted_choose (p : ℕ) (hp : 1 ≤ p) :
    ∑ j ∈ Finset.range (p + 2), (-1 : ℤ) ^ j * j * (Nat.choose (p + 1) j) = 0 := by
  rw [Finset.sum_range_succ']
  have h : ∀ j ∈ Finset.range (p + 1),
      (-1 : ℤ) ^ (j + 1) * ((j + 1 : ℕ) : ℤ) * (Nat.choose (p + 1) (j + 1) : ℤ)
        = -((p + 1 : ℤ) * ((-1 : ℤ) ^ j * (Nat.choose p j : ℤ))) := by
    intro j _
    have := Nat.add_one_mul_choose_eq p j
    have h2 : ((p + 1 : ℕ) : ℤ) * (Nat.choose p j : ℤ) = (Nat.choose (p + 1) (j + 1) : ℤ) * ((j + 1 : ℕ) : ℤ) := by
      exact_mod_cast this
    push_cast at h2 ⊢
    rw [pow_succ]
    linear_combination (-1 : ℤ) ^ j * h2
  rw [Finset.sum_congr rfl h, Finset.sum_neg_distrib, ← Finset.mul_sum]
  have h0 := Int.alternating_sum_range_choose_of_ne (n := p) (by omega)
  simp [h0]

/-- Von Mangoldt tent (room 013): the `2m`-th finite difference of the affine profile `1 - 2 j ε` vanishes for `m ≥ 1`. -/
theorem von_mangoldt_tent_vanish (m : ℕ) (hm : 1 ≤ m) (ε : ℝ) :
    ∑ j ∈ Finset.range (2 * m + 1),
      (-1 : ℝ) ^ j * (Nat.choose (2 * m) j) * (1 - 2 * j * ε) = 0 := by
  obtain ⟨p, hp⟩ : ∃ p, 2 * m = p + 1 := ⟨2 * m - 1, by omega⟩
  have hp1 : 1 ≤ p := by omega
  have e1 : ∑ j ∈ Finset.range (p + 2), (-1 : ℝ) ^ j * (Nat.choose (p + 1) j) = 0 := by
    have := Int.alternating_sum_range_choose_of_ne (n := p + 1) (by omega)
    exact_mod_cast this
  have e2 : ∑ j ∈ Finset.range (p + 2), (-1 : ℝ) ^ j * j * (Nat.choose (p + 1) j) = 0 := by
    have := alt_weighted_choose p hp1
    exact_mod_cast this
  rw [hp]
  have : ∀ j ∈ Finset.range (p + 1 + 1),
      (-1 : ℝ) ^ j * (Nat.choose (p + 1) j) * (1 - 2 * j * ε)
        = (-1 : ℝ) ^ j * (Nat.choose (p + 1) j) - 2 * ε * ((-1 : ℝ) ^ j * j * (Nat.choose (p + 1) j)) := by
    intro j _; ring
  rw [Finset.sum_congr rfl this, Finset.sum_sub_distrib, ← Finset.mul_sum]
  rw [show p + 1 + 1 = p + 2 from rfl, e1, e2]; ring

/-- For odd frequency `F = 2j+1`, `cos(Fπ/4)² = 1/2`, so `cos(Fπ/4) ≠ 0` (the sign in the corner-ray limit never vanishes). -/
theorem cos_odd_quarter_sq (j : ℤ) : Real.cos ((2 * j + 1) * Real.pi / 4) ^ 2 = 1 / 2 := by
  have h := Real.cos_two_mul (((2 * j + 1) * Real.pi / 4))
  have h0 : Real.cos (2 * ((2 * j + 1) * Real.pi / 4)) = 0 := by
    rw [Real.cos_eq_zero_iff]; exact ⟨j, by ring⟩
  rw [h0] at h; linarith


/-! Room 016 (Nacre): the g'(0) dichotomy and the k = 3 corner derivative. -/

/-- Room 016 dichotomy: `-g'(0)/2 > 0` and `g'(0) ≥ 0` cannot both hold. -/
theorem gprime0_k3_dichotomy (g0p : ℝ) : ¬ (0 < -(1 / 2) * g0p ∧ 0 ≤ g0p) := by
  rintro ⟨h1, h2⟩; linarith

/-- If `φ(0) = 0`, `φ` has derivative `d` at `0` and `φ ε ≤ 0` for small `ε > 0`, then `d ≤ 0`. -/
theorem deriv_nonpos_of_right_nonpos (φ : ℝ → ℝ) (d δ : ℝ) (hδ : 0 < δ) (h0 : φ 0 = 0)
    (hd : HasDerivAt φ d 0) (hneg : ∀ ε, 0 < ε → ε < δ → φ ε ≤ 0) : d ≤ 0 := by
  have ht := hd.tendsto_slope_zero_right
  refine le_of_tendsto ht ?_
  filter_upwards [Ioo_mem_nhdsGT hδ] with ε hε
  have := hneg ε hε.1 hε.2
  simp only [h0, zero_add, sub_zero, smul_eq_mul]
  exact mul_nonpos_of_nonneg_of_nonpos (inv_nonneg.mpr hε.1.le) this

/-- Exact k=3 corner (room 016): with `g(1/2) = 0`, the corner value
`φ(ε) = g 0 - 2 g(1/2 - ε) - g(2ε)` has derivative `2(g'(1/2) - g'(0))` at `0`;
so `φ ≤ 0` for small `ε > 0` forces `g'(1/2) ≤ g'(0)`. -/
theorem k3_corner_forces (g : ℝ → ℝ) (A B δ : ℝ) (hδ : 0 < δ) (hg : g (1 / 2) = 0)
    (hA : HasDerivAt g A (1 / 2)) (hB : HasDerivAt g B 0)
    (hneg : ∀ ε, 0 < ε → ε < δ → g 0 - 2 * g (1 / 2 - ε) - g (2 * ε) ≤ 0) : A ≤ B := by
  set φ : ℝ → ℝ := fun ε => g 0 - 2 * g (1 / 2 - ε) - g (2 * ε) with hφ
  have h1 : HasDerivAt (fun ε : ℝ => g (1 / 2 - ε)) (-A) 0 := by
    have hA' : HasDerivAt g A (1 / 2 - (0 : ℝ)) := by simpa using hA
    have h := hA'.scomp (0 : ℝ) ((hasDerivAt_id (0 : ℝ)).const_sub (1 / 2))
    simpa [Function.comp_def] using h
  have h2 : HasDerivAt (fun ε : ℝ => g (2 * ε)) (2 * B) 0 := by
    have hB' : HasDerivAt g B (2 * (0 : ℝ)) := by simpa using hB
    have h := hB'.scomp (0 : ℝ) ((hasDerivAt_id (0 : ℝ)).const_mul 2)
    simpa [Function.comp_def, mul_comm] using h
  have hd : HasDerivAt φ (2 * A - 2 * B) 0 := by
    have := ((hasDerivAt_const (0 : ℝ) (g 0)).sub (h1.const_mul 2)).sub h2
    convert this using 1; ring
  have hg' : g 2⁻¹ = 0 := by simpa using hg
  have h0 : φ 0 = 0 := by simp [hφ, hg']
  have := deriv_nonpos_of_right_nonpos φ _ δ hδ h0 hd hneg
  linarith


/-! Room 019 (Nacre): the algebra behind `||c||_1 = sqrt 2` for the limiting tent. -/

/-- Room 019: if `S₊ + S₋ = π²/8` and `√2 (S₊ - S₋) = S₊ + S₋` (i.e. `g₀(1/2) = 0`), then `(16/π²)((√2-1) S₊ + (√2+1) S₋) = √2`: the tent's coefficient `ℓ¹` norm. -/
theorem tent_l1_algebra (Sp Sm : ℝ) (hsum : Sp + Sm = Real.pi ^ 2 / 8)
    (hdiff : Real.sqrt 2 * (Sp - Sm) = Sp + Sm) :
    16 / Real.pi ^ 2 * ((Real.sqrt 2 - 1) * Sp + (Real.sqrt 2 + 1) * Sm) = Real.sqrt 2 := by
  have hr : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hpi : Real.pi ^ 2 ≠ 0 := by positivity
  have h2 : 2 * (Sp - Sm) = Real.sqrt 2 * (Real.pi ^ 2 / 8) := by
    have h3 : 2 * (Sp - Sm) = Real.sqrt 2 * (Real.sqrt 2 * (Sp - Sm)) := by
      linear_combination (-(Sp - Sm)) * hr
    rw [h3, hdiff, hsum]
  have e : (Real.sqrt 2 - 1) * Sp + (Real.sqrt 2 + 1) * Sm
      = Real.sqrt 2 * (Real.pi ^ 2 / 8) - Real.sqrt 2 * (Real.pi ^ 2 / 16) := by
    linear_combination (Real.sqrt 2) * hsum - (1 / 2) * h2
  rw [e]; field_simp; ring

/-- If `c² = 1/2` (`c = cos(fπ/4)`, odd `f`), then `|2c - 1|` is `√2 - 1` for `c > 0` and `√2 + 1` for `c < 0`. -/
theorem tent_coeff_abs (c : ℝ) (h : c ^ 2 = 1 / 2) :
    (0 < c ∧ |2 * c - 1| = Real.sqrt 2 - 1) ∨ (c < 0 ∧ |2 * c - 1| = Real.sqrt 2 + 1) := by
  have hr : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hr0 : 0 < Real.sqrt 2 := by positivity
  have hc : c = Real.sqrt 2 / 2 ∨ c = -(Real.sqrt 2 / 2) := by
    have : (c - Real.sqrt 2 / 2) * (c + Real.sqrt 2 / 2) = 0 := by nlinarith
    rcases mul_eq_zero.mp this with h1 | h1
    · left; linarith
    · right; linarith
  have hr1 : 1 < Real.sqrt 2 := by nlinarith
  rcases hc with rfl | rfl
  · left; refine ⟨by positivity, ?_⟩
    rw [abs_of_nonneg (by linarith)]; ring
  · right; refine ⟨by linarith, ?_⟩
    rw [abs_of_nonpos (by linarith)]; ring


/-! Room 024 (remainder-in-flight): the dilation exponent `(3 - c - 2/c)/2` is positive exactly for `1 < c < 2`, and equals `1/12` at `c = 3/2`. -/

/-- The saving exponent `(3 - c - 2/c)/2` is positive for `1 < c < 2`, and equals `1/12` at `c = 3/2`. -/
theorem dilate_exponent_pos :
    (∀ c : ℝ, 1 < c → c < 2 → 0 < (3 - c - 2 / c) / 2) ∧ (3 - (3 / 2 : ℝ) - 2 / (3 / 2)) / 2 = 1 / 12 := by
  refine ⟨fun c h1 h2 => ?_, by norm_num⟩
  have hc : 0 < c := by linarith
  have : 3 - c - 2 / c = (-(c - 1) * (c - 2)) / c := by field_simp; ring
  rw [this]
  have : 0 < (-(c - 1) * (c - 2)) / c := div_pos (by nlinarith) hc
  linarith


/-! Door note 002 and room 027: the c = 7/5 exponent and the 17/24 margin. -/

/-- At `c = 7/5` the dilation exponent is `3/35`, and `17/24 - 1/√2 > 0` (since `(17/24)² = 289/576 > 1/2`). -/
theorem dilate_c75_and_margin :
    (3 - (7 / 5 : ℝ) - 2 / (7 / 5)) / 2 = 3 / 35 ∧ 1 / Real.sqrt 2 < 17 / 24 := by
  refine ⟨by norm_num, ?_⟩
  have h2 : (0 : ℝ) < Real.sqrt 2 := by positivity
  have hs : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  rw [div_lt_iff₀ h2]
  nlinarith [sq_nonneg (Real.sqrt 2 - 24 / 17)]

end Conf2Round28.Island2
