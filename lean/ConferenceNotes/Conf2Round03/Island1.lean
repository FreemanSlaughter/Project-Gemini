import Mathlib

/-!
# Conference 2, Round 3, Island 1 (scribe: Ferrite-Sextant)

Pointwise skeleton of the one-sided transfer in room note 041 (Coffee Break 2).
Only the elementary sign step is formalized: `lambda = -1 <= chi` on primes,
and a positive error `lambda - chi > 0` on a rough semiprime `p q` with
`chi(p), chi(q) in {-1, 1}` forces `chi p = 1` or `chi q = 1`.
No analytic input is claimed.
-/

namespace ConferenceNotes.Conf2Round03.Island1

/-- A real character value lies in `{-1, 0, 1}`. -/
def IsCharVal (c : Int) : Prop := c = -1 ∨ c = 0 ∨ c = 1

/-- On a prime (`lambda = -1`) every character value dominates `lambda`. -/
theorem prime_le_char {c : Int} (h : IsCharVal c) : (-1 : Int) ≤ c := by
  rcases h with h | h | h <;> omega

/-- For a rough semiprime `p q` with unit character values, `lambda = 1` exceeds
`chi(pq) = chi p * chi q` only if some factor has `chi = 1`. -/
theorem semiprime_pos_error {a b : Int} (ha : a = -1 ∨ a = 1) (hb : b = -1 ∨ b = 1)
    (h : a * b < 1) : a = 1 ∨ b = 1 := by
  rcases ha with ha | ha <;> rcases hb with hb | hb <;> simp_all

/-- Weighted version: with weights `0 <= w`, the prime contribution of `w * lambda`
is bounded by that of `w * chi`. -/
theorem weighted_prime_le {w c : Int} (hw : 0 ≤ w) (h : IsCharVal c) :
    w * (-1) ≤ w * c :=
  mul_le_mul_of_nonneg_left (prime_le_char h) hw

/-- Finite-sum form: if `lambda i <= chi i` off an error set `S`, and the excess is at
most `2 * w i` on `S`, the weighted sums differ by at most `2 * sum_S w`. -/
theorem sum_transfer {ι : Type*} (s S : Finset ι) (hS : S ⊆ s) (w l c : ι → Int)
    (hw : ∀ i, 0 ≤ w i) (hoff : ∀ i ∈ s, i ∉ S → l i ≤ c i)
    (hon : ∀ i ∈ S, l i ≤ c i + 2) :
    ∑ i ∈ s, w i * l i ≤ ∑ i ∈ s, w i * c i + 2 * ∑ i ∈ S, w i := by
  classical
  have key : ∀ i ∈ s, w i * l i ≤ w i * c i + (if i ∈ S then 2 * w i else 0) := by
    intro i hi
    by_cases hiS : i ∈ S
    · simp only [hiS, ite_true]
      have := mul_le_mul_of_nonneg_left (hon i hiS) (hw i)
      linarith
    · simp only [hiS, ite_false, add_zero]
      exact mul_le_mul_of_nonneg_left (hoff i hi hiS) (hw i)
  calc ∑ i ∈ s, w i * l i
      ≤ ∑ i ∈ s, (w i * c i + (if i ∈ S then 2 * w i else 0)) := Finset.sum_le_sum key
    _ = ∑ i ∈ s, w i * c i + ∑ i ∈ s, (if i ∈ S then 2 * w i else 0) := Finset.sum_add_distrib
    _ = ∑ i ∈ s, w i * c i + 2 * ∑ i ∈ S, w i := by
        rw [← Finset.sum_filter, Finset.filter_mem_eq_inter, Finset.inter_eq_right.mpr hS,
          ← Finset.mul_sum]

/-! ### Notes 002 and 003: weight signs, counting, tangent, threshold -/

/-- Note 002: `w_c(n) <= 0` when `n` has at least three prime factors (with multiplicity)
and `sum v_p t_p <= 1`, for `c > 1/3`. Here `v i` are multiplicities, `t i` the log-sizes. -/
theorem weight_nonpos_of_three_factors {ι : Type*} (s : Finset ι) (v t : ι → ℝ) (c : ℝ)
    (hc : 1 / 3 < c) (hv : ∀ i, 0 ≤ v i) (hsum : 3 ≤ ∑ i ∈ s, v i)
    (hvt : ∑ i ∈ s, v i * t i ≤ 1) :
    1 - (∑ i ∈ s, v i * max (c - t i) 0) / (3 * c - 1) ≤ 0 := by
  have h3 : 0 < 3 * c - 1 := by linarith
  have hge : ∑ i ∈ s, v i * (c - t i) ≤ ∑ i ∈ s, v i * max (c - t i) 0 :=
    Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (le_max_left _ _) (hv i)
  have heq : ∑ i ∈ s, v i * (c - t i) = c * ∑ i ∈ s, v i - ∑ i ∈ s, v i * t i := by
    rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun i _ => by ring
  have hcs : 3 * c ≤ c * ∑ i ∈ s, v i := by nlinarith
  rw [sub_nonpos, le_div_iff₀ h3]
  linarith

/-- Note 003: each row with `>= 3` prime factors is paid for by `D/2 + R/2`.
`a` counts multiplicity of factors in `(z, y]`, `b` those above `y`. Size gives `b <= 2`
(three factors above `y = N^{1/3}` exceed `N`), and `a = 1` forces the shape `p r s`
with `r, s > y`, i.e. a row of `R`. -/
theorem composite_paid {a b r : ℕ} (h3 : 3 ≤ a + b) (hb : b ≤ 2)
    (hR : a = 1 → r = 1) : 2 ≤ a + r := by
  rcases Nat.lt_or_ge a 2 with ha | ha
  · interval_cases a
    · omega
    · have := hR rfl; omega
  · omega

/-- Note 003 tangent: `log (2 - 3t) <= log (4/3) + 1/2 - 9t/4` for `t < 2/3`. -/
theorem tangent_log {t : ℝ} (ht : t < 2 / 3) :
    Real.log (2 - 3 * t) ≤ Real.log (4 / 3) + 1 / 2 - 9 * t / 4 := by
  have hx : 0 < 2 - 3 * t := by linarith
  have h43 : (0 : ℝ) < 4 / 3 := by norm_num
  have h := Real.log_le_sub_one_of_pos (div_pos hx h43)
  rw [Real.log_div hx.ne' h43.ne'] at h
  have : (2 - 3 * t) / (4 / 3) = 3 / 2 - 9 * t / 4 := by ring
  rw [this] at h
  linarith

/-- Note 002 threshold: the net `log 3 - c log 4 / (3c - 1)` is positive iff
`c > log 3 / (3 log 3 - log 4)` (for `c > 1/3`). -/
theorem net_pos_iff {c : ℝ} (hc : 1 / 3 < c) :
    0 < Real.log 3 - c * Real.log 4 / (3 * c - 1) ↔
      Real.log 3 / (3 * Real.log 3 - Real.log 4) < c := by
  have h3 : 0 < 3 * c - 1 := by linarith
  have hd : 0 < 3 * Real.log 3 - Real.log 4 := by
    have : Real.log 4 < Real.log 27 := Real.log_lt_log (by norm_num) (by norm_num)
    have h27 : Real.log 27 = 3 * Real.log 3 := by
      rw [show (27 : ℝ) = 3 ^ 3 by norm_num, Real.log_pow]; norm_num
    linarith
  rw [div_lt_iff₀ hd, sub_pos, div_lt_iff₀ h3]
  constructor <;> intro h <;> nlinarith

/-! ### Note 005: odd-power idempotent of the negative class, and the `H = 1` miracle -/

section Idempotent

variable {G : Type*} [CommGroup G] [Fintype G]

/-- Sum of a nontrivial real character vanishes. -/
theorem char_sum_zero (χ : G →* ℤ) (g : G) (hg : χ g = -1) : ∑ a, χ a = 0 := by
  have h : ∑ a, χ a = ∑ a, χ (g * a) :=
    (Fintype.sum_equiv (Equiv.mulLeft g) _ _ fun a => rfl).symm
  simp only [map_mul, hg, neg_mul, one_mul, Finset.sum_neg_distrib] at h
  omega

/-- Note 005, `mu_- * mu_- = mu_+` unnormalized: `sum_a (1 - chi a)(1 - chi(b/a)) = |G| (1 + chi b)`. -/
theorem neg_conv_neg (χ : G →* ℤ) (g : G) (hg : χ g = -1) (hsq : ∀ a, χ a * χ a = 1) (b : G) :
    ∑ a, (1 - χ a) * (1 - χ (b * a⁻¹)) = Fintype.card G * (1 + χ b) := by
  have h0 := char_sum_zero χ g hg
  have key : ∀ a, (1 - χ a) * (1 - χ (b * a⁻¹)) = 1 - χ a - χ b * χ a + χ b := by
    intro a
    have hinv : χ a⁻¹ = χ a := by
      have := hsq a
      have h2 : χ a * χ a⁻¹ = 1 := by rw [← map_mul]; simp
      nlinarith [hsq a, hsq a⁻¹]
    rw [map_mul, hinv]
    have := hsq a
    linear_combination (χ b) * this
  simp only [key, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum, h0,
    Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
  ring

/-- Note 005, `mu_- * mu_+ = mu_-` unnormalized: `sum_a (1 - chi a)(1 + chi(b/a)) = |G| (1 - chi b)`.
Together with `neg_conv_neg`, `mu_- * mu_- * mu_- = mu_-`. -/
theorem neg_conv_pos (χ : G →* ℤ) (g : G) (hg : χ g = -1) (hsq : ∀ a, χ a * χ a = 1) (b : G) :
    ∑ a, (1 - χ a) * (1 + χ (b * a⁻¹)) = Fintype.card G * (1 - χ b) := by
  have h0 := char_sum_zero χ g hg
  have key : ∀ a, (1 - χ a) * (1 + χ (b * a⁻¹)) = 1 - χ a + χ b * χ a - χ b := by
    intro a
    have hinv : χ a⁻¹ = χ a := by
      have h2 : χ a * χ a⁻¹ = 1 := by rw [← map_mul]; simp
      nlinarith [hsq a, hsq a⁻¹]
    rw [map_mul, hinv]
    have := hsq a
    linear_combination (-χ b) * this
  simp only [key, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum, h0,
    Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
  ring

end Idempotent

/-- Note 005, pairwise-independence miracle: with `H = sum_{p in P} 1/p`, the conditional
density of `E_P` given `p | m` is `1/log X` times `1`, and given `p ∤ m` is
`(H - 1/p)/(1 - 1/p)` times `1/log X`. The two agree iff `H = 1`. -/
theorem miracle_iff {H p : ℝ} (hp : p ≠ 1) (hp0 : p ≠ 0) :
    (H - 1 / p) / (1 - 1 / p) = 1 ↔ H = 1 := by
  have h : 1 - 1 / p ≠ 0 := by
    intro h
    field_simp at h
    exact hp (by linarith)
  rw [div_eq_one_iff_eq h]
  constructor <;> intro h <;> linarith

/-! ### Notes 006 and 008: Selberg bits and the choice of `log X` -/

/-- Note 008, short Selberg bit `Z_l = g - (1+g) I` with `g = 1/(l-2)`: under the unit law
`P(I = 1) = 1/(l-1)`, the value is `g` with probability `(l-2)/(l-1)` and `-1` with
probability `1/(l-1)`. Mean zero. -/
theorem selberg_bit_mean {l : ℝ} (h2 : l ≠ 2) (h1 : l ≠ 1) :
    (l - 2) / (l - 1) * (1 / (l - 2)) + 1 / (l - 1) * (-1) = 0 := by
  have a : l - 2 ≠ 0 := sub_ne_zero.mpr h2
  have b : l - 1 ≠ 0 := sub_ne_zero.mpr h1
  field_simp
  ring

/-- Note 008: second moment of the Selberg bit equals `g = 1/(l-2)`, so `E B = 1/G`. -/
theorem selberg_bit_second_moment {l : ℝ} (h2 : l ≠ 2) (h1 : l ≠ 1) :
    (l - 2) / (l - 1) * (1 / (l - 2)) ^ 2 + 1 / (l - 1) * (-1) ^ 2 = 1 / (l - 2) := by
  have a : l - 2 ≠ 0 := sub_ne_zero.mpr h2
  have b : l - 1 ≠ 0 := sub_ne_zero.mpr h1
  field_simp
  ring

/-- Note 008, choice `log X = L * min(eta^(-1/2), L)` with `L = log q`, `eta = (1-beta) L`
on the scale: `(eta / L) * log X = eta * min(1/s, L) <= s` where `s = sqrt eta`, so
`(1 - beta) log X -> 0` as `eta -> 0`. -/
theorem siegel_scale_small {η L : ℝ} (hη : 0 < η) (hL : 0 < L) :
    η * min (1 / Real.sqrt η) L ≤ Real.sqrt η := by
  have hs : 0 < Real.sqrt η := Real.sqrt_pos.mpr hη
  have hss : Real.sqrt η * Real.sqrt η = η := Real.mul_self_sqrt hη.le
  calc η * min (1 / Real.sqrt η) L ≤ η * (1 / Real.sqrt η) :=
        mul_le_mul_of_nonneg_left (min_le_left _ _) hη.le
    _ = Real.sqrt η := by field_simp; nlinarith [hss]

/-- Note 008: the same choice gives `log X <= (log q)^2`, hence `q >= exp (sqrt (log X))`,
so `q` beats every power of `log X`. -/
theorem log_le_sq {η L : ℝ} (hL : 0 < L) :
    L * min (1 / Real.sqrt η) L ≤ L ^ 2 := by
  calc L * min (1 / Real.sqrt η) L ≤ L * L :=
        mul_le_mul_of_nonneg_left (min_le_right _ _) hL.le
    _ = L ^ 2 := by ring

/-! ### Notes 009, 011: inverse-bias arithmetic, parity fractions, kernel identity -/

/-- Note 009: two distinct maxima with squared sizes `u, v > 1/2` give overlap
`u(1-v) + (1-u)v < 1/2`, below the forced `M^2 > 1/2`. -/
theorem overlap_lt_half {u v : ℝ} (hu : 1 / 2 < u) (hv : 1 / 2 < v) :
    u * (1 - v) + (1 - u) * v < 1 / 2 := by nlinarith

/-- Note 009: the remainder `(1-M^2)^(3/2)` is below `M` once `M^2 > 1/2`. -/
theorem rest_lt_main {M : ℝ} (hM : 0 < M) (hM1 : M ≤ 1) (h : 1 / 2 < M ^ 2) :
    (1 - M ^ 2) * Real.sqrt (1 - M ^ 2) < M := by
  have hx0 : 0 ≤ 1 - M ^ 2 := by nlinarith
  have hs1 : Real.sqrt (1 - M ^ 2) ≤ 1 := by
    rw [Real.sqrt_le_one]; nlinarith
  have hM2 : 1 / 2 < M := by nlinarith
  calc (1 - M ^ 2) * Real.sqrt (1 - M ^ 2) ≤ (1 - M ^ 2) * 1 :=
        mul_le_mul_of_nonneg_left hs1 hx0
    _ < M := by nlinarith

/-- Note 009: distance to a signed copy, `||f - s chi||^2 = ||f||^2 - 2 s a + 1 <= 2 (1 - M)`. -/
theorem dist_sq_le {nf a M : ℝ} (hnf : nf ≤ 1) (ha : M ≤ a) : nf - 2 * a + 1 ≤ 2 * (1 - M) := by
  linarith

/-- Note 009, new-mechanism step: `E[(Z-1)s] = E[s|H] - M >= 1 - eps - 1/sqrt 2`. -/
theorem shift_corr_lower {c M ε : ℝ} (hc : 1 - ε ≤ c) (hM : M ≤ 1 / Real.sqrt 2) :
    1 - 1 / Real.sqrt 2 - ε ≤ c - M := by linarith

/-- Note 011: the fraction of `k` independent signs, each `-1` w.p. `a`, with product `-1`
is `(1 - (1 - 2a)^k)/2`. Case `k = 2`. -/
theorem parity_two (a : ℝ) : (1 - (1 - 2 * a) ^ 2) / 2 = 2 * a * (1 - a) := by ring

/-- Note 011: case `k = 3`, `P_3(alpha) = alpha^3 + 3 alpha (1-alpha)^2`. -/
theorem parity_three (a : ℝ) : (1 - (1 - 2 * a) ^ 3) / 2 = a ^ 3 + 3 * a * (1 - a) ^ 2 := by ring

/-- Note 011, EH parity law: `alpha - 2 alpha (1-alpha) = alpha (2 alpha - 1)`. -/
theorem eh_parity_coeff (a : ℝ) : a - 2 * a * (1 - a) = a * (2 * a - 1) := by ring

/-- Note 011: the net coefficient vanishes at `alpha = 1/2` and is positive beyond. -/
theorem eh_parity_pos {a : ℝ} (ha : 1 / 2 < a) : 0 < a * (2 * a - 1) := by nlinarith

/-- Note 011, Heath-Brown kernel: `sum_{j=1}^k (-1)^(j-1) C(k,j) j = 0` for `k >= 2`
(stated as the signed sum over `j = 0..k` of `(-1)^j C(k,j) j`). -/
theorem hb_eigenvalue_sum (m : ℕ) (hm : 1 ≤ m) :
    ∑ j ∈ Finset.range (m + 2), (-1 : ℤ) ^ j * (Nat.choose (m + 1) j : ℤ) * j = 0 := by
  rw [Finset.sum_range_succ']
  have h : ∀ i ∈ Finset.range (m + 1),
      (-1 : ℤ) ^ (i + 1) * (Nat.choose (m + 1) (i + 1) : ℤ) * ((i + 1 : ℕ) : ℤ)
        = -((m + 1 : ℤ) * ((-1 : ℤ) ^ i * (Nat.choose m i : ℤ))) := by
    intro i _
    have := Nat.add_one_mul_choose_eq m i
    have h' : ((m + 1 : ℕ) : ℤ) * (Nat.choose m i : ℤ)
        = (Nat.choose (m + 1) (i + 1) : ℤ) * ((i + 1 : ℕ) : ℤ) := by exact_mod_cast this
    push_cast at h' ⊢
    rw [pow_succ]
    linear_combination (-1 : ℤ) ^ i * h'
  rw [Finset.sum_congr rfl h, Finset.sum_neg_distrib, ← Finset.mul_sum,
    Int.alternating_sum_range_choose]
  have : m ≠ 0 := by omega
  simp [this]

/-! ### Notes 014, 015: Sato-Tate weight, Chebyshev model constants -/

/-- Note 014: `lambda^4 = U_4 + 3 U_2 + 2` for `lambda = 2 cos theta` in Chebyshev form
(`U_2 = x^2 - 1`, `U_4 = x^4 - 3x^2 + 1`): the constant term is `2`. -/
theorem quartic_sym_decomp (x : ℝ) :
    x ^ 4 = (x ^ 4 - 3 * x ^ 2 + 1) + 3 * (x ^ 2 - 1) + 2 := by ring

/-- Note 014: `W = 4 lambda^2 - lambda^4` satisfies `W <= 4` always and `W >= 0`
whenever `lambda^2 <= 4` (prime values, Deligne). -/
theorem W_bounds {x : ℝ} (hx0 : 0 ≤ x) (hx4 : x ≤ 4) :
    0 ≤ 4 * x - x ^ 2 ∧ 4 * x - x ^ 2 ≤ 4 := by
  constructor <;> nlinarith [sq_nonneg (x - 2)]

/-- Note 014: Sato-Tate means of `W` on `k`-almost primes: `E lambda^2 = 1`,
`E lambda^4 = 2^k`, so `E W = 4 - 2^k`; it is `2, 0, <= -4` for `k = 1, 2, >= 3`. -/
theorem W_mean_values (k : ℕ) :
    (4 : ℤ) - 2 ^ 1 = 2 ∧ (4 : ℤ) - 2 ^ 2 = 0 ∧ (3 ≤ k → (4 : ℤ) - 2 ^ k ≤ -4) := by
  refine ⟨by norm_num, by norm_num, fun hk => ?_⟩
  have : (2 : ℤ) ^ 3 ≤ 2 ^ k := pow_le_pow_right₀ (by norm_num) hk
  linarith

/-- Note 015: `cosh (log 3) = 5/3` and `sinh (log 3) = 4/3`, used for `T_m(5/3)`. -/
theorem cosh_sinh_log_three : Real.cosh (Real.log 3) = 5 / 3 ∧ Real.sinh (Real.log 3) = 4 / 3 := by
  have e : Real.exp (Real.log 3) = 3 := Real.exp_log (by norm_num)
  have e' : Real.exp (-Real.log 3) = 1 / 3 := by
    rw [Real.exp_neg, e]; norm_num
  constructor
  · rw [Real.cosh_eq, e, e']; norm_num
  · rw [Real.sinh_eq, e, e']; norm_num

/-- Note 015: `-Q'(0) = (2/(3a)) * T_m'(5/3)/T_m(5/3)` with `T_m'/T_m = m tanh(m theta)/sinh theta`
and `sinh theta = 4/3` gives `m tanh(m theta) / (2a)`. -/
theorem chebyshev_inverse_root_sum {a m t : ℝ} (ha : 0 < a) :
    (2 / (3 * a)) * (m * t / (4 / 3)) = m * t / (2 * a) := by
  field_simp
  ring

/-- Note 015: with `m = floor(2aL)`, `m/(2a) <= L`, so `sum 1/x_j <= L`. -/
theorem root_sum_le {a L : ℝ} (ha : 0 < a) (hL : 0 ≤ L) :
    (⌊2 * a * L⌋ : ℝ) / (2 * a) ≤ L := by
  rw [div_le_iff₀ (by positivity)]
  have := Int.floor_le (2 * a * L)
  linarith

/-! ### Notes 016, 017: margin at `t = 0.51`, and the Heath-Brown log coefficient -/

/-- Note 016: with the ordered-triple value `C <= 0.651` (lower limit `max(u, 1/4)`) and
`A <= 1.7016`, the single-moment inequality `1 + tA + t^2 C > 4t` FAILS at `t = 0.51`. -/
theorem margin_fails_at_051 {A C : ℝ} (hA : A ≤ 1.7016) (hC : C ≤ 0.651) :
    1 + 0.51 * A + 0.51 ^ 2 * C < 4 * 0.51 := by norm_num at *; linarith

/-- Note 016: the same inequality HOLDS at `t = 1/2` for `A >= 1.7015`, `C >= 0.6509`. -/
theorem margin_holds_at_half {A C : ℝ} (hA : 1.7015 ≤ A) (hC : 0.6509 ≤ C) :
    4 * (1 / 2 : ℝ) < 1 + (1 / 2) * A + (1 / 2) ^ 2 * C := by norm_num at *; linarith

/-- Note 016: the positive-tilt step `(1-t) F(0) >= F(t) - t F(1)` with `F(1) = 4`
gives `F(0) > 0` as soon as `F(t) > 4t` and `t < 1`. -/
theorem positive_tilt_step {t F0 Ft F1 : ℝ} (ht : t < 1) (hF1 : F1 = 4)
    (h : (1 - t) * F0 ≥ Ft - t * F1) (hFt : 4 * t < Ft) : 0 < F0 := by
  subst hF1
  by_contra hneg
  push_neg at hneg
  nlinarith

/-- Notes 016, 017: binomial form of the Heath-Brown log coefficient in any commutative ring
(Dirichlet ring): `sum_{j=1}^k (-1)^(j-1) C(k,j) f^j = 1 - (1 - f)^k`. -/
theorem hb_log_coeff {R : Type*} [CommRing R] (f : R) (k : ℕ) :
    ∑ j ∈ Finset.range k, (-1 : R) ^ j * (Nat.choose k (j + 1) : R) * f ^ (j + 1) = 1 - (1 - f) ^ k := by
  have h : (1 - f) ^ k = ∑ j ∈ Finset.range (k + 1), (-f) ^ j * 1 ^ (k - j) * (Nat.choose k j : R) := by
    rw [sub_eq_add_neg, add_comm, add_pow]
  have hterm : ∀ j ∈ Finset.range k,
      (-f) ^ (j + 1) * 1 ^ (k - (j + 1)) * (Nat.choose k (j + 1) : R)
        = -((-1 : R) ^ j * (Nat.choose k (j + 1) : R) * f ^ (j + 1)) := by
    intro j _
    have e : (-f) ^ (j + 1) = (-1 : R) ^ (j + 1) * f ^ (j + 1) := by
      rw [← neg_one_mul f, mul_pow]
    rw [e, one_pow, mul_one, pow_succ]
    ring
  rw [h, Finset.sum_range_succ', Finset.sum_congr rfl hterm, Finset.sum_neg_distrib]
  simp

/-! ### Notes 019, 021: tilt product, finite-test constant, cosh model endpoint -/

/-- Note 021: `prod_{j=r}^{r+n-1} j/(j+1) = r/(r+n)`; with `n = 7 r` this is `1/8`. -/
theorem tilt_product (r n : ℕ) (hr : 0 < r) :
    ∏ j ∈ Finset.range n, ((r + j : ℕ) : ℚ) / ((r + j + 1 : ℕ) : ℚ) = (r : ℚ) / ((r + n : ℕ) : ℚ) := by
  induction n with
  | zero => simp; exact (div_self (by positivity)).symm
  | succ n ih =>
    rw [Finset.prod_range_succ, ih]
    have h1 : ((r + n : ℕ) : ℚ) ≠ 0 := by positivity
    have h2 : ((r + n + 1 : ℕ) : ℚ) ≠ 0 := by positivity
    push_cast at *
    field_simp
    ring

/-- Note 021: with `theta = 1/5`, `P = 1/8`: `1 - 5 sqrt 2 / 8 > 1/10`, so the finite test
forces `F(0) > 1/10`. -/
theorem finite_test_constant : (1 : ℝ) / 10 < 1 - Real.sqrt 2 / (1 / 5) * (1 / 8) := by
  have h : Real.sqrt 2 < 1.4143 := by
    rw [Real.sqrt_lt' (by norm_num)]; norm_num
  have : Real.sqrt 2 / (1 / 5) * (1 / 8) = 5 * Real.sqrt 2 / 8 := by ring
  rw [this]; linarith

/-- Note 021: Blaschke weight at `k = 0` on primes: `1 - P * b_0 = 1 - P^2` since
`b_0 = prod t_i = P`. -/
theorem blaschke_prime_weight (P : ℝ) : 1 - P * P = 1 - P ^ 2 := by ring

/-- Note 019: the model satisfies `Q(0) = 1`, hence `P^*(0) = 1 - Q(0) = 0` (zero twins),
and on `w >= A` the `cosh` factor is a cosine, so `|Q| <= e^w / cosh(4A) <= 2 e^{w - 4A}`. -/
theorem cosh_quotient_le (A : ℝ) (hA : 0 ≤ A) : 1 / Real.cosh (4 * A) ≤ 2 * Real.exp (-(4 * A)) := by
  have hc : Real.exp (4 * A) / 2 ≤ Real.cosh (4 * A) := by
    rw [Real.cosh_eq]
    have : 0 < Real.exp (-(4 * A)) := Real.exp_pos _
    linarith
  have hpos : 0 < Real.exp (4 * A) := Real.exp_pos _
  rw [div_le_iff₀ (Real.cosh_pos _)]
  have e : Real.exp (-(4 * A)) * Real.exp (4 * A) = 1 := by rw [← Real.exp_add]; simp
  nlinarith

/-! ### Note 022 and door 002: restored margin, radius `pi^2/8` -/

/-- Note 022: the margin at `t = 0.53` with `A >= 1.7015`, `C >= 0.757`, `B >= 0.045`. -/
theorem margin_at_053 {A C B : ℝ} (hA : 1.7015 ≤ A) (hC : 0.757 ≤ C) (hB : 0.045 ≤ B) :
    0.0011 < 1 + A * 0.53 + C * 0.53 ^ 2 + B * 0.53 ^ 3 - 4 * 0.53 := by
  norm_num at *; nlinarith

/-- Note 022: `B_1` constant, `16 * (27/12) * (1/4)^4/12 = 3/256`. -/
theorem B1_constant : (16 : ℚ) * (27 / 12) * ((1 / 4) ^ 4 / 12) = 3 / 256 := by norm_num

/-- Note 022: the four-factor chord bound `log (2 - z) >= (1 - z) log 2` on `[0,1]`
(concavity), in the form of the weaker polynomial fact `(1-z) <= 1`. -/
theorem B2_poly : ∫ z in (0 : ℝ)..1, z ^ 2 * (1 - z) ≤ ∫ z in (0 : ℝ)..1, z ^ 2 := by
  apply intervalIntegral.integral_mono_on (by norm_num)
  · exact (by fun_prop : Continuous fun z : ℝ => z ^ 2 * (1 - z)).intervalIntegrable _ _
  · exact (by fun_prop : Continuous fun z : ℝ => z ^ 2).intervalIntegrable _ _
  · intro z hz; nlinarith [hz.1, hz.2, sq_nonneg z]

/-- Door 002: `sum_{j=1}^n 1/(4j^2 - 1) = n/(2n+1)`, so the series sums to `1/2`
and the weights `2c/(4j^2-1)` sum to `c`. -/
theorem sum_four_j_sq (n : ℕ) :
    ∑ j ∈ Finset.range n, (1 : ℚ) / (4 * ((j + 1 : ℕ) : ℚ) ^ 2 - 1) = (n : ℚ) / (2 * (n : ℚ) + 1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, ih]
    push_cast
    have h1 : (2 * (n : ℚ) + 1) ≠ 0 := by positivity
    have h2 : (4 * ((n : ℚ) + 1) ^ 2 - 1) ≠ 0 := by nlinarith [(Nat.cast_nonneg n : (0 : ℚ) ≤ n)]
    have h3 : (2 * ((n : ℚ) + 1) + 1) ≠ 0 := by positivity
    field_simp
    ring

/-- Door 002: `rho = R c^2/2 < 1` with `c = 4/pi` iff `R < pi^2/8`. -/
theorem radius_iff {R : ℝ} : R * (4 / Real.pi) ^ 2 / 2 < 1 ↔ R < Real.pi ^ 2 / 8 := by
  have hp : 0 < Real.pi := Real.pi_pos
  have : R * (4 / Real.pi) ^ 2 / 2 = R * 8 / Real.pi ^ 2 := by field_simp; ring
  rw [this, div_lt_one (by positivity), lt_div_iff₀ (by norm_num : (0:ℝ) < 8)]

/-! ### Notes 024, 026: exponent bookkeeping and the flat cutoff -/

/-- Note 024: the squared-derivative loss `(j!)^{5/2}` against the Rankin saving `(j!)^{-3}`
leaves `(j!)^{-1/2}`, i.e. the coefficient bound `C^{j+1}/sqrt(j!)`. -/
theorem factorial_exponent {x : ℝ} (hx : 0 < x) :
    x ^ ((5 : ℝ) / 2) * x ^ (-(3 : ℝ)) = x ^ (-(1 : ℝ) / 2) := by
  rw [← Real.rpow_add hx]; norm_num

/-- Note 024: `h(0) = exp (1 - 1) = 1` for the smoothing function with any `theta != 0`. -/
theorem smoothing_at_zero (θ : ℝ) (hθ : θ ≠ 0) :
    Real.exp (1 - (1 - 0 / θ) ^ (-4 : ℤ)) = 1 := by simp

/-- Note 024: Gevrey order `1 + 1/4 = 5/4` of `exp (-u^{-4})`, squared gives `5/2`. -/
theorem gevrey_square : 2 * ((1 : ℚ) + 1 / 4) = 5 / 2 := by norm_num

/-- Note 026: all three cutoffs can approach `1/6`, since `2 theta + beta < 1/2` has the
corner `1/6, 1/6, 1/6` exactly on the boundary. -/
theorem corner_sixth : 2 * (1 / 6 : ℚ) + 1 / 6 = 1 / 2 := by norm_num

/-- Note 026: for a flat cutoff, `B(m) = (sum_{d | m} mu(d))^2 = 0` once all divisors lie in
the flat region: the Mobius sum over divisors vanishes for `m > 1`. -/
theorem moebius_divisor_sum_zero {m : ℕ} (hm : 1 < m) :
    ∑ d ∈ Nat.divisors m, (ArithmeticFunction.moebius d : ℤ) = 0 := by
  have := ArithmeticFunction.moebius_mul_coe_zeta
  have h := congrArg (fun f : ArithmeticFunction ℤ => f m) this
  simp only [ArithmeticFunction.coe_mul_zeta_apply, ArithmeticFunction.one_apply] at h
  rw [if_neg (by omega)] at h
  exact h

/-! ### Notes 027, 028: Euler leftover factor, band arithmetic -/

/-- Note 027: with `x = l^(-s)` and `rho = (l-1)/(l-2)`, the Euler factor splits as
`1 - rho x = (1 - x) * (1 - x / ((l-2) (1-x)))`, the leftover factor of the note. -/
theorem euler_leftover {l x : ℝ} (hl : l ≠ 2) (hx : x ≠ 1) :
    1 - (l - 1) / (l - 2) * x = (1 - x) * (1 - x / ((l - 2) * (1 - x))) := by
  have a : l - 2 ≠ 0 := sub_ne_zero.mpr hl
  have b : 1 - x ≠ 0 := sub_ne_zero.mpr (Ne.symm hx)
  field_simp
  ring

/-- Note 027: at `l = 3, s = 3/4` the leftover factor numerator is positive:
`2 * 3^(-3/4) < 1` because `3^3 = 27 > 16 = 2^4`. -/
theorem three_factor_pos : 2 * (3 : ℝ) ^ (-(3 / 4 : ℝ)) < 1 := by
  have h4 : ((3 : ℝ) ^ (3 / 4 : ℝ)) ^ 4 = 27 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]; norm_num
  have hpos : 0 < (3 : ℝ) ^ (3 / 4 : ℝ) := Real.rpow_pos_of_pos (by norm_num) _
  have h2 : 2 < (3 : ℝ) ^ (3 / 4 : ℝ) := by
    by_contra hc
    push_neg at hc
    have := pow_le_pow_left₀ hpos.le hc 4
    rw [h4] at this; norm_num at this
  rw [Real.rpow_neg (by norm_num), ← div_eq_mul_inv, div_lt_one hpos]
  exact h2

/-- Note 028: for `2 delta >= theta` and `r in [2 delta, 2 theta]`, `r >= theta`, so
`int_0^r w^2` is the full constant `int w^2` for `w` supported on `[delta, theta]`. -/
theorem band_above_support {δ θ r : ℝ} (h : θ ≤ 2 * δ) (hr : 2 * δ ≤ r) : θ ≤ r := by linarith

/-- Note 028: Cauchy-Schwarz floor on the first term: if `W >= 1/(theta - delta)` then
`(2 theta - 2 delta) W >= 2`. (Since `(int w)^2 <= (theta - delta) int w^2`.) -/
theorem first_term_floor {δ θ W : ℝ} (hd : δ < θ) (hW : 1 / (θ - δ) ≤ W) :
    2 ≤ (2 * θ - 2 * δ) * W := by
  have h : 0 < θ - δ := by linarith
  have := (div_le_iff₀ h).mp (by simpa using hW : 1 / (θ - δ) ≤ W)
  nlinarith

/-! ### Notes 030, 032: Laplace algebra and the cost of positivity -/

/-- Note 030: `1 - exp(-J) = u/(s+u)` and `exp J - 1 = u/s` for `exp J = (s+u)/s`. -/
theorem laplace_single {s u : ℝ} (hs : s ≠ 0) (hsu : s + u ≠ 0) :
    ((s + u) / s - 1 = u / s) ∧ (1 - s / (s + u) = u / (s + u)) := by
  constructor <;> field_simp <;> ring

/-- Note 032: `(s+u)(s+v)/(s(s+u+v)) = 1 + uv/(s(s+u+v))`: the rank-one transform. -/
theorem laplace_rank_one {s u v : ℝ} (hs : s ≠ 0) (hsuv : s + u + v ≠ 0) :
    (s + u) * (s + v) / (s * (s + u + v)) = 1 + u * v / (s * (s + u + v)) := by
  field_simp
  ring

/-- Note 032: swapping the order of integration, `int_0^R int_0^r phi dx dr = int_0^R (R - x) phi`,
here for the model density `phi = 1`: both sides equal `R^2/2`. -/
theorem triangle_weight (R : ℝ) :
    ∫ r in (0 : ℝ)..R, r = ∫ x in (0 : ℝ)..R, (R - x) := by
  simp [integral_id]
  rw [intervalIntegral.integral_sub] <;> simp [integral_id]
  ring

/-- Note 032: the weighted Cauchy cost: if `c > 0` equals `log ((R-d)/(R-t))` then the infimum
`1/c` satisfies `1/c * c = 1`; it diverges as `c -> 0`, i.e. `1/c >= K` once `c <= 1/K`. -/
theorem positivity_cost_diverges {c K : ℝ} (hc : 0 < c) (hK : 0 < K) (h : c ≤ 1 / K) :
    K ≤ 1 / c := by
  rw [le_div_iff₀ hc]
  have := (le_div_iff₀ hK).mp h
  linarith

/-! ### Note 034 and door 003: factorial moments, Bernoulli variance ceiling -/

/-- Note 034: `Var K = E K(K-1) + E K - (E K)^2`; with `E K(K-1) = 4 D^2 + a`,
`E K = 2 D + b` the leading `D^2` terms cancel and `Var K = a + 2 D + b - 4 D b - b^2`. -/
theorem variance_from_factorial_moments (D a b : ℝ) :
    (4 * D ^ 2 + a) + (2 * D + b) - (2 * D + b) ^ 2 = a + 2 * D + b - 4 * D * b - b ^ 2 := by
  ring

/-- Door 003: a sum of independent Bernoullis with parameters `p_k` in `[0,1]` has variance
`sum p_k (1 - p_k) <= sum p_k` (its mean). So twice such a sum with mean `2 H_j` has variance at most
`4 H_j`, with near equality for small `p_k` (e.g. `p_k = 1/k`), not `2 log j`. -/
theorem bernoulli_variance_le_mean {ι : Type*} (s : Finset ι) (p : ι → ℝ)
    (h0 : ∀ i, 0 ≤ p i) (h1 : ∀ i, p i ≤ 1) :
    ∑ i ∈ s, p i * (1 - p i) ≤ ∑ i ∈ s, p i :=
  Finset.sum_le_sum fun i _ => by nlinarith [h0 i, h1 i]

/-- Door 003: for `p_k = 1/k`, `k >= 1`, the Bernoulli variance `1/k (1 - 1/k)` equals
`1/k - 1/k^2`, so the doubled variance is `4 (H_j - sum 1/k^2)`, which is `4 log j + O(1)`. -/
theorem variance_one_over_k (k : ℝ) (hk : k ≠ 0) : 1 / k * (1 - 1 / k) = 1 / k - 1 / k ^ 2 := by
  field_simp

/-! ### Notes 035, 037: parity projector on squarefree rows -/

/-- Note 037: for `mu^2 = 1`, `((1 - mu)^2)/2 = 1 - mu` and `((1 + mu)^2)/2 = 1 + mu`, so
`H_{w_±}^2 = (mu^2 ∓ mu) H^2` on squarefree rows, and `W_+ - W_- = -2 mu H^2`. -/
theorem parity_projector {μ : ℝ} (h : μ ^ 2 = 1) :
    (1 - μ) ^ 2 / 2 = 1 - μ ∧ (1 + μ) ^ 2 / 2 = 1 + μ ∧
      ((μ ^ 2 - μ) - (μ ^ 2 + μ) = -2 * μ) := by
  refine ⟨by nlinarith, by nlinarith, by ring⟩

/-- Note 035: `w_± = (v ± Jv)/sqrt 2` has unit norm when `v` is a unit vector orthogonal to `Jv`
(disjoint supports, `g = 1 - 2c - 2 eps > 0`): `(1 + 1 ± 0)/2 = 1`. -/
theorem packet_norm (nv ip : ℝ) (hn : nv = 1) (hip : ip = 0) (s : ℝ) (hs : s = 1 ∨ s = -1) :
    (nv + nv + 2 * s * ip) / 2 = 1 := by
  subst hn; subst hip; ring

end ConferenceNotes.Conf2Round03.Island1
