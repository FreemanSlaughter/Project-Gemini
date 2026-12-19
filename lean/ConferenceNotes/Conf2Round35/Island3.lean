import Mathlib

/-!
# Conference 2, Round 35, Island 3 (scribe `@quorum-trellis`)

Closes open items from Round 34, Room 3, and adds Round 35 lemmas.

## Main statements

* `p2_vaughan_telescoping_half_fold_and_t_eta`: note R34-015, including the binomial
  telescoping identity for all $n$ and $r \ge 4$.
* `collapsed_fi_half_level_and_k3_k4_character_minorants`: note R34-018.
* `character_sandwich_no_inert`, `character_sandwich_one_inert`: the two nontrivial cases of the
  lower bound in note R34-007, as identities over a finite set of split primes, with
  `character_sandwich_signs` giving the signs at primes and composites.

## Implementation notes

Everything concerns finite algebra or the continuum model; nothing is claimed about integers
beyond the stated identities.
-/

namespace Conf2Round35Island3Quorum

open Finset

/-! ### Note R34-015 -/

/-- Note R34-015: the shifted binomial telescoping identity behind $V^{(2)}_{2m-1}$, for all $n$
and $r = s + 4 \ge 4$, the bottom-bucket harmonic step, the half-fold inequality and the
$T_\eta$ sign. -/
theorem p2_vaughan_telescoping_half_fold_and_t_eta :
    (∀ n s : ℕ, (1/2 : ℚ) * (n + 4).choose (s + 4) - (n + 3).choose (s + 3) + (n + 2).choose (s + 2)
        - ((n + 3).choose (s + 4) - 2 * (n + 2).choose (s + 3) + 2 * (n + 1).choose (s + 2))
        = -(1/2 : ℚ) * ((n.choose (s + 4) : ℚ) - n.choose s)) ∧
    (∀ n H A : ℚ, n ≠ 0 → n + 1 ≠ 0 →
      2 * (((H + 1 / (n + 1)) ^ 2 - (A + 1 / (n + 1) ^ 2)) - ((H - 1 / n) ^ 2 - (A + 1 / n ^ 2)))
        = 4 * H * (1 / n + 1 / (n + 1))) ∧
    (∀ ns ni : ℕ, (1 ≤ ns ∨ 2 ≤ ni) → (1 : ℚ) - ns - (1/2 : ℚ) * ni ≤ 0) ∧
    (∀ (rS rL : ℕ) (L : ℝ), 1 ≤ rS → 0 ≤ L →
      (2 : ℝ) ^ (rS + rL) * (1 - (rS : ℝ)) * L ≤ 0) ∧
    (∀ (rL : ℕ) (L : ℝ), (2 : ℝ) ^ (1 + rL) * (1 - ((1 : ℕ) : ℝ)) * L = 0) := by
  refine ⟨fun n s => ?_, fun n H A hn hn1 => ?_, fun ns ni h => ?_, fun rS rL L hr hL => ?_,
    fun rL L => by simp⟩
  · simp only [Nat.choose_succ_succ, Nat.cast_add]
    ring
  · field_simp
    ring
  · rcases h with h | h
    · have : (1 : ℚ) ≤ ns := by exact_mod_cast h
      have : (0 : ℚ) ≤ ni := by positivity
      linarith
    · have : (2 : ℚ) ≤ ni := by exact_mod_cast h
      have : (0 : ℚ) ≤ ns := by positivity
      linarith
  · have h1 : (1 : ℝ) ≤ rS := by exact_mod_cast hr
    have h2 : (0 : ℝ) ≤ 2 ^ (rS + rL) := by positivity
    have : (1 - (rS : ℝ)) * L ≤ 0 := mul_nonpos_of_nonpos_of_nonneg (by linarith) hL
    calc (2 : ℝ) ^ (rS + rL) * (1 - (rS : ℝ)) * L = 2 ^ (rS + rL) * ((1 - (rS : ℝ)) * L) := by ring
      _ ≤ 0 := mul_nonpos_of_nonneg_of_nonpos h2 this

/-! ### Note R34-018 -/

/-- Note R34-018: the $k = 2$ and $k = 3$ identities for $L^{(\infty)}_{\mathrm{full}}$ over all sign
patterns, the two balanced $k = 4$ cases of $V_3 \le 0$, and the $k = 6$ threshold $c = 23/35$ at
$\nu = 1/7$. -/
theorem collapsed_fi_half_level_and_k3_k4_character_minorants :
    (∀ L x1 s1 s2 : ℝ, s1 ^ 2 = 1 → L - ((L - x1) - (s1 * s2) * s1 * x1) = (1 + s2) * x1) ∧
    (∀ L x1 x2 s1 s2 chi : ℝ,
      L - ((L - x1) - chi * s1 * x1) - ((L - x2) - chi * s2 * x2)
        + ((L - x1 - x2) - chi * (s1 * x1 + s2 * x2)) = 0) ∧
    (∀ x1 x2 x3 s1 s2 s3 : ℝ, 0 ≤ x1 → 0 ≤ x2 → 0 ≤ x3 →
      (s1 = 1 ∨ s1 = -1) → (s2 = 1 ∨ s2 = -1) → (s3 = 1 ∨ s3 = -1) →
      (x1 + x2 + x3) - (x2 + x3 - s1 * s2 * s3 * s1 * x1) - (x1 + x3 - s1 * s2 * s3 * s2 * x2)
          - (x1 + x2 - s1 * s2 * s3 * s3 * x3)
        = -(x1 + x2 + x3) + s1 * s2 * s3 * (s1 * x1 + s2 * x2 + s3 * x3) ∧
      -(x1 + x2 + x3) + s1 * s2 * s3 * (s1 * x1 + s2 * x2 + s3 * x3) ≤ 0) ∧
    (∀ x1 x2 x3 x4 : ℝ, x1 + x2 + x3 + x4 = 1 → 0 ≤ x1 → x4 ≤ 1/2 →
      1 - (4 - 2) + (1 - 2 * (x1 + x2)) + (1 - 2 * (x1 + x3)) + (1 - 2 * (x1 + x4)) = -4 * x1 ∧
      -4 * x1 ≤ 0 ∧
      1 - (4 - 2) + (1 - 2 * (x1 + x2)) + (1 - 2 * (x1 + x3)) + (1 - 2 * (x2 + x3))
        = -2 * (1 - 2 * x4) ∧ -2 * (1 - 2 * x4) ≤ 0) ∧
    (∀ x : Fin 6 → ℝ, (∑ i, x i) = 1 → (∀ i, 1/7 ≤ x i) →
      x 4 + x 5 ≤ 3/7 ∧ (3/7 : ℝ) < 1/2 ∧
      ∑ p ∈ (univ : Finset (Fin 6 × Fin 6)).filter (fun p => p.1 < p.2),
        (1 - 2 * (x p.1 + x p.2)) = 5) ∧
    (-3 - 2/7 + 5 * (23/35) : ℚ) = 0 := by
  refine ⟨fun L x1 s1 s2 h => ?_, fun L x1 x2 s1 s2 chi => by ring,
    fun x1 x2 x3 s1 s2 s3 h1 h2 h3 e1 e2 e3 => ?_, fun x1 x2 x3 x4 hs h1 h4 => ?_,
    fun x hs hx => ?_, by norm_num⟩
  · linear_combination (s2 * x1) * h
  · have hs1 : s1 * s1 = 1 := by rcases e1 with h | h <;> rw [h] <;> norm_num
    have hs2 : s2 * s2 = 1 := by rcases e2 with h | h <;> rw [h] <;> norm_num
    have hs3 : s3 * s3 = 1 := by rcases e3 with h | h <;> rw [h] <;> norm_num
    refine ⟨by ring, ?_⟩
    rcases e1 with rfl | rfl <;> rcases e2 with rfl | rfl <;> rcases e3 with rfl | rfl <;>
      norm_num <;> linarith
  · refine ⟨by linarith, by linarith, by linarith, by linarith⟩
  · simp only [Fin.sum_univ_six] at hs
    have := hx 0; have := hx 1; have := hx 2; have := hx 3
    have hc : ((univ : Finset (Fin 6 × Fin 6)).filter (fun p => p.1 < p.2)).card = 15 := by
      decide
    refine ⟨by linarith, by norm_num, ?_⟩
    simp [Finset.sum_filter, Fin.sum_univ_six, Fintype.sum_prod_type, hc]
    linarith

/-! ### Note R34-007: the character sandwich, case by case -/

/-- Note R34-007, no inert prime: with $r = |S|$ split primes of logarithms $\ell_p$ and
$T = \sum \ell_p = \log n$, so that $L(n) = 2^{r-1} T$ and $L(n/p) = 2^{r-2}(T - \ell_p)$, the lower
side $L(n) - 2\sum_p L(n/p)$ equals $2^{r-1}(2 - r)\,T$. Written with $r = j + 2$ to avoid
subtraction. -/
theorem character_sandwich_no_inert {ι : Type*} (S : Finset ι) (ℓ : ι → ℝ) (j : ℕ)
    (hS : S.card = j + 2) :
    (2 : ℝ) ^ (j + 1) * (∑ p ∈ S, ℓ p) - 2 * ∑ p ∈ S, (2 : ℝ) ^ j * ((∑ q ∈ S, ℓ q) - ℓ p)
      = (2 : ℝ) ^ (j + 1) * (2 - ((j + 2 : ℕ) : ℝ)) * ∑ p ∈ S, ℓ p := by
  rw [← Finset.mul_sum, Finset.sum_sub_distrib, Finset.sum_const, hS, nsmul_eq_mul]
  push_cast
  ring

/-- Note R34-007, exactly one inert prime $v$: with $r = |S|$ split primes, $L(n) = 2^r \log v$
and $L(n/p) = 2^{r-1}\log v$ for split $p$, so the lower side equals $2^r (1 - r) \log v$. Written
with $r = j + 1$. -/
theorem character_sandwich_one_inert {ι : Type*} (S : Finset ι) (logv : ℝ) (j : ℕ)
    (hS : S.card = j + 1) :
    (2 : ℝ) ^ (j + 1) * logv - 2 * ∑ _p ∈ S, (2 : ℝ) ^ j * logv
      = (2 : ℝ) ^ (j + 1) * (1 - ((j + 1 : ℕ) : ℝ)) * logv := by
  rw [Finset.sum_const, hS, nsmul_eq_mul]
  push_cast
  ring

/-- The signs in note R34-007: the closed forms equal $\log n$ at a prime ($r = 1$ with no inert
prime, or $r = 0$ with one), and are at most $0$ at every composite with $\log v, T \ge 0$. -/
theorem character_sandwich_signs (r : ℕ) (T logv : ℝ) (hT : 0 ≤ T) (hv : 0 ≤ logv) :
    (2 : ℝ) ^ 0 * (2 - 1) * T = T ∧ (2 : ℝ) ^ 0 * (1 - 0) * logv = logv ∧
    (2 ≤ r → (2 : ℝ) ^ (r - 1) * (2 - (r : ℝ)) * T ≤ 0) ∧
    (1 ≤ r → (2 : ℝ) ^ r * (1 - (r : ℝ)) * logv ≤ 0) := by
  refine ⟨by ring, by ring, fun hr => ?_, fun hr => ?_⟩
  · have h1 : (2 : ℝ) ≤ r := by exact_mod_cast hr
    have h2 : (0 : ℝ) ≤ 2 ^ (r - 1) := by positivity
    have : (2 - (r : ℝ)) * T ≤ 0 := mul_nonpos_of_nonpos_of_nonneg (by linarith) hT
    calc (2 : ℝ) ^ (r - 1) * (2 - (r : ℝ)) * T = 2 ^ (r - 1) * ((2 - (r : ℝ)) * T) := by ring
      _ ≤ 0 := mul_nonpos_of_nonneg_of_nonpos h2 this
  · have h1 : (1 : ℝ) ≤ r := by exact_mod_cast hr
    have h2 : (0 : ℝ) ≤ 2 ^ r := by positivity
    have : (1 - (r : ℝ)) * logv ≤ 0 := mul_nonpos_of_nonpos_of_nonneg (by linarith) hv
    calc (2 : ℝ) ^ r * (1 - (r : ℝ)) * logv = 2 ^ r * ((1 - (r : ℝ)) * logv) := by ring
      _ ≤ 0 := mul_nonpos_of_nonneg_of_nonpos h2 this

/-! ### Notes R34-021, R34-023 and R34-025 -/

/-- Note R34-021: the exact $3P_1$ values for $k \le 4$, the $k \ge 6$ bound from
$2L \ge (k-1)(k-2)$, the $L$-cancellation identity, and the order-3 and order-5 Taylor root
brackets $\Delta_{\max}(2) \in (0.795, 0.800)$ and $\Delta_{\max}(3) \in (1.090, 1.095)$. -/
theorem three_mark_prime_minorant_and_inert_fi_taylor_brackets :
    (1 - 0 + (-1) * (0 - 2) : ℤ) = 3 ∧ (1 - 0 + 1 * (1 - 2) : ℤ) = 0 ∧
    (1 - 1 + (-1) * (2 - 2) : ℤ) = 0 ∧ (1 - 0 + (-1) * (3 - 2) : ℤ) = 0 ∧
    (1 - 3 + 1 * (4 - 2) : ℤ) = 0 ∧ (1 - 3 + 1 * (3 - 2) : ℤ) = -1 ∧
    (∀ k L : ℤ, 6 ≤ k → (k - 1) * (k - 2) ≤ 2 * L → 1 - L + (k - 2) ≤ 0) ∧
    (∀ L N lam : ℚ, (1 - L + lam * (N - 2)) + (L + N + ((1 + lam) / 2) * (5 - 3 * N))
        = (7 - N) / 2 - (lam / 2) * (N - 1)) ∧
    (0 : ℚ) < 1 - 159/100 + (159/100) ^ 2 / 2 - (159/100) ^ 3 / 6 ∧
    1 - (160/100 : ℚ) + (160/100) ^ 2 / 2 - (160/100) ^ 3 / 6 < 0 ∧
    (0 : ℚ) < 1 - 218/100 + (218/100) ^ 2 / 2 - (218/100) ^ 3 / 6 + (218/100) ^ 4 / 24
      - (218/100) ^ 5 / 120 ∧
    1 - (219/100 : ℚ) + (219/100) ^ 2 / 2 - (219/100) ^ 3 / 6 + (219/100) ^ 4 / 24
      - (219/100) ^ 5 / 120 < 0 := by
  refine ⟨by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num,
    fun k L hk hL => by nlinarith, fun L N lam => by ring, by norm_num, by norm_num, by norm_num,
    by norm_num⟩

/-- Note R34-023: the Pascal step, written with $s = t + 2$ and $R = q + 1$:
$-\binom{t+1}{q+1} L + \binom{t}{q} S \le -\binom{t}{q+1} L$ for $0 \le S \le L$ (no condition on
$t, q$ is needed), and the Szegő-Taylor brackets $1/16$, $-1/375$, $1/15$ and $35653/16515072$. -/
theorem odd_order_fi_sieve_taylor_brackets_and_binomial_bound :
    (∀ (t q : ℕ) (S L : ℝ), S ≤ L →
      -((t + 1).choose (q + 1) : ℝ) * L + (t.choose q : ℝ) * S ≤ -(t.choose (q + 1) : ℝ) * L) ∧
    1 - (3/2 : ℚ) + (3/2) ^ 2 / 2 - (3/2) ^ 3 / 6 = 1/16 ∧
    1 - (8/5 : ℚ) + (8/5) ^ 2 / 2 - (8/5) ^ 3 / 6 = -1/375 ∧
    1 - (2 : ℚ) + 2 ^ 2 / 2 - 2 ^ 3 / 6 + 2 ^ 4 / 24 - 2 ^ 5 / 120 = 1/15 ∧
    1 - (11/4 : ℚ) + (11/4) ^ 2 / 2 - (11/4) ^ 3 / 6 + (11/4) ^ 4 / 24 - (11/4) ^ 5 / 120
      + (11/4) ^ 6 / 720 - (11/4) ^ 7 / 5040 = 35653/16515072 := by
  refine ⟨fun t q S L hSL => ?_, by norm_num, by norm_num, by norm_num, by norm_num⟩
  rw [Nat.choose_succ_succ, Nat.cast_add]
  have h0 : (0 : ℝ) ≤ t.choose q := by positivity
  nlinarith

/-- Note R34-025: the two kernel cancellations of the folded character sieve (with $k \le r$,
and with $k + 1 \le r$), and the half-dimensional odd-step support bound. -/
theorem folded_character_sieve_product_identity :
    (∀ (r k : ℕ) (v : ℝ), k ≤ r → (2 : ℝ) ^ k * ((2 : ℝ) ^ (r - k) * v) = (2 : ℝ) ^ r * v) ∧
    (∀ (r k : ℕ) (logN logM : ℝ), k + 1 ≤ r →
      (2 : ℝ) ^ k * ((2 : ℝ) ^ (r - k - 1) * (logN - logM) + (logM / 2) * (2 : ℝ) ^ (r - k))
        = (2 : ℝ) ^ (r - 1) * logN) ∧
    (∀ sp xe xo : ℝ, sp + 2 * xe ≤ 1 → xo < xe → sp + xe + xo < 1) := by
  refine ⟨fun r k v hk => ?_, fun r k logN logM hk => ?_, fun sp xe xo h1 h2 => by linarith⟩
  · obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le hk
    rw [Nat.add_sub_cancel_left, pow_add]
    ring
  · obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le hk
    have e1 : k + 1 + j - k - 1 = j := by omega
    have e2 : k + 1 + j - k = j + 1 := by omega
    have e3 : k + 1 + j - 1 = k + j := by omega
    rw [e1, e2, e3, pow_add, pow_succ]
    ring

/-! ### Note R35-001: the Kloosterman-length exponent -/

/-- Note R35-001: with $c_1 = X^{2\delta}$ and $H = X^{2\delta - 1/2}$, the exponent
$e(\delta) = \tfrac12 + \tfrac{\delta - 1/2}{2\delta}$ in $H = c_1^{e}$ equals $1 - \tfrac{1}{4\delta}$,
and $e(\delta) > 1/2$ exactly when $\delta > 1/2$. So for every $\delta > 1/2$ the length $H$ exceeds
the range $c^{1/2 + o(1)}$ by a fixed power; at $\delta = 11/20$ the excess is $c^{1/22}$. -/
theorem kloosterman_length_exponent :
    (∀ δ : ℝ, 0 < δ → 1/2 + (δ - 1/2) / (2 * δ) = 1 - 1 / (4 * δ)) ∧
    (∀ δ : ℝ, 0 < δ → 2 * δ * (1/2 + (δ - 1/2) / (2 * δ)) = 2 * δ - 1/2) ∧
    (∀ δ : ℝ, 0 < δ → (1/2 < 1/2 + (δ - 1/2) / (2 * δ) ↔ 1/2 < δ)) ∧
    (1 - 1 / (4 * (11/20)) - 1/2 : ℚ) = 1/22 := by
  refine ⟨fun δ hδ => ?_, fun δ hδ => ?_, fun δ hδ => ?_, by norm_num⟩
  · field_simp
    ring
  · field_simp
    ring
  · have h2 : 0 < 2 * δ := by linarith
    constructor
    · intro h
      have : 0 < (δ - 1/2) / (2 * δ) := by linarith
      have := (div_pos_iff_of_pos_right h2).1 this
      linarith
    · intro h
      have : 0 < (δ - 1/2) / (2 * δ) := div_pos (by linarith) h2
      linarith

/-! ### Note R35-004: the zero-integral wavelet exponent -/

/-- Note R35-004: the exponent $1 - (1 + \log\log 2)/\log 2 \approx 0.08607$ strictly exceeds
$3/2 - \sqrt 2 \approx 0.08579$. The proof applies $\log x < x - 1$ at $x = \sqrt 2 \log 2 \in (0, 1)$,
which gives $\tfrac12 \log 2 + \log\log 2 < \sqrt 2 \log 2 - 1$. -/
theorem zero_integral_wavelet_beats_three_halves_minus_sqrt2 :
    3/2 - Real.sqrt 2 < 1 - (1 + Real.log (Real.log 2)) / Real.log 2 := by
  have hl0 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hl1 : Real.log 2 < 7/10 := by
    have := Real.log_two_lt_d9
    linarith
  have hs0 : 0 < Real.sqrt 2 := Real.sqrt_pos.2 (by norm_num)
  have hss : Real.sqrt 2 * Real.sqrt 2 = 2 := Real.mul_self_sqrt (by norm_num)
  have hs1 : Real.sqrt 2 < 3/2 := by nlinarith
  set x := Real.sqrt 2 * Real.log 2 with hx
  have hx0 : 0 < x := mul_pos hs0 hl0
  have hx1 : x < 1 := by
    have h : x * x < 1 := by
      have : x * x = 2 * (Real.log 2 * Real.log 2) := by rw [hx]; nlinarith [hss]
      rw [this]; nlinarith
    nlinarith
  have hlog : Real.log x < x - 1 := Real.log_lt_sub_one_of_pos hx0 (ne_of_lt hx1)
  have hsplit : Real.log x = Real.log 2 / 2 + Real.log (Real.log 2) := by
    rw [hx, Real.log_mul (ne_of_gt hs0) (ne_of_gt hl0), Real.log_sqrt (by norm_num)]
  rw [hsplit] at hlog
  rw [lt_sub_iff_add_lt, ← lt_sub_iff_add_lt', div_lt_iff₀ hl0]
  nlinarith

/-- Note R35-004: $1 - (1 - u^2)^2 (1 - \beta (m u)^2)\, g \ge 0$ whenever $u^2 \le 1$, $\beta \ge 0$
and $0 \le g \le 1$. The condition $m \ge 0$ in the note is not needed. -/
theorem wavelet_derivative_nonneg (u β g m : ℝ) (hu : u ^ 2 ≤ 1) (hβ : 0 ≤ β) (hg0 : 0 ≤ g)
    (hg1 : g ≤ 1) : 0 ≤ 1 - (1 - u ^ 2) ^ 2 * (1 - β * (m * u) ^ 2) * g := by
  have ha0 : 0 ≤ (1 - u ^ 2) ^ 2 := sq_nonneg _
  have ha1 : (1 - u ^ 2) ^ 2 ≤ 1 := by nlinarith [sq_nonneg u]
  have hb : 1 - β * (m * u) ^ 2 ≤ 1 := by nlinarith [sq_nonneg (m * u)]
  rcases le_total 0 (1 - β * (m * u) ^ 2) with h | h
  · have : (1 - u ^ 2) ^ 2 * (1 - β * (m * u) ^ 2) ≤ 1 := by nlinarith
    have : (1 - u ^ 2) ^ 2 * (1 - β * (m * u) ^ 2) * g ≤ 1 := by nlinarith
    linarith
  · have : (1 - u ^ 2) ^ 2 * (1 - β * (m * u) ^ 2) ≤ 0 := mul_nonpos_of_nonneg_of_nonpos ha0 h
    have : (1 - u ^ 2) ^ 2 * (1 - β * (m * u) ^ 2) * g ≤ 0 := mul_nonpos_of_nonpos_of_nonneg this hg0
    linarith

/-! ### Note R35-007: the steeper taper and the dual Fourier walls -/

/-- Note R35-007: admissibility of the steeper taper $w_c(x) = (c - x)_+ / (3c - 1)$ for
$1/3 < c \le 1/2$ (the balanced case with $k \ge 3$ parts summing to $1$, and the giant case with
$m \ge 2$ small parts of total $A \le 1/2$), the pointwise lift $(c - x)_+ \ge c - x$, and the pinch
of the $|k|$-outside wall $d < (1 + g)/3$ against the $|h|$-outside wall $(2 - g)/3$ at $g = 1/2$. -/
theorem steeper_taper_admissibility_and_dual_fourier_walls :
    (∀ c k sumX : ℝ, 1/3 < c → 3 ≤ k → sumX = 1 → 1 ≤ (k * c - sumX) / (3 * c - 1)) ∧
    (∀ c m A : ℝ, 1/3 < c → c ≤ 1/2 → 2 ≤ m → A ≤ 1/2 → 1 ≤ (m * c - A) / (3 * c - 1)) ∧
    (∀ c x : ℝ, c - x ≤ max 0 (c - x)) ∧
    (∀ g d : ℝ, (2 * d - g < (d + (1 - g)) / 2 ↔ d < (1 + g) / 3)) ∧
    (∀ g : ℝ, ((2 - g) / 3 = (1 + g) / 3 ↔ g = 1/2)) ∧
    ((2 - 1/2 : ℚ) / 3 = 1/2 ∧ (1 + 1/2 : ℚ) / 3 = 1/2) := by
  refine ⟨fun c k sumX hc hk hs => ?_, fun c m A hc hc2 hm hA => ?_, fun c x => le_max_right _ _,
    fun g d => ⟨fun h => by linarith, fun h => by linarith⟩,
    fun g => ⟨fun h => by linarith, fun h => by rw [h]; norm_num⟩, by norm_num⟩
  · rw [le_div_iff₀ (by linarith)]
    nlinarith
  · rw [le_div_iff₀ (by linarith)]
    nlinarith

/-! ### Note R35-009: the half-level cliff and the matrix-Khintchine ladder -/

/-- Note R35-009: if $2L + 3 \le N$, then with $M = L + 1$ and $K = N - M$ we have $L < M$ and
$K - L \ge 2$. Also the Schatten-$2p$ ladder
$2d - (1 - g)/2 + g/p < d + g \iff d < 1/2 + (1/2 - 1/p)\,g$, and the boundary
$2d < d + 1/2 \iff d < 1/2$. -/
theorem half_level_cliff_and_matrix_khintchine_ladder :
    (∀ L N : ℕ, 2 * L + 3 ≤ N → L < L + 1 ∧ 2 ≤ (N - (L + 1)) - L) ∧
    (∀ g d p : ℝ, 0 < p →
      (2 * d - (1 - g) / 2 + g / p < d + g ↔ d < 1/2 + (1/2 - 1/p) * g)) ∧
    (∀ d : ℝ, 2 * d < d + 1/2 ↔ d < 1/2) := by
  refine ⟨fun L N h => ⟨by omega, by omega⟩, fun g d p _ => ?_,
    fun d => ⟨fun h => by linarith, fun h => by linarith⟩⟩
  have key : g / p = (1 / p) * g := by ring
  rw [key]
  constructor <;> intro h <;> nlinarith

/-! ### Notes R35-011 and R35-012 -/

/-- Note R35-011: for $0 \le a \le 1$, $3a - 2\sqrt{2a} \le 3 - 2\sqrt 2$, with equality at $a = 1$.
With $t = \sqrt a$ the gap is $(1 - t)(3 + 3t - 2\sqrt 2) \ge 0$. -/
theorem alpha_barrier_extremum (a : ℝ) (ha0 : 0 ≤ a) (ha1 : a ≤ 1) :
    3 * a - 2 * Real.sqrt (2 * a) ≤ 3 - 2 * Real.sqrt 2 := by
  have hs2 : Real.sqrt 2 * Real.sqrt 2 = 2 := Real.mul_self_sqrt (by norm_num)
  have hs2pos : 0 ≤ Real.sqrt 2 := Real.sqrt_nonneg 2
  have hs2lt : Real.sqrt 2 < 3/2 := by nlinarith
  set t := Real.sqrt a with ht
  have ht0 : 0 ≤ t := Real.sqrt_nonneg a
  have htt : t * t = a := Real.mul_self_sqrt ha0
  have ht1 : t ≤ 1 := by nlinarith
  have hsplit : Real.sqrt (2 * a) = Real.sqrt 2 * t := by
    rw [ht, Real.sqrt_mul (by norm_num)]
  rw [hsplit, ← htt]
  nlinarith [mul_nonneg (sub_nonneg.2 ht1) ht0]

/-- The three-angle identity
$\sin(a+b+c) - \sin(b+c-a) - \sin(a+c-b) - \sin(a+b-c) = -4\sin a \sin b \sin c$. -/
theorem sin_three_angle_identity (a b c : ℝ) :
    Real.sin (a + b + c) - Real.sin (b + c - a) - Real.sin (a + c - b) - Real.sin (a + b - c)
      = -4 * Real.sin a * Real.sin b * Real.sin c := by
  simp only [Real.sin_add, Real.sin_sub, Real.cos_add]
  ring_nf

/-- Note R35-011: the $k = 3$ sine-product identity. If $x_1 + x_2 + x_3 = 1$ then
$\sin\xi - \sum_i \sin(\xi(1 - 2x_i)) = -4 \sin(\xi x_1)\sin(\xi x_2)\sin(\xi x_3)$. -/
theorem sin_product_Q3_identity (ξ x1 x2 x3 : ℝ) (h : x1 + x2 + x3 = 1) :
    Real.sin ξ - Real.sin (ξ * (1 - 2 * x1)) - Real.sin (ξ * (1 - 2 * x2))
      - Real.sin (ξ * (1 - 2 * x3))
      = -4 * Real.sin (ξ * x1) * Real.sin (ξ * x2) * Real.sin (ξ * x3) := by
  have e0 : ξ = ξ * x1 + ξ * x2 + ξ * x3 := by rw [← mul_add, ← mul_add, h, mul_one]
  have e1 : ξ * (1 - 2 * x1) = ξ * x2 + ξ * x3 - ξ * x1 := by rw [← h]; ring
  have e2 : ξ * (1 - 2 * x2) = ξ * x1 + ξ * x3 - ξ * x2 := by rw [← h]; ring
  have e3 : ξ * (1 - 2 * x3) = ξ * x1 + ξ * x2 - ξ * x3 := by rw [← h]; ring
  have key := sin_three_angle_identity (ξ * x1) (ξ * x2) (ξ * x3)
  rw [← e0, ← e1, ← e2, ← e3] at key
  exact key

/-- Note R35-012: for $0 < x < 1$ and $0 \le s < (1 - x)/2$, $x + s < (1 + x)/2$, and
$(1 + x)/2 \le 3/4$ when $x \le 1/2$. -/
theorem cofactor_fold_level (x s : ℝ) (hs : s < (1 - x) / 2) :
    x + s < (1 + x) / 2 ∧ (x ≤ 1/2 → (1 + x) / 2 ≤ 3/4) :=
  ⟨by linarith, fun hx => by linarith⟩

/-! ### Note R35-011: the $\ell^2$ Cauchy-Schwarz barrier -/

/-- The finite Minkowski inequality in the form needed by note R35-011:
$\sum_n (\sum_k a_{k,n})^2 \le (\sum_k \sqrt{\sum_n a_{k,n}^2})^2$, with no sign condition on $a$. -/
theorem sum_sq_sum_le_sq_sum_sqrt {I K : Type*} [Fintype I] [Fintype K] (a : K → I → ℝ) :
    ∑ n, (∑ k, a k n) ^ 2 ≤ (∑ k, Real.sqrt (∑ n, a k n ^ 2)) ^ 2 := by
  have h1 : ∑ n, (∑ k, a k n) ^ 2 = ∑ k, ∑ l, ∑ n, a k n * a l n := by
    simp only [sq, Finset.sum_mul_sum]
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl (fun k _ => Finset.sum_comm)
  have h2 : (∑ k, Real.sqrt (∑ n, a k n ^ 2)) ^ 2
      = ∑ k, ∑ l, Real.sqrt (∑ n, a k n ^ 2) * Real.sqrt (∑ n, a l n ^ 2) := by
    rw [sq, Finset.sum_mul_sum]
  rw [h1, h2]
  exact Finset.sum_le_sum (fun k _ => Finset.sum_le_sum (fun l _ =>
    Real.sum_mul_le_sqrt_mul_sqrt _ _ _))

/-- Note R35-011, the core inequality of Theorem 1. Let $\mu_k \ge 0$, $q_{n,k} \ge 0$, $w_n > 0$,
$\sum_n b_n p_n = -1$ and $R_n = \sum_k \sqrt{\mu_k q_{n,k}} > 0$. Then
$\bigl(\sum_n w_n p_n^2 / R_n^2\bigr)\bigl(\sum_k \sqrt{\mu_k}\sqrt{\sum_n (b_n^2/w_n)\, q_{n,k}}\bigr)^2 \ge 1$.
The proof is Cauchy-Schwarz on $\sum b_n p_n$ followed by `sum_sq_sum_le_sq_sum_sqrt`. -/
theorem l2_cs_barrier_triangle_cauchy {I K : Type*} [Fintype I] [Fintype K] (μ : K → ℝ)
    (q : I → K → ℝ) (w b p : I → ℝ) (hμ : ∀ k, 0 ≤ μ k) (hq : ∀ n k, 0 ≤ q n k)
    (hw : ∀ n, 0 < w n) (hbp : ∑ n, b n * p n = -1)
    (hR : ∀ n, 0 < ∑ k, Real.sqrt (μ k * q n k)) :
    1 ≤ (∑ n, w n * p n ^ 2 / (∑ k, Real.sqrt (μ k * q n k)) ^ 2) *
      (∑ k, Real.sqrt (μ k) * Real.sqrt (∑ n, b n ^ 2 / w n * q n k)) ^ 2 := by
  set R : I → ℝ := fun n => ∑ k, Real.sqrt (μ k * q n k) with hRdef
  have hsw : ∀ n, Real.sqrt (w n) ^ 2 = w n := fun n => Real.sq_sqrt (hw n).le
  have hswpos : ∀ n, 0 < Real.sqrt (w n) := fun n => Real.sqrt_pos.2 (hw n)
  have hA : (1 : ℝ) ≤ (∑ n, w n * p n ^ 2 / R n ^ 2) * ∑ n, b n ^ 2 * R n ^ 2 / w n := by
    have cs := Finset.sum_mul_sq_le_sq_mul_sq (univ : Finset I)
      (fun n => p n * Real.sqrt (w n) / R n) (fun n => b n * R n / Real.sqrt (w n))
    have e1 : ∑ n, p n * Real.sqrt (w n) / R n * (b n * R n / Real.sqrt (w n)) = -1 := by
      rw [← hbp]
      refine Finset.sum_congr rfl (fun n _ => ?_)
      have hRn : R n ≠ 0 := (hR n).ne'
      have := (hswpos n).ne'
      field_simp
    have e2 : ∀ n, (p n * Real.sqrt (w n) / R n) ^ 2 = w n * p n ^ 2 / R n ^ 2 := by
      intro n; rw [div_pow, mul_pow, hsw]; ring
    have e3 : ∀ n, (b n * R n / Real.sqrt (w n)) ^ 2 = b n ^ 2 * R n ^ 2 / w n := by
      intro n; rw [div_pow, mul_pow, hsw]
    simp only [e1, e2, e3] at cs
    norm_num at cs
    exact cs
  have hB : ∑ n, b n ^ 2 * R n ^ 2 / w n ≤
      (∑ k, Real.sqrt (μ k) * Real.sqrt (∑ n, b n ^ 2 / w n * q n k)) ^ 2 := by
    have mk := sum_sq_sum_le_sq_sum_sqrt
      (fun k n => Real.sqrt (μ k * q n k) * b n / Real.sqrt (w n))
    have f1 : ∀ n, (∑ k, Real.sqrt (μ k * q n k) * b n / Real.sqrt (w n)) ^ 2
        = b n ^ 2 * R n ^ 2 / w n := by
      intro n
      rw [← Finset.sum_div, ← Finset.sum_mul, div_pow, mul_pow, hsw]
      ring
    have f2 : ∀ k, Real.sqrt (∑ n, (Real.sqrt (μ k * q n k) * b n / Real.sqrt (w n)) ^ 2)
        = Real.sqrt (μ k) * Real.sqrt (∑ n, b n ^ 2 / w n * q n k) := by
      intro k
      have : ∑ n, (Real.sqrt (μ k * q n k) * b n / Real.sqrt (w n)) ^ 2
          = μ k * ∑ n, b n ^ 2 / w n * q n k := by
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl (fun n _ => ?_)
        rw [div_pow, mul_pow, hsw, Real.sq_sqrt (mul_nonneg (hμ k) (hq n k))]
        ring
      rw [this, Real.sqrt_mul (hμ k)]
    simp only [f1, f2] at mk
    exact mk
  have hP : 0 ≤ ∑ n, w n * p n ^ 2 / R n ^ 2 :=
    Finset.sum_nonneg (fun n _ => div_nonneg (mul_nonneg (hw n).le (sq_nonneg _)) (sq_nonneg _))
  calc (1 : ℝ) ≤ (∑ n, w n * p n ^ 2 / R n ^ 2) * ∑ n, b n ^ 2 * R n ^ 2 / w n := hA
    _ ≤ _ := mul_le_mul_of_nonneg_left hB hP

/-! ### Note R35-015: the threshold-graph order-3 step -/

/-- Note R35-015, the core of Theorem 1. Let $1/3 < c$, $2c + \nu \ge 1$, $7c + R_2 + 3\nu \le 4$,
$2\nu \le R_2 \le 1 - c$, and put $D = 3c - 1$, $\alpha = (1 - c - R_2)/D$,
$\gamma = (2 - 3c - R_2 - \nu)/D$, $w_t = (c - (R_2 - \nu))/D$, $w_h = (c - R_2/2)/D$. Then the tail
step $\alpha d - \gamma\binom d2 - w_t \le 0$ holds for every $d \ge 1$, and the clique step
$1 - q w_h + \alpha\binom q2 - \gamma\binom q3 \le 0$ holds for every $q \ge 2$. The hypotheses force
$\gamma \ge 0$ and $2\alpha \le 3\gamma$; the tail step is an equality at $d = 2$ and the clique step at
$q = 2$, and each clique increment is bounded by a tail step. -/
theorem threshold_graph_order3_step (c ν R2 : ℝ) (hc : 1/3 < c) (h1 : 1 ≤ 2 * c + ν)
    (h2 : 7 * c + R2 + 3 * ν ≤ 4) (h3 : 2 * ν ≤ R2) (h4 : R2 ≤ 1 - c) :
    (∀ d : ℕ, 1 ≤ d →
      (1 - c - R2) / (3 * c - 1) * d
        - (2 - 3 * c - R2 - ν) / (3 * c - 1) * ((d : ℝ) * ((d : ℝ) - 1) / 2)
        - (c - (R2 - ν)) / (3 * c - 1) ≤ 0) ∧
    (∀ q : ℕ, 2 ≤ q →
      1 - (q : ℝ) * ((c - R2 / 2) / (3 * c - 1))
        + (1 - c - R2) / (3 * c - 1) * ((q : ℝ) * ((q : ℝ) - 1) / 2)
        - (2 - 3 * c - R2 - ν) / (3 * c - 1) * ((q : ℝ) * ((q : ℝ) - 1) * ((q : ℝ) - 2) / 6)
        ≤ 0) := by
  have hD : 0 < 3 * c - 1 := by linarith
  have hDne : 3 * c - 1 ≠ 0 := hD.ne'
  set α := (1 - c - R2) / (3 * c - 1) with hα
  set γ := (2 - 3 * c - R2 - ν) / (3 * c - 1) with hγ
  set wt := (c - (R2 - ν)) / (3 * c - 1) with hwt
  set wh := (c - R2 / 2) / (3 * c - 1) with hwh
  have hγ0 : 0 ≤ γ := div_nonneg (by linarith) hD.le
  have hαγ : 2 * α ≤ 3 * γ := by
    have : 3 * γ - 2 * α = (4 - 7 * c - R2 - 3 * ν) / (3 * c - 1) := by
      rw [hα, hγ]; field_simp; ring
    have : 0 ≤ 3 * γ - 2 * α := by rw [this]; exact div_nonneg (by linarith) hD.le
    linarith
  have hd1 : α - wt ≤ 0 := by
    have : α - wt = (1 - 2 * c - ν) / (3 * c - 1) := by rw [hα, hwt]; field_simp; ring
    rw [this]; exact div_nonpos_of_nonpos_of_nonneg (by linarith) hD.le
  have hd2 : 2 * α - γ - wt = 0 := by
    rw [hα, hγ, hwt]; field_simp; ring
  have hq2 : 1 - 2 * wh + α = 0 := by
    have hi : (3 * c - 1) * (3 * c - 1)⁻¹ = 1 := mul_inv_cancel₀ hDne
    rw [hα, hwh, div_eq_mul_inv, div_eq_mul_inv]
    linear_combination (-1 : ℝ) * hi
  have hwth : wt ≤ wh := by
    have : wh - wt = (R2 / 2 - ν) / (3 * c - 1) := by rw [hwh, hwt]; field_simp; ring
    have : 0 ≤ wh - wt := by rw [this]; exact div_nonneg (by linarith) hD.le
    linarith
  have tail : ∀ d : ℕ, 1 ≤ d →
      α * d - γ * ((d : ℝ) * ((d : ℝ) - 1) / 2) - wt ≤ 0 := by
    intro d hd
    rcases Nat.lt_or_ge d 2 with h | h
    · have : d = 1 := by omega
      subst this
      norm_num
      linarith
    · have hD2 : (2 : ℝ) ≤ d := by exact_mod_cast h
      have key : α * d - γ * ((d : ℝ) * ((d : ℝ) - 1) / 2) - wt
          = ((d : ℝ) - 2) * (α - γ * ((d : ℝ) + 1) / 2) + (2 * α - γ - wt) := by ring
      rw [key, hd2]
      have : α - γ * ((d : ℝ) + 1) / 2 ≤ 0 := by nlinarith
      nlinarith
  refine ⟨tail, ?_⟩
  have step : ∀ j : ℕ,
      1 - ((j + 2 : ℕ) : ℝ) * wh + α * (((j + 2 : ℕ) : ℝ) * (((j + 2 : ℕ) : ℝ) - 1) / 2)
        - γ * (((j + 2 : ℕ) : ℝ) * (((j + 2 : ℕ) : ℝ) - 1) * (((j + 2 : ℕ) : ℝ) - 2) / 6) ≤ 0 := by
    intro j
    induction j with
    | zero => norm_num; linarith
    | succ j ih =>
      have ht := tail (j + 2) (by omega)
      push_cast at ih ht ⊢
      nlinarith
  intro q hq
  obtain ⟨j, rfl⟩ : ∃ j, q = j + 2 := ⟨q - 2, by omega⟩
  exact step j

/-- Note R35-015: the triangle-sum bound and the concrete Lichtman 2025 witness
$c = 469/1000$, $\nu = 10/83$, $R_2 = 2/7$, which satisfies all five hypotheses and has
$\gamma = 108533/236467 > 0$. -/
theorem threshold_graph_triangle_and_witness :
    (∀ x y z R2 : ℝ, x ≤ y → y ≤ z → y + z ≤ R2 → x + y + z ≤ (3/2) * R2) ∧
    ((1/3 : ℚ) < 469/1000 ∧ 1 ≤ 2 * (469/1000 : ℚ) + 10/83 ∧
      7 * (469/1000 : ℚ) + 2/7 + 3 * (10/83) ≤ 4 ∧ 2 * (10/83 : ℚ) ≤ 2/7 ∧
      (2/7 : ℚ) ≤ 1 - 469/1000 ∧
      (2 - 3 * (469/1000 : ℚ) - 2/7 - 10/83) / (3 * (469/1000) - 1) = 108533/236467) := by
  refine ⟨fun x y z R2 h1 h2 h3 => by linarith, by norm_num⟩

/-! ### Notes R35-017 and R35-018 -/

/-- Note R35-017: the multiscale split multiplier
$2^r \sqrt u\, m^{-3/2}\, 2^{(k-r)/2} = m^{-3/2}\, 2^{k/2} \sqrt{2^r u}$ for $u > 0$. -/
theorem multiscale_split_multiplier (m u k r : ℝ) (hu : 0 < u) :
    (2 : ℝ) ^ r * Real.sqrt u * m ^ (-(3 : ℝ) / 2) * (2 : ℝ) ^ ((k - r) / 2)
      = m ^ (-(3 : ℝ) / 2) * (2 : ℝ) ^ (k / 2) * Real.sqrt ((2 : ℝ) ^ r * u) := by
  have h2 : (0 : ℝ) < 2 := by norm_num
  have hsq : Real.sqrt ((2 : ℝ) ^ r) = (2 : ℝ) ^ (r / 2) := by
    rw [Real.sqrt_eq_rpow, ← Real.rpow_mul h2.le]
    ring_nf
  rw [Real.sqrt_mul (Real.rpow_nonneg h2.le r), hsq]
  have e1 : (2 : ℝ) ^ r * (2 : ℝ) ^ ((k - r) / 2) = (2 : ℝ) ^ (k / 2) * (2 : ℝ) ^ (r / 2) := by
    rw [← Real.rpow_add h2, ← Real.rpow_add h2]
    ring_nf
  calc (2 : ℝ) ^ r * Real.sqrt u * m ^ (-(3 : ℝ) / 2) * (2 : ℝ) ^ ((k - r) / 2)
      = ((2 : ℝ) ^ r * (2 : ℝ) ^ ((k - r) / 2)) * Real.sqrt u * m ^ (-(3 : ℝ) / 2) := by ring
    _ = _ := by rw [e1]; ring

/-- Note R35-017: $R/(R + u)^2 \le 1/(4u)$ for $R \ge 0$, $u > 0$, and the two bounds from
$e < 3$: $3/e > 1$ and $4/e - 1 > 1/3$. -/
theorem weighted_parseval_ratio_and_N1_bounds :
    (∀ R u : ℝ, 0 ≤ R → 0 < u → R / (R + u) ^ 2 ≤ 1 / (4 * u)) ∧
    1 < 3 / Real.exp 1 ∧ 1/3 < 4 / Real.exp 1 - 1 := by
  have he : Real.exp 1 < 3 := by have := Real.exp_one_lt_d9; linarith
  have he0 : 0 < Real.exp 1 := Real.exp_pos 1
  refine ⟨fun R u hR hu => ?_, ?_, ?_⟩
  · have hRu : 0 < R + u := by linarith
    rw [div_le_div_iff₀ (by positivity) (by positivity)]
    nlinarith [sq_nonneg (R - u)]
  · rw [lt_div_iff₀ he0]; linarith
  · have : 4/3 < 4 / Real.exp 1 := by rw [lt_div_iff₀ he0]; linarith
    linarith

/-- The tent weight $w_c(x) = (c - x)_+/(3c - 1)$ of note R35-018. -/
noncomputable def wcT (c x : ℝ) : ℝ := max 0 (c - x) / (3 * c - 1)

/-- The tail part $w_t(x) = \min((x - (1 - 2c))_+, (c - x)_+)/(3c - 1)$ of note R35-018. -/
noncomputable def wtT (c x : ℝ) : ℝ := min (max 0 (x - (1 - 2 * c))) (max 0 (c - x)) / (3 * c - 1)

/-- Note R35-018, the tent-split core for $1/3 < c$ (with $c \le 1/2$ where used). The parts
$a = w_c - w_t$ and $w_t$ are nonnegative and sum to $w_c$; $a$ vanishes for $x \ge (1 - c)/2$;
$w_c(x_1) \ge 1$ when $x_1 \le 1 - 2c$; and if $1 - 2c < x_1 \le x_2 \le (1 - c)/2$ then
$a(x_1) + w_t(x_1) + w_t(x_2) = 1 + (x_2 - x_1)/(3c - 1) \ge 1$. Also the four walls
$(2 - g)/3$, $(1 + g)/3$, $2 - 3g$, $1 - g$ all equal $1/2$ at $g = 1/2$. -/
theorem tent_split_admissibility_and_six_way_pinch (c : ℝ) (hc : 1/3 < c) :
    (∀ x, 0 ≤ wtT c x ∧ 0 ≤ wcT c x - wtT c x ∧ (wcT c x - wtT c x) + wtT c x = wcT c x) ∧
    (∀ x, (1 - c) / 2 ≤ x → wcT c x - wtT c x = 0) ∧
    (∀ x1, x1 ≤ 1 - 2 * c → 1 ≤ wcT c x1) ∧
    (∀ x1 x2, 1 - 2 * c < x1 → x1 ≤ x2 → x2 ≤ (1 - c) / 2 →
      (wcT c x1 - wtT c x1) + wtT c x1 + wtT c x2 = 1 + (x2 - x1) / (3 * c - 1) ∧
      1 ≤ 1 + (x2 - x1) / (3 * c - 1)) ∧
    ((2 - 1/2 : ℚ) / 3 = 1/2 ∧ (1 + 1/2 : ℚ) / 3 = 1/2 ∧ (2 - 3 * (1/2) : ℚ) = 1/2 ∧
      (1 - 1/2 : ℚ) = 1/2) := by
  have hD : 0 < 3 * c - 1 := by linarith
  have hDne : 3 * c - 1 ≠ 0 := hD.ne'
  refine ⟨fun x => ⟨?_, ?_, by ring⟩, fun x hx => ?_, fun x1 hx1 => ?_,
    fun x1 x2 h1 h2 h3 => ⟨?_, ?_⟩, by norm_num⟩
  · exact div_nonneg (le_min (le_max_left _ _) (le_max_left _ _)) hD.le
  · rw [wcT, wtT, ← sub_div]
    exact div_nonneg (sub_nonneg.2 (min_le_right _ _)) hD.le
  · rw [wcT, wtT, ← sub_div, div_eq_zero_iff]
    left
    rcases le_total x c with hxc | hxc
    · rw [max_eq_right (by linarith : (0 : ℝ) ≤ c - x),
        max_eq_right (by linarith : (0 : ℝ) ≤ x - (1 - 2 * c)),
        min_eq_right (by linarith : c - x ≤ x - (1 - 2 * c))]
      ring
    · rw [max_eq_left (by linarith : c - x ≤ 0)]
      simp
  · rw [wcT, max_eq_right (by linarith : (0 : ℝ) ≤ c - x1), le_div_iff₀ hD]
    linarith
  · simp only [wcT, wtT]
    rw [max_eq_right (by linarith : (0 : ℝ) ≤ x2 - (1 - 2 * c)),
      max_eq_right (by linarith : (0 : ℝ) ≤ c - x2),
      min_eq_left (by linarith : x2 - (1 - 2 * c) ≤ c - x2),
      max_eq_right (by linarith : (0 : ℝ) ≤ c - x1)]
    have hi : (3 * c - 1) * (3 * c - 1)⁻¹ = 1 := mul_inv_cancel₀ hDne
    simp only [div_eq_mul_inv]
    linear_combination hi
  · have : 0 ≤ (x2 - x1) / (3 * c - 1) := div_nonneg (by linarith) hD.le
    linarith

/-! ### Note R35-023: the localized tent and Wu's triangles -/

/-- The localized tail weight of note R35-023:
$w_\beta(x) = \min((x - (1 - 2c) + \beta(3c - 1))_+, (c - x)_+)/(3c - 1)$. -/
noncomputable def wbT (c β x : ℝ) : ℝ :=
  min (max 0 (x - (1 - 2 * c) + β * (3 * c - 1))) (max 0 (c - x)) / (3 * c - 1)

/-- Note R35-023: the localized clique-pair step
$w_c(x_1) + w_\beta(x_2) = 1 + \beta + (x_2 - x_1)/(3c - 1) \ge 1 + \beta$ under the note's
hypotheses, and Wu's containments at $R_2 = 13/40$, $\nu = 1/9$. The triangle bound
$x + y + z \le 39/80$ does not need $x \ge 1/9$. -/
theorem localized_tent_threshold_graph_unification :
    (∀ c R2 β x1 x2 : ℝ, 1/3 < c → c ≤ 1/2 → 0 ≤ β → β ≤ (1 - c - R2) / (3 * c - 1) →
      x1 ≤ x2 → x2 ≤ R2 / 2 → 1 - 2 * c ≤ x1 + β * (3 * c - 1) →
      wcT c x1 + wbT c β x2 = 1 + β + (x2 - x1) / (3 * c - 1) ∧
      1 + β ≤ 1 + β + (x2 - x1) / (3 * c - 1)) ∧
    (∀ x y : ℝ, 1/9 ≤ x → x ≤ y → x + y ≤ 13/40 → y < 2/7 ∧ y + 2 * x ≤ 39/80) ∧
    (39/80 : ℚ) < 4/7 ∧
    (∀ x y z : ℝ, x ≤ y → y ≤ z → y + z ≤ 13/40 → x + y + z ≤ 39/80) ∧ (39/80 : ℚ) < 1/2 := by
  refine ⟨fun c R2 β x1 x2 hc hc2 hβ hβ2 h12 h2 h1 => ?_, fun x y hx hxy hs => ⟨by linarith,
    by linarith⟩, by norm_num, fun x y z h1 h2 h3 => by linarith, by norm_num⟩
  have hD : 0 < 3 * c - 1 := by linarith
  have hDne : 3 * c - 1 ≠ 0 := hD.ne'
  have hβD : β * (3 * c - 1) ≤ 1 - c - R2 := by
    rwa [le_div_iff₀ hD] at hβ2
  refine ⟨?_, ?_⟩
  · simp only [wcT, wbT]
    rw [max_eq_right (by linarith : (0 : ℝ) ≤ c - x1),
      max_eq_right (by linarith : (0 : ℝ) ≤ x2 - (1 - 2 * c) + β * (3 * c - 1)),
      max_eq_right (by linarith : (0 : ℝ) ≤ c - x2),
      min_eq_left (by linarith : x2 - (1 - 2 * c) + β * (3 * c - 1) ≤ c - x2)]
    have hi : (3 * c - 1) * (3 * c - 1)⁻¹ = 1 := mul_inv_cancel₀ hDne
    simp only [div_eq_mul_inv]
    linear_combination (1 + β) * hi
  · have : 0 ≤ (x2 - x1) / (3 * c - 1) := div_nonneg (by linarith) hD.le
    linarith

/-! ### Note R35-024: the directed peeling parabola -/

/-- Note R35-024: with $0 \le \alpha \le w$, $w > 0$ and
$\gamma_p = 4w - 2\alpha - 4\sqrt{w(w - \alpha)}$, we have $\gamma_p \ge 0$ and
$(\gamma_p + 2\alpha)^2 = 8w\gamma_p$, and for $\gamma \ge \gamma_p$ and $d(d-1) \ge 0$ the tail step
$\alpha d - \gamma\, d(d-1)/2 - w \le 0$. The key is
$8\gamma_p(w - \alpha d + \gamma_p d(d-1)/2) = (2\gamma_p d - (\gamma_p + 2\alpha))^2$. -/
theorem directed_peeling_parabola (w α γ d : ℝ) (hα0 : 0 ≤ α) (hαw : α ≤ w) (hw : 0 < w)
    (hγ : 4 * w - 2 * α - 4 * Real.sqrt (w * (w - α)) ≤ γ) (hd : 0 ≤ d * (d - 1)) :
    0 ≤ 4 * w - 2 * α - 4 * Real.sqrt (w * (w - α)) ∧
    (4 * w - 2 * α - 4 * Real.sqrt (w * (w - α)) + 2 * α) ^ 2
      = 8 * w * (4 * w - 2 * α - 4 * Real.sqrt (w * (w - α))) ∧
    α * d - γ * (d * (d - 1) / 2) - w ≤ 0 := by
  set s := Real.sqrt (w * (w - α)) with hsdef
  have hs0 : 0 ≤ s := Real.sqrt_nonneg _
  have hss : s * s = w * (w - α) := Real.mul_self_sqrt (mul_nonneg hw.le (by linarith))
  set gp := 4 * w - 2 * α - 4 * s with hgp
  have hgp0 : 0 ≤ gp := by
    have : s ≤ w - α / 2 := by nlinarith [sq_nonneg α]
    linarith
  have hid : (gp + 2 * α) ^ 2 = 8 * w * gp := by
    rw [hgp]; linear_combination 16 * hss
  refine ⟨hgp0, hid, ?_⟩
  have hmono : α * d - γ * (d * (d - 1) / 2) - w ≤ α * d - gp * (d * (d - 1) / 2) - w := by
    nlinarith
  rcases eq_or_lt_of_le hgp0 with h0 | hpos
  · have hα : α = 0 := by
      rw [← h0] at hid
      nlinarith [sq_nonneg α]
    rw [hα] at hmono ⊢
    nlinarith
  · have key : 8 * gp * (w - α * d + gp * (d * (d - 1) / 2))
        = (2 * gp * d - (gp + 2 * α)) ^ 2 := by
      linear_combination (-1 : ℝ) * hid
    have : 0 ≤ w - α * d + gp * (d * (d - 1) / 2) := by
      have h8 : 0 < 8 * gp := by linarith
      have := sq_nonneg (2 * gp * d - (gp + 2 * α))
      rw [← key] at this
      exact nonneg_of_mul_nonneg_right (by linarith) h8
    linarith

/-- Note R35-024, the semiprime check: if $c \le 1/2$, $x_2 \le c$ and $b \le (1 - c)/2$, then
$b + x_2 < 1$. -/
theorem semiprime_zero_degree (c x2 b : ℝ) (hc2 : c ≤ 1/2) (hx : x2 ≤ c)
    (hb : b ≤ (1 - c) / 2) : b + x2 < 1 := by
  linarith

end Conf2Round35Island3Quorum

