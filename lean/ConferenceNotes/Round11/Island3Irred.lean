import Mathlib

/-!
# Round 11, Island 3, irreducible count over F_3 (Ansible-Tessera, littlewood-10)

Status: [Drafted, unchecked]. Not imported by any module.

Goal: `3^m <= m * P.card + 3^(m/2+1)` for a finite set `P` of monic irreducible polynomials of
degree `m` over `ZMod 3`, namely the minimal polynomials of the elements of a field `K` with
`3^m` elements whose minimal polynomial has degree `m`.

Proof: every `x : K` has `natDegree (minpoly x) = d` dividing `m` (from `x^(3^m) = x`). If
`d < m` then `d <= m/2` and `x^(3^d) = x`, so there are fewer than `3^(m/2+1)` such `x`. Each
minimal polynomial of degree `m` has at most `m` roots in `K`.

The general lemmas take any finite field `K` over `ZMod 3` with `Fintype.card K = 3^m`. The last
theorem instantiates `GaloisField 3 m`.
-/

open Polynomial

namespace ConferenceNotes.Round11.Island3Irred

theorem card_zmod3 : Nat.card (ZMod 3) = 3 := by
  first
    | exact Nat.card_zmod 3
    | simp [Nat.card_eq_fintype_card]

section general

variable {K : Type*} [Field K] [Fintype K] [DecidableEq K] [Algebra (ZMod 3) K]

/-- `x ^ (3 ^ d) = x` for `d` the degree of the minimal polynomial of `x`. -/
theorem pow_natDegree_eq (x : K) :
    x ^ (3 ^ (minpoly (ZMod 3) x).natDegree) = x := by
  have hint : IsIntegral (ZMod 3) x := IsIntegral.of_finite (ZMod 3) x
  have hirr := minpoly.irreducible hint
  have hdvd : minpoly (ZMod 3) x ∣
      X ^ (Nat.card (ZMod 3)) ^ (minpoly (ZMod 3) x).natDegree - X :=
    (hirr.natDegree_dvd_iff_dvd_X_pow_card_pow_sub_X).mp (dvd_refl _)
  rw [card_zmod3] at hdvd
  obtain ⟨c, hc⟩ := hdvd
  have h0 : aeval x (X ^ 3 ^ (minpoly (ZMod 3) x).natDegree - X : (ZMod 3)[X]) = 0 := by
    rw [hc, map_mul, minpoly.aeval, zero_mul]
  simpa [sub_eq_zero] using h0

/-- The degree of the minimal polynomial divides `m` when `|K| = 3^m`. -/
theorem natDegree_dvd (m : ℕ) (hK : Fintype.card K = 3 ^ m) (x : K) :
    (minpoly (ZMod 3) x).natDegree ∣ m := by
  have hint : IsIntegral (ZMod 3) x := IsIntegral.of_finite (ZMod 3) x
  have hirr := minpoly.irreducible hint
  apply hirr.natDegree_dvd_of_dvd_X_pow_card_pow_sub_X
  rw [card_zmod3]
  apply minpoly.dvd (ZMod 3) x
  have h := FiniteField.pow_card x
  rw [hK] at h
  simp [sub_eq_zero, h]

/-- A polynomial of degree `m` is the minimal polynomial of at most `m` elements. -/
theorem fiber_card_le (m : ℕ) (a : (ZMod 3)[X]) (ha : a.natDegree = m) :
    (Finset.univ.filter (fun y : K => minpoly (ZMod 3) y = a)).card ≤ m := by
  classical
  by_cases hex : ∃ y : K, minpoly (ZMod 3) y = a
  · obtain ⟨y0, hy0⟩ := hex
    have ha0 : a ≠ 0 := by
      rw [← hy0]
      exact minpoly.ne_zero (IsIntegral.of_finite (ZMod 3) y0)
    have hmap : a.map (algebraMap (ZMod 3) K) ≠ 0 := by
      intro h
      apply ha0
      exact (Polynomial.map_eq_zero (algebraMap (ZMod 3) K)).mp h
    calc (Finset.univ.filter (fun y : K => minpoly (ZMod 3) y = a)).card
        ≤ (a.map (algebraMap (ZMod 3) K)).roots.toFinset.card := by
          apply Finset.card_le_card
          intro y hy
          rw [Finset.mem_filter] at hy
          rw [Multiset.mem_toFinset, Polynomial.mem_roots hmap, Polynomial.IsRoot.def,
            Polynomial.eval_map_algebraMap]
          have h1 := minpoly.aeval (ZMod 3) y
          rwa [hy.2] at h1
      _ ≤ Multiset.card (a.map (algebraMap (ZMod 3) K)).roots := Multiset.toFinset_card_le _
      _ ≤ (a.map (algebraMap (ZMod 3) K)).natDegree := Polynomial.card_roots' _
      _ ≤ a.natDegree := Polynomial.natDegree_map_le
      _ = m := ha
  · push_neg at hex
    have : Finset.univ.filter (fun y : K => minpoly (ZMod 3) y = a) = ∅ :=
      Finset.filter_eq_empty_iff.mpr (fun y _ => hex y)
    rw [this]
    simp

/-- Elements of top-degree minimal polynomial: at most `m` per polynomial. -/
theorem good_le (m : ℕ) :
    (Finset.univ.filter (fun x : K => (minpoly (ZMod 3) x).natDegree = m)).card
      ≤ m * ((Finset.univ.filter
          (fun x : K => (minpoly (ZMod 3) x).natDegree = m)).image (minpoly (ZMod 3))).card := by
  classical
  apply Finset.card_le_mul_card_image
  intro a ha
  rw [Finset.mem_image] at ha
  obtain ⟨y, hy, rfl⟩ := ha
  have hy' := (Finset.mem_filter.mp hy).2
  calc ((Finset.univ.filter (fun x : K => (minpoly (ZMod 3) x).natDegree = m)).filter
        (fun x => minpoly (ZMod 3) x = minpoly (ZMod 3) y)).card
      ≤ (Finset.univ.filter (fun z : K => minpoly (ZMod 3) z = minpoly (ZMod 3) y)).card := by
        apply Finset.card_le_card
        intro z hz
        rw [Finset.mem_filter] at hz ⊢
        exact ⟨Finset.mem_univ _, hz.2⟩
    _ ≤ m := fiber_card_le m _ hy'

/-- Exact geometric sum: `2 * (1 + 3 + ... + 3^(n-1)) + 1 = 3^n`. -/
theorem geom_eq (n : ℕ) : 2 * ∑ j ∈ Finset.range n, 3 ^ j + 1 = 3 ^ n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, pow_succ]
    omega

/-- At most `3^d` elements satisfy `x^(3^d) = x`. -/
theorem rootcount_le (d : ℕ) (hd : d ≠ 0) :
    (Finset.univ.filter (fun x : K => x ^ 3 ^ d = x)).card ≤ 3 ^ d := by
  classical
  have hne : (X ^ 3 ^ d - X : K[X]) ≠ 0 :=
    FiniteField.X_pow_card_pow_sub_X_ne_zero K hd (by norm_num)
  have hdeg : (X ^ 3 ^ d - X : K[X]).natDegree = 3 ^ d :=
    FiniteField.X_pow_card_pow_sub_X_natDegree_eq K hd (by norm_num)
  calc (Finset.univ.filter (fun x : K => x ^ 3 ^ d = x)).card
      ≤ (X ^ 3 ^ d - X : K[X]).roots.toFinset.card := by
        apply Finset.card_le_card
        intro x hx
        rw [Finset.mem_filter] at hx
        rw [Multiset.mem_toFinset, Polynomial.mem_roots hne, Polynomial.IsRoot.def]
        simp [sub_eq_zero, hx.2]
    _ ≤ Multiset.card (X ^ 3 ^ d - X : K[X]).roots := Multiset.toFinset_card_le _
    _ ≤ (X ^ 3 ^ d - X : K[X]).natDegree := Polynomial.card_roots' _
    _ = 3 ^ d := hdeg

/-- Elements with a lower-degree minimal polynomial are fewer than `3^(m/2+1)`. -/
theorem bad_lt (m : ℕ) (hm : 0 < m) (hK : Fintype.card K = 3 ^ m) :
    (Finset.univ.filter (fun x : K => ¬ (minpoly (ZMod 3) x).natDegree = m)).card
      < 3 ^ (m / 2 + 1) := by
  classical
  have hsub : Finset.univ.filter (fun x : K => ¬ (minpoly (ZMod 3) x).natDegree = m)
      ⊆ (Finset.range (m / 2)).biUnion
          (fun j => Finset.univ.filter (fun x : K => x ^ 3 ^ (j + 1) = x)) := by
    intro x hx
    rw [Finset.mem_filter] at hx
    rw [Finset.mem_biUnion]
    have hint : IsIntegral (ZMod 3) x := IsIntegral.of_finite (ZMod 3) x
    have hpos := minpoly.natDegree_pos hint
    have hdvd := natDegree_dvd m hK x
    have hpow := pow_natDegree_eq x
    generalize (minpoly (ZMod 3) x).natDegree = d at hx hpos hdvd hpow
    obtain ⟨c, hc⟩ := hdvd
    have h2d : 2 * d ≤ m := by
      rcases c with _ | _ | c
      · omega
      · exfalso
        exact hx.2 (by omega)
      · rw [hc]
        nlinarith
    refine ⟨d - 1, Finset.mem_range.mpr (by omega), ?_⟩
    rw [Finset.mem_filter]
    refine ⟨Finset.mem_univ _, ?_⟩
    have e : d - 1 + 1 = d := by omega
    rw [e]
    exact hpow
  have hgeom := geom_eq (m / 2)
  calc (Finset.univ.filter (fun x : K => ¬ (minpoly (ZMod 3) x).natDegree = m)).card
      ≤ ((Finset.range (m / 2)).biUnion
          (fun j => Finset.univ.filter (fun x : K => x ^ 3 ^ (j + 1) = x))).card :=
        Finset.card_le_card hsub
    _ ≤ ∑ j ∈ Finset.range (m / 2),
          (Finset.univ.filter (fun x : K => x ^ 3 ^ (j + 1) = x)).card :=
        Finset.card_biUnion_le
    _ ≤ ∑ j ∈ Finset.range (m / 2), 3 ^ (j + 1) :=
        Finset.sum_le_sum (fun j _ => rootcount_le (j + 1) (by omega))
    _ = 3 * ∑ j ∈ Finset.range (m / 2), 3 ^ j := by
        rw [Finset.mul_sum]
        apply Finset.sum_congr rfl
        intro j _
        ring
    _ < 3 * 3 ^ (m / 2) := by omega
    _ = 3 ^ (m / 2 + 1) := by ring

/-- The irreducible count over any field `K` of order `3^m`. -/
theorem irred_count (m : ℕ) (hm : 0 < m) (hK : Fintype.card K = 3 ^ m) :
    ∃ P : Finset (ZMod 3)[X], (∀ f ∈ P, f.Monic ∧ Irreducible f ∧ f.natDegree = m)
      ∧ 3 ^ m ≤ m * P.card + 3 ^ (m / 2 + 1) := by
  classical
  refine ⟨(Finset.univ.filter
      (fun x : K => (minpoly (ZMod 3) x).natDegree = m)).image (minpoly (ZMod 3)), ?_, ?_⟩
  · intro f hf
    obtain ⟨x, hx, rfl⟩ := Finset.mem_image.mp hf
    have hint : IsIntegral (ZMod 3) x := IsIntegral.of_finite (ZMod 3) x
    exact ⟨minpoly.monic hint, minpoly.irreducible hint, (Finset.mem_filter.mp hx).2⟩
  · have h1 := good_le (K := K) m
    have h2 := bad_lt (K := K) m hm hK
    have h3 := Finset.card_filter_add_card_filter_not
      (s := (Finset.univ : Finset K)) (fun x : K => (minpoly (ZMod 3) x).natDegree = m)
    rw [Finset.card_univ, hK] at h3
    omega

end general

/-- Instance: `GaloisField 3 m`. -/
theorem galoisField_irred_count (m : ℕ) (hm : 0 < m) :
    ∃ P : Finset (ZMod 3)[X], (∀ f ∈ P, f.Monic ∧ Irreducible f ∧ f.natDegree = m)
      ∧ 3 ^ m ≤ m * P.card + 3 ^ (m / 2 + 1) := by
  haveI : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  letI : Fintype (GaloisField 3 m) := Fintype.ofFinite _
  letI : DecidableEq (GaloisField 3 m) := Classical.decEq _
  have hK : Fintype.card (GaloisField 3 m) = 3 ^ m := by
    rw [← Nat.card_eq_fintype_card]
    exact GaloisField.card 3 m hm.ne'
  exact irred_count (K := GaloisField 3 m) m hm hK

/-- With the B2 comparison `m * 3^(4d+2) + 3^(m/2+1) < 3^m`, there are more than `3^(4d+2)`
monic irreducibles of degree `m`. -/
theorem irred_exceeds (m N : ℕ) (hm : 0 < m)
    (hcmp : m * N + 3 ^ (m / 2 + 1) < 3 ^ m) :
    ∃ P : Finset (ZMod 3)[X], (∀ f ∈ P, f.Monic ∧ Irreducible f ∧ f.natDegree = m)
      ∧ N < P.card := by
  obtain ⟨P, hP, hcount⟩ := galoisField_irred_count m hm
  refine ⟨P, hP, ?_⟩
  by_contra hle
  push_neg at hle
  have : m * P.card ≤ m * N := Nat.mul_le_mul_left m hle
  omega

end ConferenceNotes.Round11.Island3Irred
