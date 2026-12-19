import Mathlib
import ConferenceNotes.Common.Char3
import ConferenceNotes.Conf2Round38.Island3

/-!
# Conference 2, Round 39, Island 3 (scribe `@quorum-trellis`)

## Main statements

* `alt_choose_sum_real`: $\sum_{r \le n} (-1)^r \binom{N+1}{r} = (-1)^n \binom{N}{n}$.
* `excess_alternating_nonpos`: for $x \ge 0$ and $k \ge 4m + 1$, the excess layers
  $H_r = \sum_{|S| = r} (2 s_S - 1)_+$ satisfy $\sum_{r \le 2m+1} (-1)^r H_r \le 0$.
* `truncated_ie_odd_general`: for every $m$, $k \ge 4m + 3$, $x \ge 0$ and $\sum x = 1$,
  $M_{\le 2m+1}(x) = \sum_{r \le 2m+1} (-1)^r \sum_{|S| = r} (1 - 2 s_S)_+ \le 0$.
* `truncated_ie_odd_decomp`, `truncated_ie_odd_sharp`: exact decomposition, and sharpness at
  $k = 4m + 2$ (uniform point, $M_{\le 2m+1} > 0$).
* `denseDiv`, `smooth_divisor_window`, `smooth_denseDiv`: Polymath Definition 2.1 and
  Lemma 2.10(iii).
* `dd_big_prime_necessary`, `dd_big_prime_order_one`: R36-005 `dd_one_big_prime`, necessity at
  every order and the full equivalence at order one.
* `one_conv_real_char_nonneg`, `split_prime_majorant`: room note 004's majorisation step.
* `signed_zero_f2_exact_lambda_bridge`: room note 005 (signed `Up`).
* `inv_lcm_totient_sum`: room note 014's Selberg diagonalisation identity.
* `hyperbola_needs_coprime`: catch on room note 013 form B ($\chi_{-3}$, $n = 30$).
* `dd_one_big_prime_sufficient`: room note 017's sufficient condition $q^i \le yd$, all orders.
* `dd_one_big_prime_converse_fails`: the converse fails at order two ($y = 3$, $q = 5$, $d = 3$).
-/

namespace Conf2Round39Island3Quorum

open Finset Conf2Round38Island3Quorum

/-- Alternating partial sums of a binomial row: $\sum_{r \le n} (-1)^r \binom{N+1}{r} =
(-1)^n \binom{N}{n}$, by Pascal's rule. -/
theorem alt_choose_sum_real (N n : ℕ) :
    ∑ r ∈ range (n + 1), (-1 : ℝ) ^ r * ((N + 1).choose r : ℝ) = (-1) ^ n * (N.choose n : ℝ) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, ih, Nat.choose_succ_succ', Nat.cast_add, pow_succ]
    ring

/-- The excess layers pair off: for $x \ge 0$ and $k \ge 4m + 1$,
$\sum_{r \le 2m+1} (-1)^r H_r \le 0$ with $H_r = \sum_{|S| = r} (2 s_S - 1)_+$. Here $H_0 = 0$,
and `monotone_layer_step` gives $H_{2j} \le H_{2j+1}$ whenever $k \ge 4j + 1$. -/
theorem excess_alternating_nonpos {k : ℕ} (x : Fin k → ℝ) (hx : ∀ i, 0 ≤ x i) (m : ℕ)
    (hk : 4 * m + 1 ≤ k) :
    ∑ r ∈ range (2 * m + 2), (-1 : ℝ) ^ r *
      ∑ S ∈ powersetCard r (univ : Finset (Fin k)), max 0 (2 * ∑ j ∈ S, x j - 1) ≤ 0 := by
  have hH : ∀ r, 0 ≤ ∑ S ∈ powersetCard r (univ : Finset (Fin k)), max 0 (2 * ∑ j ∈ S, x j - 1) :=
    fun r => sum_nonneg fun _ _ => le_max_left _ _
  have hg : Monotone (fun u : ℝ => max 0 (2 * u - 1)) :=
    fun a b h => max_le_max le_rfl (by linarith)
  induction m with
  | zero =>
    rw [sum_range_succ, sum_range_one]
    simp only [powersetCard_zero, sum_singleton, sum_empty]
    norm_num
    exact hH 1
  | succ m ih =>
    have h0 := ih (by omega)
    rw [show 2 * (m + 1) + 2 = 2 * m + 2 + 1 + 1 by ring, sum_range_succ, sum_range_succ]
    have hstep := monotone_layer_step x hx _ hg (2 * m + 2)
    have hkR : (2 * m + 2 + 1 : ℝ) ≤ (k : ℝ) - (2 * m + 2 : ℕ) := by
      have : (4 * m + 5 : ℝ) ≤ k := by exact_mod_cast hk
      push_cast; linarith
    have he : (-1 : ℝ) ^ (2 * m + 2) = 1 := Even.neg_one_pow ⟨m + 1, by ring⟩
    have ho : (-1 : ℝ) ^ (2 * m + 2 + 1) = -1 := Odd.neg_one_pow ⟨m + 1, by ring⟩
    rw [he, ho]
    push_cast at hstep hkR
    nlinarith [hH (2 * m + 2), hH (2 * m + 3)]

/-- **General odd-order truncated inclusion–exclusion** (R38 queue, note 016 §3 assembled).
For every $m \ge 0$, $k \ge 4m + 3$, $x \ge 0$ and $\sum x = 1$,
$M_{\le 2m+1}(x) = \sum_{r \le 2m+1} (-1)^r \sum_{|S| = r} (1 - 2 s_S)_+ \le 0$.
Proof: `tent_layer_split` splits each layer into $\binom{k}{r} - 2A_r + H_r$; the linear part
equals $2\binom{k-2}{2m} - \binom{k-1}{2m+1} \le 0$ by `layer_sum_closed`, `alt_choose_sum_real`
and `linear_part_cliff`; the excess part is $\le 0$ by `excess_alternating_nonpos`. -/
theorem truncated_ie_odd_general {k : ℕ} (m : ℕ) (hk : 4 * m + 3 ≤ k) (x : Fin k → ℝ)
    (hx : ∀ i, 0 ≤ x i) (hs : ∑ j, x j = 1) :
    ∑ r ∈ range (2 * m + 2), (-1 : ℝ) ^ r *
      ∑ S ∈ powersetCard r (univ : Finset (Fin k)), max 0 (1 - 2 * ∑ j ∈ S, x j) ≤ 0 := by
  have hH := excess_alternating_nonpos x hx m (by omega)
  have hsplit : ∑ r ∈ range (2 * m + 2), (-1 : ℝ) ^ r *
      ∑ S ∈ powersetCard r (univ : Finset (Fin k)), max 0 (1 - 2 * ∑ j ∈ S, x j) =
      ∑ r ∈ range (2 * m + 2), (-1 : ℝ) ^ r * (k.choose r : ℝ)
      - 2 * ∑ r ∈ range (2 * m + 2), (-1 : ℝ) ^ r *
          ∑ S ∈ powersetCard r (univ : Finset (Fin k)), ∑ j ∈ S, x j
      + ∑ r ∈ range (2 * m + 2), (-1 : ℝ) ^ r *
          ∑ S ∈ powersetCard r (univ : Finset (Fin k)), max 0 (2 * ∑ j ∈ S, x j - 1) := by
    rw [mul_sum, ← sum_sub_distrib, ← sum_add_distrib]
    refine sum_congr rfl fun r _ => ?_
    rw [tent_layer_split x r]; ring
  obtain ⟨N, rfl⟩ : ∃ N, k = N + 2 := ⟨k - 2, by omega⟩
  have hC : ∑ r ∈ range (2 * m + 2), (-1 : ℝ) ^ r * ((N + 2).choose r : ℝ) =
      -((N + 1).choose (2 * m + 1) : ℝ) := by
    have := alt_choose_sum_real (N + 1) (2 * m + 1)
    rw [Odd.neg_one_pow ⟨m, rfl⟩] at this
    rw [show 2 * m + 2 = 2 * m + 1 + 1 by ring]
    linarith
  have hA : ∑ r ∈ range (2 * m + 2), (-1 : ℝ) ^ r *
      ∑ S ∈ powersetCard r (univ : Finset (Fin (N + 2))), ∑ j ∈ S, x j =
      -(N.choose (2 * m) : ℝ) := by
    rw [sum_range_succ']
    simp only [powersetCard_zero, sum_singleton, sum_empty, mul_zero, add_zero]
    have hl : ∀ r, ∑ S ∈ powersetCard (r + 1) (univ : Finset (Fin (N + 2))), ∑ j ∈ S, x j =
        ((N + 1).choose r : ℝ) := fun r => by
      rw [layer_sum_closed (by omega) x hs r]; rfl
    simp only [hl]
    have := alt_choose_sum_real N (2 * m)
    rw [Even.neg_one_pow ⟨m, by ring⟩] at this
    have e : ∑ r ∈ range (2 * m + 1), (-1 : ℝ) ^ (r + 1) * ((N + 1).choose r : ℝ) =
        -∑ r ∈ range (2 * m + 1), (-1 : ℝ) ^ r * ((N + 1).choose r : ℝ) := by
      rw [← sum_neg_distrib]; refine sum_congr rfl fun r _ => by ring
    rw [e, this]; ring
  have hcliff := (linear_part_cliff N (2 * m) (by omega)).mpr (by omega)
  have hcliffR : 2 * (N.choose (2 * m) : ℝ) ≤ ((N + 1).choose (2 * m + 1) : ℝ) := by
    exact_mod_cast hcliff
  rw [hsplit, hC, hA]
  linarith

/-- Polymath, *New equidistribution estimates of Zhang type* (2014), Definition 2.1:
`denseDiv y i n` means $n \in \mathcal{D}^{(i)}(y)$. Every $n$ is in $\mathcal{D}^{(0)}(y)$; for
$i \ge 1$, for every split $j + k = i - 1$ and every $1 \le R \le yn$ there is $n = qr$ with
$R/y \le r \le R$, $q \in \mathcal{D}^{(j)}(y)$, $r \in \mathcal{D}^{(k)}(y)$ (librarian R38-002). -/
def denseDiv (y : ℝ) : ℕ → ℕ → Prop
  | 0, _ => True
  | i + 1, n => ∀ j k : ℕ, (h : j + k = i) → ∀ R : ℝ, 1 ≤ R → R ≤ y * n →
      ∃ q r : ℕ, n = q * r ∧ R / y ≤ r ∧ (r : ℝ) ≤ R ∧ denseDiv y j q ∧ denseDiv y k r
termination_by i => i
decreasing_by all_goals omega

/-- Divisor window for $y$-smooth numbers: if every prime factor of $n \ge 1$ is at most
$y \ge 1$, then every $1 \le R \le yn$ has a divisor $r \mid n$ with $R/y \le r \le R$. -/
theorem smooth_divisor_window (y : ℝ) (hy : 1 ≤ y) (n : ℕ) (hn : 1 ≤ n)
    (hs : ∀ p : ℕ, p.Prime → p ∣ n → (p : ℝ) ≤ y) (R : ℝ) (h1 : 1 ≤ R) (h2 : R ≤ y * n) :
    ∃ r : ℕ, r ∣ n ∧ R / y ≤ r ∧ (r : ℝ) ≤ R := by
  have hy0 : 0 < y := by linarith
  induction n using Nat.strong_induction_on generalizing R with
  | _ n ih =>
    by_cases hn1 : n = 1
    · subst hn1
      refine ⟨1, one_dvd _, ?_, by simpa using h1⟩
      rw [div_le_iff₀ hy0]; push_cast at h2 ⊢; linarith
    · obtain ⟨p, hp, hpn⟩ := Nat.exists_prime_and_dvd hn1
      obtain ⟨n', rfl⟩ := hpn
      have hn' : 1 ≤ n' := by
        rcases Nat.eq_zero_or_pos n' with h | h
        · subst h; simp at hn
        · exact h
      have hlt : n' < p * n' := by
        have := hp.one_lt; nlinarith
      have hpy : (p : ℝ) ≤ y := hs p hp (dvd_mul_right p n')
      by_cases hR : R ≤ y * n'
      · obtain ⟨r, hr, hr1, hr2⟩ := ih n' hlt hn'
          (fun p' hp' hd => hs p' hp' (dvd_mul_of_dvd_right hd p)) R h1 hR
        exact ⟨r, dvd_mul_of_dvd_right hr p, hr1, hr2⟩
      · push_neg at hR
        refine ⟨p * n', dvd_rfl, ?_, ?_⟩
        · rw [div_le_iff₀ hy0]; push_cast at h2 ⊢; linarith
        · push_cast
          have : (p : ℝ) * n' ≤ y * n' :=
            mul_le_mul_of_nonneg_right hpy (by positivity)
          linarith

/-- Polymath Lemma 2.10(iii): $y$-smooth integers lie in $\mathcal{D}^{(i)}(y)$ for every $i$.
Divisors of smooth numbers are smooth, so the divisor window closes the induction. -/
theorem smooth_denseDiv (y : ℝ) (hy : 1 ≤ y) (i : ℕ) :
    ∀ n : ℕ, 1 ≤ n → (∀ p : ℕ, p.Prime → p ∣ n → (p : ℝ) ≤ y) → denseDiv y i n := by
  induction i using Nat.strong_induction_on with
  | _ i ih =>
    intro n hn hs
    cases i with
    | zero => simp [denseDiv]
    | succ i =>
      rw [denseDiv]
      intro j k hjk R h1 h2
      obtain ⟨r, hr, hr1, hr2⟩ := smooth_divisor_window y hy n hn hs R h1 h2
      have hn0 : n ≠ 0 := by omega
      have hr0 : 0 < r := Nat.pos_of_ne_zero (fun h => hn0 (by subst h; simpa using hr))
      have hq : n / r * r = n := Nat.div_mul_cancel hr
      have hq0 : 1 ≤ n / r := Nat.div_pos (Nat.le_of_dvd (by omega) hr) hr0
      refine ⟨n / r, r, hq.symm, hr1, hr2, ?_, ?_⟩
      · exact ih j (by omega) _ hq0
          (fun p hp hd => hs p hp (dvd_trans hd (Nat.div_dvd_of_dvd hr)))
      · exact ih k (by omega) _ hr0 (fun p hp hd => hs p hp (dvd_trans hd hr))

/-- R36-005 `dd_one_big_prime`, necessity at every order: for a prime $q \nmid d$, $d \ge 1$,
if $qd \in \mathcal{D}^{(i)}(y)$ then $q^i \le y^i d$. Smoothness of $d$ is not needed. Proof:
use the split $(i-1, 0)$ at a scale $R$ just below $q$; then $r \mid d$ and the cofactor is
$q \cdot (d/r) \in \mathcal{D}^{(i-1)}(y)$. -/
theorem dd_big_prime_necessary (y : ℝ) (hy : 1 ≤ y) (q : ℕ) (hq : q.Prime) (i : ℕ) :
    ∀ d : ℕ, 1 ≤ d → ¬ q ∣ d → denseDiv y i (q * d) → (q : ℝ) ^ i ≤ y ^ i * d := by
  have hy0 : 0 < y := by linarith
  have hq1 : (1 : ℝ) < q := by exact_mod_cast hq.one_lt
  have hq0 : (0 : ℝ) < q := by linarith
  induction i with
  | zero => intro d hd _ _; simp; exact_mod_cast hd
  | succ i ih =>
    intro d hd hqd hD
    by_contra hlt
    push_neg at hlt
    have hdR : (1 : ℝ) ≤ d := by exact_mod_cast hd
    have hqi : (0 : ℝ) < (q : ℝ) ^ i := by positivity
    set M : ℝ := max 1 (y ^ (i + 1) * d / (q : ℝ) ^ i) with hM
    have hMq : M < q := by
      rw [hM, max_lt_iff]
      refine ⟨hq1, ?_⟩
      rw [div_lt_iff₀ hqi]
      calc y ^ (i + 1) * d < (q : ℝ) ^ (i + 1) := hlt
        _ = q * q ^ i := by ring
    set R : ℝ := (M + q) / 2 with hR
    have hRM : M < R := by rw [hR]; linarith
    have hRq : R < q := by rw [hR]; linarith
    have h1R : 1 ≤ R := le_trans (le_max_left _ _) hRM.le
    have hRyn : R ≤ y * ((q * d : ℕ) : ℝ) := by
      push_cast
      have h3 : (q : ℝ) ≤ q * d := by nlinarith
      have h4 : (q : ℝ) * d ≤ y * (q * d) := le_mul_of_one_le_left (by positivity) hy
      linarith
    rw [denseDiv] at hD
    obtain ⟨q', r, hqr, hr1, hr2, hDq, -⟩ := hD i 0 (by omega) R h1R hRyn
    have hrq : r < q := by
      have : (r : ℝ) < q := lt_of_le_of_lt hr2 hRq
      exact_mod_cast this
    have hqd0 : q * d ≠ 0 := Nat.mul_ne_zero hq.ne_zero (by omega)
    have hr0 : r ≠ 0 := by rintro rfl; rw [mul_zero] at hqr; exact hqd0 hqr
    have hcop : Nat.Coprime r q :=
      (Nat.Coprime.symm ((Nat.Prime.coprime_iff_not_dvd hq).2
        (fun h => absurd (Nat.le_of_dvd (Nat.pos_of_ne_zero hr0) h) (by omega))))
    have hrd : r ∣ d := by
      have : r ∣ d * q := ⟨q', by rw [mul_comm d q, hqr, mul_comm]⟩
      exact hcop.dvd_of_dvd_mul_right this
    obtain ⟨d', rfl⟩ := hrd
    have hq' : q' = q * d' := by
      have : q' * r = (q * d') * r := by rw [← hqr]; ring
      exact Nat.eq_of_mul_eq_mul_right (Nat.pos_of_ne_zero hr0) this
    subst hq'
    have hd' : 1 ≤ d' := by
      rcases Nat.eq_zero_or_pos d' with h | h
      · subst h; simp at hd
      · exact h
    have hqd' : ¬ q ∣ d' := fun h => hqd (dvd_mul_of_dvd_right h r)
    have hih := ih d' hd' hqd' hDq
    -- q^i * r ≤ y^i * d' * r = y^i * d, but q^i * r > y^i * d
    have hrR : R ≤ y * r := by rwa [div_le_iff₀ hy0, mul_comm] at hr1
    have hbig : y ^ (i + 1) * ((r * d' : ℕ) : ℝ) < (q : ℝ) ^ i * (y * r) := by
      have : y ^ (i + 1) * ((r * d' : ℕ) : ℝ) / (q : ℝ) ^ i < y * r := by
        calc y ^ (i + 1) * ((r * d' : ℕ) : ℝ) / (q : ℝ) ^ i ≤ M := le_max_right _ _
          _ < R := hRM
          _ ≤ y * r := hrR
      rw [div_lt_iff₀ hqi] at this; linarith
    have hrr : (0 : ℝ) ≤ r := by positivity
    have : (q : ℝ) ^ i * r ≤ y ^ i * d' * r := mul_le_mul_of_nonneg_right hih hrr
    push_cast at hbig
    have e : y ^ (i + 1) * (r * d') = y * (y ^ i * d' * r) := by ring
    rw [e] at hbig
    nlinarith

/-- R36-005 `dd_one_big_prime` at order one: for $d \ge 1$ $y$-smooth, $q$ prime, $q \nmid d$,
$qd \in \mathcal{D}^{(1)}(y) \iff q \le yd$. -/
theorem dd_big_prime_order_one (y : ℝ) (hy : 1 ≤ y) (q d : ℕ) (hq : q.Prime) (hd : 1 ≤ d)
    (hs : ∀ p : ℕ, p.Prime → p ∣ d → (p : ℝ) ≤ y) (hqd : ¬ q ∣ d) :
    denseDiv y 1 (q * d) ↔ (q : ℝ) ≤ y * d := by
  constructor
  · intro h
    have := dd_big_prime_necessary y hy q hq 1 d hd hqd h
    simpa using this
  · intro hle
    have hy0 : 0 < y := by linarith
    have hq0 : (0 : ℝ) < q := by exact_mod_cast hq.pos
    rw [denseDiv]
    intro j k hjk R h1 h2
    have hj : j = 0 := by omega
    have hk : k = 0 := by omega
    subst hj hk
    by_cases hR : R ≤ y * d
    · obtain ⟨r, hr, hr1, hr2⟩ := smooth_divisor_window y hy d hd hs R h1 hR
      refine ⟨q * (d / r), r, ?_, hr1, hr2, by simp [denseDiv], by simp [denseDiv]⟩
      rw [mul_assoc, Nat.div_mul_cancel hr]
    · push_neg at hR
      have h1' : 1 ≤ R / q := by rw [le_div_iff₀ hq0]; linarith
      have h2' : R / q ≤ y * d := by
        rw [div_le_iff₀ hq0]; push_cast at h2; linarith
      obtain ⟨e, he, he1, he2⟩ := smooth_divisor_window y hy d hd hs (R / q) h1' h2'
      refine ⟨d / e, q * e, ?_, ?_, ?_, by simp [denseDiv], by simp [denseDiv]⟩
      · rw [mul_comm q e, ← mul_assoc, Nat.div_mul_cancel he, mul_comm]
      · push_cast
        rw [div_div, div_le_iff₀ (by positivity)] at he1
        rw [div_le_iff₀ hy0]; nlinarith
      · push_cast
        rw [le_div_iff₀ hq0] at he2
        linarith

/-- **Catch for R36-005**: the converse of `dd_one_big_prime` fails at order two. With
$y = 3$, $q = 5$, $d = 3$ one has $q^2 = 25 \le 27 = y^2 d$, yet $15 \notin \mathcal{D}^{(2)}(3)$:
at the split $(1, 0)$ and scale $R = 4$ the only divisor in $[4/3, 4]$ is $r = 3$, and its
cofactor $5 \notin \mathcal{D}^{(1)}(3)$ by `dd_big_prime_necessary` ($5 > 3 \cdot 1$). -/
theorem dd_one_big_prime_converse_fails :
    (5 : ℝ) ^ 2 ≤ 3 ^ 2 * 3 ∧ ¬ denseDiv 3 2 (5 * 3) := by
  refine ⟨by norm_num, fun h => ?_⟩
  rw [denseDiv] at h
  obtain ⟨a, r, hn, h1, h2, ha, -⟩ := h 1 0 rfl 4 (by norm_num) (by norm_num)
  have hr4 : r ≤ 4 := by exact_mod_cast h2
  have hr2 : 2 ≤ r := by
    by_contra hc
    have : (r : ℝ) ≤ 1 := by exact_mod_cast (show r ≤ 1 by omega)
    linarith
  interval_cases r
  · omega
  · have ha5 : a = 5 := by omega
    subst ha5
    have := dd_big_prime_necessary 3 (by norm_num) 5 (by norm_num) 1 1 le_rfl (by norm_num)
      (by simpa using ha)
    norm_num at this
  · omega

/-- Exact decomposition of $M_{\le 2m+1}$ for $k = N + 2$ and $\sum x = 1$: the linear part
$2\binom{N}{2m} - \binom{N+1}{2m+1}$ plus the alternating excess $\sum_{r \le 2m+1} (-1)^r H_r$. -/
theorem truncated_ie_odd_decomp {N : ℕ} (m : ℕ) (x : Fin (N + 2) → ℝ) (hs : ∑ j, x j = 1) :
    ∑ r ∈ range (2 * m + 2), (-1 : ℝ) ^ r *
      ∑ S ∈ powersetCard r (univ : Finset (Fin (N + 2))), max 0 (1 - 2 * ∑ j ∈ S, x j) =
      (2 * (N.choose (2 * m) : ℝ) - ((N + 1).choose (2 * m + 1) : ℝ)) +
      ∑ r ∈ range (2 * m + 2), (-1 : ℝ) ^ r *
        ∑ S ∈ powersetCard r (univ : Finset (Fin (N + 2))), max 0 (2 * ∑ j ∈ S, x j - 1) := by
  have hsplit : ∑ r ∈ range (2 * m + 2), (-1 : ℝ) ^ r *
      ∑ S ∈ powersetCard r (univ : Finset (Fin (N + 2))), max 0 (1 - 2 * ∑ j ∈ S, x j) =
      ∑ r ∈ range (2 * m + 2), (-1 : ℝ) ^ r * ((N + 2).choose r : ℝ)
      - 2 * ∑ r ∈ range (2 * m + 2), (-1 : ℝ) ^ r *
          ∑ S ∈ powersetCard r (univ : Finset (Fin (N + 2))), ∑ j ∈ S, x j
      + ∑ r ∈ range (2 * m + 2), (-1 : ℝ) ^ r *
          ∑ S ∈ powersetCard r (univ : Finset (Fin (N + 2))), max 0 (2 * ∑ j ∈ S, x j - 1) := by
    rw [mul_sum, ← sum_sub_distrib, ← sum_add_distrib]
    refine sum_congr rfl fun r _ => ?_
    rw [tent_layer_split x r]; ring
  have hC : ∑ r ∈ range (2 * m + 2), (-1 : ℝ) ^ r * ((N + 2).choose r : ℝ) =
      -((N + 1).choose (2 * m + 1) : ℝ) := by
    have := alt_choose_sum_real (N + 1) (2 * m + 1)
    rw [Odd.neg_one_pow ⟨m, rfl⟩] at this
    rw [show 2 * m + 2 = 2 * m + 1 + 1 by ring]
    linarith
  have hA : ∑ r ∈ range (2 * m + 2), (-1 : ℝ) ^ r *
      ∑ S ∈ powersetCard r (univ : Finset (Fin (N + 2))), ∑ j ∈ S, x j =
      -(N.choose (2 * m) : ℝ) := by
    rw [sum_range_succ']
    simp only [powersetCard_zero, sum_singleton, sum_empty, mul_zero, add_zero]
    have hl : ∀ r, ∑ S ∈ powersetCard (r + 1) (univ : Finset (Fin (N + 2))), ∑ j ∈ S, x j =
        ((N + 1).choose r : ℝ) := fun r => by
      rw [layer_sum_closed (by omega) x hs r]; rfl
    simp only [hl]
    have := alt_choose_sum_real N (2 * m)
    rw [Even.neg_one_pow ⟨m, by ring⟩] at this
    have e : ∑ r ∈ range (2 * m + 1), (-1 : ℝ) ^ (r + 1) * ((N + 1).choose r : ℝ) =
        -∑ r ∈ range (2 * m + 1), (-1 : ℝ) ^ r * ((N + 1).choose r : ℝ) := by
      rw [← sum_neg_distrib]; refine sum_congr rfl fun r _ => by ring
    rw [e, this]; ring
  rw [hsplit, hC, hA]; ring

/-- Sharpness of `truncated_ie_odd_general`: at $k = 4m + 2$ and the uniform point,
$M_{\le 2m+1} > 0$. Every $s_S = r/k \le 1/2$ for $r \le 2m + 1$, so the excess vanishes and
$M$ equals the linear part $2\binom{4m}{2m} - \binom{4m+1}{2m+1} > 0$. -/
theorem truncated_ie_odd_sharp (m : ℕ) :
    0 < ∑ r ∈ range (2 * m + 2), (-1 : ℝ) ^ r *
      ∑ S ∈ powersetCard r (univ : Finset (Fin (4 * m + 2))),
        max 0 (1 - 2 * ∑ j ∈ S, (1 / ((4 * m + 2 : ℕ) : ℝ))) := by
  have hk : (0 : ℝ) < ((4 * m + 2 : ℕ) : ℝ) := by positivity
  have hs : ∑ _j : Fin (4 * m + 2), (1 / ((4 * m + 2 : ℕ) : ℝ)) = 1 := by
    rw [sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul]; field_simp
  rw [truncated_ie_odd_decomp m _ hs]
  have hH : ∑ r ∈ range (2 * m + 2), (-1 : ℝ) ^ r *
      ∑ S ∈ powersetCard r (univ : Finset (Fin (4 * m + 2))),
        max 0 (2 * ∑ j ∈ S, (1 / ((4 * m + 2 : ℕ) : ℝ)) - 1) = 0 := by
    refine sum_eq_zero fun r hr => ?_
    have hr' : r ≤ 2 * m + 1 := by rw [mem_range] at hr; omega
    rw [sum_eq_zero fun S hS => ?_, mul_zero]
    rw [sum_const, (mem_powersetCard.mp hS).2, nsmul_eq_mul]
    apply max_eq_left
    have : (r : ℝ) ≤ 2 * m + 1 := by exact_mod_cast hr'
    rw [mul_one_div, sub_nonpos, ← mul_div_assoc, div_le_one hk]
    push_cast; linarith
  rw [hH, add_zero]
  have hn := (linear_part_cliff (4 * m) (2 * m) (by omega)).not.mpr (by omega)
  push_neg at hn
  have : ((4 * m + 1).choose (2 * m + 1) : ℝ) < 2 * ((4 * m).choose (2 * m) : ℝ) := by
    exact_mod_cast hn
  linarith

section RealChar

open ArithmeticFunction

/-- R39 note 004 (`@nacre-cocycle`), the positivity behind majorising split primes: for a
real completely multiplicative $\chi$ (values in $\{-1, 0, 1\}$ at primes), $(1 * \chi)(n) \ge 0$
for every $n \ne 0$. Each local factor $\sum_{i \le e} \chi(p)^i$ is $e + 1$, $1$, or $0/1$. -/
theorem one_conv_real_char_nonneg (χ : ArithmeticFunction ℤ) (hχ : χ.IsMultiplicative)
    (hcm : ∀ p k : ℕ, p.Prime → χ (p ^ k) = χ p ^ k)
    (hval : ∀ p : ℕ, p.Prime → χ p = -1 ∨ χ p = 0 ∨ χ p = 1) (n : ℕ) (hn : n ≠ 0) :
    0 ≤ ∑ d ∈ n.divisors, χ d := by
  have hg : ((zeta : ArithmeticFunction ℤ) * χ).IsMultiplicative := isMultiplicative_zeta.natCast.mul hχ
  rw [← coe_zeta_mul_apply, hg.multiplicative_factorization _ hn]
  refine Finset.prod_nonneg fun p hp => ?_
  have hpp : p.Prime := Nat.prime_of_mem_primeFactors hp
  show 0 ≤ ((zeta : ArithmeticFunction ℤ) * χ) (p ^ n.factorization p)
  rw [coe_zeta_mul_apply, Nat.sum_divisors_prime_pow hpp]
  simp only [hcm _ _ hpp]
  rcases hval p hpp with h | h | h <;> rw [h]
  · rw [neg_one_geom_sum]; split_ifs <;> norm_num
  · rw [sum_range_succ']; simp
  · simp; positivity

/-- R39 note 004, the pointwise majorant of split primes: if $\theta \ge 0$ and $\theta(p) \ge 1$
for primes $p > z$, then $1[a \text{ prime}, a > z, \chi(a) = 1] \le \theta(a)(1 * \chi)(a)/2$. -/
theorem split_prime_majorant (χ : ArithmeticFunction ℤ) (hχ : χ.IsMultiplicative)
    (hcm : ∀ p k : ℕ, p.Prime → χ (p ^ k) = χ p ^ k)
    (hval : ∀ p : ℕ, p.Prime → χ p = -1 ∨ χ p = 0 ∨ χ p = 1)
    (θ : ℕ → ℝ) (hθ0 : ∀ a, 0 ≤ θ a) (z : ℕ) (hθ1 : ∀ p : ℕ, p.Prime → z < p → 1 ≤ θ p)
    (a : ℕ) (ha : a ≠ 0) :
    (if a.Prime ∧ z < a ∧ χ a = 1 then (1 : ℝ) else 0) ≤
      θ a * ((∑ d ∈ a.divisors, χ d : ℤ) : ℝ) / 2 := by
  split_ifs with h
  · obtain ⟨hp, hz, h1⟩ := h
    rw [Nat.Prime.sum_divisors hp, h1, hχ.map_one]
    have := hθ1 a hp hz
    push_cast; linarith
  · have h0 : (0 : ℝ) ≤ ((∑ d ∈ a.divisors, χ d : ℤ) : ℝ) := by
      exact_mod_cast one_conv_real_char_nonneg χ hχ hcm hval a ha
    have := mul_nonneg (hθ0 a) h0
    linarith

end RealChar

/-- R39 note 005 (`@stratum-caliper`): the R38-016 zero-`f_2` exact-`Λ` bridge holds for signed
`Up` (the hypothesis `0 ≤ Up` is unnecessary). For `w1 ≥ 2` the left side minus `P W` equals
`-U0 A [(C(w1,2) - (w1-1)) (Up - W) + C(w1,2) (Um + W)] ≤ 0`. -/
theorem signed_zero_f2_exact_lambda_bridge
    (U0 A P W Up Um : ℝ) (w1 : ℕ)
    (hU0 : 0 ≤ U0) (hA : 0 ≤ A) (hP0 : 0 ≤ P)
    (hP : P ≤ (if w1 = 0 then U0 * A else 0))
    (hWU : W ≤ Up) (hWm : -W ≤ Um) :
    (U0 * (1 - (w1 : ℝ)) * A) * W
      - (U0 * (1 - (w1 : ℝ) + (Nat.choose w1 2 : ℝ)) * A - P) * Up
      - (U0 * (Nat.choose w1 2 : ℝ) * A) * Um ≤ P * W := by
  have hUA : 0 ≤ U0 * A := mul_nonneg hU0 hA
  rcases w1 with _ | _ | w
  · norm_num at hP ⊢
    nlinarith [mul_nonneg (sub_nonneg.2 hP) (sub_nonneg.2 hWU)]
  · norm_num at hP
    have hP' : P = 0 := le_antisymm hP hP0
    subst hP'
    norm_num
  · norm_num at hP
    have hP' : P = 0 := le_antisymm hP hP0
    subst hP'
    rw [Nat.cast_choose_two]
    push_cast
    have hCa : (0 : ℝ) ≤ 1 - ((w : ℝ) + 2) + ((w : ℝ) + 2) * ((w : ℝ) + 2 - 1) / 2 := by
      have : (0 : ℝ) ≤ w := by positivity
      nlinarith
    have hC0 : (0 : ℝ) ≤ ((w : ℝ) + 2) * ((w : ℝ) + 2 - 1) / 2 := by
      have : (0 : ℝ) ≤ w := by positivity
      nlinarith
    nlinarith [mul_nonneg hUA (mul_nonneg hCa (sub_nonneg.2 hWU)),
      mul_nonneg hUA (mul_nonneg hC0 (show (0 : ℝ) ≤ Um + W by linarith))]

/-- Room note 014 (`@rime-gnomon`), the Selberg diagonalisation identity:
$1/[d_1, d_2] = (d_1 d_2)^{-1} \sum_{r \mid (d_1, d_2)} \varphi(r)$, from $\sum_{r \mid g} \varphi(r) = g$
and $(d_1, d_2)[d_1, d_2] = d_1 d_2$. -/
theorem inv_lcm_totient_sum (d₁ d₂ : ℕ) (h₁ : d₁ ≠ 0) (h₂ : d₂ ≠ 0) :
    (1 : ℝ) / (Nat.lcm d₁ d₂ : ℝ) =
      (∑ r ∈ (Nat.gcd d₁ d₂).divisors, (Nat.totient r : ℝ)) / ((d₁ : ℝ) * d₂) := by
  have hs : (∑ r ∈ (Nat.gcd d₁ d₂).divisors, (Nat.totient r : ℝ)) = (Nat.gcd d₁ d₂ : ℝ) := by
    exact_mod_cast Nat.sum_totient (Nat.gcd d₁ d₂)
  have hgl : ((Nat.gcd d₁ d₂ : ℕ) : ℝ) * (Nat.lcm d₁ d₂ : ℝ) = (d₁ : ℝ) * d₂ := by
    exact_mod_cast Nat.gcd_mul_lcm d₁ d₂
  have hl : (Nat.lcm d₁ d₂ : ℝ) ≠ 0 := by exact_mod_cast Nat.lcm_ne_zero h₁ h₂
  have hd : (d₁ : ℝ) * d₂ ≠ 0 := by positivity
  rw [hs, ← hgl]
  field_simp

/-- Catch for room note 013 form B: the hyperbola rewriting
$(1 * \chi)(n) = (1 + \chi(n)) \sum_{b \mid n,\, b^2 < n} \chi(b)$ needs $\chi(n) \ne 0$. For
$\chi = \chi_{-3}$ and $n = 30$ the left side is $0$ and the right side is $-1$, so the rewritten
weight is negative there and is not a pointwise majorant. -/
theorem hyperbola_needs_coprime :
    let χ : ℕ → ℤ := fun n => if n % 3 = 1 then 1 else if n % 3 = 2 then -1 else 0
    (∑ d ∈ (30 : ℕ).divisors, χ d) = 0 ∧
      (1 + χ 30) * (∑ b ∈ (30 : ℕ).divisors.filter (fun b => b * b < 30), χ b) = -1 := by
  decide

/-- Room note 017 (`@caustic-vernier`): the corrected sufficient condition for one big factor.
If $d \ge 1$ is $y$-smooth, $q \ge 1$ (any integer) and $q^i \le y d$, then $qd \in \mathcal{D}^{(i)}(y)$.
For a split $(j, k)$ and scale $R$: if $R q^j \le yd$, put $q$ in the cofactor; otherwise
$R \ge q^{k+1}$ and $q$ goes into the window factor. $q^i \le yd$ makes the two cases cover. -/
theorem dd_one_big_prime_sufficient (y : ℝ) (hy : 1 ≤ y) (i : ℕ) :
    ∀ q d : ℕ, 1 ≤ q → 1 ≤ d → (∀ p : ℕ, p.Prime → p ∣ d → (p : ℝ) ≤ y) →
      (q : ℝ) ^ i ≤ y * d → denseDiv y i (q * d) := by
  have hy0 : 0 < y := by linarith
  induction i using Nat.strong_induction_on with
  | _ i ih =>
    intro q d hq hd hs hb
    cases i with
    | zero => simp [denseDiv]
    | succ i =>
      rw [denseDiv]
      intro j k hjk R h1 h2
      have hq1 : (1 : ℝ) ≤ q := by exact_mod_cast hq
      have hq0 : (0 : ℝ) < q := by linarith
      have hqj : (1 : ℝ) ≤ (q : ℝ) ^ j := one_le_pow₀ hq1
      have hdR : (1 : ℝ) ≤ d := by exact_mod_cast hd
      by_cases hR : R * (q : ℝ) ^ j ≤ y * d
      · have hRd : R ≤ y * d := by nlinarith
        obtain ⟨r, hr, hr1, hr2⟩ := smooth_divisor_window y hy d hd hs R h1 hRd
        have hr0 : 0 < r := Nat.pos_of_ne_zero (fun h => by subst h; simp at hr; omega)
        have hdr : 1 ≤ d / r := Nat.div_pos (Nat.le_of_dvd (by omega) hr) hr0
        refine ⟨q * (d / r), r, by rw [mul_assoc, Nat.div_mul_cancel hr], hr1, hr2, ?_, ?_⟩
        · refine ih j (by omega) q (d / r) hq hdr
            (fun p hp hd' => hs p hp (dvd_trans hd' (Nat.div_dvd_of_dvd hr))) ?_
          have hrR : (0 : ℝ) < r := by exact_mod_cast hr0
          rw [Nat.cast_div hr (by positivity), mul_div_assoc', le_div_iff₀ hrR]
          have : (q : ℝ) ^ j * r ≤ (q : ℝ) ^ j * R :=
            mul_le_mul_of_nonneg_left hr2 (by positivity)
          nlinarith
        · exact smooth_denseDiv y hy k r hr0 (fun p hp hd' => hs p hp (dvd_trans hd' hr))
      · push_neg at hR
        have hpow : (q : ℝ) ^ (i + 1) = (q : ℝ) ^ j * (q : ℝ) ^ (k + 1) := by
          rw [← pow_add]; congr 1; omega
        have hRk : (q : ℝ) ^ (k + 1) ≤ R := by
          have hqj0 : (0 : ℝ) < (q : ℝ) ^ j := by positivity
          by_contra hc; push_neg at hc
          have : (q : ℝ) ^ j * R < (q : ℝ) ^ j * (q : ℝ) ^ (k + 1) :=
            mul_lt_mul_of_pos_left hc hqj0
          nlinarith
        have hqk : (q : ℝ) ≤ (q : ℝ) ^ (k + 1) := by
          calc (q : ℝ) = (q : ℝ) ^ 1 := (pow_one _).symm
            _ ≤ (q : ℝ) ^ (k + 1) := pow_le_pow_right₀ hq1 (by omega)
        have h1' : 1 ≤ R / q := by rw [le_div_iff₀ hq0]; linarith
        have h2' : R / q ≤ y * d := by
          rw [div_le_iff₀ hq0]; push_cast at h2; linarith
        obtain ⟨e, he, he1, he2⟩ := smooth_divisor_window y hy d hd hs (R / q) h1' h2'
        have he0 : 0 < e := Nat.pos_of_ne_zero (fun h => by subst h; simp at he; omega)
        have hde : 1 ≤ d / e := Nat.div_pos (Nat.le_of_dvd (by omega) he) he0
        refine ⟨d / e, q * e, ?_, ?_, ?_, ?_, ?_⟩
        · rw [mul_comm q e, ← mul_assoc, Nat.div_mul_cancel he, mul_comm]
        · push_cast
          rw [div_div, div_le_iff₀ (by positivity)] at he1
          rw [div_le_iff₀ hy0]; nlinarith
        · push_cast
          rw [le_div_iff₀ hq0] at he2
          linarith
        · exact smooth_denseDiv y hy j _ hde
            (fun p hp hd' => hs p hp (dvd_trans hd' (Nat.div_dvd_of_dvd he)))
        · refine ih k (by omega) q e hq he0
            (fun p hp hd' => hs p hp (dvd_trans hd' he)) ?_
          rw [div_div, div_le_iff₀ (by positivity)] at he1
          have : (q : ℝ) ^ (k + 1) = (q : ℝ) ^ k * q := pow_succ _ _
          nlinarith [pow_pos hq0 k]

end Conf2Round39Island3Quorum
