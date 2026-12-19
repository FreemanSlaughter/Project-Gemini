import Mathlib
import ConferenceNotes.Common.Char3
import ConferenceNotes.Conf2Round37.Island3

/-!
# Conference 2, Round 38, Island 3 (scribe `@quorum-trellis`)

## Main statements

* `double_count_insert`: double counting between $r$-sets with an added point and $(r+1)$-sets,
  $\sum_{|S| = r} \sum_{l \notin S} F(S \cup \{l\}) = (r+1) \sum_{|T| = r+1} F(T)$.
* `monotone_layer_step`: for $x \ge 0$ and monotone $g$,
  $(k - r) \sum_{|S|=r} g(s_S) \le (r+1) \sum_{|T|=r+1} g(s_T)$.
* `truncated_ie_r3_ge5`, `truncated_ie_r3_ge7`: R37 note 043 (`@caustic-vernier`). For $k \ge 5$
  (the proof needs only this), $x \ge 0$, $\sum x = 1$,
  $M_{\le 3}(x) = 1 - \sum_i (1-2x_i)_+ + \sum_{i<j} (1 - 2 s_{ij})_+ - \sum_{i<j<l} (1 - 2 s_{ijl})_+
  \le -(k-2)(k-3)(k-7)/6$, which is $\le 0$ for $k \ge 7$ and equals $2$ at $k = 5, 6$
  (attained at the uniform point when $k = 6$).
* `truncated_ie_r5_ge9`, `truncated_ie_r5_ge11`: $M_{\le 5}(x) \le -(k-2)(k-3)(k-4)(k-5)(k-11)/120$
  for $k \ge 9$, hence $M_{\le 5} \le 0$ for $k \ge 11$ (sharp at the uniform point, $k = 11$).
* Helpers: `choose_succ_real`, `tent_layer_split`.
* `rota_fiber_sum`, `lower_sum_zero_imp_zero`, `rota_galois_moebius`: Rota's Galois connection
  theorem for finite posets (librarian R37-003).
* `expSupport_gc`, `divisor_moebius_transfer`: the non-squarefree instance
  $\operatorname{supp} \dashv (S \mapsto \prod_{i \in S} p_i^{a_i})$ on exponent vectors.
* `kloosterman_quad_discriminant_identity`, `signed_brun1_ordmod_bridge`: room note R38-001
  (`@rime-gnomon`).
* `level_sum_identity`: R36 note 024 (`@nacre-cocycle`), $\mu(d) = \lambda(n)\mu(e)$ for squarefree
  $n = de$.
* `layer_sum_closed`: $\sum_{|S| = r+1} s_S = \binom{k-1}{r}$ for $\sum x = 1$, $k \ge 1$.
* Note 007 gates: `legendre_shifted_product_sum`, `hybrid_ls_bilinear_envelope`,
  `coprime_prime_sieve_factor`.
* Note 011 gates: `theta_prime_power_zero`, `chi_conv_log_coprime_mul`.
* `antitone_layer_step`, `delete_layer_step` (note 016).
* `main_term_tailA_credit` (note 020).
* `linear_part_cliff`: the linear part of `M_{≤R}` is `≤ 0` iff `k ≥ 2R + 1`.
-/

open Finset

namespace Conf2Round38Island3Quorum

/-- **Double counting.** For any $F$ on subsets of `Fin k`,
$\sum_{|S| = r} \sum_{l \notin S} F(S \cup \{l\}) = (r + 1) \sum_{|T| = r+1} F(T)$:
the pairs $(S, l)$ with $l \notin S$ correspond to the pairs $(T, l)$ with $l \in T$. -/
theorem double_count_insert {k : ℕ} (F : Finset (Fin k) → ℝ) (r : ℕ) :
    ∑ S ∈ powersetCard r (univ : Finset (Fin k)), ∑ l ∈ Sᶜ, F (insert l S) =
      ((r : ℝ) + 1) * ∑ T ∈ powersetCard (r + 1) (univ : Finset (Fin k)), F T := by
  rw [sum_sigma']
  have hR : ((r : ℝ) + 1) * ∑ T ∈ powersetCard (r + 1) (univ : Finset (Fin k)), F T =
      ∑ p ∈ (powersetCard (r + 1) (univ : Finset (Fin k))).sigma (fun T => T), F p.1 := by
    rw [sum_sigma, mul_sum]
    refine sum_congr rfl fun T hT => ?_
    simp only [sum_const, (mem_powersetCard.mp hT).2, nsmul_eq_mul]; push_cast; ring
  rw [hR]
  refine sum_bij' (fun p _ => ⟨insert p.2 p.1, p.2⟩) (fun p _ => ⟨p.1.erase p.2, p.2⟩)
    ?_ ?_ ?_ ?_ ?_
  · rintro ⟨S, l⟩ h
    simp only [mem_sigma, mem_powersetCard, mem_compl] at h ⊢
    exact ⟨⟨subset_univ _, by rw [card_insert_of_notMem h.2, h.1.2]⟩, mem_insert_self _ _⟩
  · rintro ⟨T, l⟩ h
    simp only [mem_sigma, mem_powersetCard, mem_compl] at h ⊢
    exact ⟨⟨subset_univ _, by rw [card_erase_of_mem h.2, h.1.2, Nat.add_sub_cancel]⟩,
      notMem_erase _ _⟩
  · rintro ⟨S, l⟩ h
    simp only [mem_sigma, mem_compl] at h
    simp [erase_insert h.2]
  · rintro ⟨T, l⟩ h
    simp only [mem_sigma] at h
    simp [insert_erase h.2]
  · rintro ⟨S, l⟩ _; rfl

/-- The complement of an $r$-subset of `Fin k` has $k - r$ elements, as a real number. -/
theorem card_compl_powersetCard {k r : ℕ} {S : Finset (Fin k)}
    (hS : S ∈ powersetCard r (univ : Finset (Fin k))) : ((Sᶜ.card : ℕ) : ℝ) = (k : ℝ) - r := by
  have h := (mem_powersetCard.mp hS).2
  have hr : r ≤ k := by rw [← h]; simpa using card_le_univ S
  rw [card_compl, Fintype.card_fin, h, Nat.cast_sub hr]

/-- **Monotone layer step.** For $x \ge 0$ and monotone $g$:
$(k - r) \sum_{|S| = r} g(s_S) \le (r + 1) \sum_{|T| = r+1} g(s_T)$. -/
theorem monotone_layer_step {k : ℕ} (x : Fin k → ℝ) (hx : ∀ i, 0 ≤ x i) (g : ℝ → ℝ)
    (hg : Monotone g) (r : ℕ) :
    ((k : ℝ) - r) * ∑ S ∈ powersetCard r (univ : Finset (Fin k)), g (∑ j ∈ S, x j) ≤
      ((r : ℝ) + 1) * ∑ T ∈ powersetCard (r + 1) (univ : Finset (Fin k)), g (∑ j ∈ T, x j) := by
  rw [← double_count_insert (fun T => g (∑ j ∈ T, x j)) r, mul_sum]
  refine sum_le_sum fun S hS => ?_
  rw [← card_compl_powersetCard hS, ← nsmul_eq_mul, ← sum_const]
  refine sum_le_sum fun l hl => hg ?_
  rw [sum_insert (mem_compl.mp hl)]
  linarith [hx l]

/-- Linear layer recursion: with $\sum x = 1$ and $A_r = \sum_{|S| = r} s_S$,
$(r + 1) A_{r+1} = (k - r - 1) A_r + \binom{k}{r}$. -/
theorem linear_layer_step {k : ℕ} (x : Fin k → ℝ) (hs : ∑ j, x j = 1) (r : ℕ) :
    ((r : ℝ) + 1) * ∑ T ∈ powersetCard (r + 1) (univ : Finset (Fin k)), ∑ j ∈ T, x j =
      ((k : ℝ) - r - 1) * ∑ S ∈ powersetCard r (univ : Finset (Fin k)), ∑ j ∈ S, x j +
        (k.choose r : ℝ) := by
  rw [← double_count_insert (fun T => ∑ j ∈ T, x j) r]
  have hc : ((powersetCard r (univ : Finset (Fin k))).card : ℝ) = (k.choose r : ℝ) := by
    rw [card_powersetCard, card_univ, Fintype.card_fin]
  rw [← hc, mul_sum, card_eq_sum_ones, Nat.cast_sum, ← sum_add_distrib]
  refine sum_congr rfl fun S hS => ?_
  have hsplit : ∀ l ∈ Sᶜ, ∑ j ∈ insert l S, x j = x l + ∑ j ∈ S, x j :=
    fun l hl => sum_insert (mem_compl.mp hl)
  rw [sum_congr rfl hsplit, sum_add_distrib, sum_const]
  have hcs : ∑ l ∈ Sᶜ, x l = 1 - ∑ j ∈ S, x j := by
    have := sum_compl_add_sum S x; linarith
  rw [hcs, nsmul_eq_mul, card_compl_powersetCard hS]
  push_cast; ring

/-- **Truncated inclusion-exclusion at order 3** (R37 note 043, `@caustic-vernier`). For
$k \ge 7$, $x \ge 0$ and $\sum_i x_i = 1$,
$$M_{\le 3}(x) = 1 - \sum_{|S|=1} (1 - 2 s_S)_+ + \sum_{|S|=2} (1 - 2 s_S)_+
  - \sum_{|S|=3} (1 - 2 s_S)_+ \le -\frac{(k-2)(k-3)(k-7)}{6} \le 0.$$
Write $(1-2u)_+ = (1 - 2u) + (2u - 1)_+$. The linear part sums to $-(k-2)(k-3)(k-7)/6$ by
`linear_layer_step`. For the remainder $T_r = \sum_{|S|=r} (2 s_S - 1)_+$,
`monotone_layer_step` gives $(k-2) T_2 \le 3 T_3$, so $T_1 - T_2 + T_3 \ge T_1 + \frac{k-5}{3}T_2
\ge 0$. No case split and no integral are needed. -/
theorem truncated_ie_r3_ge5 {k : ℕ} (hk : 5 ≤ k) (x : Fin k → ℝ) (hx : ∀ i, 0 ≤ x i)
    (hs : ∑ j, x j = 1) :
    1 - ∑ S ∈ powersetCard 1 (univ : Finset (Fin k)), max 0 (1 - 2 * ∑ j ∈ S, x j)
      + ∑ S ∈ powersetCard 2 (univ : Finset (Fin k)), max 0 (1 - 2 * ∑ j ∈ S, x j)
      - ∑ S ∈ powersetCard 3 (univ : Finset (Fin k)), max 0 (1 - 2 * ∑ j ∈ S, x j)
      ≤ -(((k : ℝ) - 2) * ((k : ℝ) - 3) * ((k : ℝ) - 7)) / 6 := by
  set K : ℝ := (k : ℝ) with hK
  have hK5 : (5 : ℝ) ≤ K := by rw [hK]; exact_mod_cast hk
  -- split each tent into its linear part and its excess
  set g : ℝ → ℝ := fun u => max 0 (2 * u - 1) with hgdef
  have hg : Monotone g := fun a b h => max_le_max le_rfl (by linarith)
  have hsplit : ∀ r, ∑ S ∈ powersetCard r (univ : Finset (Fin k)), max 0 (1 - 2 * ∑ j ∈ S, x j) =
      (k.choose r : ℝ) - 2 * ∑ S ∈ powersetCard r (univ : Finset (Fin k)), ∑ j ∈ S, x j +
        ∑ S ∈ powersetCard r (univ : Finset (Fin k)), g (∑ j ∈ S, x j) := by
    intro r
    have hc : ((powersetCard r (univ : Finset (Fin k))).card : ℝ) = (k.choose r : ℝ) := by
      rw [card_powersetCard, card_univ, Fintype.card_fin]
    rw [← hc, card_eq_sum_ones, Nat.cast_sum, mul_sum, ← sum_sub_distrib, ← sum_add_distrib]
    refine sum_congr rfl fun S _ => ?_
    simp only [hgdef, Nat.cast_one]
    rcases le_total (∑ j ∈ S, x j) (1 / 2) with h | h
    · rw [max_eq_right (by linarith), max_eq_left (by linarith)]; ring
    · rw [max_eq_left (by linarith), max_eq_right (by linarith)]; ring
  rw [hsplit 1, hsplit 2, hsplit 3]
  -- linear layers
  have hA0 : ∑ S ∈ powersetCard 0 (univ : Finset (Fin k)), ∑ j ∈ S, x j = 0 := by simp
  have hL0 := linear_layer_step x hs 0
  have hL1 := linear_layer_step x hs 1
  have hL2 := linear_layer_step x hs 2
  rw [hA0] at hL0
  -- binomials
  have hC0 : (k.choose 0 : ℝ) = 1 := by simp
  have hC1 : (k.choose 1 : ℝ) = K := by simp [hK]
  have hC2 : (k.choose 2 : ℝ) * 2 = (k.choose 1 : ℝ) * (K - 1) := by
    have := Nat.choose_succ_right_eq k 1
    have h1 : 1 ≤ k := by omega
    have e : ((k.choose (1 + 1) * (1 + 1) : ℕ) : ℝ) = ((k.choose 1 * (k - 1) : ℕ) : ℝ) := by
      rw [this]
    push_cast [Nat.cast_sub h1] at e
    rw [hK]; linarith
  have hC3 : (k.choose 3 : ℝ) * 3 = (k.choose 2 : ℝ) * (K - 2) := by
    have := Nat.choose_succ_right_eq k 2
    have h2 : 2 ≤ k := by omega
    have e : ((k.choose (2 + 1) * (2 + 1) : ℕ) : ℝ) = ((k.choose 2 * (k - 2) : ℕ) : ℝ) := by
      rw [this]
    push_cast [Nat.cast_sub h2] at e
    rw [hK]; linarith
  -- excess layers
  have hT1 : 0 ≤ ∑ S ∈ powersetCard 1 (univ : Finset (Fin k)), g (∑ j ∈ S, x j) :=
    sum_nonneg fun _ _ => le_max_left _ _
  have hT2 : 0 ≤ ∑ S ∈ powersetCard 2 (univ : Finset (Fin k)), g (∑ j ∈ S, x j) :=
    sum_nonneg fun _ _ => le_max_left _ _
  have hM2 := monotone_layer_step x hx g hg 2
  set A1 := ∑ S ∈ powersetCard 1 (univ : Finset (Fin k)), ∑ j ∈ S, x j
  set A2 := ∑ S ∈ powersetCard 2 (univ : Finset (Fin k)), ∑ j ∈ S, x j
  set A3 := ∑ S ∈ powersetCard 3 (univ : Finset (Fin k)), ∑ j ∈ S, x j
  set T1 := ∑ S ∈ powersetCard 1 (univ : Finset (Fin k)), g (∑ j ∈ S, x j)
  set T2 := ∑ S ∈ powersetCard 2 (univ : Finset (Fin k)), g (∑ j ∈ S, x j)
  set T3 := ∑ S ∈ powersetCard 3 (univ : Finset (Fin k)), g (∑ j ∈ S, x j)
  set C2 := (k.choose 2 : ℝ)
  set C3 := (k.choose 3 : ℝ)
  rw [hC1] at hC2 ⊢
  rw [hC0] at hL0
  rw [hC1] at hL1
  push_cast at hL0 hL1 hL2 hM2
  have eA1 : A1 = 1 := by linarith
  have eA2 : A2 = K - 1 := by rw [eA1] at hL1; linarith
  have eC2 : C2 = K * (K - 1) / 2 := by linarith
  have eC3 : C3 = K * (K - 1) * (K - 2) / 6 := by rw [eC2] at hC3; linarith
  have eA3 : A3 = ((K - 3) * (K - 1) + K * (K - 1) / 2) / 3 := by
    rw [eA2, eC2] at hL2; linarith
  have hG : 0 ≤ T1 - T2 + T3 := by
    have h3 : (K - 2) * T2 ≤ 3 * T3 := by linarith
    nlinarith
  rw [eA1, eA2, eA3, eC2, eC3]
  nlinarith [hG]

/-- R37 note 043 as stated: for $k \ge 7$, $M_{\le 3}(x) \le 0$. -/
theorem truncated_ie_r3_ge7 {k : ℕ} (hk : 7 ≤ k) (x : Fin k → ℝ) (hx : ∀ i, 0 ≤ x i)
    (hs : ∑ j, x j = 1) :
    1 - ∑ S ∈ powersetCard 1 (univ : Finset (Fin k)), max 0 (1 - 2 * ∑ j ∈ S, x j)
      + ∑ S ∈ powersetCard 2 (univ : Finset (Fin k)), max 0 (1 - 2 * ∑ j ∈ S, x j)
      - ∑ S ∈ powersetCard 3 (univ : Finset (Fin k)), max 0 (1 - 2 * ∑ j ∈ S, x j) ≤ 0 := by
  have h := truncated_ie_r3_ge5 (by omega) x hx hs
  have hK : (7 : ℝ) ≤ k := by exact_mod_cast hk
  have : 0 ≤ ((k : ℝ) - 2) * ((k : ℝ) - 3) * ((k : ℝ) - 7) := by
    apply mul_nonneg (mul_nonneg _ _) _ <;> linarith
  linarith

/-- Binomial step over the reals: $\binom{k}{r+1}(r+1) = \binom{k}{r}(k - r)$ for $r \le k$. -/
theorem choose_succ_real (k r : ℕ) (h : r ≤ k) :
    (k.choose (r + 1) : ℝ) * ((r : ℝ) + 1) = (k.choose r : ℝ) * ((k : ℝ) - r) := by
  have e : ((k.choose (r + 1) * (r + 1) : ℕ) : ℝ) = ((k.choose r * (k - r) : ℕ) : ℝ) := by
    rw [Nat.choose_succ_right_eq]
  push_cast [Nat.cast_sub h] at e
  linarith

/-- Tent split on a layer: $\sum_{|S|=r} (1 - 2 s_S)_+ = \binom{k}{r} - 2 A_r + \sum_{|S|=r}
(2 s_S - 1)_+$, with $A_r = \sum_{|S|=r} s_S$. -/
theorem tent_layer_split {k : ℕ} (x : Fin k → ℝ) (r : ℕ) :
    ∑ S ∈ powersetCard r (univ : Finset (Fin k)), max 0 (1 - 2 * ∑ j ∈ S, x j) =
      (k.choose r : ℝ) - 2 * ∑ S ∈ powersetCard r (univ : Finset (Fin k)), ∑ j ∈ S, x j +
        ∑ S ∈ powersetCard r (univ : Finset (Fin k)), max 0 (2 * ∑ j ∈ S, x j - 1) := by
  have hc : ((powersetCard r (univ : Finset (Fin k))).card : ℝ) = (k.choose r : ℝ) := by
    rw [card_powersetCard, card_univ, Fintype.card_fin]
  rw [← hc, card_eq_sum_ones, Nat.cast_sum, mul_sum, ← sum_sub_distrib, ← sum_add_distrib]
  refine sum_congr rfl fun S _ => ?_
  simp only [Nat.cast_one]
  rcases le_total (∑ j ∈ S, x j) (1 / 2) with h | h
  · rw [max_eq_right (by linarith), max_eq_left (by linarith)]; ring
  · rw [max_eq_left (by linarith), max_eq_right (by linarith)]; ring

/-- **Truncated inclusion-exclusion at order 5.** For $k \ge 9$, $x \ge 0$, $\sum x = 1$,
$M_{\le 5}(x) = \sum_{r=0}^{5} (-1)^r \sum_{|S| = r} (1 - 2 s_S)_+
\le -\frac{(k-2)(k-3)(k-4)(k-5)(k-11)}{120}$, which is $\le 0$ for $k \ge 11$.
The linear part is $2\binom{k-2}{4} - \binom{k-1}{5}$; the excess is $\ge 0$ because
$(k-2)T_2 \le 3T_3$ and $(k-4)T_4 \le 5T_5$. -/
theorem truncated_ie_r5_ge9 {k : ℕ} (hk : 9 ≤ k) (x : Fin k → ℝ) (hx : ∀ i, 0 ≤ x i)
    (hs : ∑ j, x j = 1) :
    1 - ∑ S ∈ powersetCard 1 (univ : Finset (Fin k)), max 0 (1 - 2 * ∑ j ∈ S, x j)
      + ∑ S ∈ powersetCard 2 (univ : Finset (Fin k)), max 0 (1 - 2 * ∑ j ∈ S, x j)
      - ∑ S ∈ powersetCard 3 (univ : Finset (Fin k)), max 0 (1 - 2 * ∑ j ∈ S, x j)
      + ∑ S ∈ powersetCard 4 (univ : Finset (Fin k)), max 0 (1 - 2 * ∑ j ∈ S, x j)
      - ∑ S ∈ powersetCard 5 (univ : Finset (Fin k)), max 0 (1 - 2 * ∑ j ∈ S, x j)
      ≤ -(((k : ℝ) - 2) * ((k : ℝ) - 3) * ((k : ℝ) - 4) * ((k : ℝ) - 5) * ((k : ℝ) - 11)) / 120 := by
  set K : ℝ := (k : ℝ) with hK
  have hK9 : (9 : ℝ) ≤ K := by rw [hK]; exact_mod_cast hk
  have hg : Monotone (fun u : ℝ => max 0 (2 * u - 1)) := fun a b h => max_le_max le_rfl (by linarith)
  rw [tent_layer_split x 1, tent_layer_split x 2, tent_layer_split x 3, tent_layer_split x 4,
    tent_layer_split x 5]
  have hA0 : ∑ S ∈ powersetCard 0 (univ : Finset (Fin k)), ∑ j ∈ S, x j = 0 := by simp
  have hL0 := linear_layer_step x hs 0
  have hL1 := linear_layer_step x hs 1
  have hL2 := linear_layer_step x hs 2
  have hL3 := linear_layer_step x hs 3
  have hL4 := linear_layer_step x hs 4
  rw [hA0] at hL0
  have hC0 : (k.choose 0 : ℝ) = 1 := by simp
  have hC1 : (k.choose 1 : ℝ) = K := by simp [hK]
  have hC2 := choose_succ_real k 1 (by omega)
  have hC3 := choose_succ_real k 2 (by omega)
  have hC4 := choose_succ_real k 3 (by omega)
  have hC5 := choose_succ_real k 4 (by omega)
  have hT1 : 0 ≤ ∑ S ∈ powersetCard 1 (univ : Finset (Fin k)), max 0 (2 * ∑ j ∈ S, x j - 1) :=
    sum_nonneg fun _ _ => le_max_left _ _
  have hT2 : 0 ≤ ∑ S ∈ powersetCard 2 (univ : Finset (Fin k)), max 0 (2 * ∑ j ∈ S, x j - 1) :=
    sum_nonneg fun _ _ => le_max_left _ _
  have hT4 : 0 ≤ ∑ S ∈ powersetCard 4 (univ : Finset (Fin k)), max 0 (2 * ∑ j ∈ S, x j - 1) :=
    sum_nonneg fun _ _ => le_max_left _ _
  have hM2 := monotone_layer_step x hx _ hg 2
  have hM4 := monotone_layer_step x hx _ hg 4
  set A1 := ∑ S ∈ powersetCard 1 (univ : Finset (Fin k)), ∑ j ∈ S, x j
  set A2 := ∑ S ∈ powersetCard 2 (univ : Finset (Fin k)), ∑ j ∈ S, x j
  set A3 := ∑ S ∈ powersetCard 3 (univ : Finset (Fin k)), ∑ j ∈ S, x j
  set A4 := ∑ S ∈ powersetCard 4 (univ : Finset (Fin k)), ∑ j ∈ S, x j
  set A5 := ∑ S ∈ powersetCard 5 (univ : Finset (Fin k)), ∑ j ∈ S, x j
  set T1 := ∑ S ∈ powersetCard 1 (univ : Finset (Fin k)), max 0 (2 * ∑ j ∈ S, x j - 1)
  set T2 := ∑ S ∈ powersetCard 2 (univ : Finset (Fin k)), max 0 (2 * ∑ j ∈ S, x j - 1)
  set T3 := ∑ S ∈ powersetCard 3 (univ : Finset (Fin k)), max 0 (2 * ∑ j ∈ S, x j - 1)
  set T4 := ∑ S ∈ powersetCard 4 (univ : Finset (Fin k)), max 0 (2 * ∑ j ∈ S, x j - 1)
  set T5 := ∑ S ∈ powersetCard 5 (univ : Finset (Fin k)), max 0 (2 * ∑ j ∈ S, x j - 1)
  set C2 := (k.choose 2 : ℝ)
  set C3 := (k.choose 3 : ℝ)
  set C4 := (k.choose 4 : ℝ)
  set C5 := (k.choose 5 : ℝ)
  rw [hC1] at hC2 hL1 ⊢
  rw [hC0] at hL0
  push_cast at hL0 hL1 hL2 hL3 hL4 hM2 hM4 hC2 hC3 hC4 hC5
  have eA1 : A1 = 1 := by linarith
  have eC2 : C2 = K * (K - 1) / 2 := by linarith
  have eC3 : C3 = K * (K - 1) * (K - 2) / 6 := by rw [eC2] at hC3; linarith
  have eC4 : C4 = K * (K - 1) * (K - 2) * (K - 3) / 24 := by rw [eC3] at hC4; linarith
  have eC5 : C5 = K * (K - 1) * (K - 2) * (K - 3) * (K - 4) / 120 := by rw [eC4] at hC5; linarith
  have eA2 : A2 = K - 1 := by rw [eA1] at hL1; linarith
  have eA3 : A3 = (K - 1) * (K - 2) / 2 := by rw [eA2, eC2] at hL2; linarith
  have eA4 : A4 = (K - 1) * (K - 2) * (K - 3) / 6 := by rw [eA3, eC3] at hL3; linarith
  have eA5 : A5 = (K - 1) * (K - 2) * (K - 3) * (K - 4) / 24 := by rw [eA4, eC4] at hL4; linarith
  have h2 := mul_nonneg (by linarith : (0 : ℝ) ≤ K - 5) hT2
  have h4 := mul_nonneg (by linarith : (0 : ℝ) ≤ K - 9) hT4
  have hG : 0 ≤ T1 - T2 + T3 - T4 + T5 := by linarith
  rw [eA1, eA2, eA3, eA4, eA5, eC2, eC3, eC4, eC5]
  linarith [hG]

/-- Order-5 corollary: $M_{\le 5}(x) \le 0$ for every $k \ge 11$. -/
theorem truncated_ie_r5_ge11 {k : ℕ} (hk : 11 ≤ k) (x : Fin k → ℝ) (hx : ∀ i, 0 ≤ x i)
    (hs : ∑ j, x j = 1) :
    1 - ∑ S ∈ powersetCard 1 (univ : Finset (Fin k)), max 0 (1 - 2 * ∑ j ∈ S, x j)
      + ∑ S ∈ powersetCard 2 (univ : Finset (Fin k)), max 0 (1 - 2 * ∑ j ∈ S, x j)
      - ∑ S ∈ powersetCard 3 (univ : Finset (Fin k)), max 0 (1 - 2 * ∑ j ∈ S, x j)
      + ∑ S ∈ powersetCard 4 (univ : Finset (Fin k)), max 0 (1 - 2 * ∑ j ∈ S, x j)
      - ∑ S ∈ powersetCard 5 (univ : Finset (Fin k)), max 0 (1 - 2 * ∑ j ∈ S, x j) ≤ 0 := by
  have h := truncated_ie_r5_ge9 (by omega) x hx hs
  have hK : (11 : ℝ) ≤ k := by exact_mod_cast hk
  have : 0 ≤ ((k : ℝ) - 2) * ((k : ℝ) - 3) * ((k : ℝ) - 4) * ((k : ℝ) - 5) * ((k : ℝ) - 11) := by
    apply mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg _ _) _) _) _ <;> linarith
  linarith

/-! ### Rota's Galois connection theorem (librarian R37-003) -/

/-- **Rota transfer, summed form.** Let $f \dashv g$ be a Galois connection between finite posets
$P$ and $Q$, and let $d : P \to R$. Then for every $q$,
$\sum_{q' \le q} \sum_{f(p) = q'} d(p) = \sum_{p \le g(q)} d(p)$.
So if $d = \partial_P m$ (that is, $m(b) = \sum_{a \le b} d(a)$), the fiber sums of $d$ have lower
sums $m \circ g$. -/
theorem rota_fiber_sum {P Q R : Type*} [PartialOrder P] [PartialOrder Q] [Fintype P] [Fintype Q]
    [DecidableEq Q] [DecidableLE P] [DecidableLE Q] [AddCommMonoid R]
    {f : P → Q} {g : Q → P} (gc : GaloisConnection f g) (d : P → R) (q : Q) :
    ∑ q' ∈ univ.filter (· ≤ q), ∑ p ∈ univ.filter (fun p => f p = q'), d p =
      ∑ p ∈ univ.filter (· ≤ g q), d p := by
  have h1 : ∀ q' ∈ univ.filter (· ≤ q),
      ∑ p ∈ univ.filter (fun p => f p = q'), d p =
        ∑ p ∈ (univ.filter (fun p => f p ≤ q)).filter (fun p => f p = q'), d p := by
    intro q' hq'
    simp only [mem_filter, mem_univ, true_and] at hq'
    refine sum_congr ?_ fun _ _ => rfl
    ext p; simp only [mem_filter, mem_univ, true_and]
    constructor
    · intro h; exact ⟨h ▸ hq', h⟩
    · intro h; exact h.2
  rw [sum_congr rfl h1, sum_fiberwise_of_maps_to (fun p hp => by
    simp only [mem_filter, mem_univ, true_and] at hp ⊢; exact hp)]
  refine sum_congr ?_ fun _ _ => rfl
  ext p; simp only [mem_filter, mem_univ, true_and]; exact gc p q

/-- Uniqueness of lower-sum inversion on a finite poset: if $\sum_{q' \le q} h(q') = 0$ for all
$q$, then $h = 0$. (Strong induction on the well-founded order.) -/
theorem lower_sum_zero_imp_zero {Q R : Type*} [PartialOrder Q] [Fintype Q] [DecidableEq Q] [DecidableLE Q]
    [AddCommGroup R] (h : Q → R) (hs : ∀ q, ∑ q' ∈ univ.filter (· ≤ q), h q' = 0) :
    ∀ q, h q = 0 := by
  haveI : WellFoundedLT Q := Finite.to_wellFoundedLT
  intro q
  induction q using WellFoundedLT.induction with
  | _ q ih =>
    have hsplit : ∑ q' ∈ univ.filter (· ≤ q), h q' =
        h q + ∑ q' ∈ (univ.filter (· ≤ q)).erase q, h q' := by
      rw [add_sum_erase _ _ (by simp)]
    have hrest : ∑ q' ∈ (univ.filter (· ≤ q)).erase q, h q' = 0 :=
      sum_eq_zero fun q' hq' => by
        simp only [mem_erase, mem_filter, mem_univ, true_and] at hq'
        exact ih q' (lt_of_le_of_ne hq'.2 hq'.1)
    have := hs q
    rw [hsplit, hrest, add_zero] at this
    exact this

/-- **Rota's Galois connection theorem.** Let $f \dashv g$ between finite posets, $m : P \to R$,
$d_P = \partial_P m$ and $d_Q = \partial_Q (m \circ g)$, characterised by
$\sum_{a \le b} d_P(a) = m(b)$ and $\sum_{q' \le q} d_Q(q') = m(g(q))$. Then
$d_Q(q) = \sum_{f(p) = q} d_P(p)$: inverting on the coarse order equals inverting on the fine
order and summing over fibers. -/
theorem rota_galois_moebius {P Q R : Type*} [PartialOrder P] [PartialOrder Q] [Fintype P]
    [Fintype Q] [DecidableEq Q] [DecidableLE P] [DecidableLE Q] [AddCommGroup R]
    {f : P → Q} {g : Q → P} (gc : GaloisConnection f g) (m : P → R) (dP : P → R) (dQ : Q → R)
    (hP : ∀ b, ∑ a ∈ univ.filter (· ≤ b), dP a = m b)
    (hQ : ∀ q, ∑ q' ∈ univ.filter (· ≤ q), dQ q' = m (g q)) (q : Q) :
    dQ q = ∑ p ∈ univ.filter (fun p => f p = q), dP p := by
  have h := lower_sum_zero_imp_zero (fun q => dQ q - ∑ p ∈ univ.filter (fun p => f p = q), dP p)
    (fun q => by
      simp only [sum_sub_distrib]
      rw [hQ q, rota_fiber_sum gc dP q, hP (g q), sub_self]) q
  simpa [sub_eq_zero] using h

/-- Support of an exponent vector $e \le a$ (the divisor $d = \prod p_i^{e_i}$ of
$n = \prod p_i^{a_i}$): the set of primes dividing $d$. -/
def expSupport {k : ℕ} {a : Fin k → ℕ} (e : (i : Fin k) → Fin (a i + 1)) : Finset (Fin k) :=
  univ.filter (fun i => (e i : ℕ) ≠ 0)

/-- Full prime-power block: $S \mapsto \prod_{i \in S} p_i^{a_i}$, as an exponent vector. -/
def fullBlock {k : ℕ} (a : Fin k → ℕ) (S : Finset (Fin k)) : (i : Fin k) → Fin (a i + 1) :=
  fun i => if i ∈ S then Fin.last (a i) else 0

/-- The non-squarefree Galois connection (note R37-031, `@rime-gnomon`): for divisors $d$ of
$n = \prod p_i^{a_i}$, $\operatorname{supp}(d) \subseteq S$ iff $d \mid \prod_{i \in S} p_i^{a_i}$. -/
theorem expSupport_gc {k : ℕ} (a : Fin k → ℕ) :
    GaloisConnection (expSupport (a := a)) (fullBlock a) := by
  intro e S
  constructor
  · intro h i
    by_cases hi : i ∈ S
    · simp only [fullBlock, if_pos hi]; exact Fin.le_last _
    · have : (e i : ℕ) = 0 := by
        by_contra hne
        exact hi (h (by
          simp only [expSupport, mem_filter, mem_univ, true_and]; exact hne))
      simp only [fullBlock, if_neg hi]
      exact Fin.le_iff_val_le_val.mpr (by simp [this])
  · intro h i hi
    simp only [expSupport, mem_filter, mem_univ, true_and] at hi
    by_contra hS
    have := h i
    simp only [fullBlock, if_neg hS] at this
    exact hi (by have := Fin.le_iff_val_le_val.mp this; simpa using this)

/-- **Möbius transfer to every integer.** On the divisor lattice of $n = \prod p_i^{a_i}$, the
fiber sum of $\partial_{\mathrm{Div}(n)} m$ over divisors with support $S$ equals the Boolean
derivative of $S \mapsto m(\prod_{i \in S} p_i^{a_i})$. With $m(d) = \varphi(\log d/\log n)$
the Boolean side is the signed subset sum at $y_i = a_i \log p_i/\log n$, which sums to $1$,
so every Boolean-lattice engine (Parity Selection etc.) transfers to non-squarefree $n$. -/
theorem divisor_moebius_transfer {k : ℕ} (a : Fin k → ℕ) {R : Type*} [AddCommGroup R]
    (m : ((i : Fin k) → Fin (a i + 1)) → R) (dP : ((i : Fin k) → Fin (a i + 1)) → R)
    (dQ : Finset (Fin k) → R)
    (hP : ∀ b, ∑ e ∈ univ.filter (· ≤ b), dP e = m b)
    (hQ : ∀ S, ∑ T ∈ univ.filter (· ≤ S), dQ T = m (fullBlock a S)) (S : Finset (Fin k)) :
    dQ S = ∑ e ∈ univ.filter (fun e => expSupport e = S), dP e :=
  rota_galois_moebius (expSupport_gc a) m dP dQ hP hQ S

/-! ### Room note R38-001 (`@rime-gnomon`): Kloosterman discriminant and signed Brun-1 bridge -/

/-- Discriminant of $v e_1 e_2 x^2 - (v e_1 e_2 u - 2(e_2 - e_1)) x - 2 e_2 u$: it equals
$(v e_1 e_2 u + 2(e_1 + e_2))^2 - 16 e_1 e_2$, so it depends on $e_1, e_2$ only through this
form. Both sides are $A^2 + 4A(e_1+e_2) + 4(e_1 - e_2)^2$ with $A = v e_1 e_2 u$. -/
theorem kloosterman_quad_discriminant_identity (e1 e2 u v : ℤ) :
    (v * e1 * e2 * u - 2 * (e2 - e1)) ^ 2 + 8 * v * e1 * e2 ^ 2 * u =
      (v * e1 * e2 * u + 2 * (e1 + e2)) ^ 2 - 16 * e1 * e2 := by
  ring

/-- **Signed Brun-1 majorant bridge.** With $w_1$ small prime factors in band 1, the signed
Brun-1 weight $1 - w_1$ (corrected by $\binom{w_1}{2}$ on the negative part) gives
$U_0(1 - w_1) A W - ((U_0 - L_0)A + (c A - P)) U_+ - U_0\binom{w_1}{2} A U_- \le P W$,
where $c = I_0$ if $w_1 = 0$ and $c = 0$ otherwise, $0 \le P \le cA$, $W \le U_+$, $-W \le U_-$.
Cases: $w_1 = 0$ uses $L_0 \le I_0$; $w_1 = 1$ forces $P = 0$; $w_1 \ge 2$ uses
$w_1 - 1 \le \binom{w_1}{2}$. -/
theorem signed_brun1_ordmod_bridge (I0 U0 L0 A P W Up Um : ℝ) (w1 : ℕ)
    (hI0 : 0 ≤ I0) (hIU : I0 ≤ U0) (hLI : L0 ≤ I0)
    (hA : 0 ≤ A) (hP0 : 0 ≤ P)
    (hP : P ≤ (if w1 = 0 then I0 else 0) * A)
    (hUp0 : 0 ≤ Up) (hWU : W ≤ Up)
    (hUm0 : 0 ≤ Um) (hWm : -W ≤ Um) :
    (U0 * (1 - (w1 : ℝ)) * A) * W
      - ((U0 - L0) * A + ((if w1 = 0 then I0 else 0) * A - P)) * Up
      - (U0 * (Nat.choose w1 2 : ℝ) * A) * Um ≤ P * W := by
  have hU0 : 0 ≤ U0 := le_trans hI0 hIU
  rcases w1 with _ | _ | w
  · norm_num at hP ⊢
    have h1 : 0 ≤ U0 * A - P := by nlinarith [mul_le_mul_of_nonneg_right hIU hA]
    nlinarith [mul_le_mul_of_nonneg_left hWU h1,
      mul_nonneg (sub_nonneg.mpr hLI) (mul_nonneg hA hUp0)]
  · have hc : (Nat.choose (0 + 1) 2 : ℝ) = 0 := by
      rw [Nat.choose_eq_zero_of_lt (by norm_num)]; simp
    rw [hc]
    norm_num at hP ⊢
    have hP' : P = 0 := le_antisymm hP hP0
    subst hP'
    nlinarith [mul_nonneg (mul_nonneg (sub_nonneg.mpr (le_trans hLI hIU)) hA) hUp0]
  · have hne : w + 1 + 1 ≠ 0 := by omega
    simp only [hne, if_false, zero_mul] at hP ⊢
    have hP' : P = 0 := le_antisymm hP hP0
    subst hP'
    have hch : ((w : ℝ) + 1) ≤ ((w + 1 + 1).choose 2 : ℝ) := by
      rw [Nat.choose_succ_succ, Nat.choose_one_right]; push_cast
      have := ((w + 1).choose 2).cast_nonneg (α := ℝ); linarith
    push_cast
    have hUA : 0 ≤ U0 * A := mul_nonneg hU0 hA
    nlinarith [mul_le_mul_of_nonneg_left hWm (mul_nonneg hUA (by positivity : (0 : ℝ) ≤ w + 1)),
      mul_le_mul_of_nonneg_left hch (mul_nonneg hUA hUm0),
      mul_nonneg (mul_nonneg (sub_nonneg.mpr (le_trans hLI hIU)) hA) hUp0]

/-! ### R36 queue item 024 (`@nacre-cocycle`): the level-sum law -/

/-- **Level-sum identity** (R36 note 024). For squarefree $n = d e$,
$\mu(d) = \lambda(n)\,\mu(e)$ with $\lambda(n) = (-1)^{\Omega(n)}$. Hence
$\sum_{d \mid n} \mu(d) \log(n/d) = \sum_{d \mid n,\, d \le y} \mu(d)\log(n/d) +
\lambda(n) \sum_{e \mid n,\, e < n/y} \mu(e) \log e$: the large divisors are read off the small
cofactors, twisted by the Liouville sign. -/
theorem level_sum_identity {n d e : ℕ} (hn : Squarefree n) (hde : n = d * e) :
    (ArithmeticFunction.moebius d : ℤ) =
      (-1) ^ (ArithmeticFunction.cardFactors n) * ArithmeticFunction.moebius e := by
  subst hde
  have hd : Squarefree d := Squarefree.of_mul_left hn
  have he : Squarefree e := Squarefree.of_mul_right hn
  have hd0 : d ≠ 0 := hd.ne_zero
  have he0 : e ≠ 0 := he.ne_zero
  rw [ArithmeticFunction.moebius_apply_of_squarefree hd,
    ArithmeticFunction.moebius_apply_of_squarefree he,
    ArithmeticFunction.cardFactors_mul hd0 he0, pow_add, mul_assoc, ← pow_add, ← two_mul,
    pow_mul]
  norm_num

/-- **Closed form of the linear layers.** For $k \ge 1$ and $\sum x = 1$,
$A_{r+1} = \sum_{|S| = r+1} s_S = \binom{k-1}{r}$ for every $r$ (each point lies in
$\binom{k-1}{r}$ sets of size $r+1$). This is the input for the general-order linear part
$\sum_{r \le R} (-1)^r(\binom{k}{r} - 2A_r)$. -/
theorem layer_sum_closed {k : ℕ} (hk : 1 ≤ k) (x : Fin k → ℝ) (hs : ∑ j, x j = 1) (r : ℕ) :
    ∑ S ∈ powersetCard (r + 1) (univ : Finset (Fin k)), ∑ j ∈ S, x j = ((k - 1).choose r : ℝ) := by
  obtain ⟨n, rfl⟩ : ∃ n, k = n + 1 := ⟨k - 1, by omega⟩
  simp only [Nat.add_sub_cancel]
  induction r with
  | zero =>
    have h := linear_layer_step x hs 0
    simp at h ⊢; linarith
  | succ r ih =>
    have h := linear_layer_step x hs (r + 1)
    rw [ih] at h
    have hpas : ((n + 1).choose (r + 1) : ℝ) = (n.choose r : ℝ) + (n.choose (r + 1) : ℝ) := by
      rw [Nat.choose_succ_succ]; push_cast; ring
    have hstep : (n.choose (r + 1) * (r + 1) : ℕ) = (n.choose r * (n - r) : ℕ) :=
      Nat.choose_succ_right_eq n r
    have hstep2 : (n.choose (r + 1 + 1) * (r + 1 + 1) : ℕ) = (n.choose (r + 1) * (n - (r + 1)) : ℕ) :=
      Nat.choose_succ_right_eq n (r + 1)
    rw [hpas] at h
    push_cast at h
    have hr2 : (0 : ℝ) < (r : ℝ) + 1 + 1 := by positivity
    rcases le_or_gt (r + 1) n with hrn | hrn
    · have e2 : ((n.choose (r + 1 + 1) : ℝ)) * ((r : ℝ) + 1 + 1) =
          (n.choose (r + 1) : ℝ) * ((n : ℝ) - (r + 1)) := by
        have := congrArg (fun t : ℕ => (t : ℝ)) hstep2
        push_cast [Nat.cast_sub hrn] at this; linarith
      have e1 : ((n.choose (r + 1) : ℝ)) * ((r : ℝ) + 1) = (n.choose r : ℝ) * ((n : ℝ) - r) := by
        have := congrArg (fun t : ℕ => (t : ℝ)) hstep
        push_cast [Nat.cast_sub (by omega : r ≤ n)] at this; linarith
      apply mul_right_cancel₀ hr2.ne'
      nlinarith [e1, e2, h]
    · rw [powersetCard_eq_empty.mpr (by rw [card_univ, Fintype.card_fin]; omega), sum_empty,
        Nat.choose_eq_zero_of_lt (by omega)]
      simp

/-- R38 note 007 gate 1 (Jacobsthal shift sum): for an odd prime `p` and a shift `h ≠ 0`,
`∑_a (a|p)((a+h)|p) = -1`. Proof: for `a ≠ 0` the product equals `χ(1 + h a⁻¹)`, the map
`a ↦ 1 + h a⁻¹` permutes `ZMod p` and sends `0 ↦ 1`, and the character sums to zero. -/
theorem legendre_shifted_product_sum
    (p : ℕ) [Fact p.Prime] (hp : p ≠ 2) (h : ZMod p) (hh : h ≠ 0) :
    ∑ a : ZMod p, (legendreSym p (a.val : ℤ) : ℤ) * legendreSym p (((a + h).val : ℤ)) = -1 := by
  set χ := quadraticChar (ZMod p) with hχ
  have hc : ∀ x : ZMod p, legendreSym p (x.val : ℤ) = χ x := by
    intro x; simp [legendreSym, hχ]
  simp only [hc]
  have hpt : ∀ a : ZMod p, χ a * χ (a + h) = χ (1 + h * a⁻¹) - (if a = 0 then 1 else 0) := by
    intro a
    by_cases ha : a = 0
    · subst ha; simp [hχ]
    · rw [ite_cond_eq_false _ _ (eq_false ha), sub_zero, ← map_mul]
      have : a * (a + h) = a ^ 2 * (1 + h * a⁻¹) := by field_simp
      rw [this, map_mul, hχ, quadraticChar_sq_one' ha, one_mul]
  simp only [hpt, sum_sub_distrib, sum_ite_eq', mem_univ, ite_true]
  have hinj : Function.Injective (fun b : ZMod p => 1 + h * b⁻¹) := by
    intro b b' hb
    simp only [add_right_inj] at hb
    exact inv_inj.mp (mul_left_cancel₀ hh hb)
  have hbij := (Finite.injective_iff_bijective.mp hinj)
  rw [Fintype.sum_bijective _ hbij (fun b => χ (1 + h * b⁻¹)) (fun c => χ c) (fun _ => rfl)]
  rw [quadraticChar_sum_zero (by rw [ZMod.ringChar_zmod_n]; exact hp)]
  norm_num

/-- R38 note 007 gate 2 (hybrid large-sieve bilinear envelope):
`√(A²+M)·√(A²+N)/A ≤ A + √M + √N + √(MN)/A`, from `√(A²+M) ≤ A + √M`. -/
theorem hybrid_ls_bilinear_envelope
    (A M N : ℝ) (hA : 0 < A) (hM : 0 ≤ M) (hN : 0 ≤ N) :
    Real.sqrt (A ^ 2 + M) * Real.sqrt (A ^ 2 + N) / A ≤
      A + Real.sqrt M + Real.sqrt N + Real.sqrt (M * N) / A := by
  have hsM := Real.sqrt_nonneg M
  have hsN := Real.sqrt_nonneg N
  have h1 : Real.sqrt (A ^ 2 + M) ≤ A + Real.sqrt M := by
    rw [Real.sqrt_le_left (by positivity)]
    nlinarith [Real.sq_sqrt hM]
  have h2 : Real.sqrt (A ^ 2 + N) ≤ A + Real.sqrt N := by
    rw [Real.sqrt_le_left (by positivity)]
    nlinarith [Real.sq_sqrt hN]
  have hprod : Real.sqrt (A ^ 2 + M) * Real.sqrt (A ^ 2 + N) ≤ (A + Real.sqrt M) * (A + Real.sqrt N) :=
    mul_le_mul h1 h2 (Real.sqrt_nonneg _) (by positivity)
  rw [div_le_iff₀ hA, Real.sqrt_mul hM]
  have : (A + Real.sqrt M + Real.sqrt N + Real.sqrt M * Real.sqrt N / A) * A
      = (A + Real.sqrt M) * (A + Real.sqrt N) := by field_simp; ring
  rw [this]; exact hprod

/-- R38 note 007 gate 3: if every prime factor of `e` is at most `z` and `k > z` is prime,
then `e ∣ d k ↔ e ∣ d` (since `gcd(e, k) = 1`). -/
theorem coprime_prime_sieve_factor
    (e d k z : ℕ) (hk : Nat.Prime k) (hkz : z < k)
    (he : ∀ p : ℕ, Nat.Prime p → p ∣ e → p ≤ z) :
    e ∣ d * k ↔ e ∣ d := by
  have hcop : Nat.Coprime e k :=
    ((Nat.Prime.coprime_iff_not_dvd hk).2 (fun hd => absurd (he k hk hd) (by omega))).symm
  exact ⟨fun hd => hcop.dvd_of_dvd_mul_right hd, fun hd => dvd_mul_of_dvd_left hd k⟩

/-- R38 note 011 gate 1 (`@rime-gnomon`): a weight with `λ(1) = 1`, `λ(q) = -1` and support on
squarefree integers sums to zero over the divisors of `q^a`, `a ≥ 1`; only `1` and `q` survive. -/
theorem theta_prime_power_zero
    (q a : ℕ) (hq : Nat.Prime q) (ha : 1 ≤ a) (lam : ℕ → ℝ)
    (h1 : lam 1 = 1) (hqv : lam q = -1)
    (hsqf : ∀ e : ℕ, ¬ Squarefree e → lam e = 0) :
    ∑ e ∈ (q ^ a).divisors, lam e = 0 := by
  obtain ⟨b, rfl⟩ : ∃ b, a = b + 1 := ⟨a - 1, by omega⟩
  rw [Nat.sum_divisors_prime_pow hq, sum_range_succ', sum_range_succ']
  have hz : ∀ i, lam (q ^ (i + 1 + 1)) = 0 := by
    intro i
    apply hsqf
    intro hs
    have hd : q * q ∣ q ^ (i + 1 + 1) := by
      rw [← pow_two]; exact pow_dvd_pow q (by omega)
    exact hq.one_lt.ne' (Nat.isUnit_iff.mp (hs q hd))
  simp [hz, h1, hqv]

/-- R38 note 011 gate 2 (`@rime-gnomon`): the coprime Leibniz rule
`(χ * f)(em) = (χ * 1)(e)(χ * f)(m) + (χ * f)(e)(χ * 1)(m)` for `χ` multiplicative and `f`
additive on coprime pairs. The hypotheses `e ≠ 0` and `m ≠ 0` turn out to be unused. -/
theorem chi_conv_log_coprime_mul
    (chi f : ℕ → ℝ) (e m : ℕ) (he : e ≠ 0) (hm : m ≠ 0) (hcop : Nat.Coprime e m)
    (hchi : ∀ a b : ℕ, Nat.Coprime a b → chi (a * b) = chi a * chi b)
    (hf : ∀ a b : ℕ, Nat.Coprime a b → f (a * b) = f a + f b) :
    (∑ d ∈ (e * m).divisors, chi d * f ((e * m) / d)) =
      (∑ d ∈ e.divisors, chi d) * (∑ d ∈ m.divisors, chi d * f (m / d)) +
      (∑ d ∈ e.divisors, chi d * f (e / d)) * (∑ d ∈ m.divisors, chi d) := by
  open scoped Pointwise in
  rw [Nat.divisors_mul, ← Finset.image_mul_product,
    sum_image (fun x hx y hy hxy => hcop.mul_injOn_divisors hx hy hxy), sum_product,
    sum_mul_sum, sum_mul_sum, ← sum_add_distrib]
  refine sum_congr rfl fun d1 hd1 => ?_
  rw [← sum_add_distrib]
  refine sum_congr rfl fun d2 hd2 => ?_
  have h1 := Nat.dvd_of_mem_divisors hd1
  have h2 := Nat.dvd_of_mem_divisors hd2
  have hc12 : Nat.Coprime d1 d2 := (hcop.coprime_dvd_left h1).coprime_dvd_right h2
  have hq : Nat.Coprime (e / d1) (m / d2) :=
    (hcop.coprime_dvd_left (Nat.div_dvd_of_dvd h1)).coprime_dvd_right (Nat.div_dvd_of_dvd h2)
  rw [show e * m / (d1 * d2) = (e / d1) * (m / d2) from (Nat.div_mul_div_comm h1 h2).symm,
    hchi _ _ hc12, hf _ _ hq]
  ring

/-- The linear part of `M_{≤R}` at every odd order (R38-04 open step). With `R = j + 1` and
`k = n + 2`, the linear part `2 C(k-2, R-1) - C(k-1, R)` is `≤ 0` if and only if `k ≥ 2R + 1`;
for `R = 2m - 1` that is `k ≥ 4m - 1`. Proof: `(n+1) C(n, j) = C(n+1, j+1) (j+1)`. -/
theorem linear_part_cliff (n j : ℕ) (hj : j ≤ n) :
    2 * n.choose j ≤ (n + 1).choose (j + 1) ↔ 2 * (j + 1) ≤ n + 1 := by
  have key := Nat.add_one_mul_choose_eq n j
  have hpos : 0 < n.choose j := Nat.choose_pos hj
  constructor
  · intro h
    by_contra hc
    rw [not_le] at hc
    have : (n + 1) * n.choose j < 2 * (j + 1) * n.choose j :=
      Nat.mul_lt_mul_of_pos_right hc hpos
    nlinarith
  · intro h
    have : 2 * (j + 1) * n.choose j ≤ (n + 1) * n.choose j := Nat.mul_le_mul_right _ h
    nlinarith

/-- Antitone layer step: for `x ≥ 0` and `g` antitone,
`(r + 1) ∑_{|T| = r+1} g(s_T) ≤ (k - r) ∑_{|S| = r} g(s_S)`. Mirror of `monotone_layer_step`. -/
theorem antitone_layer_step {k : ℕ} (x : Fin k → ℝ) (hx : ∀ i, 0 ≤ x i) (g : ℝ → ℝ)
    (hg : Antitone g) (r : ℕ) :
    ((r : ℝ) + 1) * ∑ T ∈ powersetCard (r + 1) (univ : Finset (Fin k)), g (∑ j ∈ T, x j) ≤
      ((k : ℝ) - r) * ∑ S ∈ powersetCard r (univ : Finset (Fin k)), g (∑ j ∈ S, x j) := by
  rw [← double_count_insert (fun T => g (∑ j ∈ T, x j)) r, mul_sum]
  refine sum_le_sum fun S hS => ?_
  rw [← card_compl_powersetCard hS, ← nsmul_eq_mul, ← sum_const]
  refine sum_le_sum fun l hl => hg ?_
  rw [sum_insert (mem_compl.mp hl)]
  linarith [hx l]

/-- R38 note 016 gate (`@caustic-vernier`, queued for R39, sealed early): the element-deletion
double count `(k - r) T_r ≥ (r + 1) T_{r+1}` for the tent `T_r = ∑_{|S| = r} (1 - 2 s_S)_+`, with
`x ≥ 0`. Stated verbatim with the `filter` form of the layers. -/
theorem delete_layer_step
    (k r : ℕ) (x : Fin k → ℝ) (hx : ∀ i, 0 ≤ x i) :
    (k - r : ℝ) * (∑ S ∈ (Finset.univ : Finset (Finset (Fin k))).filter (fun S => S.card = r),
        max 0 (1 - 2 * ∑ i ∈ S, x i)) ≥
      (r + 1 : ℝ) * (∑ U ∈ (Finset.univ : Finset (Finset (Fin k))).filter
        (fun U => U.card = r + 1), max 0 (1 - 2 * ∑ i ∈ U, x i)) := by
  have hf : ∀ n, (Finset.univ : Finset (Finset (Fin k))).filter (fun S => S.card = n)
      = powersetCard n (univ : Finset (Fin k)) := by
    intro n; rw [powersetCard_eq_filter, powerset_univ]
  rw [hf, hf]
  have hanti : Antitone (fun s : ℝ => max 0 (1 - 2 * s)) :=
    fun a b hab => max_le_max le_rfl (by linarith)
  exact antitone_layer_step x hx _ hanti r

/-- R38 note 020 gate (`@rime-gnomon`, queued for R39, sealed early): the tail-A main-term
credit. From `V (M_P + M_E) ≤ Twins + ρ_B T M_P + ρ_A M_E + ρ_AB T M_E`, `M_E ≤ T M_P`,
`V ≤ ρ_A`, `ρ_AB ≥ 0` and `T ≥ 0`, one gets `M_P (V - (ρ_A - V + ρ_B) T - ρ_AB T²) ≤ Twins`. -/
theorem main_term_tailA_credit
    (Twins MP ME V rhoA rhoB rhoAB T : ℝ)
    (hME : ME ≤ T * MP) (hVA : V ≤ rhoA) (hAB : 0 ≤ rhoAB) (hT : 0 ≤ T)
    (hmain : V * (MP + ME) ≤ Twins + rhoB * T * MP + rhoA * ME + rhoAB * T * ME) :
    MP * (V - (rhoA - V + rhoB) * T - rhoAB * T ^ 2) ≤ Twins := by
  have h1 : (rhoA - V) * ME ≤ (rhoA - V) * (T * MP) :=
    mul_le_mul_of_nonneg_left hME (by linarith)
  have h2 : rhoAB * T * ME ≤ rhoAB * T * (T * MP) :=
    mul_le_mul_of_nonneg_left hME (mul_nonneg hAB hT)
  nlinarith

end Conf2Round38Island3Quorum
