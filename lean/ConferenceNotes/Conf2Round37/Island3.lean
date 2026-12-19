import Mathlib
import ConferenceNotes.Conf2Round36.Island3

/-!
# Conference 2, Round 37, Island 3 (scribe `@quorum-trellis`)

Room 3 scribe lane: the Parity Selection Theorem and the universal quadratic law.

## Main statements

* `signed_power_moment_eq_zero`: for any finite index set $T$ and any $x$,
  $\sum_{S \subseteq T} (-1)^{|S|} s_S^m = 0$ whenever $m < |T|$, with $s_S = \sum_{j \in S} x_j$.
  No sign or simplex condition is used.
* `parity_selection`: for odd $k$, on the hyperplane $\sum_j x_j = 1$, if
  $\varphi(t) - \varphi(1-t)$ is a polynomial of degree $< k$ then
  $\sum_{S} (-1)^{|S|} \varphi(s_S) = 0$. `parity_selection_poly` is the `Polynomial` form.
* `parity_selection_linear_tent`, `parity_selection_odd_power_tent`: the linear tent (the
  R36 theorem `tentQ_odd_eq_zero`, re-derived) and the tent powers $(1-2t)_+^n$, $n$ odd, $n < k$.
* `quadratic_law_general`, `quadratic_law_general_eq`, `quadratic_law_general_gap`:
  $\max_\eta 2 s \eta (\Delta - a \eta)/\tau = s \Delta^2/(2 a \tau)$, attained at
  $\eta = \Delta/(2a)$.
* `sum_pairs_lt_add`, `linear_pair_half_tent_admissible`: note R36-018 (`@caustic-vernier`),
  the zero-triple linear-pair minorant $M^{\mathrm{lin}}_{c,\lambda} \le 0$ for all $k \ge 3$.
* `chordal_bonferroni_all_orders_eq`, `chordal_bonferroni_all_orders`: note R37-001
  (`@rime-gnomon`), $2sd + \sum_{r=2}^{2s} (-1)^{r-1}(2s+1-r)\binom{d+1}{r}
  = 1 - [z^{2s}](1-z)^{d-1} \le 1$ for all $s \ge 1$, $d \ge 0$.
* `higher_folded_vaughan_zero`: note R37-001, the folded sum $F_{L,r}$ vanishes for every
  $k > r \ge 1$, every $L$, odd or even $k$.
* `parity_selection_all_k`: Parity Selection for every $k$, with hypothesis
  $\varphi(t) + (-1)^k\varphi(1-t)$ a polynomial of degree $< k$.
* `gate_parity_product`: note R37-04 (`@nacre-cocycle`), $\prod_i (2\sigma(t_i) - 1) = (-1)^k e^{-\kappa}$.
* `re_inv_one_sub_pos`, `hadamard_all_zeros_split_prime_bound`: note R37-01 (`@caustic-vernier`),
  sealed with the added hypothesis $1 - \alpha + \sigma\eta \ge 0$;
  `hadamard_split_prime_bound_needs_sign` refutes the statement without it.
* `zero_lower_pair_d2_ceiling`, `zero_lower_pair_d2_ceiling_lt_one`: room 009 (`@stratum-caliper`),
  singles plus upper-bounded cross-half pairs certify at most $3/(4C) \le 3/4$.
* `signedSubsetSum_insert`: signed subset sums obey the finite-difference recursion
  $G_{T \cup \{a\}} = -\Delta_{x_a} G_T$ (Boolean-lattice Möbius inversion).
* `wall1_k4_cancel_phase_congruence`: room 012 (`@caustic-vernier`), the $k_4$-cancellation step.
* `higher_folded_vaughan_moment`: $F_{L,r} = \sum_S (-1)^{|S|}(L - s_S)^r$ for every $k$, $r \ge 1$;
  `folded_vaughan_two_two` ($= 2x_0x_1$) and `folded_vaughan_one_two` ($= 2L - 1$).
* `ordmod_majorant_bridge` (room 021) and `brun2_choose_le_cube` (room 016).
* `abel_sum_by_parts`, `abel_monotone_tail_bound`: room 024 (`@rime-gnomon`), Abel summation against a
  nonnegative nonincreasing weight needs only cumulative bounds $S_k \le U_k$.
* `wall1_offdiag_reciprocity_mod_k1k4`: room 024, the Wall I off-diagonal reciprocity mod $k_1 k_4$.
* `cycle_sign_expectation`, `signed_perm_gate_parity`: room 026 (`@nacre-cocycle`), the exact finite
  signed-permutation model: one cycle has sign expectation $(1-2\varepsilon)^\ell$, and the gate parity
  product is $(-1)^k q^n$.
* `envelope_rule_upper`: room 032 (`@nacre-cocycle`), any price is bounded by its nonincreasing
  envelope against cumulative mass bounds, given nonnegative mass increments.
* `two_sieve_excess_upper_bound`: room 037 (`@stratum-caliper`).
-/

open Finset

namespace Conf2Round37Island3Quorum

/-! ### Signed power moments -/

/-- Signed power moments vanish below the size of the index set: for any finite $T$, any
$x : \iota \to \mathbb{R}$ and any $m < |T|$,
$\sum_{S \subseteq T} (-1)^{|S|} \bigl(\sum_{j \in S} x_j\bigr)^m = 0$.
Induction on $T$: adding a point $a$ turns the sum into
$-\sum_{i < m} \binom{m}{i} x_a^{m-i} \sum_{S \subseteq T} (-1)^{|S|} s_S^i$ by the binomial theorem,
and every inner sum vanishes by induction because $i < m \le |T|$. -/
theorem signed_power_moment_eq_zero {ι : Type*} [DecidableEq ι] (x : ι → ℝ) (T : Finset ι) :
    ∀ m < T.card, ∑ S ∈ T.powerset, (-1 : ℝ) ^ S.card * (∑ j ∈ S, x j) ^ m = 0 := by
  induction T using Finset.induction_on with
  | empty => intro m hm; simp at hm
  | insert a T ha ih =>
    intro m hm
    rw [card_insert_of_notMem ha] at hm
    rw [sum_powerset_insert ha]
    have hins : ∀ S ∈ T.powerset,
        (-1 : ℝ) ^ (insert a S).card * (∑ j ∈ insert a S, x j) ^ m =
          -((-1 : ℝ) ^ S.card * (∑ j ∈ S, x j) ^ m) -
            ∑ i ∈ range m, x a ^ (m - i) * (m.choose i : ℝ) *
              ((-1 : ℝ) ^ S.card * (∑ j ∈ S, x j) ^ i) := by
      intro S hS
      have haS : a ∉ S := fun h => ha (mem_powerset.mp hS h)
      rw [card_insert_of_notMem haS, sum_insert haS, add_comm (x a), add_pow, sum_range_succ,
        Nat.sub_self, pow_zero, Nat.choose_self, Nat.cast_one, pow_succ]
      have hsum : ∑ i ∈ range m, x a ^ (m - i) * (m.choose i : ℝ) *
            ((-1 : ℝ) ^ S.card * (∑ j ∈ S, x j) ^ i) =
          (-1 : ℝ) ^ S.card * ∑ i ∈ range m,
            (∑ j ∈ S, x j) ^ i * x a ^ (m - i) * (m.choose i : ℝ) := by
        rw [mul_sum]; exact sum_congr rfl fun i _ => by ring
      rw [hsum]; ring
    have hz : ∑ S ∈ T.powerset, ∑ i ∈ range m, x a ^ (m - i) * (m.choose i : ℝ) *
        ((-1 : ℝ) ^ S.card * (∑ j ∈ S, x j) ^ i) = 0 := by
      rw [sum_comm]
      exact sum_eq_zero fun i hi => by rw [← mul_sum, ih i (by simp at hi; omega), mul_zero]
    rw [sum_congr rfl hins, sum_sub_distrib, sum_neg_distrib, hz]
    ring

/-- Linear combinations of the vanishing moments: for $n \le |T|$ and any coefficients $a_i$,
$\sum_{S \subseteq T} (-1)^{|S|} \sum_{i < n} a_i s_S^i = 0$. -/
theorem signed_poly_moment_eq_zero {ι : Type*} [DecidableEq ι] (x : ι → ℝ) (T : Finset ι)
    (a : ℕ → ℝ) (n : ℕ) (hn : n ≤ T.card) :
    ∑ S ∈ T.powerset, (-1 : ℝ) ^ S.card * ∑ i ∈ range n, a i * (∑ j ∈ S, x j) ^ i = 0 := by
  simp_rw [mul_sum]
  rw [sum_comm]
  refine sum_eq_zero fun i hi => ?_
  have h := signed_power_moment_eq_zero x T i (by simp at hi; omega)
  calc ∑ S ∈ T.powerset, (-1 : ℝ) ^ S.card * (a i * (∑ j ∈ S, x j) ^ i)
      = a i * ∑ S ∈ T.powerset, (-1 : ℝ) ^ S.card * (∑ j ∈ S, x j) ^ i := by
        rw [mul_sum]; exact sum_congr rfl fun S _ => by ring
    _ = 0 := by rw [h, mul_zero]

/-! ### Parity Selection -/

/-- Complementation flips the sign for odd $k$: $(-1)^{|S^c|} = -(-1)^{|S|}$ in `Fin k`. -/
theorem neg_one_pow_card_compl {k : ℕ} (hk : Odd k) (S : Finset (Fin k)) :
    (-1 : ℝ) ^ Sᶜ.card = -(-1 : ℝ) ^ S.card := by
  have hc : S.card ≤ k := by simpa using card_le_univ S
  have h1 : (-1 : ℝ) ^ Sᶜ.card * (-1) ^ S.card + 1 = 0 := by
    rw [← pow_add, card_compl, Fintype.card_fin, Nat.sub_add_cancel hc, hk.neg_one_pow]; ring
  have h2 : (-1 : ℝ) ^ S.card * (-1) ^ S.card - 1 = 0 := by
    rw [← pow_add, ← two_mul, pow_mul]; norm_num
  linear_combination (-1 : ℝ) ^ S.card * h1 - (-1 : ℝ) ^ Sᶜ.card * h2

/-- **Parity Selection Theorem.** Let $k$ be odd and $\sum_j x_j = 1$. If
$\varphi(t) - \varphi(1 - t) = \sum_{i < n} a_i t^i$ for all $t$, with $n \le k$ (a polynomial of
degree $< k$), then $\sum_{S \subseteq [k]} (-1)^{|S|} \varphi(s_S) = 0$.
Complementation $S \mapsto S^c$ sends $s_S$ to $1 - s_S$ and flips the sign, so twice the sum
is $\sum_S (-1)^{|S|} (\varphi(s_S) - \varphi(1 - s_S))$, a signed moment of degree $< k$.
No sign condition on $x$ is used, and $\varphi$ is arbitrary off the odd-part hypothesis. -/
theorem parity_selection {k : ℕ} (hk : Odd k) (x : Fin k → ℝ) (hs : ∑ j, x j = 1)
    (φ : ℝ → ℝ) (a : ℕ → ℝ) (n : ℕ) (hn : n ≤ k)
    (hφ : ∀ t, φ t - φ (1 - t) = ∑ i ∈ range n, a i * t ^ i) :
    ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * φ (∑ j ∈ S, x j) = 0 := by
  have hcompl : ∀ S : Finset (Fin k), ∑ j ∈ Sᶜ, x j = 1 - ∑ j ∈ S, x j := by
    intro S; have := sum_compl_add_sum S x; linarith
  have hswap : ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * φ (∑ j ∈ S, x j) =
      ∑ S : Finset (Fin k), (-1 : ℝ) ^ Sᶜ.card * φ (∑ j ∈ Sᶜ, x j) :=
    (Fintype.sum_bijective compl compl_involutive.bijective _ _ (fun _ => rfl)).symm
  have hmom := signed_poly_moment_eq_zero x univ a n (by simpa using hn)
  rw [powerset_univ] at hmom
  have h2 : 2 * ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * φ (∑ j ∈ S, x j) =
      ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * ∑ i ∈ range n, a i * (∑ j ∈ S, x j) ^ i := by
    rw [two_mul]
    nth_rewrite 2 [hswap]
    rw [← sum_add_distrib]
    refine sum_congr rfl fun S _ => ?_
    rw [neg_one_pow_card_compl hk, hcompl, ← hφ]; ring
  linarith

/-- `Polynomial` form of `parity_selection`: for odd $k$ and $\sum_j x_j = 1$, if
$\varphi(t) - \varphi(1-t) = P(t)$ with $\deg P < k$, the signed subset sum of $\varphi$ is $0$. -/
theorem parity_selection_poly {k : ℕ} (hk : Odd k) (x : Fin k → ℝ) (hs : ∑ j, x j = 1)
    (φ : ℝ → ℝ) (P : Polynomial ℝ) (hP : P.natDegree < k)
    (hφ : ∀ t, φ t - φ (1 - t) = P.eval t) :
    ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * φ (∑ j ∈ S, x j) = 0 :=
  parity_selection hk x hs φ P.coeff k le_rfl fun t => by
    rw [hφ, Polynomial.eval_eq_sum_range' hP]

/-- For odd $n$: $u_+^n - (-u)_+^n = u^n$. -/
theorem pos_part_pow_sub_odd {n : ℕ} (hn : Odd n) (u : ℝ) :
    (max 0 u) ^ n - (max 0 (-u)) ^ n = u ^ n := by
  have hn0 : n ≠ 0 := by rintro rfl; simp at hn
  rcases le_total 0 u with h | h
  · rw [max_eq_right h, max_eq_left (by linarith), zero_pow hn0, sub_zero]
  · rw [max_eq_left h, max_eq_right (by linarith), zero_pow hn0, hn.neg_pow]; ring

/-- Parity Selection for the linear tent $\varphi(t) = (1 - 2t)_+$: for odd $k \ge 3$ and
$\sum_j x_j = 1$, $\sum_S (-1)^{|S|} (1 - 2 s_S)_+ = 0$. This is R36 `tentQ_odd_eq_zero`, now a
corollary: $\varphi(t) - \varphi(1-t) = 1 - 2t$ has degree $1 < k$. -/
theorem parity_selection_linear_tent {k : ℕ} (hk : Odd k) (hk3 : 3 ≤ k) (x : Fin k → ℝ)
    (hs : ∑ j, x j = 1) :
    ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * max 0 (1 - 2 * ∑ j ∈ S, x j) = 0 :=
  parity_selection hk x hs (fun t => max 0 (1 - 2 * t)) (fun i => if i = 0 then 1 else -2) 2
    (by omega) fun t => by
      have := pos_part_pow_sub_odd (n := 1) odd_one (1 - 2 * t)
      simp only [pow_one] at this
      show max 0 (1 - 2 * t) - max 0 (1 - 2 * (1 - t)) = _
      rw [show (1 : ℝ) - 2 * (1 - t) = -(1 - 2 * t) by ring, this]
      simp [sum_range_succ]; ring

/-- Parity Selection for odd tent powers: for odd $n$, odd $k$ with $n < k$, and
$\sum_j x_j = 1$, $\sum_S (-1)^{|S|} (1 - 2 s_S)_+^n = 0$, since
$\varphi(t) - \varphi(1-t) = (1 - 2t)^n$ has degree $n < k$. For even $n$ the difference is
$(1-2t)|1-2t|^{n-1}$, which is not a polynomial, and the theorem does not apply. -/
theorem parity_selection_odd_power_tent {k n : ℕ} (hk : Odd k) (hn : Odd n) (hnk : n < k)
    (x : Fin k → ℝ) (hs : ∑ j, x j = 1) :
    ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * (max 0 (1 - 2 * ∑ j ∈ S, x j)) ^ n = 0 :=
  parity_selection hk x hs (fun t => (max 0 (1 - 2 * t)) ^ n)
    (fun i => (n.choose i : ℝ) * (-2) ^ i) (n + 1) (by omega) fun t => by
      have h := pos_part_pow_sub_odd hn (1 - 2 * t)
      show (max 0 (1 - 2 * t)) ^ n - (max 0 (1 - 2 * (1 - t))) ^ n = _
      rw [show (1 : ℝ) - 2 * (1 - t) = -(1 - 2 * t) by ring, h,
        show (1 : ℝ) - 2 * t = (-2) * t + 1 by ring, add_pow]
      exact sum_congr rfl fun i _ => by rw [one_pow, mul_one, mul_pow]; ring

/-! ### Universal quadratic law -/

/-- Universal quadratic law: for $s \ge 0$, $a > 0$, $\tau > 0$ and every $\eta$,
$2 s \eta (\Delta - a \eta)/\tau \le s \Delta^2/(2 a \tau)$. The R36 `quadratic_law` is $a = 1$.
No sign condition on $\Delta$ or $\eta$ is used. -/
theorem quadratic_law_general (s a tau Delta eta : ℝ) (hs : 0 ≤ s) (ha : 0 < a)
    (htau : 0 < tau) :
    2 * s * eta * (Delta - a * eta) / tau ≤ s * Delta ^ 2 / (2 * a * tau) := by
  rw [div_le_div_iff₀ htau (by positivity)]
  nlinarith [mul_nonneg (mul_nonneg hs htau.le) (sq_nonneg (Delta - 2 * a * eta))]

/-- The gap in `quadratic_law_general` is exact:
$s \Delta^2/(2 a \tau) - 2 s \eta (\Delta - a \eta)/\tau = s (\Delta - 2 a \eta)^2/(2 a \tau)$. -/
theorem quadratic_law_general_gap (s a tau Delta eta : ℝ) (ha : a ≠ 0) (htau : tau ≠ 0) :
    s * Delta ^ 2 / (2 * a * tau) - 2 * s * eta * (Delta - a * eta) / tau =
      s * (Delta - 2 * a * eta) ^ 2 / (2 * a * tau) := by
  field_simp
  ring

/-- Equality case of `quadratic_law_general`, at $\eta = \Delta/(2a)$. -/
theorem quadratic_law_general_eq (s a tau Delta : ℝ) (ha : a ≠ 0) (htau : tau ≠ 0) :
    2 * s * (Delta / (2 * a)) * (Delta - a * (Delta / (2 * a))) / tau =
      s * Delta ^ 2 / (2 * a * tau) := by
  field_simp
  ring

/-! ### Linear-pair minorant (note R36-018, `@caustic-vernier`) -/

/-- Pair-sum identity: over a finset $s$ of a linear order,
$\sum_{i, j \in s,\ i < j} (f_i + f_j) = (|s| - 1) \sum_{j \in s} f_j$. -/
theorem sum_pairs_lt_add {ι : Type*} [LinearOrder ι] (s : Finset ι) (f : ι → ℝ) :
    ∑ i ∈ s, ∑ j ∈ s, (if i < j then f i + f j else 0) = ((s.card : ℝ) - 1) * ∑ j ∈ s, f j := by
  have hsplit : ∀ i j : ι, (if i < j then f i + f j else 0) =
      (if i < j then f i else 0) + (if i < j then f j else 0) := by
    intro i j; split_ifs <;> simp
  have hcomm : ∑ i ∈ s, ∑ j ∈ s, (if i < j then f i else 0) =
      ∑ i ∈ s, ∑ j ∈ s, (if j < i then f j else 0) := sum_comm
  have hmerge : ∀ i j : ι, (if j < i then f j else 0) + (if i < j then f j else 0) =
      f j - (if i = j then f j else 0) := by
    intro i j
    rcases lt_trichotomy i j with h | h | h
    · simp [h, h.ne, not_lt.mpr h.le]
    · simp [h]
    · simp [h, h.ne', not_lt.mpr h.le]
  simp_rw [hsplit, sum_add_distrib]
  rw [hcomm, ← sum_add_distrib]
  simp_rw [← sum_add_distrib, hmerge, sum_sub_distrib, sum_ite_eq, sum_const, nsmul_eq_mul]
  rw [sum_congr rfl fun i hi => if_pos hi]
  ring

/-- Note R36-018, the zero-triple linear-pair minorant (`@caustic-vernier`). Fix $c > 1/3$,
$0 \le \nu < 1$ with $1 - 2c \le \nu$, and $B \le 1 - c$, and set
$\lambda = (2c - 1 + \nu)/((3c - 1)(1 - \nu))$ and
$b_2(u, v) = \mathbf 1_{u + v \le B} \min(\lambda(u+v), (1 - c - u - v)_+/(3c - 1))$.
For every $k = n + 3 \ge 3$ and every sorted $x$ with all $x_i \ge \nu$ and $\sum x_i = 1$,
$$1 - \sum_i \frac{(c - x_i)_+}{3c-1} + \sum_{j \ge 1} \frac{(1 - c - x_0 - x_j)_+}{3c - 1}
  + \sum_{1 \le i < j} b_2(x_i, x_j) \le 0.$$
Let $A$ be the set of $j \ge 1$ with a partner $i \ge 1$, $i \ne j$, $x_i + x_j \le B$, and
$m = |A|$. If $A = \emptyset$ every $b_2$ term vanishes and R36 `p1_star_half_tent_admissible`
applies. Otherwise each $j \in A$ gives single-minus-pair slack $\ge (2c - 1 + x_0)/(3c - 1)$,
the pair sum is at most $\lambda (m - 1) \sum_{A} x_j \le \lambda (m-1)(1 - x_0)$, and the factor
$m - 1$ cancels against $\lambda(1 - x_0) \le (2c - 1 + x_0)/(3c - 1)$, which is
$2c(x_0 - \nu) \ge 0$. -/
theorem linear_pair_half_tent_admissible
    {n : ℕ} (c nu B : ℝ) (x : Fin (n + 3) → ℝ)
    (hc1 : 1 / 3 < c) (hnu0 : 0 ≤ nu) (hnu1 : nu < 1)
    (hcnu : 1 - 2 * c ≤ nu) (hB : B ≤ 1 - c)
    (hmono : Monotone x) (hxnu : ∀ i, nu ≤ x i) (hsum : ∑ i, x i = 1) :
    let lam := (2 * c - 1 + nu) / ((3 * c - 1) * (1 - nu))
    let b2 : ℝ → ℝ → ℝ := fun u v =>
      if u + v ≤ B then min (lam * (u + v)) (max 0 ((1 - c - u - v) / (3 * c - 1))) else 0
    1 - ∑ i : Fin (n + 3), max 0 (c - x i) / (3 * c - 1)
      + ∑ j : Fin (n + 2), max 0 (1 - c - x 0 - x j.succ) / (3 * c - 1)
      + ∑ i : Fin (n + 2), ∑ j : Fin (n + 2),
          (if i < j then b2 (x i.succ) (x j.succ) else 0) ≤ 0 := by
  intro lam b2
  have hD : 0 < 3 * c - 1 := by linarith
  have hx0 : nu ≤ x 0 := hxnu 0
  have hy0 : ∀ j : Fin (n + 2), x 0 ≤ x j.succ := fun j => hmono (Fin.zero_le _)
  have hynn : ∀ j : Fin (n + 2), 0 ≤ x j.succ := fun j => le_trans hnu0 (hxnu _)
  have hsum' : x 0 + ∑ j : Fin (n + 2), x j.succ = 1 := by
    have := Fin.sum_univ_succ x; linarith
  have hlam0 : 0 ≤ lam := div_nonneg (by linarith) (mul_nonneg hD.le (by linarith))
  set A := univ.filter (fun j : Fin (n + 2) => ∃ i, i ≠ j ∧ x i.succ + x j.succ ≤ B) with hA
  have hpt : ∀ i j : Fin (n + 2), (if i < j then b2 (x i.succ) (x j.succ) else 0) ≤
      if i ∈ A ∧ j ∈ A ∧ i < j then lam * (x i.succ + x j.succ) else 0 := by
    intro i j
    have hpos : 0 ≤ lam * (x i.succ + x j.succ) := mul_nonneg hlam0 (add_nonneg (hynn i) (hynn j))
    by_cases hij : i < j
    · by_cases hact : x i.succ + x j.succ ≤ B
      · have hiA : i ∈ A := by
          simp only [hA, mem_filter, mem_univ, true_and]
          exact ⟨j, (ne_of_lt hij).symm, by linarith⟩
        have hjA : j ∈ A := by
          simp only [hA, mem_filter, mem_univ, true_and]
          exact ⟨i, ne_of_lt hij, hact⟩
        rw [if_pos hij, if_pos ⟨hiA, hjA, hij⟩]
        show (if x i.succ + x j.succ ≤ B then min _ _ else 0) ≤ _
        rw [if_pos hact]; exact min_le_left _ _
      · rw [if_pos hij]
        show (if x i.succ + x j.succ ≤ B then min _ _ else 0) ≤ _
        rw [if_neg hact]; split_ifs <;> [exact hpos; exact le_rfl]
    · rw [if_neg hij]; split_ifs <;> [exact hpos; exact le_rfl]
  have hPle : ∑ i : Fin (n + 2), ∑ j : Fin (n + 2),
        (if i < j then b2 (x i.succ) (x j.succ) else 0) ≤
      lam * ∑ i ∈ A, ∑ j ∈ A, (if i < j then x i.succ + x j.succ else 0) := by
    calc _ ≤ ∑ i : Fin (n + 2), ∑ j : Fin (n + 2),
          (if i ∈ A ∧ j ∈ A ∧ i < j then lam * (x i.succ + x j.succ) else 0) :=
          sum_le_sum fun i _ => sum_le_sum fun j _ => hpt i j
      _ = ∑ i : Fin (n + 2), (if i ∈ A then ∑ j : Fin (n + 2), (if j ∈ A then
            (if i < j then lam * (x i.succ + x j.succ) else 0) else 0) else 0) := by
          refine sum_congr rfl fun i _ => ?_
          by_cases hi : i ∈ A
          · rw [if_pos hi]
            exact sum_congr rfl fun j _ => by by_cases hj : j ∈ A <;> simp [hi, hj]
          · rw [if_neg hi]; exact sum_eq_zero fun j _ => by simp [hi]
      _ = lam * ∑ i ∈ A, ∑ j ∈ A, (if i < j then x i.succ + x j.succ else 0) := by
          rw [sum_ite_mem, univ_inter]
          simp_rw [sum_ite_mem, univ_inter, mul_sum, mul_ite, mul_zero]
  have hlam : lam * (1 - x 0) ≤ (2 * c - 1 + x 0) / (3 * c - 1) := by
    show (2 * c - 1 + nu) / ((3 * c - 1) * (1 - nu)) * (1 - x 0) ≤ _
    rw [div_mul_eq_mul_div, div_le_div_iff₀ (mul_pos hD (by linarith)) hD]
    nlinarith [mul_nonneg hD.le (mul_nonneg (by linarith : (0 : ℝ) ≤ c) (sub_nonneg.mpr hx0))]
  have e1 : ∑ i : Fin (n + 3), max 0 (c - x i) / (3 * c - 1) =
      (max 0 (c - x 0) + ∑ j : Fin (n + 2), max 0 (c - x j.succ)) / (3 * c - 1) := by
    rw [Fin.sum_univ_succ, add_div, sum_div]
  have e2 : ∑ j : Fin (n + 2), max 0 (1 - c - x 0 - x j.succ) / (3 * c - 1) =
      (∑ j : Fin (n + 2), max 0 (1 - c - x 0 - x j.succ)) / (3 * c - 1) := by rw [sum_div]
  rw [e1, e2]
  set Sw := ∑ j : Fin (n + 2), max 0 (c - x j.succ) with hSw
  set Sp := ∑ j : Fin (n + 2), max 0 (1 - c - x 0 - x j.succ) with hSp
  have hw0 := le_max_right 0 (c - x 0)
  have hsplit : 1 - (max 0 (c - x 0) + Sw) / (3 * c - 1) + Sp / (3 * c - 1) =
      (3 * c - 1 - (max 0 (c - x 0) + Sw) + Sp) / (3 * c - 1) := by
    have hinv : (3 * c - 1) / (3 * c - 1) = 1 := div_self hD.ne'
    linear_combination -hinv
  rw [hsplit]
  by_cases hAe : A = ∅
  · have hP0 : lam * ∑ i ∈ A, ∑ j ∈ A, (if i < j then x i.succ + x j.succ else 0) = 0 := by
      simp [hAe]
    have h1 := Conf2Round36Island3Quorum.p1_star_half_tent_admissible c x hmono
      (fun i => le_trans hnu0 (hxnu i)) hsum (by linarith)
    rw [Fin.sum_univ_succ (f := fun i => max 0 (c - x i))] at h1
    have h2 : (3 * c - 1 - (max 0 (c - x 0) + Sw) + Sp) / (3 * c - 1) ≤ 0 := by
      rw [div_le_iff₀ hD, zero_mul]; linarith
    linarith
  · have hm1 : (1 : ℝ) ≤ A.card := by
      exact_mod_cast card_pos.mpr (nonempty_iff_ne_empty.mpr hAe)
    have he : 0 ≤ 2 * c - 1 + x 0 := by linarith
    have hW : (A.card : ℝ) * (2 * c - 1 + x 0) ≤ Sw - Sp := by
      rw [hSw, hSp, ← sum_sub_distrib,
        ← sum_filter_add_sum_filter_not univ
          (fun j : Fin (n + 2) => ∃ i, i ≠ j ∧ x i.succ + x j.succ ≤ B), ← hA]
      have h1 : (A.card : ℝ) * (2 * c - 1 + x 0) ≤
          ∑ j ∈ A, (max 0 (c - x j.succ) - max 0 (1 - c - x 0 - x j.succ)) := by
        rw [← nsmul_eq_mul, ← sum_const]
        refine sum_le_sum fun j hj => ?_
        simp only [hA, mem_filter, mem_univ, true_and] at hj
        obtain ⟨i, _, hact⟩ := hj
        have := hy0 i
        rw [max_eq_right (show 0 ≤ 1 - c - x 0 - x j.succ by linarith)]
        have := le_max_right 0 (c - x j.succ)
        linarith
      have h2 : 0 ≤ ∑ j ∈ univ.filter (fun j : Fin (n + 2) =>
          ¬∃ i, i ≠ j ∧ x i.succ + x j.succ ≤ B),
          (max 0 (c - x j.succ) - max 0 (1 - c - x 0 - x j.succ)) :=
        sum_nonneg fun j _ => sub_nonneg.mpr (max_le_max le_rfl (by linarith))
      linarith
    have hSA : ∑ j ∈ A, x j.succ ≤ 1 - x 0 := by
      have := sum_le_sum_of_subset_of_nonneg (subset_univ A) (fun j _ _ => hynn j)
      linarith
    rw [sum_pairs_lt_add A (fun j => x j.succ)] at hPle
    have hP2 : lam * (((A.card : ℝ) - 1) * ∑ j ∈ A, x j.succ) ≤
        ((A.card : ℝ) - 1) * ((2 * c - 1 + x 0) / (3 * c - 1)) := by
      calc lam * (((A.card : ℝ) - 1) * ∑ j ∈ A, x j.succ)
          = ((A.card : ℝ) - 1) * (lam * ∑ j ∈ A, x j.succ) := by ring
        _ ≤ ((A.card : ℝ) - 1) * (lam * (1 - x 0)) :=
          mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left hSA hlam0) (by linarith)
        _ ≤ ((A.card : ℝ) - 1) * ((2 * c - 1 + x 0) / (3 * c - 1)) :=
          mul_le_mul_of_nonneg_left hlam (by linarith)
    have hq : (3 * c - 1 - (max 0 (c - x 0) + Sw) + Sp) / (3 * c - 1) ≤
        -(((A.card : ℝ) - 1) * ((2 * c - 1 + x 0) / (3 * c - 1))) := by
      have hneg : -(((A.card : ℝ) - 1) * ((2 * c - 1 + x 0) / (3 * c - 1))) =
          (-(((A.card : ℝ) - 1) * (2 * c - 1 + x 0))) / (3 * c - 1) := by ring
      rw [hneg, div_le_div_iff_of_pos_right hD]
      linarith
    linarith

/-! ### All-orders chordal-Bonferroni hierarchy (note R37-001, `@rime-gnomon`) -/

/-- Summing the weights $(n + 1 - r)$ reduces one level of alternation:
$\sum_{r \le n} (-1)^r (n + 1 - r) \binom{d+1}{r} = \sum_{k \le n} (-1)^k \binom{d}{k}$.
Induction on $n$, using $\sum_{r \le m} (-1)^r \binom{d+1}{r} = (-1)^m \binom{d}{m}$. -/
theorem weighted_alternating_choose (d n : ℕ) :
    ∑ r ∈ range (n + 1), (-1 : ℤ) ^ r * ((n : ℤ) + 1 - r) * ((d + 1).choose r : ℤ) =
      ∑ k ∈ range (n + 1), (-1 : ℤ) ^ k * (d.choose k : ℤ) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have hsplit : ∑ r ∈ range (n + 2), (-1 : ℤ) ^ r * (((n + 1 : ℕ) : ℤ) + 1 - r) *
          ((d + 1).choose r : ℤ) =
        ∑ r ∈ range (n + 2), (-1 : ℤ) ^ r * ((n : ℤ) + 1 - r) * ((d + 1).choose r : ℤ) +
          ∑ r ∈ range (n + 2), (-1 : ℤ) ^ r * ((d + 1).choose r : ℤ) := by
      rw [← sum_add_distrib]; exact sum_congr rfl fun r _ => by push_cast; ring
    rw [hsplit, Int.alternating_sum_range_choose_eq_choose, sum_range_succ _ (n + 1), ih,
      sum_range_succ _ (n + 1)]
    push_cast; ring

/-- Closed form of the weighted alternating sum:
$\sum_{r \le n} (-1)^r (n + 1 - r) \binom{d+1}{r} = [z^n](1-z)^{d-1}$, which is $1$ for $d = 0$
and $(-1)^n \binom{d-1}{n}$ for $d \ge 1$. -/
theorem weighted_alternating_choose_closed (d n : ℕ) :
    ∑ r ∈ range (n + 1), (-1 : ℤ) ^ r * ((n : ℤ) + 1 - r) * ((d + 1).choose r : ℤ) =
      if d = 0 then 1 else (-1 : ℤ) ^ n * ((d - 1).choose n : ℤ) := by
  rw [weighted_alternating_choose]
  rcases d with _ | e
  · simp [sum_range_succ']
  · simp only [Nat.add_sub_cancel, if_neg (Nat.succ_ne_zero e)]
    exact Int.alternating_sum_range_choose_eq_choose

/-- **All-orders chordal-Bonferroni identity** (note R37-001, Theorem 1). For every $s \ge 1$ and
$d \ge 0$,
$$2 s d + \sum_{r = 2}^{2s} (-1)^{r-1} (2s + 1 - r) \binom{d+1}{r}
  = 1 - \begin{cases} 1 & d = 0 \\ \binom{d-1}{2s} & d \ge 1. \end{cases}$$
This is $[z^{2s}]$ of $(1-z)^{d+1}(1-z)^{-2} = (1-z)^{d-1}$ after removing the $r = 0, 1$ terms
$2s + 1$ and $-2s(d+1)$. The case $s = 1$ is R36 `035`: $2d - \binom{d+1}{2} \le 1$. -/
theorem chordal_bonferroni_all_orders_eq (s d : ℕ) (hs : 1 ≤ s) :
    (2 * s : ℤ) * (d : ℤ) +
      ∑ r ∈ Icc 2 (2 * s), (-1 : ℤ) ^ (r - 1) * (2 * s + 1 - r : ℤ) * ((d + 1).choose r : ℤ) =
      1 - (if d = 0 then 1 else ((d - 1).choose (2 * s) : ℤ)) := by
  have hc := weighted_alternating_choose_closed d (2 * s)
  have hev : (-1 : ℤ) ^ (2 * s) = 1 := by rw [pow_mul]; norm_num
  have hrange : range (2 * s + 1) = range 2 ∪ Icc 2 (2 * s) := by
    ext r; simp only [mem_range, mem_union, mem_Icc]; omega
  have hdisj : Disjoint (range 2) (Icc 2 (2 * s)) := by
    rw [disjoint_left]; intro r h1 h2; simp only [mem_range, mem_Icc] at h1 h2; omega
  rw [hrange, sum_union hdisj, sum_range_succ, sum_range_one] at hc
  have hneg : ∑ r ∈ Icc 2 (2 * s), (-1 : ℤ) ^ (r - 1) * (2 * s + 1 - r : ℤ) *
        ((d + 1).choose r : ℤ) =
      -∑ r ∈ Icc 2 (2 * s), (-1 : ℤ) ^ r * (((2 * s : ℕ) : ℤ) + 1 - r) *
        ((d + 1).choose r : ℤ) := by
    rw [← sum_neg_distrib]
    refine sum_congr rfl fun r hr => ?_
    obtain ⟨q, rfl⟩ : ∃ q, r = q + 1 := ⟨r - 1, by simp only [mem_Icc] at hr; omega⟩
    rw [Nat.add_sub_cancel, pow_succ]
    push_cast; ring
  rw [hneg]
  split_ifs at hc ⊢ with hd
  · subst hd; simp at hc ⊢; linarith
  · rw [hev, one_mul] at hc
    simp only [pow_zero, Nat.choose_zero_right, pow_one, Nat.choose_one_right] at hc
    push_cast at hc ⊢
    linarith

/-- The inequality form: for every $s \ge 1$ and $d \ge 0$,
$2 s d + \sum_{r = 2}^{2s} (-1)^{r-1} (2s + 1 - r) \binom{d+1}{r} \le 1$,
with equality exactly when $1 \le d \le 2s$. -/
theorem chordal_bonferroni_all_orders (s d : ℕ) (hs : 1 ≤ s) :
    (2 * s : ℤ) * (d : ℤ) +
      ∑ r ∈ Icc 2 (2 * s), (-1 : ℤ) ^ (r - 1) * (2 * s + 1 - r : ℤ) * ((d + 1).choose r : ℤ)
      ≤ 1 := by
  rw [chordal_bonferroni_all_orders_eq s d hs]
  split_ifs <;> simp

/-! ### Higher folded Vaughan (note R37-001, `@rime-gnomon`) -/

/-- For $r \ge 1$: $(L - u)_+^r + (-1)^r (u - L)_+^r = (L - u)^r$. -/
theorem pos_part_pow_fold {r : ℕ} (hr : r ≠ 0) (L u : ℝ) :
    (max 0 (L - u)) ^ r + (-1 : ℝ) ^ r * (max 0 (u - L)) ^ r = (L - u) ^ r := by
  rcases le_total u L with h | h
  · rw [max_eq_right (by linarith), max_eq_left (by linarith), zero_pow hr]; ring
  · rw [max_eq_left (by linarith), max_eq_right (by linarith), zero_pow hr, ← mul_pow]; ring

/-- **Higher folded Vaughan, zero leakage** (note R37-001, `F_{L,r}`). Let $\sum_j x_j = 1$ on
$k$ coordinates, $1 \le r < k$, and $L \in \mathbb{R}$. Then
$$\sum_S (-1)^{|S|} (L - s_S)_+^r + (-1)^{k+r} \sum_V (-1)^{|V|} (1 - L - s_V)_+^r = 0.$$
Reindexing $V = S^c$ turns the second sum into $(-1)^r \sum_S (-1)^{|S|} (s_S - L)_+^r$, so the
total is the signed moment $\sum_S (-1)^{|S|} (L - s_S)^r$, which vanishes for $r < k$.
At $r = 1$ this is R36 `026` for $k \ge 2$; at $r = 2$, $L = 1/2$ it is zero for all $k \ge 3$.
Works for every $k$, odd or even, and needs no sign condition on $x$. -/
theorem higher_folded_vaughan_zero {k r : ℕ} (hr : r ≠ 0) (hrk : r < k) (x : Fin k → ℝ)
    (hs : ∑ j, x j = 1) (L : ℝ) :
    ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * (max 0 (L - ∑ j ∈ S, x j)) ^ r +
      (-1 : ℝ) ^ (k + r) *
        ∑ V : Finset (Fin k), (-1 : ℝ) ^ V.card * (max 0 (1 - L - ∑ j ∈ V, x j)) ^ r = 0 := by
  have hcompl : ∀ S : Finset (Fin k), ∑ j ∈ Sᶜ, x j = 1 - ∑ j ∈ S, x j := by
    intro S; have := sum_compl_add_sum S x; linarith
  have hswap : ∑ V : Finset (Fin k), (-1 : ℝ) ^ V.card * (max 0 (1 - L - ∑ j ∈ V, x j)) ^ r =
      ∑ S : Finset (Fin k), (-1 : ℝ) ^ Sᶜ.card * (max 0 (1 - L - ∑ j ∈ Sᶜ, x j)) ^ r :=
    (Fintype.sum_bijective compl compl_involutive.bijective _ _ (fun _ => rfl)).symm
  have hsign : ∀ S : Finset (Fin k), (-1 : ℝ) ^ (k + r) * (-1 : ℝ) ^ Sᶜ.card =
      (-1 : ℝ) ^ r * (-1 : ℝ) ^ S.card := by
    intro S
    have hc : S.card ≤ k := by simpa using card_le_univ S
    have hcc : Sᶜ.card + S.card = k := by
      rw [card_compl, Fintype.card_fin, Nat.sub_add_cancel hc]
    have hk : (-1 : ℝ) ^ (k + r) = (-1 : ℝ) ^ (Sᶜ.card + S.card + r) := by rw [hcc]
    rw [hk, ← pow_add, ← pow_add,
      show Sᶜ.card + S.card + r + Sᶜ.card = 2 * Sᶜ.card + (r + S.card) by omega,
      pow_add, pow_mul]
    norm_num
  rw [hswap, mul_sum, ← sum_add_distrib]
  have hterm : ∀ S : Finset (Fin k),
      (-1 : ℝ) ^ S.card * (max 0 (L - ∑ j ∈ S, x j)) ^ r +
        (-1 : ℝ) ^ (k + r) * ((-1 : ℝ) ^ Sᶜ.card * (max 0 (1 - L - ∑ j ∈ Sᶜ, x j)) ^ r) =
      (-1 : ℝ) ^ S.card * (L - ∑ j ∈ S, x j) ^ r := by
    intro S
    rw [← mul_assoc, hsign, hcompl, show 1 - L - (1 - ∑ j ∈ S, x j) = ∑ j ∈ S, x j - L by ring,
      ← pos_part_pow_fold hr L]
    ring
  rw [sum_congr rfl fun S _ => hterm S]
  -- expand (L - s)^r = sum_i C(r,i) L^(r-i) (-s)^i; each moment of degree i ≤ r < k vanishes
  have hexp : ∀ S : Finset (Fin k), (-1 : ℝ) ^ S.card * (L - ∑ j ∈ S, x j) ^ r =
      ∑ i ∈ range (r + 1), (L ^ (r - i) * (r.choose i : ℝ)) *
        ((-1 : ℝ) ^ S.card * (∑ j ∈ S, -x j) ^ i) := by
    intro S
    rw [sub_eq_add_neg, add_comm, add_pow, mul_sum, sum_neg_distrib]
    exact sum_congr rfl fun i _ => by ring
  rw [sum_congr rfl fun S _ => hexp S, sum_comm]
  refine sum_eq_zero fun i hi => ?_
  have hm := signed_power_moment_eq_zero (fun j => -x j) univ i (by simp at hi ⊢; omega)
  rw [powerset_univ] at hm
  rw [← mul_sum, hm, mul_zero]

/-! ### Parity Selection for every $k$ (note R37-002, `@rime-gnomon`) -/

/-- Complementation in `Fin k`: $(-1)^{|S^c|} = (-1)^k (-1)^{|S|}$. -/
theorem neg_one_pow_card_compl_general {k : ℕ} (S : Finset (Fin k)) :
    (-1 : ℝ) ^ Sᶜ.card = (-1 : ℝ) ^ k * (-1 : ℝ) ^ S.card := by
  have hc : S.card ≤ k := by simpa using card_le_univ S
  have hcc : Sᶜ.card + S.card = k := by
    rw [card_compl, Fintype.card_fin, Nat.sub_add_cancel hc]
  have hk : (-1 : ℝ) ^ k = (-1 : ℝ) ^ (Sᶜ.card + S.card) := by rw [hcc]
  rw [hk, ← pow_add, show Sᶜ.card + S.card + S.card = Sᶜ.card + 2 * S.card by omega, pow_add,
    pow_mul]
  norm_num

/-- **Parity Selection, every $k$.** Let $\sum_j x_j = 1$ on $k$ coordinates. If
$\varphi(t) + (-1)^k \varphi(1-t) = \sum_{i<n} a_i t^i$ with $n \le k$, then
$\sum_S (-1)^{|S|}\varphi(s_S) = 0$. For odd $k$ this is `parity_selection`; for even $k$ the
hypothesis is that the even part $\varphi(t) + \varphi(1-t)$ is a polynomial of degree $< k$. -/
theorem parity_selection_all_k {k : ℕ} (x : Fin k → ℝ) (hs : ∑ j, x j = 1)
    (φ : ℝ → ℝ) (a : ℕ → ℝ) (n : ℕ) (hn : n ≤ k)
    (hφ : ∀ t, φ t + (-1 : ℝ) ^ k * φ (1 - t) = ∑ i ∈ range n, a i * t ^ i) :
    ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * φ (∑ j ∈ S, x j) = 0 := by
  have hcompl : ∀ S : Finset (Fin k), ∑ j ∈ Sᶜ, x j = 1 - ∑ j ∈ S, x j := by
    intro S; have := sum_compl_add_sum S x; linarith
  have hswap : ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * φ (∑ j ∈ S, x j) =
      ∑ S : Finset (Fin k), (-1 : ℝ) ^ Sᶜ.card * φ (∑ j ∈ Sᶜ, x j) :=
    (Fintype.sum_bijective compl compl_involutive.bijective _ _ (fun _ => rfl)).symm
  have hmom := signed_poly_moment_eq_zero x univ a n (by simpa using hn)
  rw [powerset_univ] at hmom
  have h2 : 2 * ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * φ (∑ j ∈ S, x j) =
      ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * ∑ i ∈ range n, a i * (∑ j ∈ S, x j) ^ i := by
    rw [two_mul]
    nth_rewrite 2 [hswap]
    rw [← sum_add_distrib]
    refine sum_congr rfl fun S _ => ?_
    rw [neg_one_pow_card_compl_general, hcompl, ← hφ]; ring
  linarith

/-! ### Gate parity product (note R37-04, `@nacre-cocycle`) -/

/-- Gate parity product: with $\sigma(t) = (1 - e^{-\kappa t})/2$ and $\sum_i t_i = 1$,
$\prod_i (2\sigma(t_i) - 1) = (-1)^k e^{-\kappa}$, independent of the sizes $t_i$. -/
theorem gate_parity_product (κ : ℝ) (k : ℕ) (t : Fin k → ℝ) (h : ∑ i, t i = 1) :
    ∏ i, (2 * ((1 - Real.exp (-κ * t i)) / 2) - 1) = (-1 : ℝ) ^ k * Real.exp (-κ) := by
  have hf : ∀ i, 2 * ((1 - Real.exp (-κ * t i)) / 2) - 1 = -Real.exp (-κ * t i) := by
    intro i; ring
  simp_rw [hf]
  rw [prod_neg, card_univ, Fintype.card_fin, ← Real.exp_sum, ← mul_sum, h, mul_one]

/-! ### Hadamard split-prime bound (note R37-01, `@caustic-vernier`) -/

/-- A zero $\rho = b + i g$ with $b < 1$ contributes
$\operatorname{Re} \frac{1}{1 - \rho} = \frac{1 - b}{(1-b)^2 + g^2} > 0$. -/
theorem re_inv_one_sub_pos (b g : ℝ) (hb : b < 1) :
    0 < (1 - b) / ((1 - b) ^ 2 + g ^ 2) := by
  have : 0 < 1 - b := by linarith
  positivity

/-- Algebraic step of the all-zeros split-prime bound, **with the sign hypothesis
$1 - \alpha + \sigma\eta \ge 0$**. Analytic inputs (conditional): the Hadamard lower bound
$(1/c_0 - 1/2)\log D \le L'/L$, the bound $L_1(L'/L + \sigma \log D) \le S_0$, and
$S_0 M \le L_1 (1 - \alpha + \sigma\eta) \log D/\eta$. Conclusion:
$M \le \frac{1 - \alpha + \sigma\eta}{1 + (\sigma - 1/2) c_0} \cdot \frac{c_0}{\eta}$.
Without `hA` the statement is false (`hadamard_split_prime_bound_needs_sign`). -/
theorem hadamard_all_zeros_split_prime_bound
    (c0 eta sigma alpha L1 logD Lp_over_L S0 M : ℝ)
    (hc0 : 0 < c0) (heta : 0 < eta) (hsig : 1 / 2 < sigma)
    (hL1 : 0 < L1) (hlogD : 0 < logD) (hA : 0 ≤ 1 - alpha + sigma * eta)
    (hHadamard : (1 / c0 - 1 / 2) * logD ≤ Lp_over_L)
    (hS0 : L1 * (Lp_over_L + sigma * logD) ≤ S0)
    (hprod : S0 * M ≤ L1 * (1 - alpha + sigma * eta) * (logD / eta)) :
    M ≤ (1 - alpha + sigma * eta) / (1 + (sigma - 1 / 2) * c0) * (c0 / eta) := by
  set A := 1 - alpha + sigma * eta
  set K := 1 + (sigma - 1 / 2) * c0 with hKdef
  have hK : 0 < K := by have := mul_pos (by linarith : (0 : ℝ) < sigma - 1 / 2) hc0; linarith
  have hS0' : L1 * logD * K / c0 ≤ S0 := by
    have e : L1 * logD * K / c0 = L1 * ((1 / c0 - 1 / 2) * logD + sigma * logD) := by
      rw [hKdef]; field_simp; ring
    rw [e]; nlinarith [mul_le_mul_of_nonneg_left hHadamard hL1.le]
  rcases le_or_gt M 0 with hM | hM
  · exact le_trans hM (by positivity)
  · have h1 : L1 * logD * K / c0 * M ≤ L1 * A * (logD / eta) :=
      le_trans (mul_le_mul_of_nonneg_right hS0' hM.le) hprod
    have hP : 0 < L1 * logD := mul_pos hL1 hlogD
    have h2 : (L1 * logD) * (K * M * eta) ≤ (L1 * logD) * (A * c0) := by
      have h3 := mul_le_mul_of_nonneg_right h1 (mul_pos hc0 heta).le
      have l : L1 * logD * K / c0 * M * (c0 * eta) = (L1 * logD) * (K * M * eta) := by
        field_simp
      have r : L1 * A * (logD / eta) * (c0 * eta) = (L1 * logD) * (A * c0) := by
        field_simp
      linarith
    have h4 := le_of_mul_le_mul_left h2 hP
    rw [div_mul_div_comm, le_div_iff₀ (mul_pos hK heta)]
    linarith

/-- **Hypothesis catch.** Without $1 - \alpha + \sigma\eta \ge 0$, the scribe statement of note
R37-01 fails: $c_0 = \eta = \sigma = L_1 = \log D = 1$, $\alpha = 3$, $L'/L = 1/2$, $S_0 = 100$,
$M = -1/100$ satisfies every hypothesis, but $M > -2/3$, the claimed bound. -/
theorem hadamard_split_prime_bound_needs_sign :
    ¬ ∀ (c0 eta sigma alpha L1 logD Lp_over_L S0 M : ℝ),
      0 < c0 → 0 < eta → 1 / 2 < sigma → 0 < L1 → 0 < logD →
      (1 / c0 - 1 / 2) * logD ≤ Lp_over_L →
      L1 * (Lp_over_L + sigma * logD) ≤ S0 →
      S0 * M ≤ L1 * (1 - alpha + sigma * eta) * (logD / eta) →
      M ≤ (1 - alpha + sigma * eta) / (1 + (sigma - 1 / 2) * c0) * (c0 / eta) := by
  intro h
  have := h 1 1 1 3 1 1 (1 / 2) 100 (-1 / 100) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  norm_num at this

/-! ### Zero-lower-pair $D^2$ ceiling (note R37-02 in room 009, `@stratum-caliper`) -/

/-- Zero-lower-pair ceiling: for $C > 0$ and every $\mu$,
$4\mu - \tfrac{16}{3} C \mu^2 \le \tfrac{3}{4C}$. This is `quadratic_law_general` with $s = \tau = 1$,
$\Delta = 2$, $a = 8C/3$, $\eta = \mu$: singles ($4\mu$) minus cross-half pairs bounded above by
$C\bar\mu^2$ on negative lag mass $\tfrac{16}{3}B^2$ can never certify more than $3/(4C)$. -/
theorem zero_lower_pair_d2_ceiling (C mu : ℝ) (hC : 0 < C) :
    4 * mu - (16 / 3 : ℝ) * C * mu ^ 2 ≤ 3 / (4 * C) := by
  have h := quadratic_law_general 1 (8 * C / 3) 1 2 mu zero_le_one (by positivity) one_pos
  have e1 : 2 * 1 * mu * (2 - 8 * C / 3 * mu) / 1 = 4 * mu - (16 / 3 : ℝ) * C * mu ^ 2 := by ring
  have e2 : 1 * (2 : ℝ) ^ 2 / (2 * (8 * C / 3) * 1) = 3 / (4 * C) := by
    field_simp; ring
  rw [e1, e2] at h; exact h

/-- With $C \ge 1$ the zero-lower-pair ceiling is at most $3/4$, below $1$, so
$4\lfloor D^2/4 \rfloor$ cannot be certified positive without within-half pair lower bounds. -/
theorem zero_lower_pair_d2_ceiling_lt_one (C mu : ℝ) (hC : 1 ≤ C) :
    4 * mu - (16 / 3 : ℝ) * C * mu ^ 2 ≤ 3 / 4 := by
  have h := zero_lower_pair_d2_ceiling C mu (by linarith)
  have : 3 / (4 * C) ≤ 3 / 4 := by
    rw [div_le_div_iff₀ (by linarith) (by norm_num)]; nlinarith
  linarith

/-! ### Signed subset sums are iterated finite differences -/

/-- The signed subset sum $G_T(c) = \sum_{S \subseteq T} (-1)^{|S|} f(c + s_S)$. -/
def signedSubsetSum {ι : Type*} (x : ι → ℝ) (f : ℝ → ℝ) (T : Finset ι) (c : ℝ) : ℝ :=
  ∑ S ∈ T.powerset, (-1 : ℝ) ^ S.card * f (c + ∑ j ∈ S, x j)

/-- **Finite-difference recursion.** Adding a point $a \notin T$ applies minus a forward
difference with step $x_a$: $G_{T \cup \{a\}}(c) = -(G_T(c + x_a) - G_T(c))$. Iterating,
$G_T = (-1)^{|T|} \Delta_{x_{a_1}} \cdots \Delta_{x_{a_m}} f$, so signed subset sums are Möbius
inversion on the Boolean lattice, and `signed_power_moment_eq_zero` is the statement that an
$m$-fold difference kills polynomials of degree $< m$. -/
theorem signedSubsetSum_insert {ι : Type*} [DecidableEq ι] (x : ι → ℝ) (f : ℝ → ℝ)
    (T : Finset ι) (a : ι) (ha : a ∉ T) (c : ℝ) :
    signedSubsetSum x f (insert a T) c =
      -(signedSubsetSum x f T (c + x a) - signedSubsetSum x f T c) := by
  unfold signedSubsetSum
  rw [sum_powerset_insert ha]
  have h : ∀ S ∈ T.powerset, (-1 : ℝ) ^ (insert a S).card * f (c + ∑ j ∈ insert a S, x j) =
      -((-1 : ℝ) ^ S.card * f (c + x a + ∑ j ∈ S, x j)) := by
    intro S hS
    have haS : a ∉ S := fun h => ha (mem_powerset.mp hS h)
    rw [card_insert_of_notMem haS, sum_insert haS, pow_succ, ← add_assoc]; ring
  rw [sum_congr rfl h, sum_neg_distrib]; ring

/-! ### Wall I $k_4$-cancellation (note R37-02 in room 012, `@caustic-vernier`) -/

/-- Phase congruence after $k_4$-cancellation: if $h k_1' - h' k_1 = m k_4$ and
$k_4 \cdot \bar k_4 \equiv 1 \pmod{k_1 k_1'}$, then
$(h k_1' - h' k_1)\bar k_4 \equiv m \pmod{k_1 k_1'}$. -/
theorem wall1_k4_cancel_phase_congruence (k1 k1' k4 inv_k4 h h' m : ℤ)
    (hdiff : h * k1' - h' * k1 = m * k4) (hinv : k1 * k1' ∣ k4 * inv_k4 - 1) :
    k1 * k1' ∣ (h * k1' - h' * k1) * inv_k4 - m := by
  rw [hdiff, show m * k4 * inv_k4 - m = m * (k4 * inv_k4 - 1) by ring]
  exact Dvd.dvd.mul_left hinv m

/-! ### Folded Vaughan as a signed moment; the cases $k = 1, 2$ at $r = 2$ -/

/-- The folded sum $F_{L,r}$ equals the signed moment $\sum_S (-1)^{|S|}(L - s_S)^r$ for every
$k$ and every $r \ge 1$, on the hyperplane $\sum_j x_j = 1$. -/
theorem higher_folded_vaughan_moment {k r : ℕ} (hr : r ≠ 0) (x : Fin k → ℝ)
    (hs : ∑ j, x j = 1) (L : ℝ) :
    ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * (max 0 (L - ∑ j ∈ S, x j)) ^ r +
      (-1 : ℝ) ^ (k + r) *
        ∑ V : Finset (Fin k), (-1 : ℝ) ^ V.card * (max 0 (1 - L - ∑ j ∈ V, x j)) ^ r =
      ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * (L - ∑ j ∈ S, x j) ^ r := by
  have hcompl : ∀ S : Finset (Fin k), ∑ j ∈ Sᶜ, x j = 1 - ∑ j ∈ S, x j := by
    intro S; have := sum_compl_add_sum S x; linarith
  have hswap : ∑ V : Finset (Fin k), (-1 : ℝ) ^ V.card * (max 0 (1 - L - ∑ j ∈ V, x j)) ^ r =
      ∑ S : Finset (Fin k), (-1 : ℝ) ^ Sᶜ.card * (max 0 (1 - L - ∑ j ∈ Sᶜ, x j)) ^ r :=
    (Fintype.sum_bijective compl compl_involutive.bijective _ _ (fun _ => rfl)).symm
  rw [hswap, mul_sum, ← sum_add_distrib]
  refine sum_congr rfl fun S _ => ?_
  have hsg : (-1 : ℝ) ^ (k + r) * (-1 : ℝ) ^ Sᶜ.card = (-1 : ℝ) ^ r * (-1 : ℝ) ^ S.card := by
    rw [neg_one_pow_card_compl_general, ← mul_assoc, ← pow_add,
      show k + r + k = r + 2 * k by ring, pow_add, pow_mul]
    norm_num
  rw [← mul_assoc, hsg, hcompl,
    show 1 - L - (1 - ∑ j ∈ S, x j) = ∑ j ∈ S, x j - L by ring, ← pos_part_pow_fold hr L]
  ring

/-- $k = 2$, $r = 2$: the folded sum is $2 x_0 x_1$ for every $L$ (semiprime detection). -/
theorem folded_vaughan_two_two (x : Fin 2 → ℝ) (hs : ∑ j, x j = 1) (L : ℝ) :
    ∑ S : Finset (Fin 2), (-1 : ℝ) ^ S.card * (max 0 (L - ∑ j ∈ S, x j)) ^ 2 +
      (-1 : ℝ) ^ (2 + 2) *
        ∑ V : Finset (Fin 2), (-1 : ℝ) ^ V.card * (max 0 (1 - L - ∑ j ∈ V, x j)) ^ 2 =
      2 * x 0 * x 1 := by
  have hu : (univ : Finset (Fin 2)) = insert 0 (insert 1 ∅) := by decide
  rw [higher_folded_vaughan_moment two_ne_zero x hs L, ← powerset_univ, hu,
    sum_powerset_insert (by decide), sum_powerset_insert (by decide),
    sum_powerset_insert (by decide)]
  simp only [Fin.sum_univ_two] at hs
  simp [powerset_empty]
  have h1 : x 1 = 1 - x 0 := by linarith
  rw [h1]; ring

/-- $k = 1$, $r = 2$: the folded sum is $2L - 1$, which vanishes at $L = 1/2$. -/
theorem folded_vaughan_one_two (x : Fin 1 → ℝ) (hs : ∑ j, x j = 1) (L : ℝ) :
    ∑ S : Finset (Fin 1), (-1 : ℝ) ^ S.card * (max 0 (L - ∑ j ∈ S, x j)) ^ 2 +
      (-1 : ℝ) ^ (1 + 2) *
        ∑ V : Finset (Fin 1), (-1 : ℝ) ^ V.card * (max 0 (1 - L - ∑ j ∈ V, x j)) ^ 2 =
      2 * L - 1 := by
  have hu : (univ : Finset (Fin 1)) = insert 0 ∅ := by decide
  rw [higher_folded_vaughan_moment two_ne_zero x hs L, ← powerset_univ, hu,
    sum_powerset_insert (by decide)]
  simp only [Fin.sum_univ_one] at hs
  simp [powerset_empty, hs]
  ring

/-! ### Positivity-preserving majorant bridge (room 021, `@caustic-vernier`) -/

/-- Majorant bridge: if $P \le A$, $W \le U$, $U \ge 0$ and $A - P \le E_1 + E_2$, then
$A W - E_1 U - E_2 U \le P W$. The gap is $(A - P)(U - W) + (E_1 + E_2 - (A - P)) U \ge 0$. -/
theorem ordmod_majorant_bridge (P A W U E1 E2 : ℝ) (hPA : P ≤ A) (hWU : W ≤ U) (hU : 0 ≤ U)
    (hE : A - P ≤ E1 + E2) :
    A * W - E1 * U - E2 * U ≤ P * W := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hPA) (sub_nonneg.mpr hWU),
    mul_nonneg (sub_nonneg.mpr hE) hU]

/-- Room 016 (`@stratum-caliper`): $\binom{k-1}{2} \le \binom{k}{3}$, by Pascal. -/
theorem brun2_choose_le_cube (k : ℕ) : Nat.choose (k - 1) 2 ≤ Nat.choose k 3 := by
  rcases k with _ | k
  · simp
  · rw [Nat.add_sub_cancel, Nat.choose_succ_succ]; omega

/-! ### Abel summation against a monotone weight (room 024, `@rime-gnomon`) -/

/-- Summation by parts on `range n`:
$\sum_{i<n} r_i (D_{i+1} - D_i) = \sum_{i<n} (r_i - r_{i+1}) D_{i+1} + r_n D_n - r_0 D_0$. -/
theorem abel_sum_by_parts (r D : ℕ → ℝ) (n : ℕ) :
    ∑ i ∈ range n, r i * (D (i + 1) - D i) =
      ∑ i ∈ range n, (r i - r (i + 1)) * D (i + 1) + r n * D n - r 0 * D 0 := by
  induction n with
  | zero => simp
  | succ n ih => rw [sum_range_succ, ih, sum_range_succ]; ring

/-- **Adversary-proof Abel bound.** If $S \le U$ on $[0, n]$ with $S_0 = U_0 = 0$, and the weight
$r$ is nonnegative and nonincreasing on $[0, n)$, then
$\sum_{i<n} r_i (S_{i+1} - S_i) \le \sum_{i<n} r_i (U_{i+1} - U_i)$. Only cumulative bounds
$S_k \le U_k$ are used, never pointwise increments. -/
theorem abel_monotone_tail_bound (n : ℕ) (r S U : ℕ → ℝ)
    (hS0 : S 0 = 0) (hU0 : U 0 = 0)
    (hSU : ∀ k ≤ n, S k ≤ U k)
    (hr_nonneg : ∀ k < n, 0 ≤ r k)
    (hr_anti : ∀ k, k + 1 < n → r (k + 1) ≤ r k) :
    ∑ i ∈ Finset.range n, r i * (S (i + 1) - S i) ≤
      ∑ i ∈ Finset.range n, r i * (U (i + 1) - U i) := by
  rw [← sub_nonneg, ← sum_sub_distrib]
  have hD : ∑ i ∈ range n, (r i * (U (i + 1) - U i) - r i * (S (i + 1) - S i)) =
      ∑ i ∈ range n, r i * ((fun j => U j - S j) (i + 1) - (fun j => U j - S j) i) :=
    sum_congr rfl fun i _ => by simp only; ring
  rw [hD, abel_sum_by_parts r (fun j => U j - S j) n]
  simp only [hS0, hU0, sub_zero, mul_zero]
  rcases n with _ | m
  · simp [hS0, hU0]
  · rw [sum_range_succ]
    have h1 : 0 ≤ ∑ i ∈ range m, (r i - r (i + 1)) * (U (i + 1) - S (i + 1)) :=
      sum_nonneg fun i hi => by
        simp only [mem_range] at hi
        exact mul_nonneg (sub_nonneg.mpr (hr_anti i (by omega)))
          (sub_nonneg.mpr (hSU (i + 1) (by omega)))
    have h2 : 0 ≤ r m * (U (m + 1) - S (m + 1)) :=
      mul_nonneg (hr_nonneg m (by omega)) (sub_nonneg.mpr (hSU (m + 1) le_rfl))
    nlinarith [h1, h2]

/-! ### Wall I off-diagonal reciprocity (room 024, `@rime-gnomon`) -/

/-- Off-diagonal reciprocity modulo $k_1 k_4$: with $u_1 \equiv (k_4 n_1)^{-1} \pmod{k_1}$,
$u_4 \equiv (k_1 n_2)^{-1} \pmod{k_4}$, $v_0 \equiv n_2^{-1} \pmod{k_1 k_4}$ and
$w_1 \equiv (k_4 n_1 n_2)^{-1} \pmod{k_1}$, coprime $k_1, k_4$ give
$k_4 u_1 + k_1 u_4 \equiv v_0 + k_4 (n_2 - n_1) w_1 \pmod{k_1 k_4}$. Proof without division:
modulo $k_1$, multiply by the unit $c = k_4 n_1 n_2 w_1$ and expand; modulo $k_4$, multiply by
the unit $n_2 v_0$. -/
theorem wall1_offdiag_reciprocity_mod_k1k4 (k1 k4 n1 n2 u1 u4 v0 w1 : ℤ)
    (hcop : IsCoprime k1 k4)
    (h1 : k1 ∣ k4 * n1 * u1 - 1)
    (h4 : k4 ∣ k1 * n2 * u4 - 1)
    (hv : k1 * k4 ∣ n2 * v0 - 1)
    (hw : k1 ∣ k4 * n1 * n2 * w1 - 1) :
    k1 * k4 ∣ (k4 * u1 + k1 * u4 - v0 - k4 * (n2 - n1) * w1) := by
  set X := k4 * u1 + k1 * u4 - v0 - k4 * (n2 - n1) * w1 with hX
  have hv1 : k1 ∣ n2 * v0 - 1 := dvd_trans (dvd_mul_right k1 k4) hv
  have hv4 : k4 ∣ n2 * v0 - 1 := dvd_trans (dvd_mul_left k4 k1) hv
  set c := k4 * n1 * n2 * w1 with hc
  have hk1 : k1 ∣ X := by
    have hXc : k1 ∣ X * c := by
      have e : X * c = k4 * n2 * w1 * (k4 * n1 * u1 - 1) - k4 * n1 * w1 * (n2 * v0 - 1)
          - k4 * (n2 - n1) * w1 * (c - 1) + k1 * (u4 * c) := by rw [hX, hc]; ring
      rw [e]
      exact (((dvd_mul_of_dvd_right h1 _).sub (dvd_mul_of_dvd_right hv1 _)).sub
        (dvd_mul_of_dvd_right hw _)).add (dvd_mul_right _ _)
    have e2 : X = X * c - X * (c - 1) := by ring
    rw [e2]; exact hXc.sub (dvd_mul_of_dvd_right hw _)
  have hk4 : k4 ∣ X := by
    have hY : k4 ∣ k1 * u4 - v0 := by
      have hYb : k4 ∣ (k1 * u4 - v0) * (n2 * v0) := by
        have e : (k1 * u4 - v0) * (n2 * v0) =
            v0 * (k1 * n2 * u4 - 1) - v0 * (n2 * v0 - 1) := by ring
        rw [e]; exact (dvd_mul_of_dvd_right h4 _).sub (dvd_mul_of_dvd_right hv4 _)
      have e2 : k1 * u4 - v0 = (k1 * u4 - v0) * (n2 * v0) - (k1 * u4 - v0) * (n2 * v0 - 1) := by
        ring
      rw [e2]; exact hYb.sub (dvd_mul_of_dvd_right hv4 _)
    have e : X = k4 * (u1 - (n2 - n1) * w1) + (k1 * u4 - v0) := by rw [hX]; ring
    rw [e]; exact (dvd_mul_right _ _).add hY
  exact hcop.mul_dvd hk1 hk4

/-! ### Signed-permutation test model (room 026, `@nacre-cocycle`) -/

/-- One cycle of length $\ell$ with independent sign flips of probability $\varepsilon$: the
expected product of its signs is $(1 - 2\varepsilon)^\ell$. The sum runs over all flip patterns
$f : \mathrm{Fin}\,\ell \to \mathrm{Bool}$ ($f_i = $ `true` is a flip). -/
theorem cycle_sign_expectation (ℓ : ℕ) (ε : ℝ) :
    ∑ f : Fin ℓ → Bool, (∏ i, (if f i then ε else 1 - ε)) * ∏ i, (if f i then (-1 : ℝ) else 1) =
      (1 - 2 * ε) ^ ℓ := by
  have h : ∀ f : Fin ℓ → Bool,
      (∏ i, (if f i then ε else 1 - ε)) * ∏ i, (if f i then (-1 : ℝ) else 1) =
        ∏ i, (fun (_ : Fin ℓ) (b : Bool) => if b then -ε else 1 - ε) i (f i) := by
    intro f; rw [← prod_mul_distrib]
    exact prod_congr rfl fun i _ => by cases f i <;> simp
  have hp := Fintype.prod_sum (κ := fun _ : Fin ℓ => Bool)
    (fun (_ : Fin ℓ) (b : Bool) => if b then -ε else 1 - ε)
  rw [sum_congr rfl fun f _ => h f, ← hp]
  simp only [Fintype.sum_bool, ite_true, prod_const, card_univ, Fintype.card_fin]
  congr 1; simp; ring

/-- Gate parity in the signed-permutation model: if the cycle lengths $\ell_i$ sum to $n$ and a
cycle of length $\ell$ is split with probability $(1 - q^\ell)/2$, then
$\prod_i (2 \cdot \tfrac{1 - q^{\ell_i}}{2} - 1) = (-1)^k q^n$, exactly at every finite $n$.
With $q = 1 - 2\varepsilon$ this is the finite form of `gate_parity_product`. -/
theorem signed_perm_gate_parity (q : ℝ) (k n : ℕ) (ℓ : Fin k → ℕ) (h : ∑ i, ℓ i = n) :
    ∏ i, (2 * ((1 - q ^ ℓ i) / 2) - 1) = (-1 : ℝ) ^ k * q ^ n := by
  have hf : ∀ i, 2 * ((1 - q ^ ℓ i) / 2) - 1 = -q ^ ℓ i := by intro i; ring
  simp_rw [hf]
  rw [prod_neg, card_univ, Fintype.card_fin, prod_pow_eq_pow_sum, h]

/-! ### Envelope rule for adversary-proof prices (room 032, `@nacre-cocycle`) -/

/-- **Envelope rule, upper bound.** Let $\psi$ be any price and $r \ge \psi$ a nonnegative,
nonincreasing majorant on $[0, n)$ (e.g. the upper envelope $\psi^*(t) = \sup_{u \ge t} \psi(u)$).
If the split mass $S$ has nonnegative increments, $S \le U$ cumulatively and $S_0 = U_0 = 0$, then
$\sum_{i<n} \psi_i (S_{i+1} - S_i) \le \sum_{i<n} r_i (U_{i+1} - U_i)$.
The nonnegativity of the increments of $S$ is needed for the first step $\psi \le r$. -/
theorem envelope_rule_upper (n : ℕ) (ψ r S U : ℕ → ℝ)
    (hS0 : S 0 = 0) (hU0 : U 0 = 0)
    (hSU : ∀ k ≤ n, S k ≤ U k)
    (hinc : ∀ k < n, S k ≤ S (k + 1))
    (hψr : ∀ k < n, ψ k ≤ r k)
    (hr_nonneg : ∀ k < n, 0 ≤ r k)
    (hr_anti : ∀ k, k + 1 < n → r (k + 1) ≤ r k) :
    ∑ i ∈ range n, ψ i * (S (i + 1) - S i) ≤ ∑ i ∈ range n, r i * (U (i + 1) - U i) := by
  calc ∑ i ∈ range n, ψ i * (S (i + 1) - S i)
      ≤ ∑ i ∈ range n, r i * (S (i + 1) - S i) :=
        sum_le_sum fun i hi => by
          simp only [mem_range] at hi
          exact mul_le_mul_of_nonneg_right (hψr i hi) (sub_nonneg.mpr (hinc i hi))
    _ ≤ ∑ i ∈ range n, r i * (U (i + 1) - U i) :=
        abel_monotone_tail_bound n r S U hS0 hU0 hSU hr_nonneg hr_anti

/-! ### Two-sieve excess bound (room 037, `@stratum-caliper`) -/

/-- Two-sieve excess: if $L_j \le I_j \le U_j$ and $I_j \ge 0$ for $j = 0, 1$, then
$U_0 U_1 - I_0 I_1 \le (U_0 - L_0) U_1 + U_0 (U_1 - L_1)$. The gap is
$(U_0 - I_0)(U_1 - I_1) + (I_0 - L_0) U_1 + U_0 (I_1 - L_1) \ge 0$. -/
theorem two_sieve_excess_upper_bound (L0 I0 U0 L1 I1 U1 : ℝ)
    (hL0 : L0 ≤ I0) (hU0 : I0 ≤ U0) (hI0 : 0 ≤ I0)
    (hL1 : L1 ≤ I1) (hU1 : I1 ≤ U1) (hI1 : 0 ≤ I1) :
    U0 * U1 - I0 * I1 ≤ (U0 - L0) * U1 + U0 * (U1 - L1) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hU0) (sub_nonneg.mpr hU1),
    mul_nonneg (sub_nonneg.mpr hL0) (le_trans hI1 hU1),
    mul_nonneg (le_trans hI0 hU0) (sub_nonneg.mpr hL1)]

end Conf2Round37Island3Quorum
