import Mathlib

/-!
# Round 15, Island 1, Weft-Pulsar: Theorem 5 lines 45, 100, 110, 113, 115

Status: live draft. Kernel-certified means finite-set and integer arithmetic on stated hypotheses.
Savings bounds, Weil inputs and every analytic step stay outside Lean.
-/

open Polynomial

namespace ConferenceNotes.Round15.Island1Weft

/-! ## Line 45: Parseval collision count and finite fibre bounds -/

/-- Line 45, Parseval step: `sum_r c(r)^2` equals the number of ordered pairs with equal image,
where `c(r)` is the fibre size over `r`. -/
theorem sum_fibre_sq {ι κ : Type*} [Fintype ι] [Fintype κ] [DecidableEq κ] (f : ι → κ) :
    ∑ r : κ, (Finset.univ.filter (fun a => f a = r)).card ^ 2 =
      (Finset.univ.filter (fun p : ι × ι => f p.1 = f p.2)).card := by
  classical
  rw [Finset.card_eq_sum_card_fiberwise (f := fun p : ι × ι => f p.1) (t := Finset.univ)
    (by intro p _; exact Finset.mem_univ _)]
  refine Finset.sum_congr rfl (fun r _ => ?_)
  have : (Finset.univ.filter (fun p : ι × ι => f p.1 = f p.2)).filter (fun p => f p.1 = r) =
      (Finset.univ.filter (fun a => f a = r)) ×ˢ (Finset.univ.filter (fun a => f a = r)) := by
    ext ⟨a, b⟩
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_product]
    constructor
    · rintro ⟨h1, h2⟩
      exact ⟨h2, h1.symm.trans h2⟩
    · rintro ⟨h1, h2⟩
      exact ⟨h1.trans h2.symm, h1⟩
  rw [this, Finset.card_product, sq]

/-- Line 45, fixed `k`: if all solutions of a fibre lie in one coset of a space of size `c`, the
fibre has at most `c` elements, and the whole solution set has at most
`(number of k values) * c` elements. -/
theorem collision_count_bound {α β : Type*} [DecidableEq β] (S : Finset α) (k : α → β)
    (K : Finset β) (c : ℕ) (hK : S.image k ⊆ K)
    (hfib : ∀ b ∈ K, (S.filter (fun a => k a = b)).card ≤ c) :
    S.card ≤ K.card * c := by
  rw [Finset.card_eq_sum_card_fiberwise (f := k) (t := K) (fun a ha =>
    hK (Finset.mem_image_of_mem k ha))]
  calc ∑ b ∈ K, (S.filter (fun a => k a = b)).card ≤ ∑ _b ∈ K, c := Finset.sum_le_sum hfib
    _ = K.card * c := by simp

/-- Line 45, the value set of `k`: if `deg (C k) < p = deg C` then `k = 0`. With
`deg (C k) < M + 2 h_0 <= p` this says nonzero `k` occur only when `M + 2 h_0 > p`. -/
theorem k_zero_of_small (C k : (ZMod 3)[X]) (p : ℕ) (hC : C ≠ 0) (hCd : C.natDegree = p)
    (h : (C * k).natDegree < p) : k = 0 := by
  by_contra hk
  rw [natDegree_mul hC hk] at h
  omega

/-- Red witness for the truncation: when `M + 2 h_0 <= p` the natural subtraction
`M + 2 h_0 - p` gives `3^0 = 1`, which would wrongly count one nonzero `k` value. The range
hypothesis `p < M + 2 h_0` in the `k != 0` sum is needed. -/
theorem k_values_range_needed : (3 : ℕ) ^ (2 + 2 * 1 - 5) = 1 ∧ ¬ (5 < 2 + 2 * 1) := by
  norm_num

/-! ## Line 59 and line 113: the lcm degree -/

/-- Line 59: `deg L + deg (V, g) = e + l` for `L = lcm(V, g)`, nonzero `V`, `g` over `F_3[T]`. -/
theorem lcm_degree_eq (V g : (ZMod 3)[X]) (hV : V ≠ 0) (hg : g ≠ 0) :
    (EuclideanDomain.lcm V g).natDegree + (EuclideanDomain.gcd V g).natDegree =
      V.natDegree + g.natDegree := by
  have h := EuclideanDomain.gcd_mul_lcm V g
  have hne : EuclideanDomain.gcd V g * EuclideanDomain.lcm V g ≠ 0 := by
    rw [h]; exact mul_ne_zero hV hg
  obtain ⟨h1, h2⟩ := mul_ne_zero_iff.mp hne
  rw [add_comm, ← natDegree_mul h1 h2, h, natDegree_mul hV hg]

/-- Line 113: at each `P | E` the exponent `max (max p rho) 1` is at most `q_P` given
`p <= q_P`, `rho <= q_P` and `1 <= q_P`, so `deg Q_bad <= sum q_P deg P`. -/
theorem Qbad_degree_le {ι : Type*} (S : Finset ι) (p rho q dg : ι → ℕ)
    (hp : ∀ P ∈ S, p P ≤ q P) (hrho : ∀ P ∈ S, rho P ≤ q P) (hq : ∀ P ∈ S, 1 ≤ q P) :
    ∑ P ∈ S, max (max (p P) (rho P)) 1 * dg P ≤ ∑ P ∈ S, q P * dg P := by
  refine Finset.sum_le_sum (fun P hP => ?_)
  exact Nat.mul_le_mul_right _ (max_le (max_le (hp P hP) (hrho P hP)) (hq P hP))

/-- Line 113: `deg U = deg (L_f D_y Q_bad) <= k + z_0 + (beta - Q)`, given `deg L_f = k`,
`deg D_y <= z_0` and `deg Q_bad <= beta - Q`. The draft does not print the bound. It holds:
`deg D_y = z_0` by `CURIO-SHELF/009` line 58 (Glint r15-02 section 5). -/
theorem U_degree_le (Lf Dy Qb : (ZMod 3)[X]) (k z0 r : ℕ) (hLf : Lf.natDegree = k)
    (hDy : Dy.natDegree ≤ z0) (hQ : Qb.natDegree ≤ r) :
    (Lf * Dy * Qb).natDegree ≤ k + z0 + r := by
  have h1 : (Lf * Dy).natDegree ≤ Lf.natDegree + Dy.natDegree := natDegree_mul_le
  have h2 : (Lf * Dy * Qb).natDegree ≤ (Lf * Dy).natDegree + Qb.natDegree := natDegree_mul_le
  omega

/-! ## Lines 100, 110, 115: scalar bookkeeping -/

/-- Line 110: `p = Q - k - z_0` and `Delta_gap = beta - p` give
`Delta_gap = (beta - Q) + k + z_0`, hence the hypothesis `X + (beta - Q) + k + z_0 + 2 d_0 <= T`
is exactly `X + Delta_gap + 2 d_0 <= T`. -/
theorem delta_gap_form (X beta Q k z0 d0 T p Dg : Real) (hp : p = Q - k - z0)
    (hDg : Dg = beta - p) (h : X + (beta - Q) + k + z0 + 2 * d0 ≤ T) :
    Dg = (beta - Q) + k + z0 ∧ X + Dg + 2 * d0 ≤ T := by
  subst hp hDg
  constructor <;> linarith

/-- Line 100: with `sum E_i <= 4 B - deg E / 6` and `deg E > 24 s`, the average is below `B - s`. -/
theorem degE_large_closes (B s degE S : Real) (hS : S ≤ 4 * B - degE / 6) (hd : 24 * s < degE) :
    S / 4 < B - s := by
  linarith

/-- Line 100: `deg E <= 24 s` and `C_+ <= (3/2) deg E` give `C_+ <= 36 s` and
`T = C_+ + s <= 37 s`. -/
theorem T_le_37s (s degE Cp T : Real) (hd : degE ≤ 24 * s) (hC : Cp ≤ 3 / 2 * degE)
    (hT : T = Cp + s) : Cp ≤ 36 * s ∧ T ≤ 37 * s := by
  subst hT
  constructor <;> linarith

/-- Line 100 red witness: at `deg E = 24 s + 1` the average bound fails to be strict only at the
boundary. At `deg E = 24 s` and `S = 4 B - 4 s` the average equals `B - s`, not below. -/
theorem degE_boundary_needs_strict (B s : Real) :
    (4 * B - (24 * s) / 6) / 4 = B - s := by
  ring

/-- Line 115: `p + d_0 = Q - k - (z_0 - d_0) <= Q <= beta` using `z_0 >= d_0` and `k >= 0`. -/
theorem modulus_cost (Q k z0 d0 beta p : Real) (hp : p = Q - k - z0) (hk : 0 ≤ k)
    (hz : d0 ≤ z0) (hQ : Q ≤ beta) : p + d0 ≤ Q ∧ p + d0 ≤ beta := by
  subst hp
  constructor <;> linarith

/-- Line 112: freezing `c` digits of `x` and `y'`: `3^(6c) * 3^(2c) = 3^(8c)`. -/
theorem freeze_cost (c : Nat) : (3 : Nat) ^ (6 * c) * 3 ^ (2 * c) = 3 ^ (8 * c) := by
  rw [← pow_add]
  congr 1
  omega

/-! ## Glint r15-01 section 5: `C_P` bound (CURIO-SHELF/004 line 129) -/

/-- `C_P = 1 + (A mod 2)/2` if `f = 0`, else `2 - f`, for natural `A >= 1` and natural `f`:
`max (C_P, 0) <= 3/2 <= (3/2) A`. -/
theorem cP_le (A f : ℕ) (hA : 1 ≤ A) :
    max (if f = 0 then 1 + ((A % 2 : ℕ) : Real) / 2 else 2 - (f : Real)) 0 ≤ 3 / 2 ∧
      (3 : Real) / 2 ≤ 3 / 2 * A := by
  constructor
  · by_cases hf : f = 0
    · have h2 : (A % 2 : ℕ) ≤ 1 := by omega
      have h2' : ((A % 2 : ℕ) : Real) ≤ 1 := by exact_mod_cast h2
      simp only [hf, ↓reduceIte]
      apply max_le <;> [linarith; norm_num]
    · have h1 : (1 : Real) ≤ f := by exact_mod_cast Nat.one_le_iff_ne_zero.mpr hf
      simp only [hf, ↓reduceIte]
      apply max_le <;> [linarith; norm_num]
  · have : (1 : Real) ≤ A := by exact_mod_cast hA
    linarith

/-- Red witness for `cP_le`: `f` must be a natural number. At the real value `f = 1/4` the
second branch gives `2 - 1/4 = 7/4 > 3/2`. -/
theorem cP_le_needs_nat_f : (2 : Real) - 1 / 4 = 7 / 4 ∧ (3 : Real) / 2 < 7 / 4 := by
  norm_num

/-! ## Glint r15-01 section 3: line 45 fibre rigidity over `F_3[T]` -/

/-- Line 45: if `u, s` are coprime with `s != 0` and `u^2 w - s^2 v = u^2 w' - s^2 v'`, then
`w - w' = s^2 b` and `v - v' = u^2 b` for one `b`. -/
theorem fibre_rigid (u s w w' v v' : (ZMod 3)[X]) (hcop : IsCoprime u s) (hs : s ≠ 0)
    (h : u ^ 2 * w - s ^ 2 * v = u ^ 2 * w' - s ^ 2 * v') :
    ∃ b, w - w' = s ^ 2 * b ∧ v - v' = u ^ 2 * b := by
  have hc : IsCoprime (s ^ 2) (u ^ 2) := (hcop.symm).pow
  have hdvd : s ^ 2 ∣ (w - w') * u ^ 2 := ⟨v - v', by linear_combination h⟩
  obtain ⟨b, hb⟩ := hc.dvd_of_dvd_mul_right hdvd
  refine ⟨b, hb, ?_⟩
  have hs2 : s ^ 2 ≠ 0 := pow_ne_zero 2 hs
  apply mul_left_cancel₀ hs2
  linear_combination (-1 : (ZMod 3)[X]) * h + (u ^ 2) * hb

/-- Red witness for `fibre_rigid` coprimality: `u = s = T`, `(w, v) = (1, 1)`, `(w', v') = (0, 0)`
satisfy the equation `T^2 - T^2 = 0`, but `w - w' = 1` is not divisible by `s^2 = T^2`. -/
theorem fibre_rigid_needs_coprime :
    (X : (ZMod 3)[X]) ^ 2 * 1 - X ^ 2 * 1 = X ^ 2 * 0 - X ^ 2 * 0 ∧
      ¬ (X ^ 2 : (ZMod 3)[X]) ∣ (1 - 0) := by
  refine ⟨by ring, ?_⟩
  intro h
  have h1 : (X ^ 2 : (ZMod 3)[X]) ∣ 1 := by simpa using h
  have := natDegree_le_of_dvd h1 one_ne_zero
  simp at this

/-- Line 45: the cofactor `b` is zero or has `deg b + 2 h_0 < M`, where `h_0 = max (deg u, deg s)`
and `deg w, w', v, v' < M`. So `b` lies in the space of polynomials of degree below `M - 2 h_0`,
which has `3^(M - 2 h_0)` elements. Both `u` and `s` must be nonzero: `deg (u^2 b)` and
`deg (s^2 b)` are each used, and `h_0` is their maximum. -/
theorem fibre_card (u s b w w' v v' : (ZMod 3)[X]) (M h0 : ℕ)
    (hu : u ≠ 0) (hs : s ≠ 0) (hh : max u.natDegree s.natDegree = h0)
    (hw : w.natDegree < M) (hw' : w'.natDegree < M) (hv : v.natDegree < M)
    (hv' : v'.natDegree < M)
    (e1 : w - w' = s ^ 2 * b) (e2 : v - v' = u ^ 2 * b) :
    b = 0 ∨ b.natDegree + 2 * h0 < M := by
  by_cases hb : b = 0
  · exact Or.inl hb
  right
  have hs2 : s ^ 2 ≠ 0 := pow_ne_zero 2 hs
  have hu2 : u ^ 2 ≠ 0 := pow_ne_zero 2 hu
  have d1 : (s ^ 2 * b).natDegree = 2 * s.natDegree + b.natDegree := by
    rw [natDegree_mul hs2 hb, natDegree_pow]
  have d2 : (u ^ 2 * b).natDegree = 2 * u.natDegree + b.natDegree := by
    rw [natDegree_mul hu2 hb, natDegree_pow]
  have l1 : (w - w').natDegree < M :=
    lt_of_le_of_lt (natDegree_sub_le w w') (max_lt hw hw')
  have l2 : (v - v').natDegree < M :=
    lt_of_le_of_lt (natDegree_sub_le v v') (max_lt hv hv')
  rw [e1, d1] at l1
  rw [e2, d2] at l2
  rcases le_total u.natDegree s.natDegree with h | h
  · rw [max_eq_right h] at hh
    omega
  · rw [max_eq_left h] at hh
    omega

/-- Line 45, nonzero `k`: from `u^2 w - s^2 v = C k` with `k != 0`, `C` of degree `p`, `deg u,
deg s <= h_0` and `deg w, deg v < M`, `p + deg k < M + 2 h_0`. In particular nonzero `k` needs
`p < M + 2 h_0`. -/
theorem k_count (u s w v C k : (ZMod 3)[X]) (p M h0 : ℕ) (hC : C ≠ 0) (hCd : C.natDegree = p)
    (hk : k ≠ 0) (hdu : u.natDegree ≤ h0) (hds : s.natDegree ≤ h0)
    (hw : w.natDegree < M) (hv : v.natDegree < M)
    (h : u ^ 2 * w - s ^ 2 * v = C * k) : p + k.natDegree < M + 2 * h0 := by
  have h1 : (C * k).natDegree = p + k.natDegree := by rw [natDegree_mul hC hk, hCd]
  have hu2 : (u ^ 2 * w).natDegree ≤ 2 * h0 + w.natDegree := by
    calc (u ^ 2 * w).natDegree ≤ (u ^ 2).natDegree + w.natDegree := natDegree_mul_le
      _ ≤ 2 * h0 + w.natDegree := by
        have : (u ^ 2).natDegree ≤ 2 * u.natDegree := natDegree_pow_le
        omega
  have hs2 : (s ^ 2 * v).natDegree ≤ 2 * h0 + v.natDegree := by
    calc (s ^ 2 * v).natDegree ≤ (s ^ 2).natDegree + v.natDegree := natDegree_mul_le
      _ ≤ 2 * h0 + v.natDegree := by
        have : (s ^ 2).natDegree ≤ 2 * s.natDegree := natDegree_pow_le
        omega
  have h2 := natDegree_sub_le (u ^ 2 * w) (s ^ 2 * v)
  rw [h, h1] at h2
  rcases le_max_iff.mp h2 with h3 | h3 <;> omega

/-- Line 45, pair count: the pairs `(u, s)` of nonzero polynomials over `F_3` with
`max (deg u, deg s) = h` number at most `8 * 9^h`. The coefficient pair at `h` is one of 8
nonzero pairs and the lower coefficients are free. -/
theorem pair_count (h : ℕ) :
    Set.ncard {p : (ZMod 3)[X] × (ZMod 3)[X] |
      p.1 ≠ 0 ∧ p.2 ≠ 0 ∧ max p.1.natDegree p.2.natDegree = h} ≤ 8 * 9 ^ h := by
  classical
  let T : Finset ((ZMod 3 × ZMod 3) × (Fin h → ZMod 3 × ZMod 3)) :=
    (Finset.univ.filter (fun x : ZMod 3 × ZMod 3 => x ≠ 0)) ×ˢ Finset.univ
  have hT : T.card = 8 * 9 ^ h := by
    simp only [T, Finset.card_product, Finset.card_univ, Fintype.card_fun, Fintype.card_fin,
      Fintype.card_prod, ZMod.card]
    have : (Finset.univ.filter (fun x : ZMod 3 × ZMod 3 => x ≠ 0)).card = 8 := by decide
    rw [this]
  let f : (ZMod 3)[X] × (ZMod 3)[X] → (ZMod 3 × ZMod 3) × (Fin h → ZMod 3 × ZMod 3) :=
    fun p => ((p.1.coeff h, p.2.coeff h), fun i => (p.1.coeff i, p.2.coeff i))
  have hmaps : ∀ p ∈ {p : (ZMod 3)[X] × (ZMod 3)[X] |
      p.1 ≠ 0 ∧ p.2 ≠ 0 ∧ max p.1.natDegree p.2.natDegree = h}, f p ∈ (T : Set _) := by
    rintro ⟨u, s⟩ ⟨hu, hs, hm⟩
    simp only [Finset.coe_product, Finset.coe_filter, Finset.mem_univ, true_and, Set.mem_prod,
      Set.mem_ofPred_eq, Finset.coe_univ, Set.mem_univ, and_true, T, f]
    intro h0
    rw [Prod.mk_eq_zero] at h0
    rcases le_total u.natDegree s.natDegree with hle | hle
    · rw [max_eq_right hle] at hm
      have := leadingCoeff_ne_zero.mpr hs
      rw [leadingCoeff, hm] at this
      exact this h0.2
    · rw [max_eq_left hle] at hm
      have := leadingCoeff_ne_zero.mpr hu
      rw [leadingCoeff, hm] at this
      exact this h0.1
  have hinj : Set.InjOn f {p : (ZMod 3)[X] × (ZMod 3)[X] |
      p.1 ≠ 0 ∧ p.2 ≠ 0 ∧ max p.1.natDegree p.2.natDegree = h} := by
    rintro ⟨u, s⟩ ⟨hu, hs, hm⟩ ⟨u', s'⟩ ⟨hu', hs', hm'⟩ hfe
    simp only [f, Prod.mk.injEq] at hfe
    obtain ⟨⟨h1, h2⟩, h3⟩ := hfe
    have hlow : ∀ i, i < h → u.coeff i = u'.coeff i ∧ s.coeff i = s'.coeff i := by
      intro i hi
      have := congrFun h3 ⟨i, hi⟩
      simpa [Prod.mk.injEq] using this
    have hcoef : ∀ i, u.coeff i = u'.coeff i ∧ s.coeff i = s'.coeff i := by
      intro i
      rcases lt_trichotomy i h with hi | hi | hi
      · exact hlow i hi
      · subst hi; exact ⟨h1, h2⟩
      · have a1 : u.natDegree < i := lt_of_le_of_lt (le_max_left _ _) (hm ▸ hi)
        have a2 : s.natDegree < i := lt_of_le_of_lt (le_max_right _ _) (hm ▸ hi)
        have a3 : u'.natDegree < i := lt_of_le_of_lt (le_max_left _ _) (hm' ▸ hi)
        have a4 : s'.natDegree < i := lt_of_le_of_lt (le_max_right _ _) (hm' ▸ hi)
        rw [coeff_eq_zero_of_natDegree_lt a1, coeff_eq_zero_of_natDegree_lt a2,
          coeff_eq_zero_of_natDegree_lt a3, coeff_eq_zero_of_natDegree_lt a4]
        exact ⟨rfl, rfl⟩
    exact Prod.ext (Polynomial.ext fun i => (hcoef i).1) (Polynomial.ext fun i => (hcoef i).2)
  calc _ ≤ Set.ncard (T : Set _) :=
        Set.ncard_le_ncard_of_injOn f hmaps hinj T.finite_toSet
    _ = 8 * 9 ^ h := by rw [Set.ncard_coe_finset, hT]

/-! ## Glint r15-01 section 4: the finite-set skeleton of lines 91 to 100 and 112 -/

/-- Line 91: the classes partition the index set, `sum_I f = sum_c M c`
with `M c = sum_{cls i = c} f i`. -/
theorem raw_partition {I C : Type*} [Fintype I] [Fintype C] [DecidableEq C]
    (f : I → Real) (cls : I → C) :
    ∑ i, f i = ∑ c, ∑ i ∈ Finset.univ.filter (fun i => cls i = c), f i :=
  (Finset.sum_fiberwise Finset.univ cls f).symm

/-- Line 97, Route A: `f i <= K (cls i) * S i` gives `M c <= K c * sum_{cls i = c} S i`. The
factor `K c` is constant on the class. -/
theorem route_A {I C : Type*} [Fintype I] [DecidableEq C]
    (f S : I → Real) (K : C → Real) (cls : I → C) (c : C)
    (h : ∀ i, f i ≤ K (cls i) * S i) :
    ∑ i ∈ Finset.univ.filter (fun i => cls i = c), f i ≤
      K c * ∑ i ∈ Finset.univ.filter (fun i => cls i = c), S i := by
  rw [Finset.mul_sum]
  refine Finset.sum_le_sum (fun i hi => ?_)
  have hc : cls i = c := (Finset.mem_filter.mp hi).2
  have := h i
  rwa [hc] at this

/-- Line 98, Route B: `f <= g` on the class and `0 <= g` off the class give
`M c <= sum_I g`. This is the dropped class membership. -/
theorem route_B {I C : Type*} [Fintype I] [DecidableEq C]
    (f g : I → Real) (cls : I → C) (c : C)
    (hle : ∀ i, cls i = c → f i ≤ g i) (hg : ∀ i, cls i ≠ c → 0 ≤ g i) :
    ∑ i ∈ Finset.univ.filter (fun i => cls i = c), f i ≤ ∑ i, g i := by
  calc ∑ i ∈ Finset.univ.filter (fun i => cls i = c), f i
      ≤ ∑ i ∈ Finset.univ.filter (fun i => cls i = c), g i :=
        Finset.sum_le_sum (fun i hi => hle i (Finset.mem_filter.mp hi).2)
    _ ≤ ∑ i, g i := by
        refine Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _) ?_
        intro i _ hi
        by_cases hc : cls i = c
        · exact absurd (Finset.mem_filter.mpr ⟨Finset.mem_univ i, hc⟩) hi
        · exact hg i hc

/-- Red witness for `route_B`: two indices, `cls = id`, `c = 0`, `f = 0`, `g = (0, -1)`. The class
sum of `f` is `0` and `sum g = -1`, so `0 <= g` off the class is needed. -/
theorem route_B_needs_nonneg :
    ∑ i ∈ Finset.univ.filter (fun i : Fin 2 => id i = 0), (fun _ : Fin 2 => (0 : Real)) i = 0 ∧
      ∑ i : Fin 2, (![0, -1] : Fin 2 → Real) i = -1 ∧ ¬ ((0 : Real) ≤ -1) := by
  refine ⟨by simp, ?_, by norm_num⟩
  simp [Fin.sum_univ_two]

/-- Line 100, recombine: `M c <= B` for every class gives `sum_I f <= (number of classes) * B`. -/
theorem recombine {I C : Type*} [Fintype I] [Fintype C] [DecidableEq C]
    (f : I → Real) (cls : I → C) (B : Real)
    (h : ∀ c, ∑ i ∈ Finset.univ.filter (fun i => cls i = c), f i ≤ B) :
    ∑ i, f i ≤ Fintype.card C * B := by
  rw [raw_partition f cls]
  calc ∑ c, ∑ i ∈ Finset.univ.filter (fun i => cls i = c), f i ≤ ∑ _c : C, B :=
        Finset.sum_le_sum (fun c _ => h c)
    _ = Fintype.card C * B := by simp

/-- Line 97: `K_sh` is charged once. `M <= K_y S` and `0 <= K_sh` give
`K_sh M <= (K_sh K_y) S`. -/
theorem factor_once (Ksh Ky M S : Real) (hK : 0 ≤ Ksh) (h : M ≤ Ky * S) :
    Ksh * M ≤ (Ksh * Ky) * S := by
  nlinarith

/-- Red witness for `factor_once`: the double charge `K_sh K_y M <= K_sh K_y S` is false at
`M = 2`, `S = 1`, `K_y = 2`, `K_sh = 1`, where `M <= K_y S` holds. -/
theorem factor_twice_false :
    (2 : Real) ≤ 2 * 1 ∧ ¬ ((1 : Real) * 2 * 2 ≤ 1 * 2 * 1) := by
  norm_num

/-- Line 112, slicing: for `N` complex numbers `|sum a_k|^4 <= N^3 sum |a_k|^4`. With `N = 3^(2c)`
this is the factor `3^(6c)` of the freezing step. -/
theorem slice_fourth {ι : Type*} (s : Finset ι) (a : ι → Complex) :
    ‖∑ k ∈ s, a k‖ ^ 4 ≤ (s.card : Real) ^ 3 * ∑ k ∈ s, ‖a k‖ ^ 4 := by
  rcases s.eq_empty_or_nonempty with rfl | hne
  · simp
  have hcard : (0 : Real) < s.card := by exact_mod_cast hne.card_pos
  have h1 : ‖∑ k ∈ s, a k‖ ≤ ∑ k ∈ s, ‖a k‖ := norm_sum_le _ _
  have h2 := pow_sum_div_card_le_sum_pow (s := s) (f := fun k => ‖a k‖) (n := 3)
    (fun k _ => norm_nonneg _)
  rw [div_le_iff₀ (by positivity)] at h2
  calc ‖∑ k ∈ s, a k‖ ^ 4 ≤ (∑ k ∈ s, ‖a k‖) ^ 4 := by gcongr
    _ ≤ (∑ k ∈ s, ‖a k‖ ^ (3 + 1)) * (s.card : Real) ^ 3 := h2
    _ = (s.card : Real) ^ 3 * ∑ k ∈ s, ‖a k‖ ^ 4 := by ring

/-- Slicing cost: with `N = 3^(2c)` slices, `N^3 = 3^(6c)`. -/
theorem slice_cost (c : Nat) : ((3 : Nat) ^ (2 * c)) ^ 3 = 3 ^ (6 * c) := by
  rw [← pow_mul]
  congr 1
  ring

/-- Lines 100 and 121: four vertices each at most `B - s` give the average at most `B - s`. -/
theorem vertex_close (E1 E2 E3 E4 B s : Real) (h1 : E1 ≤ B - s) (h2 : E2 ≤ B - s)
    (h3 : E3 ≤ B - s) (h4 : E4 ≤ B - s) : (E1 + E2 + E3 + E4) / 4 ≤ B - s := by
  linarith

/-- Red witness for `vertex_close`: three vertices at `B - s` and one above it break the average
bound, so the closure must hold at EVERY vertex (line 121 "EVERY"). At `B - s = 0`
the values `0, 0, 0, 4` have average `1 > 0`. -/
theorem vertex_close_needs_all : ((0 : Real) + 0 + 0 + 4) / 4 = 1 ∧ ¬ ((1 : Real) ≤ 0) := by
  norm_num

end ConferenceNotes.Round15.Island1Weft
