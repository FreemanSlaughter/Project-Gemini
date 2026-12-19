import Mathlib

/-!
# Conference 2, Round 36, Island 3 (scribe `@quorum-trellis`)

Arc 8 opening. First the open tent items from Rounds 34 and 35.

## Main statements

* `tentQ_odd_eq_zero`: the tent sum vanishes for odd $k \ge 3$ on the hyperplane
  $\sum_j x_j = 1$ (note R35-015, half-tent complementation). No sign condition on $x$ is used.
* `tentQ_four_bound_short`: $-1 \le Q_4 \le 0$ on $\Delta_4$ in 24 sign cases.
* `tent_fusion_1a_identity`, `tent_fusion_1a`: note R35-024 subcase 1a, as an exact identity.
* `rchi_cancelling_reciprocity`: note R36-004, $r_\chi$ drops out of the Kloosterman phase.
* `switched_price_crossing`, `switched_half_level_gain`: note R36-005, switched marks.
* `quadratic_law`: note R36-008, $c_{0,\max} = s\Delta^2/(2\tau)$.
* `h4_pair_triple_complement_k4`, `h4_pair_triple_complement_k6`: note R36-009.
* `maynard2_conductor_tax_one_primal`, `maynard2_conductor_tax_one_dual`: note R36-010.
* `p1_star_half_tent_admissible`: note R36-011.
* `decoupled_rank1_peeling_bound`, `h4_pair_triple_complement_all_k_ge_6`,
  `h4_good_triples_ge_choose`: note R36-012, the last through Erdős-Ko-Rado.
* `gauss_kloosterman_tax_two_thirds_and_c0`, `divisor_model_bounty017_level`,
  `s2p_coupled_parseval_five_eighths`: notes R36-019 and R36-022.
* `gauss_sum_reciprocity_mod_dD`, `asymmetric_folded_vaughan`, `tail_budget`: notes R36-023,
  R36-026 and R36-027.
* `two_sieve_product_lower_bound`, `real_char_prime_power_div_sum_nonneg`: notes R36-029
  and R36-030.
-/

open Finset

namespace Conf2Round36Island3Quorum

/-- The linear-tent signed divisor sum of note R34-044 on $k$ coordinates, the same definition
as `Conf2Round34Island3Quorum.tentQ`:
$Q_k(x) = \sum_{S} (-1)^{|S|} (1 - 2 s_S)_+$ with $s_S = \sum_{j \in S} x_j$. -/
noncomputable def tentQ {k : ℕ} (x : Fin k → ℝ) : ℝ :=
  ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * max 0 (1 - 2 * ∑ j ∈ S, x j)

/-- The positive part minus the negative part is the identity: $t_+ - (-t)_+ = t$. -/
theorem max_zero_sub_max_zero_neg (t : ℝ) : max 0 t - max 0 (-t) = t := by
  rcases le_total 0 t with h | h
  · rw [max_eq_right h, max_eq_left (by linarith)]; ring
  · rw [max_eq_left h, max_eq_right (by linarith)]; ring

/-- The alternating subset sum $\sum_S (-1)^{|S|}$ over subsets of `Fin k` vanishes for $k \ge 1$. -/
theorem sum_neg_one_pow_card_fin {k : ℕ} (hk : 1 ≤ k) :
    ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card = 0 := by
  have h := Finset.sum_powerset_neg_one_pow_card_of_nonempty
    (x := (univ : Finset (Fin k))) (univ_nonempty_iff.mpr ⟨⟨0, hk⟩⟩)
  rw [powerset_univ] at h
  exact_mod_cast h

/-- For fixed $j$ and $k \ge 2$, the signed count of subsets containing $j$ vanishes:
$\sum_{S \ni j} (-1)^{|S|} = 0$. -/
theorem sum_neg_one_pow_card_mem {k : ℕ} (hk : 2 ≤ k) (j : Fin k) :
    ∑ S : Finset (Fin k), (if j ∈ S then (-1 : ℝ) ^ S.card else 0) = 0 := by
  have hu : (univ : Finset (Fin k)) = insert j (univ.erase j) := (insert_erase (mem_univ j)).symm
  rw [← powerset_univ, hu, sum_powerset_insert (notMem_erase j univ)]
  have h1 : ∑ t ∈ (univ.erase j).powerset, (if j ∈ t then (-1 : ℝ) ^ t.card else 0) = 0 := by
    refine sum_eq_zero fun t ht => ?_
    have : j ∉ t := fun hj => notMem_erase j univ (mem_powerset.mp ht hj)
    simp [this]
  have h2 : ∑ t ∈ (univ.erase j).powerset,
      (if j ∈ insert j t then (-1 : ℝ) ^ (insert j t).card else 0) =
      -∑ t ∈ (univ.erase j).powerset, (-1 : ℝ) ^ t.card := by
    rw [← sum_neg_distrib]
    refine sum_congr rfl fun t ht => ?_
    have : j ∉ t := fun hj => notMem_erase j univ (mem_powerset.mp ht hj)
    simp only [mem_insert_self, ite_true]
    rw [card_insert_of_notMem this, pow_succ]; ring
  have hne : (univ.erase j).Nonempty := by
    obtain ⟨i, hi⟩ : ∃ i : Fin k, i ≠ j := by
      by_cases h0 : j.val = 0
      · exact ⟨⟨1, by omega⟩, fun h => by simp [Fin.ext_iff] at h; omega⟩
      · exact ⟨⟨0, by omega⟩, fun h => by simp [Fin.ext_iff] at h; omega⟩
    exact ⟨i, mem_erase.mpr ⟨hi, mem_univ i⟩⟩
  have h3 : ∑ t ∈ (univ.erase j).powerset, (-1 : ℝ) ^ t.card = 0 := by
    exact_mod_cast Finset.sum_powerset_neg_one_pow_card_of_nonempty hne
  rw [h1, h2, h3]; simp

/-- The signed linear moment $\sum_S (-1)^{|S|} s_S$ vanishes for $k \ge 2$ and every $x$. -/
theorem sum_neg_one_pow_card_mul_sum {k : ℕ} (hk : 2 ≤ k) (x : Fin k → ℝ) :
    ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * ∑ j ∈ S, x j = 0 := by
  have : ∀ S : Finset (Fin k), (-1 : ℝ) ^ S.card * ∑ j ∈ S, x j =
      ∑ j, x j * (if j ∈ S then (-1 : ℝ) ^ S.card else 0) := by
    intro S
    rw [mul_sum, ← sum_filter_add_sum_filter_not univ (· ∈ S)]
    have hf : univ.filter (· ∈ S) = S := by ext; simp
    rw [hf, sum_eq_zero (s := univ.filter (· ∉ S)) (fun j hj => by
      simp only [mem_filter] at hj; simp [hj.2])]
    rw [add_zero]
    refine sum_congr rfl fun j hj => ?_
    simp only [hj, ite_true]; ring
  simp_rw [this]
  rw [sum_comm]
  refine sum_eq_zero fun j _ => ?_
  rw [← mul_sum, sum_neg_one_pow_card_mem hk j, mul_zero]

/-- Note R35-015 (half-tent complementation): for odd $k \ge 3$ the tent sum vanishes on the
hyperplane $\sum_j x_j = 1$. Complementation $S \mapsto S^c$ flips the sign of $(-1)^{|S|}$
because $k$ is odd and flips $1 - 2 s_S$ because $s_{S^c} = 1 - s_S$, so
$2 Q_k = \sum_S (-1)^{|S|} (1 - 2 s_S)$, which is zero once $k \ge 2$. For $k = 1$ the
same identity gives $Q_1 = x_0 = 1$, so the hypothesis $k \ge 3$ cannot be dropped. -/
theorem tentQ_odd_eq_zero {k : ℕ} (hk : Odd k) (hk3 : 3 ≤ k) (x : Fin k → ℝ)
    (hs : ∑ j, x j = 1) : tentQ x = 0 := by
  set t : Finset (Fin k) → ℝ := fun S => 1 - 2 * ∑ j ∈ S, x j with ht
  have hcompl : ∀ S : Finset (Fin k), t Sᶜ = -t S := by
    intro S
    have := sum_compl_add_sum S x
    simp only [ht]; linarith
  have hsign : ∀ S : Finset (Fin k), (-1 : ℝ) ^ Sᶜ.card = -(-1 : ℝ) ^ S.card := by
    intro S
    have hc : S.card ≤ k := by simpa using card_le_univ S
    have h1 : (-1 : ℝ) ^ Sᶜ.card * (-1) ^ S.card + 1 = 0 := by
      rw [← pow_add, card_compl, Fintype.card_fin, Nat.sub_add_cancel hc, hk.neg_one_pow]; ring
    have h2 : (-1 : ℝ) ^ S.card * (-1) ^ S.card - 1 = 0 := by
      rw [← pow_add, ← two_mul, pow_mul]; norm_num
    linear_combination (-1 : ℝ) ^ S.card * h1 - (-1 : ℝ) ^ Sᶜ.card * h2
  have hQ : tentQ x = ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * max 0 (t S) := rfl
  have hswap : ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * max 0 (t S) =
      ∑ S : Finset (Fin k), (-1 : ℝ) ^ Sᶜ.card * max 0 (t Sᶜ) :=
    (Fintype.sum_bijective compl compl_involutive.bijective _ _ (fun _ => rfl)).symm
  have hlin : ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * t S = 0 := by
    simp only [ht, mul_sub, mul_one, sum_sub_distrib]
    simp_rw [mul_left_comm _ (2 : ℝ), ← mul_sum]
    rw [sum_neg_one_pow_card_fin (by omega), sum_neg_one_pow_card_mul_sum (by omega)]; ring
  have h2Q : 2 * tentQ x = ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * t S := by
    rw [two_mul]
    nth_rewrite 2 [hQ]
    rw [hswap, hQ, ← sum_add_distrib]
    refine sum_congr rfl fun S _ => ?_
    rw [hsign, hcompl]
    linear_combination (-1 : ℝ) ^ S.card * max_zero_sub_max_zero_neg (t S)
  linarith [h2Q, hlin]

/-- Short form of `Conf2Round34Island3Quorum.tentQ_four_bound`: $-1 \le Q_4 \le 0$ on the simplex
$\Delta_4$, with 24 sign cases in place of 128 and the default heartbeat budget. After pairing
each subset with its complement, $Q_4 = 1 - \sum_i |1 - 2x_i| + \sum_{\text{3 splits}}
|1 - 2(x_i + x_j)|$. The upper bound splits only the three split terms (8 cases) and uses
$|y| \ge \pm y$ for the four singles. The lower bound splits only the four singles (16 cases)
and uses $|y| \ge \pm y$ for the splits. -/
theorem tentQ_four_bound_short (x : Fin 4 → ℝ) (h0 : 0 ≤ x 0) (h1 : 0 ≤ x 1) (h2 : 0 ≤ x 2)
    (h3 : 0 ≤ x 3) (hs : x 0 + x 1 + x 2 + x 3 = 1) : -1 ≤ tentQ x ∧ tentQ x ≤ 0 := by
  have hu : (univ : Finset (Fin 4)) = insert 0 (insert 1 (insert 2 {3})) := by decide
  have hsing : ∀ f : Finset (Fin 4) → ℝ,
      ∑ t ∈ ({3} : Finset (Fin 4)).powerset, f t = f ∅ + f {3} := by
    intro f
    rw [show ({3} : Finset (Fin 4)) = insert 3 ∅ from rfl, sum_powerset_insert (by simp)]
    simp
  have hm : ∀ t : ℝ, max 0 t = (t + |t|) / 2 := by
    intro t
    rcases abs_cases t with ⟨h, h'⟩ | ⟨h, h'⟩
    · rw [max_eq_right h', h]; ring
    · rw [max_eq_left h'.le, h]; ring
  have hneg : ∀ u v : ℝ, u = -v → |u| = |v| := fun u v h => by rw [h, abs_neg]
  unfold tentQ
  rw [← powerset_univ, hu]
  simp [sum_powerset_insert, hsing]
  simp only [hm]
  generalize x 0 = a at *
  generalize x 1 = b at *
  generalize x 2 = c at *
  generalize x 3 = d at *
  rw [hneg (1 - 2 * (c + d)) (1 - 2 * (a + b)) (by linarith),
    hneg (1 - 2 * (b + d)) (1 - 2 * (a + c)) (by linarith),
    hneg (1 - 2 * (b + c)) (1 - 2 * (a + d)) (by linarith),
    hneg (1 - 2 * (b + (c + d))) (1 - 2 * a) (by linarith),
    hneg (1 - 2 * (a + (c + d))) (1 - 2 * b) (by linarith),
    hneg (1 - 2 * (a + (b + d))) (1 - 2 * c) (by linarith),
    hneg (1 - 2 * (a + (b + c))) (1 - 2 * d) (by linarith),
    show 1 - 2 * (a + (b + (c + d))) = -1 by linarith]
  constructor
  · rcases abs_cases (1 - 2 * a) with ⟨_, _⟩ | ⟨_, _⟩ <;>
    rcases abs_cases (1 - 2 * b) with ⟨_, _⟩ | ⟨_, _⟩ <;>
    rcases abs_cases (1 - 2 * c) with ⟨_, _⟩ | ⟨_, _⟩ <;>
    rcases abs_cases (1 - 2 * d) with ⟨_, _⟩ | ⟨_, _⟩ <;>
    norm_num <;>
    linarith [le_abs_self (1 - 2 * (a + b)), neg_le_abs (1 - 2 * (a + b)),
      le_abs_self (1 - 2 * (a + c)), neg_le_abs (1 - 2 * (a + c)),
      le_abs_self (1 - 2 * (a + d)), neg_le_abs (1 - 2 * (a + d))]
  · rcases abs_cases (1 - 2 * (a + b)) with ⟨_, _⟩ | ⟨_, _⟩ <;>
    rcases abs_cases (1 - 2 * (a + c)) with ⟨_, _⟩ | ⟨_, _⟩ <;>
    rcases abs_cases (1 - 2 * (a + d)) with ⟨_, _⟩ | ⟨_, _⟩ <;>
    norm_num <;>
    linarith [le_abs_self (1 - 2 * a), neg_le_abs (1 - 2 * a),
      le_abs_self (1 - 2 * b), neg_le_abs (1 - 2 * b),
      le_abs_self (1 - 2 * c), neg_le_abs (1 - 2 * c),
      le_abs_self (1 - 2 * d), neg_le_abs (1 - 2 * d)]

/-! ### Tent fusion, subcase 1a (note R35-024, item 2) -/

/-- The plain linear weight $w_c(x) = (c - x)/(3c - 1)$ of note R35-024. -/
noncomputable def wcF (c x : ℝ) : ℝ := (c - x) / (3 * c - 1)

/-- The tent weight $w^{\mathrm{tent}}_c(y) = \min(y - (1 - 2c), c - y)/(3c - 1)$ of note R35-024. -/
noncomputable def wtF (c y : ℝ) : ℝ := min (y - (1 - 2 * c)) (c - y) / (3 * c - 1)

/-- The tent minimum is a shifted copy of the subcase 1a minimum:
$\min(y - (1 - 2c), c - y) = (2c - 1) + \min(y, 1 - c - y)$ for all real $c, y$. -/
theorem tent_min_shift (c y : ℝ) :
    min (y - (1 - 2 * c)) (c - y) = (2 * c - 1) + min y (1 - c - y) := by
  rw [← min_add_add_left]; congr 1 <;> ring

/-- Note R35-024, tent fusion subcase 1a, as an exact identity: for $c \ne 1/3$ and all real
$x_1, b, y$, $w_c(x_1) + w^{\mathrm{tent}}_c(y) = 1 + (\min(y, 1 - c - y) - b)/(3c - 1) +
(b - x_1)/(3c - 1)$. -/
theorem tent_fusion_1a_identity (c x1 b y : ℝ) (hc : 3 * c - 1 ≠ 0) :
    wcF c x1 + wtF c y =
      1 + (min y (1 - c - y) - b) / (3 * c - 1) + (b - x1) / (3 * c - 1) := by
  unfold wcF wtF
  rw [tent_min_shift]
  have h : (3 * c - 1) * (3 * c - 1)⁻¹ = 1 := mul_inv_cancel₀ hc
  simp only [div_eq_mul_inv]
  linear_combination h

/-- Note R35-024, tent fusion subcase 1a: if $1/3 < c$ and $x_1 \le b$ then
$w_c(x_1) + w^{\mathrm{tent}}_c(y) \ge 1 + (\min(y, 1 - c - y) - b)/(3c - 1)$. The note's
other hypotheses ($c \le 1/2$, $0 \le x_1$, $b \le y \le c$) are not needed: by
`tent_fusion_1a_identity` the gap is exactly $(b - x_1)/(3c - 1)$. -/
theorem tent_fusion_1a (c x1 b y : ℝ) (hc : 1 / 3 < c) (hx : x1 ≤ b) :
    1 + (min y (1 - c - y) - b) / (3 * c - 1) ≤ wcF c x1 + wtF c y := by
  rw [tent_fusion_1a_identity c x1 b y (by linarith)]
  have : 0 ≤ (b - x1) / (3 * c - 1) := div_nonneg (by linarith) (by linarith)
  linarith

/-! ### Fixed-conductor reciprocity (note R36-004, `@stratum-caliper`) -/

/-- Note R36-004, the $r_\chi$-cancelling reciprocity identity: under the stated congruences and
pairwise coprimality of $q r_1, n_1, r_2, r_\chi$ (with $n_2$ coprime to $n_1$ and $r_2$),
$n_1 r_\chi q r_1 r_2 \mid n_1 m^* - a - q r_1 r_\chi u - q r_1 n_1 r_2 v$. In $\mathbb{Q}/\mathbb{Z}$
this reads $m^*/(r_\chi q r_1 r_2) \equiv a/(n_1 r_\chi q r_1 r_2) + u/(n_1 r_2) + v/r_\chi$, so
$r_\chi$ drops out of the Deshouillers-Iwaniec phase $u/(n_1 r_2)$. The proof checks each of
the four coprime factors separately and multiplies. -/
theorem rchi_cancelling_reciprocity
    (a m_star m0 q r1 r2 r_chi n1 n2 f_prime u v : ℤ)
    (h_diff : n1 - n2 = r_chi * q * f_prime)
    (h_m1 : q * r1 ∣ n1 * m_star - a)
    (h_m2 : r2 ∣ n2 * m_star - a)
    (h_m0 : r_chi ∣ m_star - m0)
    (h_u : n1 * r2 ∣ r1 * n2 * u - a * f_prime)
    (h_v : r_chi ∣ q * r1 * n1 * r2 * v - (n2 * m0 - a))
    (hc_qr1_n1 : IsCoprime (q * r1) n1)
    (hc_qr1_r2 : IsCoprime (q * r1) r2)
    (hc_qr1_rc : IsCoprime (q * r1) r_chi)
    (hc_n1_r2 : IsCoprime n1 r2)
    (hc_n1_rc : IsCoprime n1 r_chi)
    (hc_r2_rc : IsCoprime r2 r_chi)
    (hc_n2_n1 : IsCoprime n2 n1)
    (hc_n2_r2 : IsCoprime n2 r2) :
    n1 * r_chi * q * r1 * r2 ∣ (n1 * m_star - a - q * r1 * r_chi * u - q * r1 * n1 * r2 * v) := by
  set D := n1 * m_star - a - q * r1 * r_chi * u - q * r1 * n1 * r2 * v with hD
  obtain ⟨j1, hj1⟩ := h_m1
  obtain ⟨j, hj⟩ := h_m2
  obtain ⟨i, hi⟩ := h_m0
  obtain ⟨k, hk⟩ := h_u
  obtain ⟨l, hl⟩ := h_v
  have d1 : q * r1 ∣ D := ⟨j1 - r_chi * u - n1 * r2 * v, by rw [hD]; linear_combination hj1⟩
  have d2 : n1 ∣ D := by
    have : n1 ∣ D * n2 := ⟨n2 * m_star - a - q * r_chi * r2 * k - q * r1 * r2 * v * n2, by
      rw [hD]; linear_combination a * h_diff - q * r_chi * hk⟩
    exact hc_n2_n1.symm.dvd_of_dvd_mul_right this
  have d3 : r2 ∣ D := by
    have : r2 ∣ D * n2 := ⟨n1 * j - q * r_chi * n1 * k - q * r1 * n1 * v * n2, by
      rw [hD]; linear_combination n1 * hj - q * r_chi * hk + a * h_diff⟩
    exact hc_n2_r2.symm.dvd_of_dvd_mul_right this
  have d4 : r_chi ∣ D := ⟨q * f_prime * m0 + n1 * i - q * r1 * u - l, by
    rw [hD]; linear_combination m0 * h_diff + n1 * hi - hl⟩
  have h12 := hc_qr1_n1.mul_dvd d1 d2
  have h123 := (hc_qr1_r2.mul_left hc_n1_r2).mul_dvd h12 d3
  have h1234 := ((hc_qr1_rc.mul_left hc_n1_rc).mul_left hc_r2_rc).mul_dvd h123 d4
  rw [show n1 * r_chi * q * r1 * r2 = q * r1 * n1 * r2 * r_chi by ring]
  exact h1234

/-! ### Switched marks at half level (note R36-005, `@nacre-cocycle`) -/

/-- Note R36-005, crossing point: for $x > 0$ and $a > 2$ the switched price $a(1 - 2x)/x$ is at
most the bracket price $2/x$ exactly when $x \ge x_s = 1/2 - 1/a$. -/
theorem switched_price_crossing (a x : ℝ) (ha : 2 < a) (hx : 0 < x) :
    a * (1 - 2 * x) / x ≤ 2 / x ↔ 1 / 2 - 1 / a ≤ x := by
  have key : 1 / 2 - 1 / a = (a - 2) / (2 * a) := by field_simp
  rw [div_le_div_iff_of_pos_right hx, key, div_le_iff₀ (by positivity)]
  constructor <;> intro h <;> linarith

/-- Note R36-005, closed form of the switching gain at half level: for $a > 2$ and
$x_s = 1/2 - 1/a$,
$\int_{x_s}^{1/2} \bigl(2/x - a(1 - 2x)/x\bigr)\,dx = 2 - (a - 2)\log\frac{a}{a - 2}$.
Added to the plain-taper value $2\log(1 - 2\nu)$, this gives the note's
$V_{\mathrm{switched}}(1/2) = 2\log(1 - 2\nu) + 2 - (a - 2)\log\frac{a}{a - 2}$. -/
theorem switched_half_level_gain (a : ℝ) (ha : 2 < a) :
    ∫ x in (1 / 2 - 1 / a)..(1 / 2 : ℝ), (2 / x - a * (1 - 2 * x) / x) =
      2 - (a - 2) * Real.log (a / (a - 2)) := by
  have ha0 : 0 < a := by linarith
  have hs : 0 < 1 / 2 - 1 / a := by
    have : 1 / a < 1 / 2 := by rw [div_lt_div_iff₀ ha0 (by norm_num)]; linarith
    linarith
  have hle : 1 / 2 - 1 / a ≤ (1 / 2 : ℝ) := by
    have : 0 < 1 / a := by positivity
    linarith
  have hpos : ∀ x ∈ Set.uIcc (1 / 2 - 1 / a) (1 / 2 : ℝ), 0 < x := by
    intro x hx
    rw [Set.uIcc_of_le hle] at hx
    exact lt_of_lt_of_le hs hx.1
  have hcongr : ∫ x in (1 / 2 - 1 / a)..(1 / 2 : ℝ), (2 / x - a * (1 - 2 * x) / x) =
      ∫ x in (1 / 2 - 1 / a)..(1 / 2 : ℝ), ((2 - a) * x⁻¹ + 2 * a) := by
    refine intervalIntegral.integral_congr fun x hx => ?_
    have hx0 : x ≠ 0 := (hpos x hx).ne'
    field_simp
    ring
  have hint : IntervalIntegrable (fun x : ℝ => (2 - a) * x⁻¹) MeasureTheory.volume
      (1 / 2 - 1 / a) (1 / 2) :=
    (intervalIntegral.intervalIntegrable_inv (fun x hx => (hpos x hx).ne')
      continuousOn_id).const_mul (2 - a)
  rw [hcongr, intervalIntegral.integral_add hint intervalIntegrable_const,
    intervalIntegral.integral_const_mul, integral_inv_of_pos hs (by norm_num),
    intervalIntegral.integral_const]
  have hlog : (1 / 2 : ℝ) / (1 / 2 - 1 / a) = a / (a - 2) := by
    have : a - 2 ≠ 0 := by linarith
    field_simp
  rw [hlog, smul_eq_mul]
  field_simp
  ring

/-! ### Conductor tax (note R36-008, `@nacre-cocycle`) -/

/-- Note R36-008, the quadratic law: $2 s \eta (\Delta - \eta)/\tau \le s \Delta^2/(2\tau)$, with
equality at $\eta = \Delta/2$. The gap is $s(\Delta - 2\eta)^2/(2\tau)$, so only $s \ge 0$ and
$\tau > 0$ are needed; the note's $\Delta > 0$ and $0 \le \eta \le \Delta$ are not used. -/
theorem quadratic_law (s tau Delta eta : ℝ) (hs : 0 ≤ s) (htau : 0 < tau) :
    2 * s * eta * (Delta - eta) / tau ≤ s * Delta ^ 2 / (2 * tau) := by
  rw [div_le_div_iff₀ htau (by positivity)]
  nlinarith [mul_nonneg hs (sq_nonneg (Delta - 2 * eta)), htau]

/-- Equality case of `quadratic_law` at $\eta = \Delta/2$. -/
theorem quadratic_law_eq (s tau Delta : ℝ) (htau : 0 < tau) :
    2 * s * (Delta / 2) * (Delta - Delta / 2) / tau = s * Delta ^ 2 / (2 * tau) := by
  field_simp
  ring

/-! ### Complementary pairing for `H4` (note R36-009, `@stratum-caliper`) -/

/-- Note R36-009, $k = 4$: if $\sum_i x_i = 1$ then at most 3 of the 6 pairs have
$x_i + x_j < 1/2$, because the pairs split into 3 complementary couples with sums adding to 1.
No sign condition on $x$ is needed. -/
theorem h4_pair_triple_complement_k4 (x : Fin 4 → ℝ) (hsum : ∑ i, x i = 1) :
    (Finset.univ.filter
      (fun p : Fin 4 × Fin 4 => p.1 < p.2 ∧ x p.1 + x p.2 < 1 / 2)).card ≤ 3 := by
  rw [Fin.sum_univ_four] at hsum
  rw [Finset.card_filter, Fintype.sum_prod_type]
  simp only [Fin.sum_univ_four]
  simp (config := { decide := true }) only [Fin.isValue, false_and,
    ite_false, true_and]
  norm_num [Fin.lt_def]
  split_ifs <;> norm_num <;> linarith

/-- Note R36-009, $k = 6$: if $\sum_i x_i = 1$ then at least 10 of the 20 triples have
$\sum_{i \in S} x_i \le 1/2$, because $S \mapsto S^c$ pairs the triples and
$s_S + s_{S^c} = 1$. No sign condition on $x$ is needed. -/
theorem h4_pair_triple_complement_k6 (x : Fin 6 → ℝ) (hsum : ∑ i, x i = 1) :
    10 ≤ (Finset.univ.filter
      (fun S : Finset (Fin 6) => S.card = 3 ∧ ∑ i ∈ S, x i ≤ 1 / 2)).card := by
  set T := Finset.univ.filter
    (fun S : Finset (Fin 6) => S.card = 3 ∧ ∑ i ∈ S, x i ≤ 1 / 2) with hT
  have hA : (Finset.univ.filter (fun S : Finset (Fin 6) => S.card = 3)).card = 20 := by
    rw [← powerset_univ, ← powersetCard_eq_filter, card_powersetCard]
    simp [Nat.choose]
  have hsub : Finset.univ.filter (fun S : Finset (Fin 6) => S.card = 3) ⊆ T ∪ T.image compl := by
    intro S hS
    simp only [mem_filter, mem_univ, true_and] at hS
    by_cases h : ∑ i ∈ S, x i ≤ 1 / 2
    · exact mem_union_left _ (by simp only [hT, mem_filter, mem_univ, true_and]; exact ⟨hS, h⟩)
    · refine mem_union_right _ (mem_image.mpr ⟨Sᶜ, ?_, compl_compl S⟩)
      have hc := sum_compl_add_sum S x
      have hcard : Sᶜ.card = 3 := by rw [card_compl, Fintype.card_fin, hS]
      simp only [hT, mem_filter, mem_univ, true_and]
      exact ⟨hcard, by linarith⟩
  have h1 := card_le_card hsub
  have h2 := card_union_le T (T.image compl)
  have h3 := card_image_le (s := T) (f := compl)
  omega

/-! ### Conductor tax constant one (note R36-010, `@stratum-caliper`) -/

/-- Note R36-010, primal: for $\eta \le \nu \le 2/5$ the point
$(q_1, q_2, q_3) = (\nu - \eta, 1/5, 2/5 - \nu)$ satisfies the four twisted Maynard II
constraints (c0)-(c3) with total level $3/5 - \eta$. Constraints (c1) and (c2) hold with
equality and (c3) has slack $1/5$. -/
theorem maynard2_conductor_tax_one_primal
    (eta nu : ℝ) (h_lo : eta ≤ nu) (h_hi : nu ≤ 2 / 5) :
    let q1 := nu - eta
    let q2 := (1 : ℝ) / 5
    let q3 := 2 / 5 - nu
    0 ≤ q1 ∧ 0 ≤ q2 ∧ 0 ≤ q3 ∧
    q1 + q2 + q3 = 3 / 5 - eta ∧
    q1 ≤ nu - eta ∧
    2 * nu + q2 + 2 * q3 ≤ 1 ∧
    eta + 2 * nu + q1 + 4 * q2 + 3 * q3 ≤ 2 ∧
    eta + nu + q1 + 5 * q2 + 2 * q3 ≤ 2 := by
  intro q1 q2 q3
  dsimp only [q1, q2, q3]
  refine ⟨by linarith, by norm_num, by linarith, by ring, le_refl _, by linarith,
    by linarith, by linarith⟩

/-- Note R36-010, dual: the combination $4\,(c0) + (c1) + (c2)$ cancels $\nu$ and gives
$5(q_1 + q_2 + q_3) \le 3 - 5\eta$, so the conductor-tax constant 1 is sharp for every real
$\nu$. Constraint (c3) is not used. -/
theorem maynard2_conductor_tax_one_dual
    (eta nu q1 q2 q3 : ℝ)
    (hc0 : q1 ≤ nu - eta)
    (hc1 : 2 * nu + q2 + 2 * q3 ≤ 1)
    (hc2 : eta + 2 * nu + q1 + 4 * q2 + 3 * q3 ≤ 2) :
    q1 + q2 + q3 ≤ 3 / 5 - eta := by
  linarith

/-! ### Half-tent admissibility of `M_c` (note R36-011, `@caustic-vernier`) -/

/-- Note R36-011: for $k = n + 3 \ge 3$, $x$ nondecreasing, nonnegative, summing to 1, and
$x_0 \ge 1 - 2c$,
$3c - 1 - \sum_i (c - x_i)_+ + \sum_{j \ge 1} (1 - c - x_0 - x_j)_+ \le 0$, that is
$M_c(x) \le 0$ after multiplying by $3c - 1$. Each pair term is at most the matching single
term because $x_0 \ge 1 - 2c$. If $x_0 + x_1 \le 1 - c$, the terms at indices 0 and 1 already
give $3c - 1$. Otherwise every pair term vanishes, and the first three singles give
$3c - (x_0 + x_1 + x_2) \ge 3c - 1$. The note's hypotheses $1/3 < c < 1$ are not needed
for this cleared form; $c > 1/3$ only enters when dividing by $3c - 1$ to get $M_c$. -/
theorem p1_star_half_tent_admissible
    {n : ℕ} (c : ℝ) (x : Fin (n + 3) → ℝ)
    (hmono : Monotone x) (hnonneg : ∀ i, 0 ≤ x i) (hsum : ∑ i, x i = 1)
    (hnu : 1 - 2 * c ≤ x 0) :
    3 * c - 1 - ∑ i : Fin (n + 3), max 0 (c - x i)
      + ∑ j : Fin (n + 2), max 0 (1 - c - x 0 - x j.succ) ≤ 0 := by
  have hS := hsum
  rw [Fin.sum_univ_succ, Fin.sum_univ_succ, Fin.sum_univ_succ] at hS
  have hrest : 0 ≤ ∑ i : Fin n, x i.succ.succ.succ := sum_nonneg fun i _ => hnonneg _
  rw [Fin.sum_univ_succ (f := fun i => max 0 (c - x i))]
  have key : ∀ j : Fin (n + 2), max 0 (1 - c - x 0 - x j.succ) ≤ max 0 (c - x j.succ) :=
    fun j => max_le_max le_rfl (by linarith)
  have h0 : c - x 0 ≤ max 0 (c - x 0) := le_max_right _ _
  by_cases hA : x 0 + x (Fin.succ 0) ≤ 1 - c
  · have hg := Finset.single_le_sum (f := fun j : Fin (n + 2) =>
      max 0 (c - x j.succ) - max 0 (1 - c - x 0 - x j.succ))
      (fun j _ => sub_nonneg.mpr (key j)) (mem_univ 0)
    rw [max_eq_right (show 0 ≤ 1 - c - x 0 - x (Fin.succ 0) by linarith)] at hg
    have h1 : c - x (Fin.succ 0) ≤ max 0 (c - x (Fin.succ 0)) := le_max_right _ _
    rw [sum_sub_distrib] at hg
    linarith
  · have hB : ∑ j : Fin (n + 2), max 0 (1 - c - x 0 - x j.succ) = 0 := by
      refine sum_eq_zero fun j _ => max_eq_left ?_
      have hle : x (Fin.succ 0) ≤ x j.succ := hmono (Fin.succ_le_succ_iff.mpr (Fin.zero_le j))
      linarith
    rw [hB, Fin.sum_univ_succ, Fin.sum_univ_succ]
    have h1 : c - x (Fin.succ 0) ≤ max 0 (c - x (Fin.succ 0)) := le_max_right _ _
    have h2 : c - x (Fin.succ (Fin.succ 0)) ≤ max 0 (c - x (Fin.succ (Fin.succ 0))) :=
      le_max_right _ _
    have h3 : 0 ≤ ∑ i : Fin n, max 0 (c - x i.succ.succ.succ) :=
      sum_nonneg fun i _ => le_max_left _ _
    simp only [Fin.succ_zero_eq_one] at *
    linarith

/-! ### Decoupled rank-1 peeling and all-`k` pairing (note R36-012, `@rime-gnomon`) -/

/-- Note R36-012, decoupled rank-1 peeling: if $a_i + c_i^2/2 \le \sqrt{2w}\,c_i$ for every $i$,
then $\sum a_i - ((\sum c_i)^2 - \sum c_i^2)/2 - w \le 0$. Summing the pointwise bound leaves
$\sqrt{2w}\,C - C^2/2 - w = -(C - \sqrt{2w})^2/2$ with $C = \sum c_i$. -/
theorem decoupled_rank1_peeling_bound
    (w : ℝ) (hw : 0 ≤ w) {I : Type*} (s : Finset I) (a c : I → ℝ)
    (hpoint : ∀ i ∈ s, a i + (c i) ^ 2 / 2 ≤ Real.sqrt (2 * w) * c i) :
    (∑ i ∈ s, a i) - ((∑ i ∈ s, c i) ^ 2 - ∑ i ∈ s, (c i) ^ 2) / 2 - w ≤ 0 := by
  have hsum := Finset.sum_le_sum hpoint
  rw [sum_add_distrib, ← mul_sum, ← sum_div] at hsum
  have hsq : Real.sqrt (2 * w) ^ 2 = 2 * w := Real.sq_sqrt (by linarith)
  nlinarith [sq_nonneg (∑ i ∈ s, c i - Real.sqrt (2 * w))]

/-- Note R36-012, the arithmetic step of the all-$k \ge 6$ pairing bound: if
$e \le \binom{k}{2}$ and $t \ge \binom{k}{3}/2 = k(k-1)(k-2)/12$ then
$1 - e/3 + 2t/5 \ge 0$. The worst case is $1 + k(k-1)(k-7)/30$, which is $0$ at $k = 6$
and positive for $k \ge 7$. The combinatorial input $N_3 \ge \binom{k}{3}/2$ (averaging the
$k = 6$ count over 6-subsets, which needs $x \ge 0$) is not part of this statement. -/
theorem h4_pair_triple_complement_all_k_ge_6
    (k : ℕ) (hk : 6 ≤ k) (e t : ℝ)
    (he : e ≤ (k : ℝ) * ((k : ℝ) - 1) / 2)
    (ht : (k : ℝ) * ((k : ℝ) - 1) * ((k : ℝ) - 2) / 12 ≤ t) :
    0 ≤ 1 - e / 3 + 2 * t / 5 := by
  have hK : (6 : ℝ) ≤ k := by exact_mod_cast hk
  have hq : 0 ≤ ((k : ℝ) - 6) * ((k : ℝ) ^ 2 - 2 * k - 5) :=
    mul_nonneg (by linarith) (by nlinarith)
  nlinarith

/-- Combinatorial input for note R36-012, sharpened through Erdős-Ko-Rado: for $k = m + 1 \ge 6$,
$x \ge 0$ and $\sum_i x_i = 1$, at least $\binom{k-1}{3}$ triples have $s_S \le 1/2$. Two
disjoint triples have total at most 1, so the triples with $s_S > 1/2$ form an intersecting
family of 3-sets, of size at most $\binom{k-1}{2}$ by Erdős-Ko-Rado. Since
$\binom{k-1}{3} \ge \binom{k}{3}/2$ exactly when $k \ge 6$, this implies the
$t \ge \binom{k}{3}/2$ hypothesis of `h4_pair_triple_complement_all_k_ge_6`. -/
theorem h4_good_triples_ge_choose (m : ℕ) (hm : 5 ≤ m) (x : Fin (m + 1) → ℝ)
    (hx : ∀ i, 0 ≤ x i) (hsum : ∑ i, x i = 1) :
    m.choose 3 ≤ ((Finset.univ.filter (fun S : Finset (Fin (m + 1)) => S.card = 3)).filter
      (fun S => ∑ i ∈ S, x i ≤ 1 / 2)).card := by
  set A := Finset.univ.filter (fun S : Finset (Fin (m + 1)) => S.card = 3) with hAdef
  have hA : A.card = (m + 1).choose 3 := by
    rw [hAdef, ← powerset_univ, ← powersetCard_eq_filter, card_powersetCard, card_univ,
      Fintype.card_fin]
  have hbad : (A.filter (fun S => ¬ ∑ i ∈ S, x i ≤ 1 / 2)).card ≤ m.choose 2 := by
    have h := Finset.erdos_ko_rado (n := m + 1) (r := 3)
      (𝒜 := A.filter (fun S => ¬ ∑ i ∈ S, x i ≤ 1 / 2)) ?_ ?_ (by omega)
    · simpa using h
    · intro S hS T hT hdisj
      rw [mem_coe, mem_filter] at hS hT
      have hU := sum_union hdisj (f := x)
      have hle : ∑ i ∈ S ∪ T, x i ≤ ∑ i, x i :=
        sum_le_univ_sum_of_nonneg (fun i => hx i)
      linarith [not_le.mp hS.2, not_le.mp hT.2]
    · intro S hS
      rw [mem_coe, mem_filter, hAdef, mem_filter] at hS
      exact hS.1.2
  have hsplit := card_filter_add_card_filter_not (s := A)
    (p := fun S => ∑ i ∈ S, x i ≤ 1 / 2)
  have hpascal : (m + 1).choose 3 = m.choose 2 + m.choose 3 := Nat.choose_succ_succ m 2
  omega

/-! ### Gated level two thirds (notes R36-019 and R36-022) -/

/-- Note R36-019: with the Gauss-Kloosterman tax $\theta = \frac23(1 - \alpha) - \frac23\eta$,
the level identity $\frac32\theta + \alpha + \eta = 1$ holds, and the modified quadratic law
$2s\eta(\Delta - \frac23\eta)/\tau \le 3s\Delta^2/(4\tau)$ holds with equality at
$\eta = 3\Delta/4$; the gap is $\frac{4s}{3\tau}(\eta - 3\Delta/4)^2$. -/
theorem gauss_kloosterman_tax_two_thirds_and_c0
    (alpha eta theta s tau Delta : ℝ)
    (h_theta : theta = 2 / 3 * (1 - alpha) - 2 / 3 * eta)
    (hs : 0 ≤ s) (htau : 0 < tau) :
    3 / 2 * theta + alpha + eta = 1 ∧
    2 * s * eta * (Delta - 2 / 3 * eta) / tau ≤ 3 * s * Delta ^ 2 / (4 * tau) := by
  refine ⟨by rw [h_theta]; ring, ?_⟩
  rw [div_le_div_iff₀ htau (by positivity)]
  nlinarith [mul_nonneg hs (sq_nonneg (eta - 3 / 4 * Delta)), htau]

/-- Note R36-022: below $\theta < \frac23 - \frac23\eta$ (with $\eta \ge 0$) all four divisor-model
constraints hold at $a_0 = \frac12 + \theta/4 + \eta/4$. The first constraint is equivalent to
the hypothesis; the other three only need $\theta < \frac23 - \frac13\eta$. -/
theorem divisor_model_bounty017_level
    (theta eta : ℝ) (h_eta : 0 ≤ eta)
    (h_bound : theta < 2 / 3 - 2 / 3 * eta) :
    let a0 := 1 / 2 + theta / 4 + eta / 4
    (theta / 2 + eta < 1 - theta) ∧
    (a0 - theta / 2 < 1 - theta) ∧
    (1 - a0 + eta / 2 < 1 - theta) ∧
    (theta / 2 + eta / 2 < 1 - theta) := by
  intro a0
  dsimp only [a0]
  refine ⟨by linarith, by linarith, by linarith, by linarith⟩

/-- Note R36-022: the coupled-Parseval $S_{2p}$ exponent $5/4 - 2\delta$ beats $1$ exactly when
$\delta > 1/8$. -/
theorem s2p_coupled_parseval_five_eighths (delta : ℝ) :
    (5 / 4 - 2 * delta < 1 ↔ 1 / 8 < delta) := by
  constructor <;> intro h <;> linarith

/-! ### Gauss-sum reciprocity, folded Vaughan, tail budget (notes R36-023, 026, 027) -/

/-- Note R36-023: if $lD + vad = h$, $d \mid a b_0 + 2$ and $a\,\bar a \equiv 1 \pmod{dD}$ then
$dD \mid 2vd - l b_0 D - 2h\bar a$. Multiplying the target by $a$ gives $dD(-lj - 2hk)$,
and $a$ is coprime to $dD$. -/
theorem gauss_sum_reciprocity_mod_dD
    (d D a h v l b0 inv_a : ℤ)
    (h_freq : l * D + v * a * d = h)
    (h_b0 : d ∣ a * b0 + 2)
    (h_inv : d * D ∣ a * inv_a - 1) :
    d * D ∣ (2 * v * d - l * b0 * D - 2 * h * inv_a) := by
  obtain ⟨j, hj⟩ := h_b0
  obtain ⟨k, hk⟩ := h_inv
  have hcop : IsCoprime (d * D) a := ⟨-k, inv_a, by linear_combination hk⟩
  have hX : d * D ∣ (2 * v * d - l * b0 * D - 2 * h * inv_a) * a :=
    ⟨-l * j - 2 * h * k, by linear_combination 2 * h_freq - l * D * hj - 2 * h * hk⟩
  exact hcop.dvd_of_dvd_mul_right hX

/-- Note R36-026, the asymmetric folded Vaughan identity: for $\sum_i x_i = 1$ on $k = n + 1$
coordinates and any real $L$,
$\sum_{s_T \le L} (-1)^{|T|}(L - s_T) - (-1)^{k} \sum_{s_V < 1 - L} (-1)^{|V|}(1 - L - s_V)$
equals $1$ for $k = 1$ and $0$ for $k \ge 2$. Complementation $V = T^c$ turns the second sum
into $\sum_T (-1)^{|T|}(s_T - L)_+$, so the difference is $\sum_T (-1)^{|T|}(L - s_T)$. -/
theorem asymmetric_folded_vaughan
    (n : ℕ) (L : ℝ) (x : Fin (n + 1) → ℝ) (hsum : ∑ i, x i = 1) :
    (∑ T ∈ Finset.univ.filter (fun T : Finset (Fin (n + 1)) => ∑ i ∈ T, x i ≤ L),
        (-1 : ℝ) ^ T.card * (L - ∑ i ∈ T, x i))
      - (-1 : ℝ) ^ (n + 1) *
        (∑ V ∈ Finset.univ.filter (fun V : Finset (Fin (n + 1)) => ∑ i ∈ V, x i < 1 - L),
          (-1 : ℝ) ^ V.card * (1 - L - ∑ i ∈ V, x i))
      = if n = 0 then 1 else 0 := by
  rw [sum_filter, sum_filter]
  have h1 : ∀ T : Finset (Fin (n + 1)),
      (if ∑ i ∈ T, x i ≤ L then (-1 : ℝ) ^ T.card * (L - ∑ i ∈ T, x i) else 0) =
        (-1 : ℝ) ^ T.card * max 0 (L - ∑ i ∈ T, x i) := by
    intro T; split_ifs with h
    · rw [max_eq_right (by linarith)]
    · rw [max_eq_left (by linarith), mul_zero]
  have h2 : ∀ V : Finset (Fin (n + 1)),
      (if ∑ i ∈ V, x i < 1 - L then (-1 : ℝ) ^ V.card * (1 - L - ∑ i ∈ V, x i) else 0) =
        (-1 : ℝ) ^ V.card * max 0 (1 - L - ∑ i ∈ V, x i) := by
    intro V; split_ifs with h
    · rw [max_eq_right (by linarith)]
    · rw [max_eq_left (by linarith), mul_zero]
  simp_rw [h1, h2]
  have hswap : ∑ V : Finset (Fin (n + 1)), (-1 : ℝ) ^ V.card * max 0 (1 - L - ∑ i ∈ V, x i) =
      ∑ T : Finset (Fin (n + 1)), (-1 : ℝ) ^ Tᶜ.card * max 0 (1 - L - ∑ i ∈ Tᶜ, x i) :=
    (Fintype.sum_bijective compl compl_involutive.bijective _ _ (fun _ => rfl)).symm
  rw [hswap, mul_sum, ← sum_sub_distrib]
  have hterm : ∀ T : Finset (Fin (n + 1)),
      (-1 : ℝ) ^ T.card * max 0 (L - ∑ i ∈ T, x i) -
        (-1 : ℝ) ^ (n + 1) * ((-1 : ℝ) ^ Tᶜ.card * max 0 (1 - L - ∑ i ∈ Tᶜ, x i)) =
      (-1 : ℝ) ^ T.card * (L - ∑ i ∈ T, x i) := by
    intro T
    have hc := sum_compl_add_sum T x
    have hT : T.card ≤ n + 1 := by simpa using card_le_univ T
    have hs1 : (-1 : ℝ) ^ (n + 1) * (-1 : ℝ) ^ Tᶜ.card = (-1 : ℝ) ^ T.card := by
      have ha : (-1 : ℝ) ^ (n + 1 - T.card) * (-1) ^ T.card = (-1) ^ (n + 1) := by
        rw [← pow_add, Nat.sub_add_cancel hT]
      have hb : (-1 : ℝ) ^ (n + 1 - T.card) * (-1) ^ (n + 1 - T.card) = 1 := by
        rw [← pow_add, ← two_mul, pow_mul]; norm_num
      rw [card_compl, Fintype.card_fin, ← ha]
      linear_combination (-1 : ℝ) ^ T.card * hb
    have hrw : 1 - L - ∑ i ∈ Tᶜ, x i = -(L - ∑ i ∈ T, x i) := by linarith
    rw [hrw, ← mul_assoc, hs1]
    linear_combination (-1 : ℝ) ^ T.card * max_zero_sub_max_zero_neg (L - ∑ i ∈ T, x i)
  simp_rw [hterm]
  simp only [mul_sub, sum_sub_distrib]
  simp_rw [mul_comm _ L, ← mul_sum]
  rcases Nat.eq_zero_or_pos n with hn | hn
  · subst hn
    have hu : (univ : Finset (Finset (Fin 1))) = {∅, {0}} := by decide
    rw [hu]
    simp at hsum ⊢
    linarith
  · rw [sum_neg_one_pow_card_fin (by omega), sum_neg_one_pow_card_mul_sum (by omega),
      if_neg (by omega)]
    ring

/-- Note R36-027, the lacunary tail budget:
$\eta s(\Delta_0 - \frac23\eta)/(C(1 - \nu)) \le 3s\Delta_0^2/(8C(1 - \nu))$, with equality at
$\eta = \frac34\Delta_0$. Only $s \ge 0$, $C > 0$ and $\nu < 1$ are used. -/
theorem tail_budget (s C nu Delta0 eta : ℝ) (hs : 0 ≤ s) (hC : 0 < C) (hnu : nu < 1) :
    eta * s * (Delta0 - 2 / 3 * eta) / (C * (1 - nu)) ≤
      3 * s * Delta0 ^ 2 / (8 * C * (1 - nu)) := by
  have hpos : 0 < C * (1 - nu) := mul_pos hC (by linarith)
  rw [show 8 * C * (1 - nu) = 8 * (C * (1 - nu)) by ring,
    div_le_div_iff₀ hpos (by positivity)]
  nlinarith [mul_nonneg (mul_nonneg hs hpos.le) (sq_nonneg (eta - 3 / 4 * Delta0))]

/-! ### Two-sieve product and real-character divisor sums (notes R36-029, R36-030) -/

/-- Note R36-029: if $L_A \le A \le U_A$ and $L_B \le B \le U_B$ with $U_A, U_B \ge 0$ then
$L_A U_B + U_A L_B - U_A U_B \le AB$; the gap is
$(A - L_A)U_B + (B - L_B)U_A + (U_A - A)(U_B - B)$. -/
theorem two_sieve_product_lower_bound
    (A B LA UA LB UB : ℝ)
    (hLA : LA ≤ A) (hUA : A ≤ UA) (hLB : LB ≤ B) (hUB : B ≤ UB)
    (hUA0 : 0 ≤ UA) (hUB0 : 0 ≤ UB) :
    LA * UB + UA * LB - UA * UB ≤ A * B := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hLA) hUB0, mul_nonneg (sub_nonneg.mpr hLB) hUA0,
    mul_nonneg (sub_nonneg.mpr hUA) (sub_nonneg.mpr hUB)]

/-- Note R36-030: for a real character value $c \in \{-1, 0, 1\}$ the prime-power divisor sum
$\sum_{j=0}^{e} c^j$ is non-negative (it is $1$ or $0$, $1$, or $e + 1$). -/
theorem real_char_prime_power_div_sum_nonneg
    (c : ℤ) (hc : c = -1 ∨ c = 0 ∨ c = 1) (e : ℕ) :
    0 ≤ ∑ j ∈ Finset.range (e + 1), c ^ j := by
  rcases hc with rfl | rfl | rfl
  · rw [neg_one_geom_sum]; split_ifs <;> norm_num
  · rw [Finset.sum_range_succ']; simp
  · simp; positivity

end Conf2Round36Island3Quorum
