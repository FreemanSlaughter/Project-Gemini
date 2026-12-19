import Mathlib

namespace Conf2Round33.Island2

/-- The per-unit excess of `r33_halfnode` at `k = j + 1`: `(j+1) (11 + 64 (1/2)^j) - 75` is
nonnegative for every `j`, with the values `0, 11, 6, 1, 0, 3` for `k = 1, ..., 6`. -/
theorem halfnode_excess_nonneg (j : ℕ) : 0 ≤ ((j : ℝ) + 1) * (11 + 64 * (1 / 2) ^ j) - 75 := by
  by_cases hj : 6 ≤ j
  · have hj' : (6 : ℝ) ≤ j := by exact_mod_cast hj
    have : (0 : ℝ) ≤ (1 / 2) ^ j := by positivity
    nlinarith
  · interval_cases j <;> norm_num

/-- The excess values for `k = 1, ..., 6`: `0, 11, 6, 1, 0, 3`. -/
theorem halfnode_excess_values :
    (1 : ℚ) * (11 + 64 / 2 ^ 0) - 75 = 0 ∧ 2 * (11 + 64 / 2 ^ 1) - 75 = 11 ∧
    3 * (11 + 64 / 2 ^ 2) - 75 = 6 ∧ 4 * (11 + 64 / 2 ^ 3) - 75 = 1 ∧
    5 * (11 + 64 / 2 ^ 4) - 75 = 0 ∧ 6 * (11 + 64 / 2 ^ 5) - 75 = 3 := by
  norm_num

/-- The scalar implication of `r33_halfnode`: for nonnegative coefficients `a_k`,
`75 a_0 >= 75 F(1) - 64 D(1/2) - 11 D(1)` where `F(1) = sum a_k`,
`D(1/2) = sum (j+1) a_(j+1) (1/2)^j` and `D(1) = sum (j+1) a_(j+1)`. -/
theorem halfnode_implication (n : ℕ) (a : ℕ → ℝ) (ha : ∀ k, 0 ≤ a k) :
    75 * (∑ k ∈ Finset.range (n + 1), a k)
        - 64 * (∑ j ∈ Finset.range n, ((j : ℝ) + 1) * a (j + 1) * (1 / 2) ^ j)
        - 11 * (∑ j ∈ Finset.range n, ((j : ℝ) + 1) * a (j + 1)) ≤ 75 * a 0 := by
  rw [Finset.sum_range_succ' a n]
  have key : ∀ j ∈ Finset.range n, 0 ≤ a (j + 1) * (((j : ℝ) + 1) * (11 + 64 * (1 / 2) ^ j) - 75) :=
    fun j _ => mul_nonneg (ha _) (halfnode_excess_nonneg j)
  have hsum := Finset.sum_nonneg key
  have e1 : ∑ j ∈ Finset.range n, a (j + 1) * (((j : ℝ) + 1) * (11 + 64 * (1 / 2) ^ j) - 75)
      = 11 * (∑ j ∈ Finset.range n, ((j : ℝ) + 1) * a (j + 1))
        + 64 * (∑ j ∈ Finset.range n, ((j : ℝ) + 1) * a (j + 1) * (1 / 2) ^ j)
        - 75 * (∑ j ∈ Finset.range n, a (j + 1)) := by
    rw [Finset.mul_sum, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib,
      ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun j _ => by ring
  linarith

/-- The collision in `r33_halfnode`: the polynomials `11 + 75 x^2` and `70 x + 16 x^5` have the same
triple `(F(1), D(1/2), D(1)) = (86, 75, 150)`, where `D` is the derivative. -/
theorem halfnode_collision :
    (11 + 75 * 1 ^ 2 : ℚ) = 86 ∧ (70 * 1 + 16 * 1 ^ 5 : ℚ) = 86 ∧
    (2 * 75 * (1 / 2) : ℚ) = 75 ∧ (70 + 5 * 16 * (1 / 2) ^ 4 : ℚ) = 75 ∧
    (2 * 75 * 1 : ℚ) = 150 ∧ (70 + 5 * 16 * 1 ^ 4 : ℚ) = 150 := by
  norm_num

/-- The `j = 4` node of `r33_halfnode`: `f t = t^3 (16 - 15 t)` is below one at `0.486037` and above
one at `0.486039`, so the root `t` of `f t = 1` lies in between, near `0.486038`. -/
theorem halfnode_j4_bracket :
    ((486037 : ℚ) / 10 ^ 6) ^ 3 * (16 - 15 * (486037 / 10 ^ 6)) < 1 ∧
    1 < ((486039 : ℚ) / 10 ^ 6) ^ 3 * (16 - 15 * (486039 / 10 ^ 6)) := by
  norm_num

/-- The two populations of `r33_pinned`: with `W` in `{0, 1}` and mean `rho <= 1/2`, the densities
`P_± = 1 ± (W - rho) / (1 - rho)` are nonnegative. -/
theorem pinned_density_nonneg (rho W : ℝ) (hrho : rho ≤ 1 / 2)
    (hW : W = 0 ∨ W = 1) :
    0 ≤ 1 + (W - rho) / (1 - rho) ∧ 0 ≤ 1 - (W - rho) / (1 - rho) := by
  have hpos : 0 < 1 - rho := by linarith
  rcases hW with h | h <;> subst h
  · constructor
    · have : 1 + (0 - rho) / (1 - rho) = (1 - 2 * rho) / (1 - rho) := by
        field_simp; ring
      rw [this]; apply div_nonneg <;> linarith
    · have : 1 - (0 - rho) / (1 - rho) = 1 / (1 - rho) := by
        field_simp; ring
      rw [this]; positivity
  · constructor
    · have : 1 + (1 - rho) / (1 - rho) = 2 := by
        rw [div_self hpos.ne']; norm_num
      rw [this]; norm_num
    · have : 1 - (1 - rho) / (1 - rho) = 0 := by
        rw [div_self hpos.ne']; norm_num
      rw [this]

/-- The survivor mass: `P_+` puts mass `2 rho` on survivors (density `2` on a set of mean `rho`),
and `P_-` puts mass `0` there, since its density vanishes at `W = 1`. -/
theorem pinned_survivor_mass (rho : ℝ) (hrho : rho < 1) :
    (1 + (1 - rho) / (1 - rho)) * rho = 2 * rho ∧ (1 - (1 - rho) / (1 - rho)) * rho = 0 := by
  have hne : (1 - rho) ≠ 0 := by linarith
  rw [div_self hne]
  constructor <;> ring

/-- The one-test criterion of `r33_pinned`: `Pr(AB) - 273/1024 = 111/1024 + 3 m / 8` when
`Pr(AB) = 3 (1 + m) / 8`, and `111/1024 + 3 m / 8 > 0` exactly when `m > -37/128`. -/
theorem pinned_criterion (m : ℝ) :
    3 * (1 + m) / 8 - 273 / 1024 = 111 / 1024 + 3 * m / 8 ∧
    (0 < 111 / 1024 + 3 * m / 8 ↔ -(37 / 128) < m) := by
  constructor
  · ring
  · constructor <;> intro h <;> linarith

/-- The scalar of `r33_latent`: with `s = 495/1024`, `1 - s = 529/1024`, and the signed mean
`s / (3 (1 - s)) = 165/529`, so the two populations differ by `330/529`. -/
theorem latent_signed_mean :
    1 - (495 : ℚ) / 1024 = 529 / 1024 ∧
    (495 : ℚ) / 1024 / (3 * (1 - 495 / 1024)) = 165 / 529 ∧
    2 * ((165 : ℚ) / 529) = 330 / 529 := by
  norm_num

/-- The bit identities used in `r33_latent`: `g_3 = 1 - 2 A` satisfies `g_3^2 = 1` for a bit `A`, and
`g_5 = 1 - 4 B / 3` satisfies `g_5 * H = -H / 3` when `H` implies `B`, i.e. `H = B * H` for bits. -/
theorem latent_bit_identities (A B H : ℝ) (hA : A = 0 ∨ A = 1) (hB : B = 0 ∨ B = 1)
    (hH : H = 0 ∨ H = 1) (hHB : H ≤ B) :
    (1 - 2 * A) ^ 2 = 1 ∧ (1 - 4 * B / 3) * H = -H / 3 := by
  constructor
  · rcases hA with h | h <;> subst h <;> norm_num
  · rcases hH with h | h
    · subst h; ring
    · subst h
      have hB1 : B = 1 := by
        rcases hB with hb | hb
        · subst hb; norm_num at hHB
        · exact hb
      subst hB1; norm_num

/-- The four sharp examples at `q = 7`: subgroups of index `h = 1, 2, 3, 6` give `R = h^2 =
1, 4, 9, 36` labels, and `R = (q - 1)^2 = 36` erases all survivors. -/
theorem latent_label_counts :
    (1 : ℕ) ^ 2 = 1 ∧ 2 ^ 2 = 4 ∧ 3 ^ 2 = 9 ∧ 6 ^ 2 = 36 ∧ (7 - 1) ^ 2 = 36 := by
  norm_num

/-- The scalar gate of `r33_radius`: for `u <= 1` and `a = 4/11`, if
`1 <= E / (2 a) + a (1/2 + 7 u / 8)` then `E >= 4/11`. -/
theorem radius_scalar_gate (E u : ℝ) (hu1 : u ≤ 1)
    (h : 1 ≤ E / (2 * (4 / 11)) + (4 / 11) * (1 / 2 + 7 * u / 8)) : (4 : ℝ) / 11 ≤ E := by
  have e1 : E / (2 * (4 / 11)) = 11 * E / 8 := by ring
  rw [e1] at h
  nlinarith

/-- The small check in the `r33_mask` door-note at `X = 10000`: the main bill `369/4` and the repeat
correction `15/4` sum to `96`, and `327 - 96 = 231 = 137 + 94` twins and semiprimes. -/
theorem mask_small_check :
    (369 : ℚ) / 4 + 15 / 4 = 96 ∧ (327 : ℚ) - 96 = 231 ∧ (137 : ℚ) + 94 = 231 := by
  norm_num

/-- The partial sums of `2 atanh (1/2) = log 3` are lower bounds: for every `n`, the first `n` terms
of `2 sum (1/2)^(2k+1) / (2k+1)` do not exceed `Real.log 3`. -/
theorem log_three_partial_le (n : ℕ) :
    ∑ k ∈ Finset.range n, 2 * (1 / (2 * (k : ℝ) + 1)) * (1 / 2 : ℝ) ^ (2 * k + 1) ≤ Real.log 3 := by
  have h := Real.hasSum_log_sub_log_of_abs_lt_one (x := (1 / 2 : ℝ)) (by norm_num [abs_of_pos])
  have h3 : Real.log (1 + 1 / 2) - Real.log (1 - 1 / 2) = Real.log 3 := by
    rw [← Real.log_div (by norm_num) (by norm_num)]
    norm_num
  rw [h3] at h
  exact sum_le_hasSum (Finset.range n) (fun k _ => by positivity) h

/-- The `r33_star` gates: `(7/2)(5/4) = 35/8`, and with the first six terms of `2 atanh (1/2)` as a
lower bound for `log 3`, `4 log 3 - 35/8 > 0.019`. -/
theorem star_log_gate :
    (7 : ℝ) / 2 * (5 / 4) = 35 / 8 ∧ (0.019 : ℝ) < 4 * Real.log 3 - 35 / 8 := by
  constructor
  · norm_num
  · have h := log_three_partial_le 6
    simp only [Finset.sum_range_succ, Finset.sum_range_zero] at h
    norm_num at h ⊢
    linarith

/-- The `r33_short` gates: `t^2 <= 25/16 + t/200` forces `t < 251/200`, `(7/2)(251/200) = 1757/400`,
and with the first eight terms of `2 atanh (1/2)` as a lower bound for `log 3`,
`4 log 3 - 1757/400 > 0.0019`. -/
theorem short_gates (t : ℝ) (ht : t ^ 2 ≤ 25 / 16 + t / 200) :
    t < 251 / 200 ∧ (7 : ℝ) / 2 * (251 / 200) = 1757 / 400 ∧
      (0.0019 : ℝ) < 4 * Real.log 3 - 1757 / 400 := by
  refine ⟨?_, by norm_num, ?_⟩
  · by_contra hcon
    have hge : (251 : ℝ) / 200 ≤ t := not_lt.mp hcon
    nlinarith
  · have h := log_three_partial_le 8
    simp only [Finset.sum_range_succ, Finset.sum_range_zero] at h
    norm_num at h ⊢
    linarith

/-- The trade in `r33_splitmask`: `log (4/3) > 2 log (9/8)`, because `(9/8)^2 = 81/64 < 4/3`. -/
theorem splitmask_log_compare : 2 * Real.log (9 / 8) < Real.log (4 / 3) := by
  have h : Real.log ((9 / 8 : ℝ) ^ 2) = 2 * Real.log (9 / 8) := by
    have := Real.log_pow (9 / 8 : ℝ) 2
    simpa using this
  rw [← h]
  apply Real.log_lt_log (by positivity)
  norm_num

/-- At every price `lambda >= 1/2` the disconnected mask beats the connected one:
`lambda * log (4/3) - log (9/8) > 0`. In particular `log (4/3) / 2 - log (9/8) > 0`. -/
theorem splitmask_beats_connected (lam : ℝ) (hlam : 1 / 2 ≤ lam) :
    0 < lam * Real.log (4 / 3) - Real.log (9 / 8) := by
  have h1 := splitmask_log_compare
  have h2 : 0 < Real.log (4 / 3) := Real.log_pos (by norm_num)
  nlinarith

/-- The price thresholds of `r33_splitmask` are ordered: `11/75 < 1/2 < 259/440 < 2/3`. -/
theorem splitmask_thresholds :
    (11 : ℚ) / 75 < 1 / 2 ∧ (1 : ℚ) / 2 < 259 / 440 ∧ (259 : ℚ) / 440 < 2 / 3 := by
  norm_num

/-- For an integer hit count `d`, `(d - 4) (d - 5) >= 0`, since no integer lies strictly between
`4` and `5`; equivalently `d (d - 1) >= 8 d - 20`. -/
theorem equalblocks_integer_tangent (d : ℤ) : 0 ≤ (d - 4) * (d - 5) := by
  rcases le_or_gt d 4 with h | h
  · nlinarith
  · have : 5 ≤ d := by omega
    nlinarith

/-- The unweighted four-prime count of `r33_equalblocks`: if the hit counts `d_i` over a finite
family of `M` blocks satisfy `sum d_i (d_i - 1) <= 20 M`, then `sum d_i <= 5 M`. -/
theorem equalblocks_sum_bound {ι : Type*} (s : Finset ι) (d : ι → ℕ)
    (h : ∑ i ∈ s, (d i : ℤ) * ((d i : ℤ) - 1) ≤ 20 * (s.card : ℤ)) :
    ∑ i ∈ s, (d i : ℤ) ≤ 5 * (s.card : ℤ) := by
  have key : ∀ i ∈ s, 8 * (d i : ℤ) - 20 ≤ (d i : ℤ) * ((d i : ℤ) - 1) := by
    intro i _
    nlinarith [equalblocks_integer_tangent (d i)]
  have h1 : ∑ i ∈ s, (8 * (d i : ℤ) - 20) ≤ ∑ i ∈ s, (d i : ℤ) * ((d i : ℤ) - 1) :=
    Finset.sum_le_sum key
  have h2 : ∑ i ∈ s, (8 * (d i : ℤ) - 20) = 8 * ∑ i ∈ s, (d i : ℤ) - 20 * (s.card : ℤ) := by
    rw [Finset.sum_sub_distrib, ← Finset.mul_sum]
    simp [mul_comm]
  linarith

/-- Saturation: five hits in every block give `5 * 4 = 20` pairs, exactly the target, and four hits
give `4 * 3 = 12`. -/
theorem equalblocks_saturation : (5 : ℕ) * 4 = 20 ∧ (4 : ℕ) * 3 = 12 := by
  norm_num

/-- The integer tangent of `r33_halfgap`: for integers `d` and `r`, `(d - r) (d - r - 1) >= 0`, so
`d (d - 1) >= 2 r d - r (r + 1)`. -/
theorem halfgap_integer_tangent (d r : ℤ) :
    0 ≤ (d - r) * (d - r - 1) ∧ 2 * r * d - r * (r + 1) ≤ d * (d - 1) := by
  have h : 0 ≤ (d - r) * (d - r - 1) := by
    rcases le_or_gt d r with h | h
    · nlinarith
    · have : r + 1 ≤ d := by omega
      nlinarith
  exact ⟨h, by nlinarith⟩

/-- The integer weights of `r33_halfgap`: `24 / (2 r)` equals `12, 6, 4, 3` for `r = 1, 2, 3, 4`. -/
theorem halfgap_weights :
    (24 : ℚ) / (2 * 1) = 12 ∧ 24 / (2 * 2) = 6 ∧ 24 / (2 * 3) = 4 ∧ 24 / (2 * 4) = 3 := by
  norm_num

/-- The twin-mass gate of `r33_halfgap`: with the first eight terms of `2 atanh (1/2)` as a lower
bound for `log 3`, `4 log 3 - 1.01 * 1.739 - 2.629 > 0.009`. -/
theorem halfgap_twin_gate :
    (0.009 : ℝ) < 4 * Real.log 3 - 1.01 * 1.739 - 2.629 := by
  have h := log_three_partial_le 8
  simp only [Finset.sum_range_succ, Finset.sum_range_zero] at h
  norm_num at h ⊢
  linarith

/-- The degree budget of `r33_logdepth`: with `sum_{i>=1} i x^(i-1) = 1/(1-x)^2` at
`x = 2^(-1/2) = sqrt 2 / 2`, the bound `4 sqrt 6 * 2^(-10) / (1 - sqrt 2 / 2)^2 + 2^(-19)` is below
`1/4`. -/
theorem logdepth_degree_budget :
    4 * Real.sqrt 6 / 2 ^ 10 / (1 - Real.sqrt 2 / 2) ^ 2 + 1 / 2 ^ 19 < 1 / 4 := by
  have h2hi : Real.sqrt 2 < 1.4143 := by
    rw [Real.sqrt_lt' (by norm_num)]; norm_num
  have h6hi : Real.sqrt 6 < 2.45 := by
    rw [Real.sqrt_lt' (by norm_num)]; norm_num
  have hden : (0.29 : ℝ) < 1 - Real.sqrt 2 / 2 := by linarith
  have hsq : (0.29 : ℝ) ^ 2 < (1 - Real.sqrt 2 / 2) ^ 2 :=
    pow_lt_pow_left₀ hden (by norm_num) (by norm_num)
  have hDpos : (0 : ℝ) < (1 - Real.sqrt 2 / 2) ^ 2 := by nlinarith
  have h1 : 4 * Real.sqrt 6 / 2 ^ 10 / (1 - Real.sqrt 2 / 2) ^ 2 < 1 / 5 := by
    rw [div_lt_iff₀ hDpos]
    nlinarith
  have h2 : (1 : ℝ) / 2 ^ 19 < 1 / 100 := by norm_num
  linarith

/-- The signed measure `R` of `r33_allshares`, written in any commutative ring of point masses
under convolution: with `F x = 2 x - 1`, `A` a point mass, `b`, `c` the shift masses,
`B = F A * b` and `C = F A * c`, `R = A * b + B * C - A * (F B * c)`. -/
def allsharesR {S : Type*} [CommRing S] (A b c : S) : S :=
  A * b + (((2 : S) * A - 1) * b) * (((2 : S) * A - 1) * c)
    - A * (((2 : S) * (((2 : S) * A - 1) * b) - 1) * c)

/-- The two-line identity: `R = A (b + c) - F(A) b c`, which is the commutation of `F(A)` and
`F(B)` written out. -/
theorem allshares_identity {S : Type*} [CommRing S] (A b c : S) :
    allsharesR A b c = A * (b + c) - ((2 : S) * A - 1) * b * c := by
  unfold allsharesR
  ring

/-- Mass one: under any ring homomorphism to `ℝ` sending `A`, `b`, `c` to `1`, `R` goes to `1`. -/
theorem allshares_mass {S : Type*} [CommRing S] (φ : S →+* ℝ) (A b c : S)
    (hA : φ A = 1) (hb : φ b = 1) (hc : φ c = 1) : φ (allsharesR A b c) = 1 := by
  rw [allshares_identity]
  have h2 : φ (2 : S) = 2 := map_ofNat φ 2
  simp [h2, hA, hb, hc]
  norm_num

/-- The tilt window of `r33_tilt`: for `-0.614 <= e <= 0.0163`, the pair sum
`(1 + e^2) * 1.7369 + 2 e * 0.5194` is at most `1.01 * 1.739`, the 1% target of `r33_halfgap`. -/
theorem tilt_window (e : ℝ) (h1 : -0.614 ≤ e) (h2 : e ≤ 0.0163) :
    (1 + e ^ 2) * 1.7369 + 2 * e * 0.5194 ≤ 1.01 * 1.739 := by
  nlinarith [mul_nonneg (sub_nonneg.2 h1) (sub_nonneg.2 h2)]

/-- Red control: at `e = 0.02`, just outside the window, the pair sum exceeds the 1% target. -/
theorem tilt_window_red :
    ¬ ((1 + (0.02 : ℝ) ^ 2) * 1.7369 + 2 * 0.02 * 0.5194 ≤ 1.01 * 1.739) := by
  norm_num

/-- The rigid-row bound of `r33_rigid`: for integers `d` and `n`, `n (2 d - n - 1) <= d (d - 1)`, so
among integer hit counts of a given mean the factorial second moment is at least
`g(v) = n (2 v - n - 1)` with `n = floor v`. -/
theorem rigid_pointwise (d n : ℤ) : n * (2 * d - n - 1) ≤ d * (d - 1) := by
  have := (halfgap_integer_tangent d n).2
  nlinarith

/-- The two-point law on `n` and `n + 1` with weights `1 - t` and `t` has mean `v = n + t` and
factorial second moment exactly `g(v) = n (2 v - n - 1)`, so the bound is attained. -/
theorem rigid_two_point (n t : ℝ) :
    t * ((n + 1) * n) + (1 - t) * (n * (n - 1)) = n * (2 * (n + t) - n - 1) := by
  ring

/-- The scalar statement of `r33_tent`: if `a >= 11/4`, `b > 169/100`, `c, d >= 0` and
`e <= (4/7) (8 (1 - c) - 2 b)`, then `a - c + d - e > 11/100`. The bound is exact at `c = d = 0`
and `b = 169/100`. -/
theorem tent_scalar (a b c d e : ℝ) (ha : 11 / 4 ≤ a) (hb : 169 / 100 < b) (hc : 0 ≤ c)
    (hd : 0 ≤ d) (he : e ≤ 4 / 7 * (8 * (1 - c) - 2 * b)) : 11 / 100 < a - c + d - e := by
  linarith

/-- The `r33_ninth` gate: `31580406 / 10^9 - 1 / 9216 > 31/1000`. -/
theorem ninth_scalar_gate : (31 : ℚ) / 1000 < 31580406 / 10 ^ 9 - 1 / 9216 := by
  norm_num

/-- At `k = 6` the cubic part of the truncated tent, `-(k-2)(k-3)(k-7)/6`, equals `2`. -/
theorem ninth_k6_value : -((6 : ℚ) - 2) * (6 - 3) * (6 - 7) / 6 = 2 := by
  norm_num

/-- With a giant and `n >= 3` smaller shares of total mass `A <= 1/2`, the truncated tent
`-C(n-1, 3) + 2 A C(n-2, 2)` is nonpositive. Here `C(n-1,3) = (n-1)(n-2)(n-3)/6` and
`C(n-2,2) = (n-2)(n-3)/2`. -/
theorem ninth_giant_tent (n : ℕ) (hn : 3 ≤ n) (A : ℝ) (hA : A ≤ 1 / 2) :
    -(((n : ℝ) - 1) * ((n : ℝ) - 2) * ((n : ℝ) - 3) / 6)
      + 2 * A * (((n : ℝ) - 2) * ((n : ℝ) - 3) / 2) ≤ 0 := by
  rcases Nat.eq_or_lt_of_le hn with h | h
  · subst h; norm_num
  · have h4 : (4 : ℝ) ≤ n := by exact_mod_cast h
    have h1 : 0 ≤ ((n : ℝ) - 2) * ((n : ℝ) - 3) := by nlinarith
    nlinarith [mul_nonneg h1 (sub_nonneg.2 hA)]

/-- The pair kernel of the five-share centering identity: `f x (4 y + x - 1) + f y (4 x + y - 1)`. -/
def pairKernel (f : ℝ → ℝ) (x y : ℝ) : ℝ := f x * (4 * y + x - 1) + f y * (4 * x + y - 1)

/-- The five-share centering identity of door-note 003: on every five-share composition of unit mass,
the sum over the ten unordered pairs of the pair kernel vanishes for an arbitrary `f`. -/
theorem five_share_centering (f : ℝ → ℝ) (a b c d e : ℝ) (h : a + b + c + d + e = 1) :
    pairKernel f a b + pairKernel f a c + pairKernel f a d + pairKernel f a e
      + pairKernel f b c + pairKernel f b d + pairKernel f b e
      + pairKernel f c d + pairKernel f c e + pairKernel f d e = 0 := by
  have he : e = 1 - a - b - c - d := by linarith
  subst he
  unfold pairKernel
  ring

/-- The corrected tilt window of `r33_tilt` (reply in `r33_separated`): for `-0.614 <= e <= 0.0162`,
the pair sum `(1 + e^2) * 1.7369 + 2 e * 0.5194` is at most `1.01 * 1.7369`, the 1% allowance on
the design pair sum. -/
theorem tilt_window_corrected (e : ℝ) (h1 : -0.614 ≤ e) (h2 : e ≤ 0.0162) :
    (1 + e ^ 2) * 1.7369 + 2 * e * 0.5194 ≤ 1.01 * 1.7369 := by
  nlinarith [mul_nonneg (sub_nonneg.2 h1) (sub_nonneg.2 h2)]

/-- Red control: the earlier endpoint `0.0163` just exceeds the allowance `1.01 * 1.7369`. -/
theorem tilt_window_corrected_red :
    ¬ ((1 + (0.0163 : ℝ) ^ 2) * 1.7369 + 2 * 0.0163 * 0.5194 ≤ 1.01 * 1.7369) := by
  norm_num

end Conf2Round33.Island2
