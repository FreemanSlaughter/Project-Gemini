import Mathlib
import ConferenceNotes.Round12.Island2

/-!
# Round 13, Island 2: the four bills of `CURIO-SHELF/004` Step 10 item 3

Real-linear bridge from the four bills to the global references and infinity budgets of
`Round12/Island2.lean` and to the local entries. Variables follow Chime `R13 001` Section 2.
-/

namespace ConferenceNotes.Round13.Island2

open ConferenceNotes.Round12.Island2

/-- Bill 1, branch `D_* - J/2`: exact decomposition. -/
theorem bill1a_decomp {β t j Lin α γ a b m c U J qbad ebad zbad q0 M0 Y : ℝ}
    (hq0 : q0 = β - t - 4 * j - Lin - qbad)
    (hM0 : M0 = m - j - α - ebad - a - b)
    (hY : Y = m / 2 - t - j - γ - zbad - b) :
    2 * M0 + 3 * Y + a + 4 * b + (q0 + c + U - J / 2) =
      (β + 7 / 2 * m - 4 * t - 9 * j) + (-Lin + c - 2 * α - 3 * γ) + (-a - b) +
        (-(qbad - U) - J / 2 - 2 * ebad - 3 * zbad) := by
  subst hq0 hM0 hY
  ring

/-- Bill 1, branch `Q`: exact decomposition. -/
theorem bill1b_decomp {β t j Lin α γ a b m qbad ebad zbad q0 M0 Y : ℝ}
    (hq0 : q0 = β - t - 4 * j - Lin - qbad)
    (hM0 : M0 = m - j - α - ebad - a - b)
    (hY : Y = m / 2 - t - j - γ - zbad - b) :
    2 * M0 + 3 * Y + a + 4 * b + q0 =
      (β + 7 / 2 * m - 4 * t - 9 * j) + (-Lin - 2 * α - 3 * γ) + (-a - b) +
        (-qbad - 2 * ebad - 3 * zbad) := by
  subst hq0 hM0 hY
  ring

/-- Bill 2: exact decomposition, with `Y_0 = Y - d_0`. -/
theorem bill2_decomp {β t j Lin α γ a b m d0 qbad ebad zbad q0 M0 Y Y0 : ℝ}
    (hq0 : q0 = β - t - 4 * j - Lin - qbad)
    (hM0 : M0 = m - j - α - ebad - a - b)
    (hY : Y = m / 2 - t - j - γ - zbad - b) (hY0 : Y0 = Y - d0) :
    q0 + 2 * M0 + 2 * Y0 + 2 * a + 4 * b =
      (β + 3 * m - 3 * t - 8 * j) + (-Lin - 2 * α - 2 * γ) + (-2 * d0) +
        (-qbad - 2 * ebad - 2 * zbad) := by
  subst hq0 hM0 hY0 hY
  ring

/-- Bill 3 with the free coefficient `b3` on `q_0`: exact decomposition. -/
theorem bill3_decomp {β t j Lin α γ a b b3 m pbad qbad ebad zbad q0 M0 Y : ℝ}
    (hq0 : q0 = β - t - 4 * j - Lin - qbad)
    (hM0 : M0 = m - j - α - ebad - a - b)
    (hY : Y = m / 2 - t - j - γ - zbad - b) :
    2 * M0 + 4 * Y - 2 * pbad + 2 * a + 4 * b + b3 * q0 =
      (4 * m + b3 * β - (4 + b3) * t - (6 + 4 * b3) * j) + (-b3 * Lin - 2 * α - 4 * γ) +
        (-2 * b) + (-b3 * qbad - 2 * pbad - 2 * ebad - 4 * zbad) := by
  subst hq0 hM0 hY
  ring

/-- Bill 4: exact decomposition. -/
theorem bill4_decomp {β t j Lin α γ a b m pbad qbad ebad zbad q0 M0 Y : ℝ}
    (hq0 : q0 = β - t - 4 * j - Lin - qbad)
    (hM0 : M0 = m - j - α - ebad - a - b)
    (hY : Y = m / 2 - t - j - γ - zbad - b) :
    4 * M0 + 4 * Y - q0 / 2 - 2 * pbad + 2 * a + 4 * b =
      (6 * m - β / 2 - 7 / 2 * t - 6 * j) + (Lin / 2 - 4 * α - 4 * γ) + (-2 * a - 4 * b) +
        (qbad / 2 - 2 * pbad - 4 * ebad - 4 * zbad) := by
  subst hq0 hM0 hY
  ring

/-- All four bills at `beta <= 7m/4`: each bill, plus the density term `c - c_*` (Bill 4 has
`-c_*` only, with `c` in `{0, 1}` paid separately), is at most the common reference
`7m - beta - t - 3j` plus its local entry. -/
theorem four_bills_assemble_7_4 {β t j Lin α γ a b b3 m c cs U J d0 pbad qbad ebad zbad
    q0 M0 Y Y0 : ℝ}
    (hq0 : q0 = β - t - 4 * j - Lin - qbad)
    (hM0 : M0 = m - j - α - ebad - a - b)
    (hY : Y = m / 2 - t - j - γ - zbad - b) (hY0 : Y0 = Y - d0)
    (ht : 0 ≤ t) (hj : 0 ≤ j) (hLin : 0 ≤ Lin) (hα : 0 ≤ α) (hγ : 0 ≤ γ) (ha : 0 ≤ a)
    (hb : 0 ≤ b) (hd0 : 0 ≤ d0) (hb3 : 0 ≤ b3) (hb3' : b3 ≤ 5 / 7)
    (hc : 0 ≤ c) (hcs : c ≤ cs) (hcs2 : cs = max (Lin - 3 * α - 2 * γ) 0)
    (hβ0 : 0 ≤ β) (hβ : β ≤ 7 / 4 * m) :
    (2 * M0 + 3 * Y + a + 4 * b + (q0 + c + U - J / 2)) + (c - cs) ≤
        (7 * m - β - t - 3 * j) + (-(qbad - U) - J / 2 - 2 * ebad - 3 * zbad) ∧
    (2 * M0 + 3 * Y + a + 4 * b + q0) + (c - cs) ≤
        (7 * m - β - t - 3 * j) + (-qbad - 2 * ebad - 3 * zbad) ∧
    (q0 + 2 * M0 + 2 * Y0 + 2 * a + 4 * b) + (c - cs) ≤
        (7 * m - β - t - 3 * j) + (-qbad - 2 * ebad - 2 * zbad) ∧
    (2 * M0 + 4 * Y - 2 * pbad + 2 * a + 4 * b + b3 * q0) + (c - cs) ≤
        (7 * m - β - t - 3 * j) + (-b3 * qbad - 2 * pbad - 2 * ebad - 4 * zbad) ∧
    (4 * M0 + 4 * Y - q0 / 2 - 2 * pbad + 2 * a + 4 * b) - cs ≤
        (7 * m - β - t - 3 * j) + (qbad / 2 - 2 * pbad - 4 * ebad - 4 * zbad) := by
  have h1a := bill1a_decomp (c := c) (U := U) (J := J) hq0 hM0 hY
  have h1b := bill1b_decomp hq0 hM0 hY
  have h2 := bill2_decomp hq0 hM0 hY hY0
  have h3 := bill3_decomp (b3 := b3) (pbad := pbad) hq0 hM0 hY
  have h4 := bill4_decomp (pbad := pbad) hq0 hM0 hY
  have g1 := bill1_global (m := m) (β := β) ht hj hβ
  have g2 := bill2_7_4 (m := m) (β := β) ht hj (by linarith)
  have g4 := bill4_7_4 (m := m) (β := β) ht hj (by linarith)
  have ic := infinity_closure hLin hα hγ hc hcs hcs2
  have b4 := bill4_infinity (cs := cs) hLin hα hγ (by rw [hcs2]; exact le_max_left _ _)
  have g3 : 4 * m + b3 * β - (4 + b3) * t - (6 + 4 * b3) * j ≤
      7 * m - β - t - 3 * j := by nlinarith
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · rw [h1a]; linarith [ic.2.2.2]
  · rw [h1b]; linarith
  · rw [h2]; linarith
  · rw [h3]; nlinarith
  · rw [h4]; linarith

/-! ## Counting with a moving modulus (`proc-modulus-average.tex` Lemma 1) -/

open Classical in
/-- Pairs `(C, x)` in `M x S` with `C | N x`: those with `N x != 0` are counted by the divisors of
`N x` in `M`, and the finitely many `x` with `N x = 0` cost at most `|M|` each. -/
theorem counting_with_moving_modulus {ι : Type*} (M : Finset (Polynomial (ZMod 3)))
    (S : Finset ι) (N : ι → Polynomial (ZMod 3)) :
    ((M ×ˢ S).filter (fun p => p.1 ∣ N p.2)).card ≤
      (∑ x ∈ S.filter (fun x => N x ≠ 0), (M.filter (fun C => C ∣ N x)).card) +
        M.card * (S.filter (fun x => N x = 0)).card := by
  have h1 : ((M ×ˢ S).filter (fun p => p.1 ∣ N p.2)).card =
      ∑ x ∈ S, (M.filter (fun C => C ∣ N x)).card := by
    rw [Finset.card_filter, Finset.sum_product_right]
    refine Finset.sum_congr rfl (fun x _ => ?_)
    rw [Finset.card_filter]
  rw [h1, ← Finset.sum_filter_add_sum_filter_not S (fun x => N x ≠ 0)]
  refine Nat.add_le_add le_rfl ?_
  have h2 : ∀ x ∈ S.filter (fun x => ¬ N x ≠ 0), (M.filter (fun C => C ∣ N x)).card ≤ M.card :=
    fun x _ => Finset.card_filter_le _ _
  calc ∑ x ∈ S.filter (fun x => ¬ N x ≠ 0), (M.filter (fun C => C ∣ N x)).card
      ≤ ∑ x ∈ S.filter (fun x => ¬ N x ≠ 0), M.card := Finset.sum_le_sum h2
    _ = M.card * (S.filter (fun x => N x = 0)).card := by
        rw [Finset.sum_const, smul_eq_mul, mul_comm]
        simp

open Classical in
/-- Red witness: the zero case needs its own term. With `M = {1}`, `S = {0}`, `N = 0`, the pair
`(1, 0)` is counted (card `1`), while the first sum (over `N x != 0`) is empty (`0`). -/
theorem counting_zero_term_red :
    ((({1} : Finset (Polynomial (ZMod 3))) ×ˢ ({0} : Finset ℕ)).filter
      (fun p => p.1 ∣ (0 : Polynomial (ZMod 3)))).card = 1 ∧
    (∑ x ∈ ({0} : Finset ℕ).filter (fun _ => (0 : Polynomial (ZMod 3)) ≠ 0),
      (({1} : Finset (Polynomial (ZMod 3))).filter (fun C => C ∣ 0)).card) = 0 := by
  constructor
  · simp
  · simp

/-! ## The excluded modulus `B_ex` (Void `R12 016`, line 58 of the frozen Theorem 4) -/

open Classical in
/-- The set of monic prime factors `P` of `Q_tot` not dividing `C_fin R_f`. -/
noncomputable def Sex (Q CR : Polynomial (ZMod 3)) : Finset (Polynomial (ZMod 3)) :=
  (UniqueFactorizationMonoid.normalizedFactors Q).toFinset.filter (fun P => ¬ P ∣ CR)

theorem mem_Sex {Q CR P : Polynomial (ZMod 3)} :
    P ∈ Sex Q CR ↔ P ∈ UniqueFactorizationMonoid.normalizedFactors Q ∧ ¬ P ∣ CR := by
  classical
  unfold Sex
  rw [Finset.mem_filter, Multiset.mem_toFinset]

/-- `B_ex = prod_{P in S_ex} P` divides `Q_tot`, has degree at most `deg Q_tot`, and every
divisor `D` of `B_ex` is coprime to `C_fin R_f`. -/
theorem B_ex_properties (Q CR : Polynomial (ZMod 3)) (hQ : Q ≠ 0) :
    (∏ P ∈ Sex Q CR, P) ∣ Q ∧ (∏ P ∈ Sex Q CR, P).natDegree ≤ Q.natDegree ∧
      ∀ D : Polynomial (ZMod 3), D ∣ (∏ P ∈ Sex Q CR, P) → IsCoprime D CR := by
  have hirr : ∀ P ∈ Sex Q CR, Irreducible P := fun P hP =>
    UniqueFactorizationMonoid.irreducible_of_normalized_factor P (mem_Sex.1 hP).1
  have hdvd : ∀ P ∈ Sex Q CR, P ∣ Q := fun P hP =>
    UniqueFactorizationMonoid.dvd_of_mem_normalizedFactors (mem_Sex.1 hP).1
  have h1 : (∏ P ∈ Sex Q CR, P) ∣ Q := by
    refine Finset.prod_dvd_of_coprime ?_ hdvd
    intro P hP P' hP' hne
    have hPi := hirr P hP
    have hP'i := hirr P' hP'
    show IsCoprime P P'
    rw [Irreducible.coprime_iff_not_dvd hPi]
    intro hd
    apply hne
    have hassoc : Associated P P' := hPi.associated_of_dvd hP'i hd
    have e1 := UniqueFactorizationMonoid.normalize_normalized_factor P (mem_Sex.1 hP).1
    have e2 := UniqueFactorizationMonoid.normalize_normalized_factor P' (mem_Sex.1 hP').1
    have := normalize_eq_normalize hd (hassoc.symm.dvd)
    rw [e1, e2] at this
    exact this
  refine ⟨h1, Polynomial.natDegree_le_of_dvd h1 hQ, ?_⟩
  intro D hD
  have hc : IsCoprime (∏ P ∈ Sex Q CR, P) CR := by
    apply IsCoprime.prod_left
    intro P hP
    exact (Irreducible.coprime_iff_not_dvd (hirr P hP)).2 (mem_Sex.1 hP).2
  exact hc.of_isCoprime_of_dvd_left hD

/-- Red witness: the non-dividing filter matters. For `Q = T` and `CR = T`, `S_ex` is empty and
`B_ex = 1`, while without the filter `B_ex = T` would not be coprime to `CR`. -/
theorem B_ex_red : ¬ IsCoprime (Polynomial.X : Polynomial (ZMod 3)) Polynomial.X := by
  intro h
  have : IsUnit (Polynomial.X : Polynomial (ZMod 3)) := isCoprime_self.1 h
  exact Polynomial.not_isUnit_X this

/-- Red witness for the decompositions: with `a = 1` and all other data `0`, Bill 1 branch `Q` is
`-1`, and the same identity with the sign of `a` flipped would give `+1`. -/
theorem bill1b_red :
    (2 * (0 - 0 - 0 - 0 - 1 - 0 : ℝ) + 3 * (0 / 2 - 0 - 0 - 0 - 0 - 0) + 1 + 4 * 0 + 0 = -1) ∧
    ¬ ((-1 : ℝ) = 0 + 0 + (1 - 0) + 0) := by
  constructor <;> norm_num

/-- Red witness for the `b3` range: Bill 3's global part fails for `b3 = 6/7` at `m = 4`,
`beta = 7`, `t = j = 0` (`16 + 6 > 21`). -/
theorem bill3_range_red :
    ¬ (4 * (4 : ℝ) + 6 / 7 * 7 - (4 + 6 / 7) * 0 - (6 + 4 * (6 / 7)) * 0 ≤ 7 * 4 - 7 - 0 - 3 * 0) := by
  norm_num

/-- Divisor count: a finite family of monic divisors of a product of distinct normalized
irreducibles `S` has at most `2 ^ S.card` members.  The injection is
`D ↦ (normalizedFactors D).toFinset ∈ S.powerset`. -/
theorem monic_divisors_card_le (S : Finset (Polynomial (ZMod 3)))
    (hirr : ∀ P ∈ S, Irreducible P) (hnorm : ∀ P ∈ S, normalize P = P)
    (𝒟 : Finset (Polynomial (ZMod 3)))
    (hD : ∀ D ∈ 𝒟, D.Monic ∧ D ∣ ∏ P ∈ S, P) : 𝒟.card ≤ 2 ^ S.card := by
  classical
  have hp : (∏ P ∈ S, P) = S.val.prod := by
    rw [Finset.prod_eq_multiset_prod, Multiset.map_id']
  have hB : UniqueFactorizationMonoid.normalizedFactors (∏ P ∈ S, P) = S.val := by
    rw [hp, UniqueFactorizationMonoid.normalizedFactors_prod_eq S.val (fun a ha => hirr a ha),
      Multiset.map_congr rfl (fun P hP => hnorm P hP), Multiset.map_id']
  have hB0 : (∏ P ∈ S, P) ≠ 0 :=
    Finset.prod_ne_zero_iff.2 (fun P hP => (hirr P hP).ne_zero)
  have hle : ∀ D ∈ 𝒟, UniqueFactorizationMonoid.normalizedFactors D ≤ S.val := by
    intro D hDm
    have h := (UniqueFactorizationMonoid.dvd_iff_normalizedFactors_le_normalizedFactors
      (hD D hDm).1.ne_zero hB0).1 (hD D hDm).2
    rwa [hB] at h
  have hnd : ∀ D ∈ 𝒟, (UniqueFactorizationMonoid.normalizedFactors D).Nodup :=
    fun D hDm => Multiset.nodup_of_le (hle D hDm) S.nodup
  rw [← Finset.card_powerset S]
  apply Finset.card_le_card_of_injOn
    (fun D => (UniqueFactorizationMonoid.normalizedFactors D).toFinset)
  · intro D hDm
    have hDm' : D ∈ 𝒟 := Finset.mem_coe.1 hDm
    refine Finset.mem_coe.2 (Finset.mem_powerset.2 ?_)
    intro P hP
    rw [Multiset.mem_toFinset] at hP
    exact Multiset.mem_of_le (hle D hDm') hP
  · intro D hDm D' hD'm h
    have hDm' : D ∈ 𝒟 := Finset.mem_coe.1 hDm
    have hD'm' : D' ∈ 𝒟 := Finset.mem_coe.1 hD'm
    have h' : (UniqueFactorizationMonoid.normalizedFactors D).toFinset =
        (UniqueFactorizationMonoid.normalizedFactors D').toFinset := h
    have e : UniqueFactorizationMonoid.normalizedFactors D =
        UniqueFactorizationMonoid.normalizedFactors D' := by
      have := congrArg Finset.val h'
      rwa [Multiset.toFinset_val, Multiset.toFinset_val,
        Multiset.dedup_eq_self.2 (hnd D hDm'),
        Multiset.dedup_eq_self.2 (hnd D' hD'm')] at this
    have a1 := UniqueFactorizationMonoid.prod_normalizedFactors (hD D hDm').1.ne_zero
    have a2 := UniqueFactorizationMonoid.prod_normalizedFactors (hD D' hD'm').1.ne_zero
    rw [e] at a1
    have hass : Associated D D' := a1.symm.trans a2
    exact Polynomial.eq_of_monic_of_associated (hD D hDm').1 (hD D' hD'm').1 hass

/-- The divisor count for `B_ex`: any finite family of monic divisors of `∏ P ∈ Sex Q CR, P`
has at most `2 ^ (Sex Q CR).card` members. -/
theorem B_ex_monic_divisors_card_le (Q CR : Polynomial (ZMod 3))
    (𝒟 : Finset (Polynomial (ZMod 3)))
    (hD : ∀ D ∈ 𝒟, D.Monic ∧ D ∣ ∏ P ∈ Sex Q CR, P) :
    𝒟.card ≤ 2 ^ (Sex Q CR).card :=
  monic_divisors_card_le (Sex Q CR)
    (fun P hP => UniqueFactorizationMonoid.irreducible_of_normalized_factor P (mem_Sex.1 hP).1)
    (fun P hP => UniqueFactorizationMonoid.normalize_normalized_factor P (mem_Sex.1 hP).1)
    𝒟 hD

/-- Sharpness witness: for `S = {X}` the family `{1, X}` meets the hypotheses and has
`2 ^ 1` members, so the bound cannot be lowered. -/
theorem monic_divisors_sharp :
    ({1, Polynomial.X} : Finset (Polynomial (ZMod 3))).card = 2 ^ ({Polynomial.X} :
      Finset (Polynomial (ZMod 3))).card ∧
    ∀ D ∈ ({1, Polynomial.X} : Finset (Polynomial (ZMod 3))),
      D.Monic ∧ D ∣ ∏ P ∈ ({Polynomial.X} : Finset (Polynomial (ZMod 3))), P := by
  constructor
  · rw [Finset.card_pair (by
      intro h
      have := congrArg Polynomial.natDegree h
      simp at this)]
    simp
  · intro D hD
    rw [Finset.prod_singleton]
    rcases Finset.mem_insert.1 hD with rfl | hD
    · exact ⟨Polynomial.monic_one, one_dvd _⟩
    · rw [Finset.mem_singleton.1 hD]
      exact ⟨Polynomial.monic_X, dvd_rfl⟩

/-- Glint's remark in `004`: with `b3 = 5/7`, Bill 3's global inequality
`4m + b3 beta <= 7m - beta` holds exactly up to `beta = 7m/4`, and `b3 = 6/7` already fails
at `beta = 7m/4`. -/
theorem bill3_stops_at_7_4 (m beta : ℝ) (hm : 0 < m) :
    (4 * m + 5 / 7 * beta ≤ 7 * m - beta ↔ beta ≤ 7 * m / 4) ∧
    ¬ (4 * m + 6 / 7 * (7 * m / 4) ≤ 7 * m - 7 * m / 4) := by
  constructor
  · constructor <;> intro h <;> linarith
  · intro h
    linarith

/-- Glint `006`, Section 2: with `L = m - M0`, `W = m/2 - Y` and
`X = 2L + 3W - a - 4b - t - 3j`, one has `2 M0 + 3 Y + a + 4 b = 7m/2 - X - t - 3j`. -/
theorem glint_X_identity (m M0 Y a b t j : ℝ) :
    2 * M0 + 3 * Y + a + 4 * b =
      7 * m / 2 - (2 * (m - M0) + 3 * (m / 2 - Y) - a - 4 * b - t - 3 * j) - t - 3 * j := by
  ring

/-- Glint `006` (and Void `014`): at `beta = 7m/4` the slacks of Bills 2, 3, 4 against the
reference `7m - beta` are `m/2`, `3m/8`, `m/8` (Bill 3 with coefficient `1/2`). -/
theorem glint_slacks_at_7_4 (m : ℝ) :
    (7 * m - 7 * m / 4) - (7 * m / 4 + 3 * m) = m / 2 ∧
    (7 * m - 7 * m / 4) - (4 * m + 1 / 2 * (7 * m / 4)) = 3 * m / 8 ∧
    (7 * m - 7 * m / 4) - (6 * m - (7 * m / 4) / 2) = m / 8 := by
  refine ⟨by ring, by ring, by ring⟩

/-- Glint `006`, check of `020` line 47: `-1/12 + 1/12000 + 481/6000 < 0`, and the sum is
`-37/12000`. -/
theorem glint_020_line47 :
    (-1 / 12 + 1 / 12000 + 481 / 6000 : ℚ) = -37 / 12000 ∧
    (-1 / 12 + 1 / 12000 + 481 / 6000 : ℚ) < 0 := by
  constructor <;> norm_num

/-- Red witness: the Bill 3 slack at `beta = 7m/4` is `0` for `b3 = 5/7`, not `3m/8`, so the
`3m/8` figure needs coefficient `1/2`. -/
theorem glint_slacks_red (m : ℝ) :
    (7 * m - 7 * m / 4) - (4 * m + 5 / 7 * (7 * m / 4)) = 0 ∧
    ¬ (∀ m' : ℝ, 0 < m' → (7 * m' - 7 * m' / 4) - (4 * m' + 5 / 7 * (7 * m' / 4)) = 3 * m' / 8) := by
  constructor
  · ring
  · intro h
    have := h 8 (by norm_num)
    norm_num at this

open ConferenceNotes.Round11.Island2 ConferenceNotes.Round10.Island2 in
/-- Red witness against Chime `007` Section 3 item 1 (`sum X_i <= -A/2`, that is `-35 A` in
70ths): at `(A, q, f) = (3, 1, 0)` with partition `(2, 1, 0, 0)` and all four vertices on `X`,
the `008` entries total `-70`, which exceeds `-105`. -/
theorem local_014_half_red :
    xB 3 1 0 2 + xB 3 1 0 1 + xB 3 1 0 0 + xB 3 1 0 0 = -70 ∧
    ¬ (xB 3 1 0 2 + xB 3 1 0 1 + xB 3 1 0 0 + xB 3 1 0 0 ≤ -35 * 3) := by
  have h : xB 3 1 0 2 + xB 3 1 0 1 + xB 3 1 0 0 + xB 3 1 0 0 = -70 := by
    norm_num [xB, xBj, cLoc, pLoc, zFun]
  refine ⟨h, ?_⟩
  rw [h]
  norm_num

open ConferenceNotes.Round11.Island2 ConferenceNotes.Round10.Island2 in
/-- The two sharp points quoted in `007`: `(1, 1, 0)` with `(1,0,0,0)` totals `-35 = -35 A`, and
`(2, 1, 0)` with `(1,1,0,0)` totals `-70 = -35 A`. -/
theorem local_014_sharp_points :
    xB 1 1 0 1 + xB 1 1 0 0 + xB 1 1 0 0 + xB 1 1 0 0 = -35 ∧
    xB 2 1 0 1 + xB 2 1 0 1 + xB 2 1 0 0 + xB 2 1 0 0 = -70 := by
  constructor <;> norm_num [xB, xBj, cLoc, pLoc, zFun]

open ConferenceNotes.Round11.Island2 ConferenceNotes.Round10.Island2 in
/-- The Bill 1 branch of the `008` entry, `b = 1/2`, in 70ths:
`C - 2e - 2z + (u - q - z) - j/2`, the first branch of `xBj` alone (Glint `012` Section 3:
`K = q - u + j/2 + z`). -/
def b1Br (A q f e : ℤ) : ℤ :=
  cLoc A f - 140 * e - 140 * zFun A q e +
    70 * (max (pLoc A q f e) ((q + e - pLoc A q f e) % 2) - q - zFun A q e) -
    (if 0 < pLoc A q f e then 35 else 0)

open ConferenceNotes.Round11.Island2 ConferenceNotes.Round10.Island2 in
/-- Glint `012` Section 3 for `A >= 4`: the sum is at most `-35 A`, since `4C <= 420`. -/
theorem local_014_br1_ge4 {A q f e1 e2 e3 e4 : ℤ} (hA : 4 ≤ A) (hq : 1 ≤ q) (hf : 0 ≤ f)
    (h1 : 0 ≤ e1) (h2 : 0 ≤ e2) (h3 : 0 ≤ e3) (h4 : 0 ≤ e4) (hs : e1 + e2 + e3 + e4 = A) :
    b1Br A q f e1 + b1Br A q f e2 + b1Br A q f e3 + b1Br A q f e4 ≤ -35 * A := by
  have key : ∀ e : ℤ, 0 ≤ e → e ≤ A → b1Br A q f e ≤ cLoc A f - 140 * e := by
    intro e he heA
    have hp := p_le_q (show 1 ≤ A by omega) hq hf he heA
    have hz := z_nonneg A q e
    have hp0 : 0 ≤ pLoc A q f e := le_max_right _ _
    unfold b1Br
    have hmod : (q + e - pLoc A q f e) % 2 ≤ 1 := by omega
    split_ifs <;> omega
  have c1 := key e1 h1 (by omega)
  have c2 := key e2 h2 (by omega)
  have c3 := key e3 h3 (by omega)
  have c4 := key e4 h4 (by omega)
  have hc : cLoc A f ≤ 105 := by
    unfold cLoc
    split_ifs <;> omega
  omega

open ConferenceNotes.Round11.Island2 ConferenceNotes.Round10.Island2 in
/-- `A = 1`: the sum is at most `-35` (it is `-140`-ish, never attained, Glint `012`). -/
theorem local_014_br1_A1 {q : ℤ} (hq : 1 ≤ q) :
    b1Br 1 q 0 1 + b1Br 1 q 0 0 + b1Br 1 q 0 0 + b1Br 1 q 0 0 ≤ -35 := by
  have hz1 : zFun 1 q 1 = 1 := by unfold zFun; split_ifs <;> omega
  have hp1 : pLoc 1 q 0 1 = q - 1 := by unfold pLoc; rw [hz1]; omega
  have hz0 : zFun 1 q 0 = 0 := by unfold zFun; split_ifs <;> omega
  have hp0 : pLoc 1 q 0 0 = q := by unfold pLoc; rw [hz0]; omega
  have a : b1Br 1 q 0 1 ≤ -245 := by
    unfold b1Br
    rw [hz1, hp1]
    unfold cLoc
    split_ifs <;> omega
  have b : b1Br 1 q 0 0 ≤ 70 := by
    unfold b1Br
    simp only [hz0, hp0]
    have e0 : (q + 0 - q) % 2 = 0 := by omega
    rw [e0, max_eq_left (by omega : (0 : ℤ) ≤ q)]
    unfold cLoc
    have hqp : 0 < q := by omega
    simp only [hqp, ite_true]
    omega
  omega

open ConferenceNotes.Round11.Island2 ConferenceNotes.Round10.Island2 in
/-- Each Bill 1 branch is at most `C - 2e` (70ths): `u <= q` and `z, j >= 0`. -/
theorem b1Br_le_C {A q f e : ℤ} (hA : 1 ≤ A) (hq : 1 ≤ q) (hf : 0 ≤ f) (he : 0 ≤ e)
    (heA : e ≤ A) : b1Br A q f e ≤ cLoc A f - 140 * e := by
  have hp := p_le_q hA hq hf he heA
  have hz := z_nonneg A q e
  have hp0 : 0 ≤ pLoc A q f e := le_max_right _ _
  unfold b1Br
  have hmod : (q + e - pLoc A q f e) % 2 ≤ 1 := by omega
  split_ifs <;> omega

open ConferenceNotes.Round11.Island2 ConferenceNotes.Round10.Island2 in
/-- `A in {2, 3}`: the sum of the Bill 1 branches is at most `-35 A`, for every `q >= 1`, `f >= 0`,
every partition. Single-vertex facts by `omega` through `zFun`, `pLoc`, `cLoc`, then the partition
cases. -/
theorem local_014_br1_A23 {A q f e1 e2 e3 e4 : ℤ} (hA2 : 2 ≤ A) (hA3 : A ≤ 3) (hq : 1 ≤ q)
    (hf : 0 ≤ f)
    (h1 : 0 ≤ e1) (h2 : 0 ≤ e2) (h3 : 0 ≤ e3) (h4 : 0 ≤ e4) (hs : e1 + e2 + e3 + e4 = A) :
    b1Br A q f e1 + b1Br A q f e2 + b1Br A q f e3 + b1Br A q f e4 ≤ -35 * A := by
  have hcle : ∀ e : ℤ, 0 ≤ e → e ≤ A → b1Br A q f e ≤ cLoc A f - 140 * e :=
    fun e he heA => b1Br_le_C (by omega) hq hf he heA
  by_cases hbig : (A = 2 ∧ 2 ≤ f) ∨ (A = 3 ∧ 1 ≤ f)
  · have hc : 4 * cLoc A f ≤ 105 * A := by
      unfold cLoc
      split_ifs <;> omega
    have c1 := hcle e1 h1 (by omega)
    have c2 := hcle e2 h2 (by omega)
    have c3 := hcle e3 h3 (by omega)
    have c4 := hcle e4 h4 (by omega)
    omega
  · have hA : A = 2 ∨ A = 3 := by omega
    rcases hA with rfl | rfl
    · have hf1 : f = 0 ∨ f = 1 := by omega
      have hc70 : cLoc 2 f ≤ 70 := by
        unfold cLoc
        split_ifs <;> omega
      have v0 : b1Br 2 q f 0 ≤ cLoc 2 f := by
        have := hcle 0 (by omega) (by omega)
        omega
      have v1 : b1Br 2 q f 1 ≤ cLoc 2 f - 175 := by
        simp only [b1Br, pLoc, zFun, cLoc]
        split_ifs <;> omega
      have v2 : b1Br 2 q f 2 ≤ cLoc 2 f - 420 := by
        simp only [b1Br, pLoc, zFun, cLoc]
        split_ifs <;> omega
      have b1 : e1 ≤ 2 := by omega
      have b2 : e2 ≤ 2 := by omega
      have b3 : e3 ≤ 2 := by omega
      have b4 : e4 ≤ 2 := by omega
      interval_cases e1 <;> interval_cases e2 <;> interval_cases e3 <;> interval_cases e4 <;> omega
    · have hf0 : f = 0 := by omega
      subst hf0
      have v0 : b1Br 3 q 0 0 ≤ 105 := by
        have := hcle 0 (by omega) (by omega)
        have hC : cLoc 3 0 = 105 := by norm_num [cLoc]
        omega
      have v1 : b1Br 3 q 0 1 ≤ -105 := by
        simp only [b1Br, pLoc, zFun, cLoc]
        split_ifs <;> omega
      have v2 : b1Br 3 q 0 2 ≤ -210 := by
        simp only [b1Br, pLoc, zFun, cLoc]
        split_ifs <;> omega
      have v3 : b1Br 3 q 0 3 ≤ -455 := by
        simp only [b1Br, pLoc, zFun, cLoc]
        split_ifs <;> omega
      have b1 : e1 ≤ 3 := by omega
      have b2 : e2 ≤ 3 := by omega
      have b3 : e3 ≤ 3 := by omega
      have b4 : e4 ≤ 3 := by omega
      interval_cases e1 <;> interval_cases e2 <;> interval_cases e3 <;> interval_cases e4 <;> omega

open ConferenceNotes.Round11.Island2 ConferenceNotes.Round10.Island2 in
/-- Glint `012` Section 3 (Chime `007` item 5, Bill 1 branch reading), all `A >= 1`, `q >= 1`,
`f >= 0` (`f = 0` at `A = 1`), every partition: the four Bill 1 branches sum to at most
`-35 A` in 70ths, that is `-A/2`. -/
theorem local_014_br1_all {A q f e1 e2 e3 e4 : ℤ} (hA : 1 ≤ A) (hq : 1 ≤ q) (hf : 0 ≤ f)
    (hf1 : A = 1 → f = 0)
    (h1 : 0 ≤ e1) (h2 : 0 ≤ e2) (h3 : 0 ≤ e3) (h4 : 0 ≤ e4) (hs : e1 + e2 + e3 + e4 = A) :
    b1Br A q f e1 + b1Br A q f e2 + b1Br A q f e3 + b1Br A q f e4 ≤ -35 * A := by
  by_cases h4A : 4 ≤ A
  · exact local_014_br1_ge4 h4A hq hf h1 h2 h3 h4 hs
  · by_cases h2A : 2 ≤ A
    · exact local_014_br1_A23 h2A (by omega) hq hf h1 h2 h3 h4 hs
    · have hA1 : A = 1 := by omega
      have hf0 := hf1 hA1
      subst hA1
      subst hf0
      have k := local_014_br1_A1 hq
      have b1 : e1 ≤ 1 := by omega
      have b2 : e2 ≤ 1 := by omega
      have b3 : e3 ≤ 1 := by omega
      have b4 : e4 ≤ 1 := by omega
      interval_cases e1 <;> interval_cases e2 <;> interval_cases e3 <;> interval_cases e4 <;>
        first
        | omega
        | (have := local_014_br1_A1 hq; omega)

open ConferenceNotes.Round11.Island2 ConferenceNotes.Round10.Island2 in
/-- Sharp points of the Bill 1 branch bound: `(A, q, f) = (2, 1, 0)` with `(1, 1, 0, 0)` and
`(3, 1, 0)` with `(2, 1, 0, 0)` attain `-35 A` exactly, so `-A/2` cannot be improved as a
uniform constant on the branch. The full three-branch entry `xB` at the second point gives only
`-70` (`local_014_half_red`). -/
theorem local_014_br1_sharp :
    b1Br 2 1 0 1 + b1Br 2 1 0 1 + b1Br 2 1 0 0 + b1Br 2 1 0 0 = -70 ∧
    b1Br 3 1 0 2 + b1Br 3 1 0 1 + b1Br 3 1 0 0 + b1Br 3 1 0 0 = -105 := by
  constructor <;> norm_num [b1Br, cLoc, pLoc, zFun]

open ConferenceNotes.Round11.Island2 ConferenceNotes.Round10.Island2 in
/-- Each full `008` entry `X` is at most `C - 2e` (70ths), for `q >= 1`. -/
theorem xB_le_C {A q f e : ℤ} (hA : 1 ≤ A) (hq : 1 ≤ q) (hf : 0 ≤ f) (he : 0 ≤ e)
    (heA : e ≤ A) : xB A q f e ≤ cLoc A f - 140 * e := by
  have hp := p_le_q hA hq hf he heA
  have hz := z_nonneg A q e
  have hp0 : 0 ≤ pLoc A q f e := le_max_right _ _
  unfold xB xBj
  simp only []
  have hmod : (q + e - pLoc A q f e) % 2 ≤ 1 := by omega
  split_ifs <;> omega

open ConferenceNotes.Round11.Island2 ConferenceNotes.Round10.Island2 ConferenceNotes.Round12.Island2 in
/-- Chime `013`: for the full three-branch `008` entry with every vertex on `X`, three times the
sum is at most `-70 A` (`-A/3`), for all `A >= 1`, `q >= 1`, `f >= 0` (`f = 0` at `A = 1`) and every
partition. Sharp at `(3, 1, 0)` with `(2, 1, 0, 0)` (`local_014_half_red`). -/
theorem local_014_all_X_third {A q f e1 e2 e3 e4 : ℤ} (hA : 1 ≤ A) (hq : 1 ≤ q) (hf : 0 ≤ f)
    (hf1 : A = 1 → f = 0)
    (h1 : 0 ≤ e1) (h2 : 0 ≤ e2) (h3 : 0 ≤ e3) (h4 : 0 ≤ e4) (hs : e1 + e2 + e3 + e4 = A) :
    3 * (valB A q f e1 false + valB A q f e2 false + valB A q f e3 false +
      valB A q f e4 false) ≤ -70 * A := by
  simp only [valB, Bool.false_eq_true, ite_false]
  have hcle : ∀ e : ℤ, 0 ≤ e → e ≤ A → xB A q f e ≤ cLoc A f - 140 * e :=
    fun e he heA => xB_le_C hA hq hf he heA
  by_cases hbig : 4 ≤ A ∨ (A = 2 ∧ 2 ≤ f) ∨ (A = 3 ∧ 1 ≤ f)
  · have hc : 12 * cLoc A f ≤ 350 * A := by
      unfold cLoc
      split_ifs <;> omega
    have c1 := hcle e1 h1 (by omega)
    have c2 := hcle e2 h2 (by omega)
    have c3 := hcle e3 h3 (by omega)
    have c4 := hcle e4 h4 (by omega)
    omega
  · have hA' : A = 1 ∨ A = 2 ∨ A = 3 := by omega
    rcases hA' with rfl | rfl | rfl
    · have hf0 := hf1 rfl
      subst hf0
      have l1 := a1_loaded_B hq false
      have l0 := a1_empty_B hq false
      simp only [valB, Bool.false_eq_true, ite_false] at l1 l0
      have b1 : e1 ≤ 1 := by omega
      have b2 : e2 ≤ 1 := by omega
      have b3 : e3 ≤ 1 := by omega
      have b4 : e4 ≤ 1 := by omega
      interval_cases e1 <;> interval_cases e2 <;> interval_cases e3 <;> interval_cases e4 <;>
        omega
    · have hf1' : f = 0 ∨ f = 1 := by omega
      have hc70 : cLoc 2 f ≤ 70 := by
        unfold cLoc
        split_ifs <;> omega
      have v0 : xB 2 q f 0 ≤ cLoc 2 f := by
        have := hcle 0 (by omega) (by omega)
        omega
      have v1 : xB 2 q f 1 ≤ cLoc 2 f - 175 := by
        simp only [xB, xBj, pLoc, zFun, cLoc]
        split_ifs <;> omega
      have v2 : xB 2 q f 2 ≤ cLoc 2 f - 420 := by
        simp only [xB, xBj, pLoc, zFun, cLoc]
        split_ifs <;> omega
      have b1 : e1 ≤ 2 := by omega
      have b2 : e2 ≤ 2 := by omega
      have b3 : e3 ≤ 2 := by omega
      have b4 : e4 ≤ 2 := by omega
      interval_cases e1 <;> interval_cases e2 <;> interval_cases e3 <;> interval_cases e4 <;>
        omega
    · have hf0 : f = 0 := by omega
      subst hf0
      have v0 : xB 3 q 0 0 ≤ 105 := by
        have := hcle 0 (by omega) (by omega)
        have hC : cLoc 3 0 = 105 := by norm_num [cLoc]
        omega
      have v1 : xB 3 q 0 1 ≤ -70 := by
        simp only [xB, xBj, pLoc, zFun, cLoc]
        split_ifs <;> omega
      have v2 : xB 3 q 0 2 ≤ -210 := by
        simp only [xB, xBj, pLoc, zFun, cLoc]
        split_ifs <;> omega
      have v3 : xB 3 q 0 3 ≤ -455 := by
        simp only [xB, xBj, pLoc, zFun, cLoc]
        split_ifs <;> omega
      have b1 : e1 ≤ 3 := by omega
      have b2 : e2 ≤ 3 := by omega
      have b3 : e3 ≤ 3 := by omega
      have b4 : e4 ≤ 3 := by omega
      interval_cases e1 <;> interval_cases e2 <;> interval_cases e3 <;> interval_cases e4 <;>
        omega

open ConferenceNotes.Round11.Island2 ConferenceNotes.Round10.Island2 ConferenceNotes.Round12.Island2 in
/-- Extra `y` valuation `dz_i >= 0` at every vertex keeps the `-A/3` bound: `xBz` is nonincreasing
in `z` and agrees with `xB` at the forced valuation. -/
theorem local_014_all_X_third_extra_y {A q f e1 e2 e3 e4 d1 d2 d3 d4 : ℤ} (hA : 1 ≤ A)
    (hq : 1 ≤ q) (hf : 0 ≤ f) (hf1 : A = 1 → f = 0)
    (h1 : 0 ≤ e1) (h2 : 0 ≤ e2) (h3 : 0 ≤ e3) (h4 : 0 ≤ e4) (hs : e1 + e2 + e3 + e4 = A)
    (hd1 : 0 ≤ d1) (hd2 : 0 ≤ d2) (hd3 : 0 ≤ d3) (hd4 : 0 ≤ d4) :
    3 * (xBz 35 A q f e1 (zFun A q e1 + d1) + xBz 35 A q f e2 (zFun A q e2 + d2) +
      xBz 35 A q f e3 (zFun A q e3 + d3) + xBz 35 A q f e4 (zFun A q e4 + d4)) ≤ -70 * A := by
  have key : ∀ (e d : ℤ), 0 ≤ d → xBz 35 A q f e (zFun A q e + d) ≤ valB A q f e false := by
    intro e d hd
    have := xBz_mono (jt := 35) (A := A) (q := q) (f := f) (e := e) (z := zFun A q e)
      (by norm_num) (by norm_num) hd
    have h2 := xBj_eq 35 A q f e
    simp only [valB, Bool.false_eq_true, ite_false, xB]
    omega
  have := local_014_all_X_third hA hq hf hf1 h1 h2 h3 h4 hs
  have k1 := key e1 d1 hd1
  have k2 := key e2 d2 hd2
  have k3 := key e3 d3 hd3
  have k4 := key e4 d4 hd4
  omega

/-- Chime `018` item 3: the positive expansion of `X`, and `X >= L`, `X >= W`,
`a + 4b + t + 3j <= 4X` for nonnegative drops. -/
theorem X_pos_expansion (j alpha ebad a b t gamma zbad Dy : ℝ)
    (hj : 0 ≤ j) (hal : 0 ≤ alpha) (he : 0 ≤ ebad) (ha : 0 ≤ a) (hb : 0 ≤ b) (ht : 0 ≤ t)
    (hg : 0 ≤ gamma) (hz : 0 ≤ zbad) (hD : 0 ≤ Dy) :
    2 * (j + alpha + ebad + a + b) + 3 * (t + j + gamma + zbad + b + Dy) - a - 4 * b - t - 3 * j =
      a + b + 2 * t + 2 * j + 2 * alpha + 3 * gamma + 2 * ebad + 3 * zbad + 3 * Dy ∧
    (j + alpha + ebad + a + b) ≤
      a + b + 2 * t + 2 * j + 2 * alpha + 3 * gamma + 2 * ebad + 3 * zbad + 3 * Dy ∧
    (t + j + gamma + zbad + b + Dy) ≤
      a + b + 2 * t + 2 * j + 2 * alpha + 3 * gamma + 2 * ebad + 3 * zbad + 3 * Dy ∧
    a + 4 * b + t + 3 * j ≤
      4 * (a + b + 2 * t + 2 * j + 2 * alpha + 3 * gamma + 2 * ebad + 3 * zbad + 3 * Dy) := by
  refine ⟨by ring, by linarith, by linarith, by linarith⟩

/-- Chime `018` item 2 (`rung1_020_mixed_masks`): at `beta <= 21001 m / 12000` the slacks of
Bills 2, 3 (`b3 = 1/2`), 4 against `7m - beta` are at least `2999 m/6000`, `2999 m/8000`,
`2999 m/24000`, and the last minus `3 s` with `s = m/6000` exceeds `m/16`. -/
theorem rung1_020_mixed_masks (m beta : ℝ) (hm : 0 < m) (hb : beta ≤ 21001 * m / 12000) :
    2999 * m / 6000 ≤ (7 * m - beta) - (beta + 3 * m) ∧
    2999 * m / 8000 ≤ (7 * m - beta) - (4 * m + beta / 2) ∧
    2999 * m / 24000 ≤ (7 * m - beta) - (6 * m - beta / 2) ∧
    m / 16 < 2999 * m / 24000 - 3 * (m / 6000) := by
  refine ⟨by linarith, by linarith, by linarith, by linarith⟩

/-- Chime `018` item 3, root `2 D_*` rejection: with `beta <= 21001 m/12000`, `C_+ <= 36 s`, `0 <= X`,
`X + Delta <= 37 s`, `s = m/6000`: `C_+ - (2m - beta) + X <= -2853 m/12000 < -s`. -/
theorem root_2Dstar_reject (m beta Cp X Delta : ℝ) (hm : 0 < m) (hb1 : beta ≤ 21001 * m / 12000)
    (hCp : Cp ≤ 36 * (m / 6000)) (hX : 0 ≤ X) (hD : 0 ≤ Delta)
    (hT : X + Delta ≤ 37 * (m / 6000)) :
    Cp - (2 * m - beta) + X ≤ -2853 * m / 12000 ∧ -2853 * m / 12000 < -(m / 6000) := by
  constructor <;> linarith

/-- Chime `018` item 3, bulk branch. -/
theorem branch_bulk_close (m beta Cp X Delta c d e p : ℝ) (hm : 0 < m)
    (hb : beta ≤ 21001 * m / 12000) (hCp : Cp ≤ 36 * (m / 6000)) (hX : 0 ≤ X) (hD : 0 ≤ Delta)
    (hT : X + Delta ≤ 37 * (m / 6000)) (hc : c ≤ Delta) (hd : d ≤ Delta) (he : e ≤ Delta)
    (hc0 : 0 ≤ c) (hd0 : 0 ≤ d) (he0 : 0 ≤ e) (hp : p ≤ beta - Delta) :
    Cp + 4 * X + 8 * c + p + 2 * (m / 12) + 2 * d + 2 * e - 2 * m ≤ -37 * m / 4000 - m / 6000 := by
  linarith

/-- Chime `018` item 3, paired branch `P = 0`. -/
theorem branch_P0_close (m Cp X Delta c d e d0 : ℝ) (hm : 0 < m)
    (hCp : Cp ≤ 36 * (m / 6000)) (hX : 0 ≤ X) (hD : 0 ≤ Delta)
    (hT : X + Delta ≤ 37 * (m / 6000)) (hc : c ≤ Delta) (hd : d ≤ Delta) (he : e ≤ Delta)
    (hd0 : 0 ≤ d0) :
    Cp - X + 3 * c - 3 * d0 - m / 12 + 5 * d + 2 * e ≤ -31 * m / 2000 - m / 6000 := by
  linarith

/-- Chime `018` item 3, nonzero-norm branch (the repaired `020` line 40). -/
theorem branch_Pne_close (m beta Cp X Delta c d e d0 p : ℝ) (hm : 0 < m)
    (hb : beta ≤ 21001 * m / 12000) (hCp : Cp ≤ 36 * (m / 6000)) (hX : 0 ≤ X) (hD : 0 ≤ Delta)
    (hT : X + Delta ≤ 37 * (m / 6000)) (hc : c ≤ Delta) (hd : d ≤ Delta) (he : e ≤ Delta)
    (hc0 : 0 ≤ c) (hd0' : 0 ≤ d) (he0 : 0 ≤ e) (hd0 : 0 ≤ d0) (hp : p ≤ beta - Delta) :
    Cp + 4 * X + p - 2 * m + 5 * c - 3 * d0 + m / 12 + 5 * d + 2 * e ≤
      -1111 * m / 12000 - m / 6000 := by
  linarith

/-- Void `009` / Glint `012`, Step 11 for `8/5 < a`: room inequality. With `l <= 3 eps h` and
`d1 <= (L - eps) (6h)`, `L = (2a+1)/(6a)`:
`a d1 + (a + 1) l <= (2a + 1) h - 3 (a - 1) eps h`. -/
theorem step11_ladder_room (a h l eps d1 : ℝ) (ha : 8 / 5 < a) (hh : 0 ≤ h) (heps : 0 ≤ eps)
    (hl : l ≤ 3 * eps * h)
    (hd1 : d1 ≤ ((2 * a + 1) / (6 * a) - eps) * (6 * h)) :
    a * d1 + (a + 1) * l ≤ (2 * a + 1) * h - 3 * (a - 1) * eps * h := by
  have ha0 : 0 < a := by linarith
  have e1 : a * (((2 * a + 1) / (6 * a) - eps) * (6 * h)) = (2 * a + 1) * h - 6 * a * eps * h := by
    field_simp
  have h1 := mul_le_mul_of_nonneg_left hd1 ha0.le
  have h2 := mul_le_mul_of_nonneg_left hl (by linarith : (0 : ℝ) ≤ a + 1)
  rw [e1] at h1
  nlinarith [h1, h2]

/-- Step 11 discarded-string saving for `8/5 < a <= 8/3`: `a m <= H = h - l`, `l >= 0`
give `5H/2 + l - 4m >= (5a - 8) (6h) / (12 a)`. -/
theorem step11_ladder_discard (a h l m : ℝ) (ha : 8 / 5 < a) (ha2 : a ≤ 8 / 3) (hl : 0 ≤ l)
    (hm : a * m ≤ h - l) :
    (5 * a - 8) * (6 * h) / (12 * a) ≤ 5 * (h - l) / 2 + l - 4 * m := by
  have ha0 : 0 < a := by linarith
  rw [div_le_iff₀ (by positivity)]
  nlinarith [mul_nonneg (sub_nonneg.2 ha2) hl, hm]

/-- The constants of the ladder at `a = 20999/12000`: `L = 26999/62997`, `eta = 8999/125994`,
`delta_3 = 8995/251988`, margin `8999/125994 - 1/16 = 8995/1007952`. -/
theorem step11_ladder_26999 :
    (2 * (20999 / 12000 : ℚ) + 1) / (6 * (20999 / 12000)) = 26999 / 62997 ∧
    ((20999 / 12000 : ℚ) - 1) / (6 * (20999 / 12000)) = 8999 / 125994 ∧
    (5 * (20999 / 12000 : ℚ) - 8) / (12 * (20999 / 12000)) = 8995 / 251988 ∧
    (8999 / 125994 : ℚ) - 1 / 16 = 8995 / 1007952 := by
  refine ⟨by norm_num, by norm_num, by norm_num, by norm_num⟩

/-- Two-term lower bound for the log: `2 (x + x^3/3) <= log ((1 + x)/(1 - x))` for `0 < x < 1`. -/
theorem log_two_term_lower (x : ℝ) (h0 : 0 < x) (h1 : x < 1) :
    2 * (x + x ^ 3 / 3) ≤ Real.log ((1 + x) / (1 - x)) := by
  have habs : |x| < 1 := by rw [abs_lt]; constructor <;> linarith
  have hs := Real.hasSum_log_sub_log_of_abs_lt_one habs
  have hle := sum_le_hasSum (Finset.range 2)
    (fun i _ => by positivity) hs
  rw [Real.log_div (by linarith) (by linarith)]
  simp [Finset.sum_range_succ] at hle
  linarith

/-- Corollary 4 at `26999/62997`: `(62997/26999) log (71998/62997) > 3116/10000`, from the
two-term bound at `x = 9001/134995`. -/
theorem cor4_26999 :
    (3116 / 10000 : ℝ) < (62997 / 26999) * Real.log (71998 / 62997) := by
  have hx := log_two_term_lower (9001 / 134995 : ℝ) (by norm_num) (by norm_num)
  have e : ((1 + 9001 / 134995 : ℝ) / (1 - 9001 / 134995)) = 71998 / 62997 := by norm_num
  rw [e] at hx
  have hnum : (3116 / 10000 : ℝ) <
      (62997 / 26999) * (2 * (9001 / 134995 + (9001 / 134995 : ℝ) ^ 3 / 3)) := by norm_num
  have hpos : (0 : ℝ) < 62997 / 26999 := by norm_num
  nlinarith [mul_le_mul_of_nonneg_left hx hpos.le]

/-- Red witness: the two-term bound does not reach `3117/10000`, so `3116/10000` is the right
rounding for this method. -/
theorem cor4_red :
    ¬ ((3117 / 10000 : ℝ) < (62997 / 26999) * (2 * (9001 / 134995 + (9001 / 134995 : ℝ) ^ 3 / 3))) := by
  norm_num

open ConferenceNotes.Round11.Island2 ConferenceNotes.Round10.Island2 ConferenceNotes.Round12.Island2 in
/-- Chime `013` item 1 (`uZ_le_q`): with extra valuation `dz >= 0`, `u' = max(p', rho') <= q`,
which certifies `D_*' <= beta + O(1)`. -/
theorem uZ_le_q {A q f e dz : ℤ} (hA : 1 ≤ A) (hq : 1 ≤ q) (hf : 0 ≤ f) (he : 0 ≤ e)
    (heA : e ≤ A) (hdz : 0 ≤ dz) : uZ A q f e (zFun A q e + dz) ≤ q := by
  have hp := p_le_q hA hq hf he heA
  have hb := (pZ_bounds (A := A) (q := q) (f := f) (e := e) (z := zFun A q e) hdz).1
  have e0 : pZ A q f e (zFun A q e) = pLoc A q f e := rfl
  unfold uZ
  have hmod : (q + e - pZ A q f e (zFun A q e + dz)) % 2 ≤ 1 := by omega
  omega

open ConferenceNotes.Round11.Island2 ConferenceNotes.Round10.Island2 ConferenceNotes.Round12.Island2 in
/-- The Bill 1 branch with the valuation `z` free (70ths). -/
def b1BrZ (A q f e z : ℤ) : ℤ :=
  cLoc A f - 140 * e - 140 * z + 70 * (uZ A q f e z - q - z) -
    (if 0 < pZ A q f e z then 35 else 0)

open ConferenceNotes.Round11.Island2 ConferenceNotes.Round10.Island2 ConferenceNotes.Round12.Island2 in
/-- At the forced valuation the parametrized branch is `b1Br`. -/
theorem b1BrZ_eq (A q f e : ℤ) : b1BrZ A q f e (zFun A q e) = b1Br A q f e := by
  unfold b1BrZ b1Br uZ pZ pLoc
  rfl

open ConferenceNotes.Round11.Island2 ConferenceNotes.Round10.Island2 ConferenceNotes.Round12.Island2 in
/-- Chime `018` item 1: extra valuation never increases the Bill 1 branch. -/
theorem b1BrZ_mono {A q f e z dz : ℤ} (hdz : 0 ≤ dz) :
    b1BrZ A q f e (z + dz) ≤ b1BrZ A q f e z := by
  unfold b1BrZ uZ pZ
  split_ifs <;> omega

open ConferenceNotes.Round11.Island2 ConferenceNotes.Round10.Island2 ConferenceNotes.Round12.Island2 in
/-- Extra `y` valuation on the Bill 1 branch: for every `dz_i >= 0` the sum stays at most
`-35 A` (`-A/2`). -/
theorem local_014_br1_extra_y {A q f e1 e2 e3 e4 d1 d2 d3 d4 : ℤ} (hA : 1 ≤ A) (hq : 1 ≤ q)
    (hf : 0 ≤ f) (hf1 : A = 1 → f = 0)
    (h1 : 0 ≤ e1) (h2 : 0 ≤ e2) (h3 : 0 ≤ e3) (h4 : 0 ≤ e4) (hs : e1 + e2 + e3 + e4 = A)
    (hd1 : 0 ≤ d1) (hd2 : 0 ≤ d2) (hd3 : 0 ≤ d3) (hd4 : 0 ≤ d4) :
    b1BrZ A q f e1 (zFun A q e1 + d1) + b1BrZ A q f e2 (zFun A q e2 + d2) +
      b1BrZ A q f e3 (zFun A q e3 + d3) + b1BrZ A q f e4 (zFun A q e4 + d4) ≤ -35 * A := by
  have key : ∀ (e d : ℤ), 0 ≤ d →
      b1BrZ A q f e (zFun A q e + d) ≤ b1Br A q f e := by
    intro e d hd
    have := b1BrZ_mono (A := A) (q := q) (f := f) (e := e) (z := zFun A q e) hd
    rw [b1BrZ_eq] at this
    exact this
  have := local_014_br1_all hA hq hf hf1 h1 h2 h3 h4 hs
  have k1 := key e1 d1 hd1
  have k2 := key e2 d2 hd2
  have k3 := key e3 d3 hd3
  have k4 := key e4 d4 hd4
  omega

end ConferenceNotes.Round13.Island2
