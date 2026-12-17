import Mathlib

/-!
# Round 15, Island 1, Tessera-Kernel: Theorem 5 line 45 fibre bounds over `F_3[T]`

Status: live draft. Finite polynomial algebra only. Parseval, Weil inputs and every analytic step
stay outside Lean. Partner file `Island1Weft.lean` holds the Parseval collision count and the
`k = 0` truncation, so they are not repeated here.
-/

open Polynomial

namespace ConferenceNotes.Round15.Island1

/-- Line 45, fibre rigidity: for `u, s` coprime, two solutions of `u^2 w - s^2 v = r` differ by
`(s^2 b, u^2 b)` for one polynomial `b`. No `s != 0` is needed: at `s = 0` coprimality makes `u` a
unit. -/
theorem fibre_rigid (u s w w' v v' : (ZMod 3)[X]) (hc : IsCoprime u s)
    (h : u ^ 2 * w - s ^ 2 * v = u ^ 2 * w' - s ^ 2 * v') :
    ∃ b, w - w' = s ^ 2 * b ∧ v - v' = u ^ 2 * b := by
  have e1 : u ^ 2 * (w - w') = s ^ 2 * (v - v') := by linear_combination h
  by_cases hs : s = 0
  · subst hs
    have hu : IsUnit (u ^ 2) := (isCoprime_zero_right.mp hc).pow 2
    obtain ⟨r, hr⟩ := hu.exists_right_inv
    have hw : w - w' = 0 := by
      have h0 : u ^ 2 * (w - w') = 0 := by rw [e1]; ring
      exact (mul_eq_zero.mp h0).resolve_left hu.ne_zero
    refine ⟨(v - v') * r, by rw [hw]; ring, ?_⟩
    calc v - v' = (u ^ 2 * r) * (v - v') := by rw [hr]; ring
      _ = u ^ 2 * ((v - v') * r) := by ring
  have hc2 : IsCoprime (s ^ 2) (u ^ 2) := (IsCoprime.pow hc : IsCoprime (u ^ 2) (s ^ 2)).symm
  have h1 : s ^ 2 ∣ u ^ 2 * (w - w') := ⟨v - v', e1⟩
  obtain ⟨b, hb⟩ := hc2.dvd_of_dvd_mul_left h1
  refine ⟨b, hb, ?_⟩
  have h3 : s ^ 2 * (v - v') = s ^ 2 * (u ^ 2 * b) := by
    linear_combination (-1 : (ZMod 3)[X]) * e1 + u ^ 2 * hb
  exact mul_left_cancel₀ (pow_ne_zero 2 hs) h3

/-- Red witness for `fibre_rigid`: with `u = s = T` (not coprime), `(w, v) = (1, 1)` and
`(w', v') = (0, 0)` the equation holds, yet `T^2` does not divide `w - w' = 1`. -/
theorem fibre_rigid_red :
    (X : (ZMod 3)[X]) ^ 2 * 1 - X ^ 2 * 1 = X ^ 2 * 0 - X ^ 2 * 0 ∧
    ¬ ∃ b : (ZMod 3)[X], (1 : (ZMod 3)[X]) - 0 = X ^ 2 * b := by
  refine ⟨by ring, ?_⟩
  rintro ⟨b, hb⟩
  have hb0 : b ≠ 0 := by
    rintro rfl
    simp at hb
  have := congrArg natDegree hb
  rw [sub_zero, natDegree_one, natDegree_mul (pow_ne_zero 2 X_ne_zero) hb0, natDegree_pow,
    natDegree_X] at this
  omega

/-- Line 45, fibre size: if `w - w'` and `v - v'` have degree below `M` and
`h_0 <= max (deg u) (deg s)`, the shift `b` is zero or has `deg b + 2 h_0 < M`. So a fibre sits in
a coset of the space of `b` of degree below `M - 2 h_0`. -/
theorem fibre_deg (u s w w' v v' b : (ZMod 3)[X]) (M h0 : ℕ) (hu : u ≠ 0) (hs : s ≠ 0)
    (hh : h0 ≤ max u.natDegree s.natDegree)
    (hw : (w - w').degree < M) (hv : (v - v').degree < M)
    (e1 : w - w' = s ^ 2 * b) (e2 : v - v' = u ^ 2 * b) :
    b = 0 ∨ b.natDegree + 2 * h0 < M := by
  by_cases hb : b = 0
  · exact Or.inl hb
  right
  have hs2 : s ^ 2 ≠ 0 := pow_ne_zero 2 hs
  have hu2 : u ^ 2 ≠ 0 := pow_ne_zero 2 hu
  have h1 : (w - w').natDegree < M := by
    rw [natDegree_lt_iff_degree_lt (by rw [e1]; exact mul_ne_zero hs2 hb)]
    exact hw
  have h2 : (v - v').natDegree < M := by
    rw [natDegree_lt_iff_degree_lt (by rw [e2]; exact mul_ne_zero hu2 hb)]
    exact hv
  rw [e1, natDegree_mul hs2 hb, natDegree_pow] at h1
  rw [e2, natDegree_mul hu2 hb, natDegree_pow] at h2
  omega

/-- Line 45, fibre size: for `u, s` nonzero and coprime, `h_0 <= max (deg u) (deg s)`, any finite
set `F` of pairs `(w, v)` with degrees below `M` and one common value `u^2 w - s^2 v = r` has at
most `3^(M - 2 h_0)` elements. -/
theorem fibre_card (u s r : (ZMod 3)[X]) (M h0 : ℕ) (hu : u ≠ 0) (hs : s ≠ 0)
    (hc : IsCoprime u s) (hh : h0 ≤ max u.natDegree s.natDegree)
    (F : Finset ((ZMod 3)[X] × (ZMod 3)[X]))
    (hF : ∀ p ∈ F, u ^ 2 * p.1 - s ^ 2 * p.2 = r ∧ p.1.degree < M ∧ p.2.degree < M) :
    F.card ≤ 3 ^ (M - 2 * h0) := by
  classical
  rcases F.eq_empty_or_nonempty with rfl | ⟨p0, hp0⟩
  · simp
  have key : ∀ p ∈ F, ∃ b ∈ degreeLT (ZMod 3) (M - 2 * h0),
      p.1 - p0.1 = s ^ 2 * b ∧ p.2 - p0.2 = u ^ 2 * b := by
    intro p hp
    obtain ⟨h1, hw, hv⟩ := hF p hp
    obtain ⟨h1', hw', hv'⟩ := hF p0 hp0
    obtain ⟨b, e1, e2⟩ := fibre_rigid u s p.1 p0.1 p.2 p0.2 hc (h1.trans h1'.symm)
    have hw2 : (p.1 - p0.1).degree < M := lt_of_le_of_lt (degree_sub_le _ _) (max_lt hw hw')
    have hv2 : (p.2 - p0.2).degree < M := lt_of_le_of_lt (degree_sub_le _ _) (max_lt hv hv')
    refine ⟨b, ?_, e1, e2⟩
    rw [mem_degreeLT]
    by_cases hb0 : b = 0
    · simp [hb0]
    · rcases fibre_deg u s p.1 p0.1 p.2 p0.2 b M h0 hu hs hh hw2 hv2 e1 e2 with hb | hb
      · exact absurd hb hb0
      · rw [degree_eq_natDegree hb0]
        exact_mod_cast (by omega : b.natDegree < M - 2 * h0)
  choose! g hgmem hg1 hg2 using key
  let _ : Fintype (degreeLT (ZMod 3) (M - 2 * h0)) :=
    Fintype.ofEquiv (Fin (M - 2 * h0) → ZMod 3)
      (degreeLTEquiv (ZMod 3) (M - 2 * h0)).symm.toEquiv
  have hcard : Fintype.card (degreeLT (ZMod 3) (M - 2 * h0)) = 3 ^ (M - 2 * h0) := by
    rw [Fintype.card_congr (degreeLTEquiv (ZMod 3) (M - 2 * h0)).toEquiv]
    simp
  have hT : ((Finset.univ : Finset (degreeLT (ZMod 3) (M - 2 * h0))).image Subtype.val).card ≤
      3 ^ (M - 2 * h0) := by
    calc _ ≤ (Finset.univ : Finset (degreeLT (ZMod 3) (M - 2 * h0))).card :=
          Finset.card_image_le
      _ = 3 ^ (M - 2 * h0) := by rw [Finset.card_univ, hcard]
  refine le_trans (Finset.card_le_card_of_injOn g ?_ ?_) hT
  · intro p hp
    simp only [Finset.coe_image, Finset.coe_univ, Set.image_univ, Set.mem_range]
    exact ⟨⟨g p, hgmem p hp⟩, rfl⟩
  · intro p hp q hq hpq
    have a1 := hg1 p hp
    have a2 := hg2 p hp
    have b1 := hg1 q hq
    have b2 := hg2 q hq
    rw [hpq] at a1 a2
    exact Prod.ext (sub_left_inj.mp (a1.trans b1.symm)) (sub_left_inj.mp (a2.trans b2.symm))

/-- Line 45, nonzero `k`: from `u^2 w - s^2 v = C k` with `C` of degree `p`, `k != 0`,
`deg u, deg s <= h_0` and `deg w, deg v < M`, we get `deg k + p < M + 2 h_0`. -/
theorem k_count (u s w v C k : (ZMod 3)[X]) (h0 M p : ℕ) (hC : C.natDegree = p) (hC0 : C ≠ 0)
    (hu : u.natDegree ≤ h0) (hs : s.natDegree ≤ h0) (hw : w.natDegree < M)
    (hv : v.natDegree < M) (hk : k ≠ 0) (h : u ^ 2 * w - s ^ 2 * v = C * k) :
    k.natDegree + p < M + 2 * h0 := by
  have h1 := natDegree_sub_le (u ^ 2 * w) (s ^ 2 * v)
  have a1 : (u ^ 2 * w).natDegree ≤ (u ^ 2).natDegree + w.natDegree := natDegree_mul_le
  have a2 : (s ^ 2 * v).natDegree ≤ (s ^ 2).natDegree + v.natDegree := natDegree_mul_le
  have b1 : (u ^ 2).natDegree ≤ 2 * u.natDegree := natDegree_pow_le
  have b2 : (s ^ 2).natDegree ≤ 2 * s.natDegree := natDegree_pow_le
  rw [h, natDegree_mul hC0 hk, hC] at h1
  omega

/-- Line 44: a weight with `|w a| <= 1` on a fibre has fibre sum of norm at most the fibre size. -/
theorem fibre_weight {α : Type*} (S : Finset α) (w : α → ℂ) (hw : ∀ a ∈ S, ‖w a‖ ≤ 1) :
    ‖∑ a ∈ S, w a‖ ≤ S.card := by
  calc ‖∑ a ∈ S, w a‖ ≤ ∑ a ∈ S, ‖w a‖ := norm_sum_le _ _
    _ ≤ ∑ _a ∈ S, (1 : ℝ) := Finset.sum_le_sum hw
    _ = S.card := by simp

/-- Red witness for `fibre_weight`: the weight `2` violates `|w| <= 1` and breaks the bound on a
fibre of size one. -/
theorem fibre_weight_red :
    ‖∑ _a ∈ ({0} : Finset ℕ), (2 : ℂ)‖ = 2 ∧ ¬ (‖∑ _a ∈ ({0} : Finset ℕ), (2 : ℂ)‖ ≤
      (({0} : Finset ℕ).card : ℝ)) := by
  have h : ‖∑ _a ∈ ({0} : Finset ℕ), (2 : ℂ)‖ = 2 := by simp
  refine ⟨h, ?_⟩
  rw [h]
  norm_num

/-! ## Section 5.4: the finite-set skeleton of the common raw class (lines 91 to 100, 112, 121) -/

/-- Lines 91 to 94: the classes partition the index set, so `sum_I f = sum_c M c` with
`M c = sum_{cls i = c} f i`. -/
theorem raw_partition {ι κ : Type*} [Fintype ι] [Fintype κ] [DecidableEq κ] (cls : ι → κ)
    (f : ι → ℝ) :
    ∑ i, f i = ∑ c : κ, ∑ i ∈ Finset.univ.filter (fun i => cls i = c), f i := by
  rw [Finset.sum_fiberwise]

/-- Line 97, Route A: `f i <= K (cls i) * S i` pointwise gives `M c <= K c * sum_{i in c} S i`.
The factor `K c` is constant on the class. -/
theorem route_A {ι κ : Type*} [Fintype ι] [DecidableEq κ] (cls : ι → κ) (f S : ι → ℝ)
    (K : κ → ℝ) (hf : ∀ i, f i ≤ K (cls i) * S i) (c : κ) :
    ∑ i ∈ Finset.univ.filter (fun i => cls i = c), f i ≤
      K c * ∑ i ∈ Finset.univ.filter (fun i => cls i = c), S i := by
  rw [Finset.mul_sum]
  refine Finset.sum_le_sum (fun i hi => ?_)
  have h := hf i
  rw [(Finset.mem_filter.mp hi).2] at h
  exact h

/-- Line 98, Route B: `f <= g` on the class and `0 <= g` off the class give
`M c <= sum_I g`. This is the dropped class membership. -/
theorem route_B {ι κ : Type*} [Fintype ι] [DecidableEq κ] (cls : ι → κ) (f g : ι → ℝ) (c : κ)
    (hfg : ∀ i, cls i = c → f i ≤ g i) (hg : ∀ i, cls i ≠ c → 0 ≤ g i) :
    ∑ i ∈ Finset.univ.filter (fun i => cls i = c), f i ≤ ∑ i, g i := by
  calc ∑ i ∈ Finset.univ.filter (fun i => cls i = c), f i
      ≤ ∑ i ∈ Finset.univ.filter (fun i => cls i = c), g i :=
        Finset.sum_le_sum (fun i hi => hfg i (Finset.mem_filter.mp hi).2)
    _ ≤ ∑ i, g i := by
        refine Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _) ?_
        intro i _ hi
        exact hg i (fun h => hi (Finset.mem_filter.mpr ⟨Finset.mem_univ _, h⟩))

/-- Red witness for `route_B`: on `Fin 2` with `cls = id`, `c = 0`, `f = (1, 0)`, `g = (1, -5)`,
the inequality `f <= g` holds on the class, but `g` is negative off it and the conclusion fails
(`1 <= -4` is false). -/
theorem route_B_red :
    (∀ i : Fin 2, i = 0 → (![1, 0] : Fin 2 → ℝ) i ≤ (![1, -5] : Fin 2 → ℝ) i) ∧
    ¬ (∑ i ∈ Finset.univ.filter (fun i : Fin 2 => i = 0), (![1, 0] : Fin 2 → ℝ) i ≤
      ∑ i, (![1, -5] : Fin 2 → ℝ) i) := by
  refine ⟨?_, ?_⟩
  · intro i hi
    subst hi
    simp
  · simp [Finset.sum_filter, Fin.sum_univ_two]

/-- Line 100: if every class has `M c <= B`, then `sum_I f <= (number of classes) * B`. -/
theorem recombine {ι κ : Type*} [Fintype ι] [Fintype κ] [DecidableEq κ] (cls : ι → κ)
    (f : ι → ℝ) (B : ℝ)
    (h : ∀ c, ∑ i ∈ Finset.univ.filter (fun i => cls i = c), f i ≤ B) :
    ∑ i, f i ≤ Fintype.card κ * B := by
  rw [raw_partition cls f]
  calc ∑ c : κ, ∑ i ∈ Finset.univ.filter (fun i => cls i = c), f i ≤ ∑ _c : κ, B :=
        Finset.sum_le_sum (fun c _ => h c)
    _ = Fintype.card κ * B := by simp

/-- Line 97: `M <= K_y * S` and `0 <= K_sh` give `K_sh * M <= (K_sh * K_y) * S`. The shelf
constant `K_sh` and `K_y` are each charged once. -/
theorem factor_once (Ksh Ky M S : ℝ) (hK : 0 ≤ Ksh) (h : M ≤ Ky * S) :
    Ksh * M ≤ (Ksh * Ky) * S := by
  calc Ksh * M ≤ Ksh * (Ky * S) := mul_le_mul_of_nonneg_left h hK
    _ = (Ksh * Ky) * S := by ring

/-- Red witness for `factor_once`: at `M = 2`, `S = 1`, `K_y = 2`, `K_sh = 1` the hypothesis
`M <= K_y S` holds (`2 <= 2`) but the double charge `K_sh K_y M <= K_sh K_y S` fails
(`4 <= 2`). -/
theorem factor_once_red :
    (2 : ℝ) ≤ 2 * 1 ∧ ¬ ((1 : ℝ) * 2 * 2 ≤ 1 * 2 * 1) := by
  constructor <;> norm_num

/-- Line 112: splitting a sum of `N` terms into slices, `|sum a_k|^4 <= N^3 * sum |a_k|^4`. -/
theorem slice_fourth {ι : Type*} (s : Finset ι) (a : ι → ℂ) :
    ‖∑ k ∈ s, a k‖ ^ 4 ≤ (s.card : ℝ) ^ 3 * ∑ k ∈ s, ‖a k‖ ^ 4 := by
  have h2 : (∑ k ∈ s, ‖a k‖) ^ (3 + 1) ≤ (s.card : ℝ) ^ 3 * ∑ k ∈ s, ‖a k‖ ^ (3 + 1) :=
    pow_sum_le_card_mul_sum_pow (s := s) (f := fun k => ‖a k‖) (fun k _ => norm_nonneg _) 3
  have h3 : ‖∑ k ∈ s, a k‖ ^ 4 ≤ (∑ k ∈ s, ‖a k‖) ^ 4 :=
    pow_le_pow_left₀ (norm_nonneg _) (norm_sum_le _ _) 4
  exact h3.trans h2

/-- Line 112 with `N = 3^(2c)` slices: the factor is `3^(6c)`. -/
theorem slice_fourth_pow {ι : Type*} (s : Finset ι) (a : ι → ℂ) (c : ℕ)
    (hs : s.card = 3 ^ (2 * c)) :
    ‖∑ k ∈ s, a k‖ ^ 4 ≤ (3 : ℝ) ^ (6 * c) * ∑ k ∈ s, ‖a k‖ ^ 4 := by
  have h := slice_fourth s a
  have e : ((s.card : ℕ) : ℝ) ^ 3 = (3 : ℝ) ^ (6 * c) := by
    rw [hs]
    push_cast
    rw [← pow_mul]
    congr 1
    ring
  rw [e] at h
  exact h

/-- Lines 100, 121: `E_i <= B - s` at each of four vertices gives
`(sum E_i) / 4 <= B - s`. -/
theorem vertex_close (E : Fin 4 → ℝ) (B s : ℝ) (h : ∀ i, E i ≤ B - s) :
    (∑ i, E i) / 4 ≤ B - s := by
  have := Finset.sum_le_sum (s := Finset.univ) (fun i _ => h i)
  simp [Fin.sum_univ_four] at this ⊢
  linarith

end ConferenceNotes.Round15.Island1
