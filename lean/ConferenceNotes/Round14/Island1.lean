import Mathlib
import ConferenceNotes.Round13.Island2

/-!
# Round 14, Island 1 (Tessera-Kernel, `littlewood-9`)

Status: live file, Round 14.

Scope: scalar arithmetic and finite divisor counting over `F_3[T]`. The Step 11 ladder of
`Round13/Island2.lean` (`step11_ladder_room`, `step11_ladder_discard`) is instantiated at the rungs of
Island 1, and the monic divisors of a product of distinct normalized irreducibles are counted exactly.
Nothing here checks a modular or character-sum step.
-/

namespace ConferenceNotes.Round14.Island1

/-- The level of the Step 11 ladder as a function of the chart parameter `a`:
`(2a + 1) / (6a) = 1/3 + 1/(6a)`. -/
theorem ladder_level_eq (a : ℝ) (ha : a ≠ 0) :
    (2 * a + 1) / (6 * a) = 1 / 3 + 1 / (6 * a) := by
  field_simp
  ring

/-- Inverse of the ladder: every level `L > 1/3` is the level of the chart parameter
`a = 1 / (6 L - 2)`. -/
theorem ladder_a_of_level (L : ℝ) (hL : 1 / 3 < L) :
    (2 * (1 / (6 * L - 2)) + 1) / (6 * (1 / (6 * L - 2))) = L := by
  have h : 6 * L - 2 ≠ 0 := by linarith
  field_simp
  ring

/-- `53/123` is the ladder level at `a = 41/24`, with `eta = (a - 1)/(6a) = 17/246`
(`= 1/2 - 53/123`) and discard coefficient `(5a - 8)/(12a) = 13/492`. -/
theorem ladder_53_123 :
    (2 * (41 / 24 : ℚ) + 1) / (6 * (41 / 24)) = 53 / 123 ∧
    ((41 / 24 : ℚ) - 1) / (6 * (41 / 24)) = 17 / 246 ∧
    (1 / 2 : ℚ) - 53 / 123 = 17 / 246 ∧
    (5 * (41 / 24 : ℚ) - 8) / (12 * (41 / 24)) = 13 / 492 ∧
    8 / 5 < (41 / 24 : ℚ) ∧ (41 / 24 : ℚ) ≤ 7 / 4 := by
  refine ⟨by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num⟩

/-- `25/58` is the ladder level at `a = 29/17`, with `eta = 2/29` and discard coefficient
`3/116`. -/
theorem ladder_25_58 :
    (2 * (29 / 17 : ℚ) + 1) / (6 * (29 / 17)) = 25 / 58 ∧
    ((29 / 17 : ℚ) - 1) / (6 * (29 / 17)) = 2 / 29 ∧
    (1 / 2 : ℚ) - 25 / 58 = 2 / 29 ∧
    (5 * (29 / 17 : ℚ) - 8) / (12 * (29 / 17)) = 3 / 116 ∧
    8 / 5 < (29 / 17 : ℚ) ∧ (29 / 17 : ℚ) ≤ 7 / 4 := by
  refine ⟨by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num⟩

/-- Red witness: `a = 8/5` gives discard coefficient `0`, so the ladder needs `a > 8/5`
strictly, and at `a = 7/4` it returns `3/7`. -/
theorem ladder_endpoints :
    (5 * (8 / 5 : ℚ) - 8) / (12 * (8 / 5)) = 0 ∧
    (2 * (7 / 4 : ℚ) + 1) / (6 * (7 / 4)) = 3 / 7 := by
  constructor <;> norm_num

/-- The normalized factors of a product of distinct normalized irreducibles `T` are `T` itself. -/
theorem nf_prod_finset (T : Finset (Polynomial (ZMod 3)))
    (hirr : ∀ P ∈ T, Irreducible P) (hnorm : ∀ P ∈ T, normalize P = P) :
    UniqueFactorizationMonoid.normalizedFactors (∏ P ∈ T, P) = T.val := by
  have hp : (∏ P ∈ T, P) = T.val.prod := by
    rw [Finset.prod_eq_multiset_prod, Multiset.map_id']
  rw [hp, UniqueFactorizationMonoid.normalizedFactors_prod_eq T.val (fun a ha => hirr a ha),
    Multiset.map_congr rfl (fun P hP => hnorm P hP), Multiset.map_id']

/-- Exact divisor count: the monic divisors of `prod_{P in S} P`, for `S` a finite set of normalized
irreducibles over `F_3[T]`, are exactly the products over subsets of `S`, and there are `2 ^ S.card`
of them. This upgrades `monic_divisors_card_le` of Round 13 to equality. -/
theorem monic_divisors_eq (S : Finset (Polynomial (ZMod 3)))
    (hirr : ∀ P ∈ S, Irreducible P) (hnorm : ∀ P ∈ S, normalize P = P) :
    ∃ 𝒟 : Finset (Polynomial (ZMod 3)),
      (∀ D, D ∈ 𝒟 ↔ D.Monic ∧ D ∣ ∏ P ∈ S, P) ∧ 𝒟.card = 2 ^ S.card := by
  classical
  have hmon : ∀ P ∈ S, P.Monic := by
    intro P hP
    have := Polynomial.monic_normalize (hirr P hP).ne_zero
    rwa [hnorm P hP] at this
  refine ⟨S.powerset.image (fun T => ∏ P ∈ T, P), ?_, ?_⟩
  · intro D
    rw [Finset.mem_image]
    constructor
    · rintro ⟨T, hT, rfl⟩
      have hTS : T ⊆ S := Finset.mem_powerset.1 hT
      exact ⟨Polynomial.monic_prod_of_monic _ _ (fun P hP => hmon P (hTS hP)),
        Finset.prod_dvd_prod_of_subset _ _ _ hTS⟩
    · rintro ⟨hDm, hDd⟩
      have hB0 : (∏ P ∈ S, P) ≠ 0 :=
        Finset.prod_ne_zero_iff.2 (fun P hP => (hirr P hP).ne_zero)
      have hB : UniqueFactorizationMonoid.normalizedFactors (∏ P ∈ S, P) = S.val :=
        nf_prod_finset S hirr hnorm
      have hle : UniqueFactorizationMonoid.normalizedFactors D ≤ S.val := by
        have h := (UniqueFactorizationMonoid.dvd_iff_normalizedFactors_le_normalizedFactors
          hDm.ne_zero hB0).1 hDd
        rwa [hB] at h
      have hnd : (UniqueFactorizationMonoid.normalizedFactors D).Nodup :=
        Multiset.nodup_of_le hle S.nodup
      refine ⟨(UniqueFactorizationMonoid.normalizedFactors D).toFinset, ?_, ?_⟩
      · refine Finset.mem_powerset.2 (fun P hP => ?_)
        rw [Multiset.mem_toFinset] at hP
        exact Multiset.mem_of_le hle hP
      · have hTval : (UniqueFactorizationMonoid.normalizedFactors D).toFinset.val =
            UniqueFactorizationMonoid.normalizedFactors D := by
          rw [Multiset.toFinset_val, Multiset.dedup_eq_self.2 hnd]
        have hprod : (∏ P ∈ (UniqueFactorizationMonoid.normalizedFactors D).toFinset, P) =
            (UniqueFactorizationMonoid.normalizedFactors D).prod := by
          rw [Finset.prod_eq_multiset_prod, hTval, Multiset.map_id']
        rw [hprod]
        have hass := UniqueFactorizationMonoid.prod_normalizedFactors hDm.ne_zero
        have hmP : ∀ P ∈ (UniqueFactorizationMonoid.normalizedFactors D).toFinset, P.Monic := by
          intro P hP
          rw [Multiset.mem_toFinset] at hP
          exact hmon P (Multiset.mem_of_le hle hP)
        have hmprod : (∏ P ∈ (UniqueFactorizationMonoid.normalizedFactors D).toFinset, P).Monic :=
          Polynomial.monic_prod_of_monic _ _ hmP
        rw [hprod] at hmprod
        exact Polynomial.eq_of_monic_of_associated hmprod hDm hass
  · rw [Finset.card_image_of_injOn, Finset.card_powerset]
    intro T hT T' hT' h
    have hTS : T ⊆ S := Finset.mem_powerset.1 (Finset.mem_coe.1 hT)
    have hTS' : T' ⊆ S := Finset.mem_powerset.1 (Finset.mem_coe.1 hT')
    have h' : (∏ P ∈ T, P) = ∏ P ∈ T', P := h
    have e1 := nf_prod_finset T (fun P hP => hirr P (hTS hP)) (fun P hP => hnorm P (hTS hP))
    have e2 := nf_prod_finset T' (fun P hP => hirr P (hTS' hP)) (fun P hP => hnorm P (hTS' hP))
    rw [h'] at e1
    exact Finset.val_inj.1 (e1.symm.trans e2)

/-- Red witness: the count `2 ^ S.card` is for MONIC divisors. Over `F_3` the unit `2` is not monic
and divides `X` (`X = 2 * (2 * X)`), so without monic the divisors of `X` are doubled. -/
theorem divisors_need_monic :
    ¬ (2 : Polynomial (ZMod 3)).Monic ∧ (2 : Polynomial (ZMod 3)) ∣ Polynomial.X := by
  have h2 : (2 : Polynomial (ZMod 3)) = Polynomial.C 2 := (map_ofNat Polynomial.C 2).symm
  have h22 : (2 : ZMod 3) * 2 = 1 := by decide
  constructor
  · rw [h2, Polynomial.Monic, Polynomial.leadingCoeff_C]
    intro h
    exact absurd h (by decide)
  · refine ⟨2 * Polynomial.X, ?_⟩
    rw [← mul_assoc, h2, ← Polynomial.C_mul, h22, map_one, one_mul]

/-- The exact divisor count for `B_ex`: the monic divisors of `prod_{P in Sex Q CR} P` number
exactly `2 ^ (Sex Q CR).card`. -/
theorem B_ex_monic_divisors_eq (Q CR : Polynomial (ZMod 3)) :
    ∃ 𝒟 : Finset (Polynomial (ZMod 3)),
      (∀ D, D ∈ 𝒟 ↔ D.Monic ∧ D ∣ ∏ P ∈ ConferenceNotes.Round13.Island2.Sex Q CR, P) ∧
      𝒟.card = 2 ^ (ConferenceNotes.Round13.Island2.Sex Q CR).card :=
  monic_divisors_eq (ConferenceNotes.Round13.Island2.Sex Q CR)
    (fun P hP => UniqueFactorizationMonoid.irreducible_of_normalized_factor P
      (ConferenceNotes.Round13.Island2.mem_Sex.1 hP).1)
    (fun P hP => UniqueFactorizationMonoid.normalize_normalized_factor P
      (ConferenceNotes.Round13.Island2.mem_Sex.1 hP).1)

/-- Lemma 5.2 tail exponent, line 72 of the frozen Theorem 5 draft. -/
theorem l52_bprime (Bp Y dL D g l f e : ℤ) (hB : Bp = Y - dL - D) (hg : g ≤ dL + f)
    (hd : dL ≤ e + l) (hl : 0 ≤ l) (hf : 0 ≤ f) :
    -4 * l - Bp - 3 * f + g ≤ -Y + D + 2 * e := by
  subst hB
  linarith

/-- Lemma 5.2, paired term, line 77: the sum identity and the `4 d` bound. -/
theorem l52_paired (M Y p D e d j R r : ℤ) (hR : R = p - M) (hr : r = R + d - j)
    (hj : j ≤ d) :
    (4 * M + 4 * Y - 2 * p) + (-Y + D + 2 * e) + (4 * j + 2 * r - 2 * D)
        = 2 * M + 3 * Y - D + 2 * d + 2 * j + 2 * e ∧
    (4 * M + 4 * Y - 2 * p) + (-Y + D + 2 * e) + (4 * j + 2 * r - 2 * D)
        ≤ 2 * M + 3 * Y - D + 4 * d + 2 * e := by
  subst hR
  subst hr
  constructor <;> linarith

/-- Lemma 5.2, nonzero term, line 78: the sum identity and the `5 d` bound. -/
theorem l52_nonzero (M Y p D e d j R r : ℤ) (hR : R = p - M) (hr : r = R + d - j)
    (hj : j ≤ d) :
    (4 * M + 4 * Y - 2 * p) + (-Y + D + 2 * e) + (5 * j + 4 * r - p)
        = p + 3 * Y + D + 4 * d + j + 2 * e ∧
    (4 * M + 4 * Y - 2 * p) + (-Y + D + 2 * e) + (5 * j + 4 * r - p)
        ≤ p + 3 * Y + D + 5 * d + 2 * e := by
  subst hR
  subst hr
  constructor <;> linarith

/-- Lemma 5.2 with the unique-lift cost: paired term costs `3 j`, nonzero term costs `4 j`.
Totals are `2M + 3Y - D + 2d + j + 2e <= ... + 3d` and `p + 3Y + D + 4d + 2e`. -/
theorem l52_unique_lift (M Y p D e d j R r : ℤ) (hR : R = p - M) (hr : r = R + d - j)
    (hj : j ≤ d) :
    (4 * M + 4 * Y - 2 * p) + (-Y + D + 2 * e) + (3 * j + 2 * r - 2 * D)
        = 2 * M + 3 * Y - D + 2 * d + j + 2 * e ∧
    (4 * M + 4 * Y - 2 * p) + (-Y + D + 2 * e) + (3 * j + 2 * r - 2 * D)
        ≤ 2 * M + 3 * Y - D + 3 * d + 2 * e ∧
    (4 * M + 4 * Y - 2 * p) + (-Y + D + 2 * e) + (4 * j + 4 * r - p)
        = p + 3 * Y + D + 4 * d + 2 * e := by
  subst hR
  subst hr
  refine ⟨?_, ?_, ?_⟩ <;> linarith

/-- Red witness for `l52_nonzero`: without `j <= d` the `5 d` bound fails
(`j = 1`, all other letters `0`, `r = -1`). -/
theorem l52_nonzero_needs_hyp :
    ∃ M Y p D e d j R r : ℤ, R = p - M ∧ r = R + d - j ∧ ¬ j ≤ d ∧
      ¬ ((4 * M + 4 * Y - 2 * p) + (-Y + D + 2 * e) + (5 * j + 4 * r - p)
          ≤ p + 3 * Y + D + 5 * d + 2 * e) :=
  ⟨0, 0, 0, 0, 0, 0, 1, 0, -1, by norm_num, by norm_num, by norm_num, by norm_num⟩

/-- Red witness for `l52_bprime`: without `l >= 0` the bound fails
(`l = -1`, `dL = g = -1`, `Bp = 1`, other letters `0`). -/
theorem l52_bprime_needs_hyp :
    ∃ Bp Y dL D g l f e : ℤ, Bp = Y - dL - D ∧ g ≤ dL + f ∧ dL ≤ e + l ∧ 0 ≤ f ∧ ¬ 0 ≤ l ∧
      ¬ (-4 * l - Bp - 3 * f + g ≤ -Y + D + 2 * e) :=
  ⟨1, 0, -1, 0, -1, -1, 0, 0, by norm_num, by norm_num, by norm_num, by norm_num,
    by norm_num, by norm_num⟩

/-- Lemma 5.1, line 45, the `k != 0` sum: with `2 Y <= M`,
`sum_{h < Y, M + 2h > p} 3^(Y + h) 3^(M + 2h - p) 3^(M - 2h) <= (1/2) 3^(2M + 2Y - p)`. -/
theorem geom_5_1_knz (M Y p : ℕ) (hY : 2 * Y ≤ M) :
    ∑ h ∈ (Finset.range Y).filter (fun h => p < M + 2 * h),
      (3 : ℝ) ^ (Y + h) * (3 : ℝ) ^ ((M : ℤ) + 2 * h - p) * (3 : ℝ) ^ (M - 2 * h)
      ≤ 1 / 2 * (3 : ℝ) ^ ((2 * M + 2 * Y : ℤ) - p) := by
  have hterm : ∀ h ∈ Finset.range Y,
      (3 : ℝ) ^ (Y + h) * (3 : ℝ) ^ ((M : ℤ) + 2 * h - p) * (3 : ℝ) ^ (M - 2 * h)
        = (3 : ℝ) ^ ((2 * M + Y : ℤ) - p) * 3 ^ h := by
    intro h hh
    have hh' := Finset.mem_range.mp hh
    have e : ((Y + h : ℕ) : ℤ) + ((M : ℤ) + 2 * h - p) + ((M - 2 * h : ℕ) : ℤ)
        = ((2 * M + Y : ℤ) - p) + (h : ℤ) := by omega
    rw [← zpow_natCast (3 : ℝ) (Y + h), ← zpow_natCast (3 : ℝ) (M - 2 * h),
      ← zpow_natCast (3 : ℝ) h, ← zpow_add₀ (by norm_num), ← zpow_add₀ (by norm_num), e,
      zpow_add₀ (by norm_num)]
  have hg : ∀ n : ℕ, 2 * ∑ h ∈ Finset.range n, (3 : ℝ) ^ h + 1 = 3 ^ n := by
    intro n
    induction n with
    | zero => simp
    | succ n ih => rw [Finset.sum_range_succ, pow_succ]; linarith
  have hsum : ∑ h ∈ Finset.range Y, (3 : ℝ) ^ h ≤ 3 ^ Y / 2 := by
    have := hg Y
    linarith
  have hk : (3 : ℝ) ^ ((2 * M + Y : ℤ) - p) * 3 ^ Y = (3 : ℝ) ^ ((2 * M + 2 * Y : ℤ) - p) := by
    rw [← zpow_natCast (3 : ℝ) Y, ← zpow_add₀ (by norm_num)]
    congr 1
    ring
  have hsub : ∑ h ∈ (Finset.range Y).filter (fun h => p < M + 2 * h),
      (3 : ℝ) ^ (Y + h) * (3 : ℝ) ^ ((M : ℤ) + 2 * h - p) * (3 : ℝ) ^ (M - 2 * h)
      ≤ ∑ h ∈ Finset.range Y,
      (3 : ℝ) ^ (Y + h) * (3 : ℝ) ^ ((M : ℤ) + 2 * h - p) * (3 : ℝ) ^ (M - 2 * h) :=
    Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _)
      (fun _ _ _ => by positivity)
  calc _ ≤ _ := hsub
    _ = ∑ h ∈ Finset.range Y, (3 : ℝ) ^ ((2 * M + Y : ℤ) - p) * 3 ^ h :=
        Finset.sum_congr rfl hterm
    _ = (3 : ℝ) ^ ((2 * M + Y : ℤ) - p) * ∑ h ∈ Finset.range Y, (3 : ℝ) ^ h := by
        rw [← Finset.mul_sum]
    _ ≤ (3 : ℝ) ^ ((2 * M + Y : ℤ) - p) * (3 ^ Y / 2) := by
        gcongr
    _ = 1 / 2 * ((3 : ℝ) ^ ((2 * M + Y : ℤ) - p) * 3 ^ Y) := by ring
    _ = 1 / 2 * (3 : ℝ) ^ ((2 * M + 2 * Y : ℤ) - p) := by rw [hk]

/-- Red witness for the term identity in `geom_5_1_knz`: without `2 Y <= M`, `M - 2h`
truncates. At `M = 0`, `Y = 2`, `h = 1`, `p = 0` the left term is `3^3 * 3^2 * 3^0 = 243`
and the claimed value `3^(2M + Y - p) * 3^h` is `27`. -/
theorem geom_5_1_knz_term_needs_hyp :
    (3 : ℝ) ^ (2 + 1) * (3 : ℝ) ^ (((0 : ℕ) : ℤ) + 2 * ((1 : ℕ) : ℤ) - ((0 : ℕ) : ℤ))
        * (3 : ℝ) ^ (0 - 2 * 1)
      ≠ (3 : ℝ) ^ ((2 * ((0 : ℕ) : ℤ) + ((2 : ℕ) : ℤ)) - ((0 : ℕ) : ℤ)) * 3 ^ 1 := by
  norm_num

end ConferenceNotes.Round14.Island1
