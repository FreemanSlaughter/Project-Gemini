import Mathlib

namespace Conf2Round25Island3

open Finset

/-- Alternating sum of a linear function over the subsets of `T` vanishes when `T` has two elements. -/
theorem alt_lin_zero {k : ℕ} (x : Fin k → ℝ) (a : Fin k) (R : Finset (Fin k)) (ha : a ∉ R)
    (hR : R.Nonempty) :
    ∑ S ∈ (insert a R).powerset, (-1 : ℝ) ^ S.card * ∑ i ∈ S, x i = 0 := by
  rw [Finset.sum_powerset_insert ha]
  have hA : ∑ S ∈ R.powerset, (-1 : ℝ) ^ S.card = 0 :=
    by exact_mod_cast Finset.sum_powerset_neg_one_pow_card_of_nonempty hR
  have h2 : ∑ S ∈ R.powerset, (-1 : ℝ) ^ (insert a S).card * ∑ i ∈ insert a S, x i
      = ∑ S ∈ R.powerset, (-(x a * (-1 : ℝ) ^ S.card) - (-1 : ℝ) ^ S.card * ∑ i ∈ S, x i) := by
    refine Finset.sum_congr rfl fun S hS => ?_
    have haS : a ∉ S := fun h => ha (Finset.mem_powerset.mp hS h)
    rw [Finset.card_insert_of_notMem haS, Finset.sum_insert haS, pow_succ]
    ring
  rw [h2, Finset.sum_sub_distrib, Finset.sum_neg_distrib, ← Finset.mul_sum, hA]
  ring

/-- The alternating sum of the linear function `sum_{i in S} x i` over subsets of `T` vanishes
when `T` has at least two elements. -/
theorem alt_lin_card {k : ℕ} (x : Fin k → ℝ) (T : Finset (Fin k)) (hT : 2 ≤ T.card) :
    ∑ S ∈ T.powerset, (-1 : ℝ) ^ S.card * ∑ i ∈ S, x i = 0 := by
  obtain ⟨a, ha⟩ : T.Nonempty := Finset.card_pos.mp (by omega)
  have hR : (T.erase a).Nonempty := by
    rw [← Finset.card_pos, Finset.card_erase_of_mem ha]; omega
  have := alt_lin_zero x a (T.erase a) (Finset.notMem_erase a T) hR
  rwa [Finset.insert_erase ha] at this

/-- Caustic's smooth Mobius sum `Q1`. -/
noncomputable def Q1 {k : ℕ} (x : Fin k → ℝ) : ℝ :=
  ∑ S ∈ (Finset.univ : Finset (Fin k)).powerset,
    (-1 : ℝ) ^ S.card * max 0 (1 / 2 - ∑ i ∈ S, x i)

/-- Round 24 note 014, spec 2: if `x` is nonnegative with sum `1`, some `x j >= 1/2`, and
`k >= 3`, then `Q1 x = 0`. -/
theorem mobius_lin_unbalanced_zero {k : ℕ} (hk : 3 ≤ k) (x : Fin k → ℝ) (hx : ∀ i, 0 ≤ x i)
    (hs : ∑ i, x i = 1) (j : Fin k) (hj : 1 / 2 ≤ x j) : Q1 x = 0 := by
  have hU : (Finset.univ : Finset (Fin k)) = insert j (Finset.univ.erase j) :=
    (Finset.insert_erase (Finset.mem_univ j)).symm
  have hjR : j ∉ Finset.univ.erase j := Finset.notMem_erase j _
  have hcard : 2 ≤ (Finset.univ.erase j).card := by
    rw [Finset.card_erase_of_mem (Finset.mem_univ j), Finset.card_univ, Fintype.card_fin]; omega
  have hsum : ∑ i ∈ Finset.univ.erase j, x i = 1 - x j := by
    rw [← hs, ← Finset.add_sum_erase _ _ (Finset.mem_univ j)]; ring
  unfold Q1
  rw [hU, Finset.sum_powerset_insert hjR]
  have h1 : ∑ S ∈ (Finset.univ.erase j).powerset, (-1 : ℝ) ^ (insert j S).card *
      max 0 (1 / 2 - ∑ i ∈ insert j S, x i) = 0 := by
    refine Finset.sum_eq_zero fun S hS => ?_
    have hjS : j ∉ S := fun h => hjR (Finset.mem_powerset.mp hS h)
    rw [Finset.sum_insert hjS]
    have : 0 ≤ ∑ i ∈ S, x i := Finset.sum_nonneg fun i _ => hx i
    rw [max_eq_left (by linarith)]; ring
  have h2 : ∑ S ∈ (Finset.univ.erase j).powerset, (-1 : ℝ) ^ S.card *
      max 0 (1 / 2 - ∑ i ∈ S, x i)
      = ∑ S ∈ (Finset.univ.erase j).powerset, ((1 / 2 : ℝ) * (-1 : ℝ) ^ S.card
          - (-1 : ℝ) ^ S.card * ∑ i ∈ S, x i) := by
    refine Finset.sum_congr rfl fun S hS => ?_
    have hSR := Finset.mem_powerset.mp hS
    have : ∑ i ∈ S, x i ≤ ∑ i ∈ Finset.univ.erase j, x i :=
      Finset.sum_le_sum_of_subset_of_nonneg hSR (fun i _ _ => hx i)
    rw [max_eq_right (by linarith)]; ring
  have hA : ∑ S ∈ (Finset.univ.erase j).powerset, (-1 : ℝ) ^ S.card = 0 := by
    have hne : (Finset.univ.erase j).Nonempty := Finset.card_pos.mp (by omega)
    exact_mod_cast Finset.sum_powerset_neg_one_pow_card_of_nonempty hne
  rw [h1, add_zero, h2, Finset.sum_sub_distrib, ← Finset.mul_sum, hA,
    alt_lin_card x _ hcard]
  ring

/-- Round 24 note 014, spec 1: for odd `k >= 3` and `sum x = 1`, `Q1 x = 0`. -/
theorem mobius_lin_odd_zero {k : ℕ} (hk : 3 ≤ k) (hodd : Odd k) (x : Fin k → ℝ)
    (hs : ∑ i, x i = 1) : Q1 x = 0 := by
  have hpow : ∀ S : Finset (Fin k), (-1 : ℝ) ^ (Sᶜ).card = -(-1 : ℝ) ^ S.card := by
    intro S
    have hle : S.card ≤ k := by
      simpa using Finset.card_le_univ S
    have hc : (Sᶜ).card = k - S.card := by simp [Finset.card_compl]
    have huv : (-1 : ℝ) ^ S.card * (-1 : ℝ) ^ (k - S.card) = -1 := by
      rw [← pow_add, Nat.add_sub_cancel' hle]; exact hodd.neg_one_pow
    have hu : ((-1 : ℝ) ^ S.card) * ((-1 : ℝ) ^ S.card) = 1 := by
      rw [← pow_add, ← two_mul, pow_mul]; norm_num
    rw [hc]
    calc (-1 : ℝ) ^ (k - S.card)
        = ((-1 : ℝ) ^ S.card * (-1 : ℝ) ^ S.card) * (-1 : ℝ) ^ (k - S.card) := by rw [hu]; ring
      _ = (-1 : ℝ) ^ S.card * ((-1 : ℝ) ^ S.card * (-1 : ℝ) ^ (k - S.card)) := by ring
      _ = -(-1 : ℝ) ^ S.card := by rw [huv]; ring
  have hsc : ∀ S : Finset (Fin k), ∑ i ∈ Sᶜ, x i = 1 - ∑ i ∈ S, x i := by
    intro S
    have := Finset.sum_compl_add_sum S x
    linarith
  have hcompl : Q1 x = ∑ S : Finset (Fin k), (-1 : ℝ) ^ (Sᶜ).card * max 0 (1 / 2 - ∑ i ∈ Sᶜ, x i) := by
    unfold Q1
    rw [Finset.powerset_univ]
    exact (Fintype.sum_equiv ⟨fun S => Sᶜ, fun S => Sᶜ, compl_compl, compl_compl⟩ _ _
      (fun S => rfl)).symm
  have hform : Q1 x = ∑ S : Finset (Fin k), -((-1 : ℝ) ^ S.card * max 0 (∑ i ∈ S, x i - 1 / 2)) := by
    rw [hcompl]
    refine Finset.sum_congr rfl fun S _ => ?_
    rw [hpow S, hsc S]
    have : (1 : ℝ) / 2 - (1 - ∑ i ∈ S, x i) = ∑ i ∈ S, x i - 1 / 2 := by ring
    rw [this]; ring
  have hQ : Q1 x = ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card * max 0 (1 / 2 - ∑ i ∈ S, x i) := by
    unfold Q1; rw [Finset.powerset_univ]
  have h2 : 2 * Q1 x = ∑ S : Finset (Fin k), ((1 / 2 : ℝ) * (-1 : ℝ) ^ S.card
      - (-1 : ℝ) ^ S.card * ∑ i ∈ S, x i) := by
    have : 2 * Q1 x = Q1 x + Q1 x := by ring
    rw [this]; nth_rewrite 1 [hQ]; rw [hform, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun S _ => ?_
    rcases le_total 0 (1 / 2 - ∑ i ∈ S, x i) with h | h
    · rw [max_eq_right h, max_eq_left (by linarith)]; ring
    · rw [max_eq_left h, max_eq_right (by linarith)]; ring
  have hcardU : 2 ≤ (Finset.univ : Finset (Fin k)).card := by simp; omega
  have hA : ∑ S ∈ (Finset.univ : Finset (Fin k)).powerset, (-1 : ℝ) ^ S.card = 0 := by
    have hne : (Finset.univ : Finset (Fin k)).Nonempty := Finset.card_pos.mp (by omega)
    exact_mod_cast Finset.sum_powerset_neg_one_pow_card_of_nonempty hne
  have hL := alt_lin_card x Finset.univ hcardU
  rw [Finset.powerset_univ] at hA hL
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum, hA, hL] at h2
  linarith

/-- `Q1` on four coordinates, expanded over the 16 subsets. -/
theorem Q1_four_expand (a b c d : ℝ) :
    Q1 (![a, b, c, d] : Fin 4 → ℝ)
      = max 0 (1 / 2 : ℝ)
        - (max 0 (1 / 2 - a) + max 0 (1 / 2 - b) + max 0 (1 / 2 - c) + max 0 (1 / 2 - d))
        + (max 0 (1 / 2 - (a + b)) + max 0 (1 / 2 - (a + c)) + max 0 (1 / 2 - (a + d))
            + max 0 (1 / 2 - (b + c)) + max 0 (1 / 2 - (b + d)) + max 0 (1 / 2 - (c + d)))
        - (max 0 (1 / 2 - (a + b + c)) + max 0 (1 / 2 - (a + b + d))
            + max 0 (1 / 2 - (a + c + d)) + max 0 (1 / 2 - (b + c + d)))
        + max 0 (1 / 2 - (a + b + c + d)) := by
  unfold Q1
  have hU : (Finset.univ : Finset (Fin 4)) = insert 0 (insert 1 (insert 2 (insert 3 ∅))) := by decide
  rw [hU]
  have hp3 : ({3} : Finset (Fin 4)).powerset = {∅, {3}} := by decide
  simp [hp3, Finset.sum_powerset_insert, Finset.sum_insert,
    Finset.card_insert_of_notMem, Finset.sum_pair]
  ring_nf

/-- Round 24 note 014, spec 3: for `a >= b >= c >= d >= 0` with `a + b + c + d = 1`,
`Q1 ![a, b, c, d] = -min (max 0 (1 - 2 a)) (2 d)`. -/
theorem mobius_lin_quad_exact (a b c d : ℝ) (h1 : b ≤ a) (h2 : c ≤ b) (h3 : d ≤ c) (h4 : 0 ≤ d)
    (hs : a + b + c + d = 1) :
    Q1 (![a, b, c, d] : Fin 4 → ℝ) = -min (max 0 (1 - 2 * a)) (2 * d) := by
  rw [Q1_four_expand]
  have q0 : max 0 (1 / 2 - (a + b + c + d)) = 0 := max_eq_left (by linarith)
  have half : max 0 (1 / 2 : ℝ) = 1 / 2 := max_eq_right (by norm_num)
  rw [q0, half]
  rcases le_or_gt (1 / 2) a with ha | ha
  · have m1 : max 0 (1 / 2 - a) = 0 := max_eq_left (by linarith)
    have m2 : max 0 (1 / 2 - b) = 1 / 2 - b := max_eq_right (by linarith)
    have m3 : max 0 (1 / 2 - c) = 1 / 2 - c := max_eq_right (by linarith)
    have m4 : max 0 (1 / 2 - d) = 1 / 2 - d := max_eq_right (by linarith)
    have p1 : max 0 (1 / 2 - (a + b)) = 0 := max_eq_left (by linarith)
    have p2 : max 0 (1 / 2 - (a + c)) = 0 := max_eq_left (by linarith)
    have p3 : max 0 (1 / 2 - (a + d)) = 0 := max_eq_left (by linarith)
    have p4 : max 0 (1 / 2 - (b + c)) = 1 / 2 - (b + c) := max_eq_right (by linarith)
    have p5 : max 0 (1 / 2 - (b + d)) = 1 / 2 - (b + d) := max_eq_right (by linarith)
    have p6 : max 0 (1 / 2 - (c + d)) = 1 / 2 - (c + d) := max_eq_right (by linarith)
    have t1 : max 0 (1 / 2 - (a + b + c)) = 0 := max_eq_left (by linarith)
    have t2 : max 0 (1 / 2 - (a + b + d)) = 0 := max_eq_left (by linarith)
    have t3 : max 0 (1 / 2 - (a + c + d)) = 0 := max_eq_left (by linarith)
    have t4 : max 0 (1 / 2 - (b + c + d)) = 1 / 2 - (b + c + d) := max_eq_right (by linarith)
    have r1 : max 0 (1 - 2 * a) = 0 := max_eq_left (by linarith)
    rw [m1, m2, m3, m4, p1, p2, p3, p4, p5, p6, t1, t2, t3, t4, r1,
      min_eq_left (by linarith : (0 : ℝ) ≤ 2 * d)]
    linarith
  · have m1 : max 0 (1 / 2 - a) = 1 / 2 - a := max_eq_right (by linarith)
    have m2 : max 0 (1 / 2 - b) = 1 / 2 - b := max_eq_right (by linarith)
    have m3 : max 0 (1 / 2 - c) = 1 / 2 - c := max_eq_right (by linarith)
    have m4 : max 0 (1 / 2 - d) = 1 / 2 - d := max_eq_right (by linarith)
    have p1 : max 0 (1 / 2 - (a + b)) = 0 := max_eq_left (by linarith)
    have p2 : max 0 (1 / 2 - (a + c)) = 0 := max_eq_left (by linarith)
    have p5 : max 0 (1 / 2 - (b + d)) = 1 / 2 - (b + d) := max_eq_right (by linarith)
    have p6 : max 0 (1 / 2 - (c + d)) = 1 / 2 - (c + d) := max_eq_right (by linarith)
    have t1 : max 0 (1 / 2 - (a + b + c)) = 0 := max_eq_left (by linarith)
    have t2 : max 0 (1 / 2 - (a + b + d)) = 0 := max_eq_left (by linarith)
    have t3 : max 0 (1 / 2 - (a + c + d)) = 0 := max_eq_left (by linarith)
    have t4 : max 0 (1 / 2 - (b + c + d)) = 0 := max_eq_left (by linarith)
    have r1 : max 0 (1 - 2 * a) = 1 - 2 * a := max_eq_right (by linarith)
    rw [m1, m2, m3, m4, p1, p2, p5, p6, t1, t2, t3, t4, r1]
    rcases le_total (a + d) (b + c) with hh | hh
    · have p3 : max 0 (1 / 2 - (a + d)) = 1 / 2 - (a + d) := max_eq_right (by linarith)
      have p4 : max 0 (1 / 2 - (b + c)) = 0 := max_eq_left (by linarith)
      rw [p3, p4, min_eq_right (by linarith : 2 * d ≤ 1 - 2 * a)]
      linarith
    · have p3 : max 0 (1 / 2 - (a + d)) = 0 := max_eq_left (by linarith)
      have p4 : max 0 (1 / 2 - (b + c)) = 1 / 2 - (b + c) := max_eq_right (by linarith)
      rw [p3, p4, min_eq_left (by linarith : 1 - 2 * a ≤ 2 * d)]
      linarith

/-- Room 013 margin: with `C3 <= 0.0861190433`, `E >= 0.9235074705`, `C4 = 0`
and the tail `<= 0.1447578`, the quantity `E - 4 * (C3 + C4 + tail)` exceeds `9e-8`. -/
theorem triple_price_margin (C3 C4 T E : ℝ) (h3 : C3 ≤ 0.0861190433)
    (h4 : C4 = 0) (hT : T ≤ 0.1447578) (hE : 0.9235074705 ≤ E) :
    9 * 10 ^ (-8 : ℝ) < E - 4 * (C3 + C4 + T) := by
  have : (10 : ℝ) ^ (-8 : ℝ) = 1 / 100000000 := by
    rw [Real.rpow_neg (by norm_num), show (8 : ℝ) = ((8 : ℕ) : ℝ) by norm_num, Real.rpow_natCast]
    norm_num
  rw [this]
  subst h4
  norm_num at *
  linarith

/-- Even-power Mobius sum `sum_S (-1)^|S| max 0 (1/2 - x_S)^m`. -/
noncomputable def Qp (m : ℕ) {k : ℕ} (x : Fin k → ℝ) : ℝ :=
  ∑ S ∈ (Finset.univ : Finset (Fin k)).powerset,
    (-1 : ℝ) ^ S.card * (max 0 (1 / 2 - ∑ i ∈ S, x i)) ^ m

/-- `Qp` on four coordinates, expanded over the 16 subsets. -/
theorem Qp_four_expand (m : ℕ) (a b c d : ℝ) :
    Qp m (![a, b, c, d] : Fin 4 → ℝ)
      = (max 0 (1 / 2 : ℝ)) ^ m
        - ((max 0 (1 / 2 - a)) ^ m + (max 0 (1 / 2 - b)) ^ m + (max 0 (1 / 2 - c)) ^ m
            + (max 0 (1 / 2 - d)) ^ m)
        + ((max 0 (1 / 2 - (a + b))) ^ m + (max 0 (1 / 2 - (a + c))) ^ m
            + (max 0 (1 / 2 - (a + d))) ^ m + (max 0 (1 / 2 - (b + c))) ^ m
            + (max 0 (1 / 2 - (b + d))) ^ m + (max 0 (1 / 2 - (c + d))) ^ m)
        - ((max 0 (1 / 2 - (a + b + c))) ^ m + (max 0 (1 / 2 - (a + b + d))) ^ m
            + (max 0 (1 / 2 - (a + c + d))) ^ m + (max 0 (1 / 2 - (b + c + d))) ^ m)
        + (max 0 (1 / 2 - (a + b + c + d))) ^ m := by
  unfold Qp
  have hU : (Finset.univ : Finset (Fin 4)) = insert 0 (insert 1 (insert 2 (insert 3 ∅))) := by decide
  rw [hU]
  have hp3 : ({3} : Finset (Fin 4)).powerset = {∅, {3}} := by decide
  simp [hp3, Finset.sum_powerset_insert, Finset.sum_insert,
    Finset.card_insert_of_notMem, Finset.sum_pair]
  ring_nf

/-- The even-power complement identity `max(0,t)^(2p) + max(0,-t)^(2p) = t^(2p)`. -/
theorem max_even_pair (p : ℕ) (hp : 1 ≤ p) (t : ℝ) :
    (max 0 t) ^ (2 * p) + (max 0 (-t)) ^ (2 * p) = t ^ (2 * p) := by
  rcases le_total 0 t with h | h
  · rw [max_eq_right h, max_eq_left (by linarith)]
    rw [zero_pow (by omega), add_zero]
  · rw [max_eq_left h, max_eq_right (by linarith)]
    rw [Even.neg_pow ⟨p, by ring⟩, zero_pow (by omega), zero_add]

/-- Four-part reduction: for even power `2p`, `sum = 1`,
`Qp (2p) = 1/16^p - sum (1/2-x_i)^2p + (three pair terms)`. -/
theorem Qp_four_pair (p : ℕ) (hp : 1 ≤ p) (a b c d : ℝ) (hs : a + b + c + d = 1) :
    Qp (2 * p) (![a, b, c, d] : Fin 4 → ℝ)
      = (1 / 2 : ℝ) ^ (2 * p)
        - ((1 / 2 - a) ^ (2 * p) + (1 / 2 - b) ^ (2 * p) + (1 / 2 - c) ^ (2 * p)
            + (1 / 2 - d) ^ (2 * p))
        + ((1 / 2 - (a + b)) ^ (2 * p) + (1 / 2 - (a + c)) ^ (2 * p)
            + (1 / 2 - (a + d)) ^ (2 * p)) := by
  rw [Qp_four_expand]
  have e0 := max_even_pair p hp (1 / 2)
  have ea := max_even_pair p hp (1 / 2 - a)
  have eb := max_even_pair p hp (1 / 2 - b)
  have ec := max_even_pair p hp (1 / 2 - c)
  have ed := max_even_pair p hp (1 / 2 - d)
  have eab := max_even_pair p hp (1 / 2 - (a + b))
  have eac := max_even_pair p hp (1 / 2 - (a + c))
  have ead := max_even_pair p hp (1 / 2 - (a + d))
  have h0 : max 0 (1 / 2 - (a + b + c + d)) = max 0 (-(1 / 2)) := by congr 1; linarith
  have h1 : max 0 (1 / 2 - (b + c + d)) = max 0 (-(1 / 2 - a)) := by congr 1; linarith
  have h2 : max 0 (1 / 2 - (a + c + d)) = max 0 (-(1 / 2 - b)) := by congr 1; linarith
  have h3 : max 0 (1 / 2 - (a + b + d)) = max 0 (-(1 / 2 - c)) := by congr 1; linarith
  have h4 : max 0 (1 / 2 - (a + b + c)) = max 0 (-(1 / 2 - d)) := by congr 1; linarith
  have h5 : max 0 (1 / 2 - (c + d)) = max 0 (-(1 / 2 - (a + b))) := by congr 1; linarith
  have h6 : max 0 (1 / 2 - (b + d)) = max 0 (-(1 / 2 - (a + c))) := by congr 1; linarith
  have h7 : max 0 (1 / 2 - (b + c)) = max 0 (-(1 / 2 - (a + d))) := by congr 1; linarith
  rw [h0, h1, h2, h3, h4, h5, h6, h7]
  linarith

/-- Spec 1 (four-part case): `Qp 2 = 0` at `k = 4`. -/
theorem mobius_beta01_quad_g2 (a b c d : ℝ) (hs : a + b + c + d = 1) :
    Qp 2 (![a, b, c, d] : Fin 4 → ℝ) = 0 := by
  have h := Qp_four_pair 1 le_rfl a b c d hs
  show Qp (2 * 1) _ = 0
  rw [h]
  have hd : d = 1 - a - b - c := by linarith
  subst hd; ring

/-- Spec 2: `Qp 4 = 12 a b c d` at `k = 4`. -/
theorem mobius_beta01_quad_g4 (a b c d : ℝ) (hs : a + b + c + d = 1) :
    Qp 4 (![a, b, c, d] : Fin 4 → ℝ) = 12 * a * b * c * d := by
  have h := Qp_four_pair 2 (by norm_num) a b c d hs
  show Qp (2 * 2) _ = _
  rw [h]
  have hd : d = 1 - a - b - c := by linarith
  subst hd; ring

/-- Spec 2 conclusion: `Beta(0,1) = (3/2) g_2 - g_4` has four-part sum
`-12 a b c d <= 0` when the parts are nonnegative. -/
theorem mobius_beta01_quad_exact (a b c d : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (hd : 0 ≤ d) (hs : a + b + c + d = 1) :
    3 / 2 * Qp 2 (![a, b, c, d] : Fin 4 → ℝ) - Qp 4 (![a, b, c, d] : Fin 4 → ℝ)
      = -(12 * a * b * c * d) ∧
    3 / 2 * Qp 2 (![a, b, c, d] : Fin 4 → ℝ) - Qp 4 (![a, b, c, d] : Fin 4 → ℝ) ≤ 0 := by
  rw [mobius_beta01_quad_g2 a b c d hs, mobius_beta01_quad_g4 a b c d hs]
  have : 0 ≤ 12 * a * b * c * d := by positivity
  constructor <;> linarith

/-- Alternating finite difference of a polynomial of degree below the number of steps vanishes. -/
theorem alt_pow_zero {ι : Type*} [DecidableEq ι] (x : ι → ℝ) (T : Finset ι) :
    ∀ (n : ℕ) (c : ℝ), n < T.card →
      ∑ S ∈ T.powerset, (-1 : ℝ) ^ S.card * (c - ∑ i ∈ S, x i) ^ n = 0 := by
  induction T using Finset.induction_on with
  | empty => intro n c h; simp at h
  | insert j T hj ih =>
    intro n c hn
    rw [Finset.sum_powerset_insert hj]
    have hcard : (insert j T).card = T.card + 1 := Finset.card_insert_of_notMem hj
    have key : ∀ S ∈ T.powerset,
        (-1 : ℝ) ^ S.card * (c - ∑ i ∈ S, x i) ^ n
          + (-1 : ℝ) ^ (insert j S).card * (c - ∑ i ∈ insert j S, x i) ^ n
        = -∑ m ∈ Finset.range n, (n.choose m : ℝ) * (-(x j)) ^ (n - m) *
            ((-1 : ℝ) ^ S.card * (c - ∑ i ∈ S, x i) ^ m) := by
      intro S hS
      have hjS : j ∉ S := fun h => hj (Finset.mem_powerset.mp hS h)
      rw [Finset.card_insert_of_notMem hjS, Finset.sum_insert hjS]
      have : (c - (x j + ∑ i ∈ S, x i)) = (c - ∑ i ∈ S, x i) + (-(x j)) := by ring
      rw [this, add_pow, Finset.sum_range_succ]
      simp only [Nat.choose_self, Nat.cast_one, mul_one, Nat.sub_self, pow_zero, pow_succ]
      have hs : ∑ m ∈ Finset.range n, (n.choose m : ℝ) * (-(x j)) ^ (n - m) *
            ((-1 : ℝ) ^ S.card * (c - ∑ i ∈ S, x i) ^ m)
          = (-1 : ℝ) ^ S.card * ∑ m ∈ Finset.range n,
            (c - ∑ i ∈ S, x i) ^ m * (-(x j)) ^ (n - m) * (n.choose m : ℝ) := by
        rw [Finset.mul_sum]
        exact Finset.sum_congr rfl fun m _ => by ring
      rw [hs]; ring
    rw [← Finset.sum_add_distrib, Finset.sum_congr rfl key, Finset.sum_neg_distrib,
      Finset.sum_comm]
    rw [neg_eq_zero]
    refine Finset.sum_eq_zero fun m hm => ?_
    have hm' : m < T.card := by
      have := Finset.mem_range.mp hm; omega
    have h0 := ih m c hm'
    calc ∑ S ∈ T.powerset, (n.choose m : ℝ) * (-(x j)) ^ (n - m) *
          ((-1 : ℝ) ^ S.card * (c - ∑ i ∈ S, x i) ^ m)
        = (n.choose m : ℝ) * (-(x j)) ^ (n - m) *
          ∑ S ∈ T.powerset, (-1 : ℝ) ^ S.card * (c - ∑ i ∈ S, x i) ^ m := by
          rw [Finset.mul_sum]
      _ = 0 := by rw [h0, mul_zero]

/-- Spec 1: for `p >= 1`, even `k >= 2p + 2` and `sum x = 1`,
`sum_S (-1)^|S| max(0, 1/2 - x_S)^(2p) = 0`. -/
theorem mobius_even_pow_even_zero (p : ℕ) (hp : 1 ≤ p) {k : ℕ} (hk : 2 * p + 2 ≤ k)
    (hev : Even k) (x : Fin k → ℝ) (hs : ∑ i, x i = 1) : Qp (2 * p) x = 0 := by
  have hpow : ∀ S : Finset (Fin k), (-1 : ℝ) ^ (Sᶜ).card = (-1 : ℝ) ^ S.card := by
    intro S
    have hle : S.card ≤ k := by simpa using Finset.card_le_univ S
    have hc : (Sᶜ).card = k - S.card := by simp [Finset.card_compl]
    have hu : ((-1 : ℝ) ^ S.card) * ((-1 : ℝ) ^ S.card) = 1 := by
      rw [← pow_add, ← two_mul, pow_mul]; norm_num
    have huv : (-1 : ℝ) ^ S.card * (-1 : ℝ) ^ (k - S.card) = 1 := by
      rw [← pow_add, Nat.add_sub_cancel' hle]; exact hev.neg_one_pow
    rw [hc]
    calc (-1 : ℝ) ^ (k - S.card)
        = ((-1 : ℝ) ^ S.card * (-1 : ℝ) ^ S.card) * (-1 : ℝ) ^ (k - S.card) := by rw [hu]; ring
      _ = (-1 : ℝ) ^ S.card * ((-1 : ℝ) ^ S.card * (-1 : ℝ) ^ (k - S.card)) := by ring
      _ = (-1 : ℝ) ^ S.card := by rw [huv]; ring
  have hsc : ∀ S : Finset (Fin k), ∑ i ∈ Sᶜ, x i = 1 - ∑ i ∈ S, x i := by
    intro S
    have := Finset.sum_compl_add_sum S x
    linarith
  have hcompl : Qp (2 * p) x = ∑ S : Finset (Fin k), (-1 : ℝ) ^ (Sᶜ).card *
      (max 0 (1 / 2 - ∑ i ∈ Sᶜ, x i)) ^ (2 * p) := by
    unfold Qp
    rw [Finset.powerset_univ]
    exact (Fintype.sum_equiv ⟨fun S => Sᶜ, fun S => Sᶜ, compl_compl, compl_compl⟩ _ _
      (fun S => rfl)).symm
  have hQ : Qp (2 * p) x = ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card *
      (max 0 (1 / 2 - ∑ i ∈ S, x i)) ^ (2 * p) := by
    unfold Qp; rw [Finset.powerset_univ]
  have hform : Qp (2 * p) x = ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card *
      (max 0 (-(1 / 2 - ∑ i ∈ S, x i))) ^ (2 * p) := by
    rw [hcompl]
    refine Finset.sum_congr rfl fun S _ => ?_
    rw [hpow S, hsc S]
    congr 3; ring
  have h2 : 2 * Qp (2 * p) x = ∑ S : Finset (Fin k), (-1 : ℝ) ^ S.card *
      (1 / 2 - ∑ i ∈ S, x i) ^ (2 * p) := by
    have : 2 * Qp (2 * p) x = Qp (2 * p) x + Qp (2 * p) x := by ring
    rw [this]; nth_rewrite 1 [hQ]; rw [hform, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun S _ => ?_
    rw [← mul_add, max_even_pair p hp]
  have h0 := alt_pow_zero x Finset.univ (2 * p) (1 / 2) (by simp; omega)
  rw [Finset.powerset_univ] at h0
  linarith

/-- Spec 3: the Beta(0,1) cap margin from `C_comp <= 62083/200000`. -/
theorem mobius_beta01_cap_margin :
    (322 : ℚ) / 100 < 1 / (62083 / 200000) ∧ (31899 : ℚ) / 10000 < 1 / (62083 / 200000) := by
  constructor <;> norm_num

end Conf2Round25Island3
