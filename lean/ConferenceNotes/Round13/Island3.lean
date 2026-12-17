import Mathlib
import ConferenceNotes.Round12.Island3Cut
import ConferenceNotes.Round12.Island3CutNec

/-!
# Round 13, Island 3 (Ansible-Tessera, `littlewood-10`)

Status: [Drafted, unchecked].

Contents:
1. `isP_iff`: the trial-division test `Round12.Island3Cut.isP` agrees with `Nat.Prime` below 3600.
2. `cnt_216`: at `X = 216` the label count `cnt 216 i` is the number of primes among
   `6 (216 + i) - 1` and `6 (216 + i) + 1`.
3. `no_shuffle_216_13_33` and `no_shuffle_216_7_33`: no set `A` of distinct slots in `[0, 216)` has
   the prescribed class counts. Here "prescribed" means the label totals `clsSum` mod 13 (resp. 7)
   in every class and mod 33 on the chosen class set. These apply `cut_necessary_margins` with
   `pos = id`, so only margins are used, and the class counts are computed by the kernel on
   `Finset` data (no list-to-`Finset` bridge needed).

4. `hit_lower`, `hit_7`, `hit_13`, `exactly_one_hit_7`, `exactly_one_hit_13`: for each pair
   `(7, 33)` and `(13, 33)`, two color masks preserving the separate prime counts must share a
   slot, and Exterior Zero's masks attain exactly one shared slot. The lower bound composes
   `cut_necessary_margins` (through `no_shuffle_216_*`) with the disjoint-union step of
   Void-Lattice (R13 room 003).

Not formalized: the three-modulus statement (see `Island3Eight.lean`, unchecked).
-/

open ConferenceNotes.Round12.Island3Cut
open ConferenceNotes.Round12.Island3CutNec

namespace ConferenceNotes.Round13.Island3

/-- Trial division by `d < 60` is exact below 3600. -/
theorem isP_iff (n : ℕ) (hn : n < 3600) : isP n = true ↔ Nat.Prime n := by
  have key : isP n = true ↔ (2 ≤ n ∧ ∀ d, d < 60 → 2 ≤ d → d < n → n % d ≠ 0) := by
    unfold isP
    simp only [Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true, List.mem_range,
      Bool.or_eq_true, bne_iff_ne, ne_eq]
    constructor
    · rintro ⟨h2, h⟩
      refine ⟨h2, fun d hd hd2 hdn => ?_⟩
      rcases h d hd with (h1 | h1) | h1
      · omega
      · omega
      · exact h1
    · rintro ⟨h2, h⟩
      refine ⟨h2, fun d hd => ?_⟩
      by_cases h1 : d < 2
      · exact Or.inl (Or.inl h1)
      · by_cases h3 : n ≤ d
        · exact Or.inl (Or.inr h3)
        · exact Or.inr (h d hd (by omega) (by omega))
  rw [key, Nat.prime_def_lt']
  constructor
  · rintro ⟨h2, h⟩
    refine ⟨h2, fun m hm2 hmn hdvd => ?_⟩
    obtain ⟨k, hk⟩ := hdvd
    have hk2 : 2 ≤ k := by
      rcases k with _ | _ | k
      · omega
      · omega
      · omega
    by_cases hm60 : m < 60
    · exact h m hm60 hm2 hmn (by rw [hk]; exact Nat.mul_mod_right m k)
    · have hk60 : k < 60 := by
        by_contra hc
        push_neg at hc
        have h6 : 60 * 60 ≤ m * k := Nat.mul_le_mul (by omega) hc
        rw [← hk] at h6
        omega
      have hkn : k < n := by nlinarith
      exact h k hk60 hk2 hkn (by rw [hk]; exact Nat.mul_mod_left m k)
  · rintro ⟨h2, h⟩
    refine ⟨h2, fun d hd hd2 hdn hmod => ?_⟩
    exact h d hd2 hdn (Nat.dvd_of_mod_eq_zero hmod)

/-- `Bool.toNat` of a test that agrees with a decidable proposition. -/
theorem toNat_of_iff (b : Bool) (P : Prop) [Decidable P] (h : b = true ↔ P) :
    b.toNat = if P then 1 else 0 := by
  cases b
  · have hP : ¬ P := fun hp => absurd (h.mpr hp) (by decide)
    simp [hP]
  · have hP : P := h.mp rfl
    simp [hP]

/-- Label counts at `X = 216` are prime counts. -/
theorem cnt_216 (i : ℕ) (hi : i < 216) :
    cnt 216 i = (if Nat.Prime (6 * (216 + i) - 1) then 1 else 0)
      + (if Nat.Prime (6 * (216 + i) + 1) then 1 else 0) := by
  unfold cnt
  rw [toNat_of_iff _ _ (isP_iff (6 * (216 + i) - 1) (by omega)),
    toNat_of_iff _ _ (isP_iff (6 * (216 + i) + 1) (by omega))]

/-- The class set of the six-chair cut. -/
def T13fin : Finset ℕ := {0, 4, 11, 19, 31, 32}

/-- The class set of the `(7, 33)` cut (list `T7` of `Island3Cut`). -/
def T7fin : Finset ℕ :=
  {0, 1, 4, 9, 10, 11, 16, 18, 19, 21, 22, 23, 25, 27, 29, 30, 31, 32}

/-- No overlap-free redistribution at `X = 216` for `(13, 33)`: distinct slots `A` cannot carry
the label totals of every class mod 13 and of the six classes `T13fin` mod 33. -/
theorem no_shuffle_216_13_33 (A : Finset ℕ) (hA : A ⊆ Finset.range 216)
    (h13 : ∀ r ∈ Finset.range 13, (A.filter (fun s => s % 13 = r)).card = clsSum 216 13 r)
    (h33 : ∀ r ∈ T13fin, (A.filter (fun s => s % 33 = r)).card = clsSum 216 33 r) :
    False := by
  have h := cut_necessary_margins (Finset.range 216) A hA (fun s => s % 13) (fun s => s % 33)
    (fun r => clsSum 216 13 r) (fun r => clsSum 216 33 r) T13fin (Finset.range 13) h13 h33
    (by
      intro s _ _
      exact Finset.mem_range.mpr (Nat.mod_lt _ (by norm_num)))
  have h' : ∑ r ∈ T13fin, clsSum 216 33 r ≤ ∑ r ∈ Finset.range 13, min (clsSum 216 13 r)
      ((Finset.range 216).filter (fun s => s % 13 = r ∧ s % 33 ∈ T13fin)).card := h
  have hl : ∑ r ∈ T13fin, clsSum 216 33 r = 39 := by
    unfold T13fin
    decide +kernel
  have hr : ∑ r ∈ Finset.range 13, min (clsSum 216 13 r)
      ((Finset.range 216).filter (fun s => s % 13 = r ∧ s % 33 ∈ T13fin)).card ≤ 38 := by
    unfold T13fin
    decide +kernel
  omega

/-- The `(7, 33)` case with the class set `T7fin`: `lhs = 108` against `rhs <= 107`. -/
theorem no_shuffle_216_7_33 (A : Finset ℕ) (hA : A ⊆ Finset.range 216)
    (h7 : ∀ r ∈ Finset.range 7, (A.filter (fun s => s % 7 = r)).card = clsSum 216 7 r)
    (h33 : ∀ r ∈ T7fin, (A.filter (fun s => s % 33 = r)).card = clsSum 216 33 r) :
    False := by
  have h := cut_necessary_margins (Finset.range 216) A hA (fun s => s % 7) (fun s => s % 33)
    (fun r => clsSum 216 7 r) (fun r => clsSum 216 33 r) T7fin (Finset.range 7) h7 h33
    (by
      intro s _ _
      exact Finset.mem_range.mpr (Nat.mod_lt _ (by norm_num)))
  have h' : ∑ r ∈ T7fin, clsSum 216 33 r ≤ ∑ r ∈ Finset.range 7, min (clsSum 216 7 r)
      ((Finset.range 216).filter (fun s => s % 7 = r ∧ s % 33 ∈ T7fin)).card := h
  have hl : ∑ r ∈ T7fin, clsSum 216 33 r = 108 := by
    unfold T7fin
    decide +kernel
  have hr : ∑ r ∈ Finset.range 7, min (clsSum 216 7 r)
      ((Finset.range 216).filter (fun s => s % 7 = r ∧ s % 33 ∈ T7fin)).card ≤ 107 := by
    unfold T7fin
    decide +kernel
  omega

/-! ### Disjoint colors and the single-hit witnesses (Void-Lattice, R12 room 012 and R13 room 003)

Colors: red uses the primes `1295 + 6 i`, blue the primes `1297 + 6 i`, `i < 216`. A mask is
a natural number, low bit first. `hit_lower` says that any two masks preserving the red and blue
class counts mod `q` (`q = 7` or `13`) and mod 33 must share a slot. `hit_7` and `hit_13` show
one shared slot is attained. -/

/-- The trial test decides genuine primality on the small inputs. -/
def smallPrime (n : Nat) : Decidable (Nat.Prime n) :=
  if hn : n < 3600 then decidable_of_iff (isP n = true) (isP_iff n hn)
  else Nat.decidablePrime n

/-- Occupied slots from a bit mask, low bit first. -/
def slots (a : Nat) : Finset Nat :=
  (Finset.range 216).filter fun i => a / 2 ^ i % 2 = 1

/-- The margin for base `k` uses exactly the primes `k + 6 i`. -/
def colorFits (q k a : Nat) : Prop :=
  ∀ r, r < q →
    ((slots a).filter fun i => i % q = r).card =
    (((Finset.range 216).filter fun i => i % q = r).filter fun i =>
      @decide (Nat.Prime (k + 6 * i)) (smallPrime _) = true).card

/-- Separate colors preserve both margins and meet just at `j`. -/
def oneHit (q a b j : Nat) : Prop :=
  colorFits q 1295 a ∧ colorFits q 1297 b ∧
  colorFits 33 1295 a ∧ colorFits 33 1297 b ∧
  Inter.inter (slots a) (slots b) = {j}

/-- Exterior Zero's two masks for 7 and 33. -/
theorem hit_7 : oneHit 7
    0x4141651fa1208c6350894b3642f5cb1120023b426958760588ba12
    0xa286984018d2728c852434c13800058a8f7cc4b896a781aa740521 96 := by
  unfold oneHit colorFits
  decide +kernel

/-- Exterior Zero's two masks for 13 and 33. -/
theorem hit_13 : oneHit 13
    0x4345259d81628e6b02a8532a4601da1964c2eb826b1917008c1c04
    0x0482584078947004b9112c45b87601a2913c047494a6a1fe60c233 32 := by
  unfold oneHit colorFits
  decide +kernel

/-- Count one color in a given row. -/
def countColor (q k r : Nat) : Nat :=
  (((Finset.range 216).filter fun i => i % q = r).filter fun i =>
    @decide (Nat.Prime (k + 6 * i)) (smallPrime _) = true).card

/-- Check the row totals against the two separate prime counts. -/
def splitAtQ (q : Nat) : Prop :=
  ∀ r, r < q →
    clsSum 216 q r = countColor q 1295 r + countColor q 1297 r

/-- All three moduli use the same two colors. -/
theorem split_three : splitAtQ 7 ∧ splitAtQ 13 ∧ splitAtQ 33 := by
  unfold splitAtQ
  decide +kernel

/-- Disjoint colors add their row counts without loss. -/
theorem union_counts (q a b : Nat) (hs : splitAtQ q)
    (ha : colorFits q 1295 a) (hb : colorFits q 1297 b)
    (hd : Disjoint (slots a) (slots b)) (r : Nat) (hr : r < q) :
    ((Union.union (slots a) (slots b)).filter fun i => i % q = r).card = clsSum 216 q r := by
  rw [Finset.filter_union, Finset.card_union_of_disjoint
    (Finset.disjoint_filter_filter hd), ha r hr, hb r hr]
  exact (hs r hr).symm

/-- A red-blue collision is necessary for either choice of the first modulus. -/
theorem hit_lower (q a b : Nat) (hq : q = 7 ∨ q = 13)
    (ha : colorFits q 1295 a) (hb : colorFits q 1297 b)
    (hc : colorFits 33 1295 a) (hd : colorFits 33 1297 b) :
    1 ≤ (Inter.inter (slots a) (slots b)).card := by
  by_contra! hz
  have dis := Finset.disjoint_iff_inter_eq_empty.mpr
    (Finset.card_eq_zero.mp (Nat.eq_zero_of_le_zero (Nat.le_of_lt_succ hz)))
  have sub : (Union.union (slots a) (slots b)) ⊆ Finset.range 216 :=
    Finset.union_subset (Finset.filter_subset _ _) (Finset.filter_subset _ _)
  have h33 := union_counts 33 a b split_three.2.2 hc hd dis
  rcases hq with rfl | rfl
  · have ht : T7fin ⊆ Finset.range 33 := by decide +kernel
    exact no_shuffle_216_7_33 _ sub
      (fun r hr => union_counts 7 a b split_three.1 ha hb dis r (Finset.mem_range.mp hr))
      (fun r hr => h33 r (Finset.mem_range.mp (ht hr)))
  · have ht : T13fin ⊆ Finset.range 33 := by decide +kernel
    exact no_shuffle_216_13_33 _ sub
      (fun r hr => union_counts 13 a b split_three.2.1 ha hb dis r (Finset.mem_range.mp hr))
      (fun r hr => h33 r (Finset.mem_range.mp (ht hr)))

/-- Exactly one hit for the pair `(7, 33)`: attained by `hit_7`, forced by `hit_lower`. -/
theorem exactly_one_hit_7 :
    (∀ a b, colorFits 7 1295 a → colorFits 7 1297 b →
      colorFits 33 1295 a → colorFits 33 1297 b →
      1 ≤ (Inter.inter (slots a) (slots b)).card) ∧
    (∃ a b j, oneHit 7 a b j) :=
  ⟨fun a b ha hb hc hd => hit_lower 7 a b (Or.inl rfl) ha hb hc hd,
    ⟨_, _, _, hit_7⟩⟩

/-- Exactly one hit for the pair `(13, 33)`. -/
theorem exactly_one_hit_13 :
    (∀ a b, colorFits 13 1295 a → colorFits 13 1297 b →
      colorFits 33 1295 a → colorFits 33 1297 b →
      1 ≤ (Inter.inter (slots a) (slots b)).card) ∧
    (∃ a b j, oneHit 13 a b j) :=
  ⟨fun a b ha hb hc hd => hit_lower 13 a b (Or.inr rfl) ha hb hc hd,
    ⟨_, _, _, hit_13⟩⟩

end ConferenceNotes.Round13.Island3

/-! ### Zero's three-margin LP witness (copy of `Round13/Island3Eight.lean`)

Placed under the inner namespace `Island3.Island3Eight` so that this file is self-contained and
does not collide with the standalone module `ConferenceNotes.Round13.Island3Eight`. -/

namespace ConferenceNotes.Round13.Island3.Island3Eight

/-- Score vector mod 7. -/
def Aw : ℕ → ℤ := fun r => [0, 17, -2, 15, 20, 25, 18].getD r 0

/-- Score vector mod 13. -/
def Bw : ℕ → ℤ := fun r => [-5, 3, 0, -27, -19, -22, -3, -30, -10, -2, -17, -20, -14].getD r 0

/-- Score vector mod 33. -/
def Cw : ℕ → ℤ := fun r =>
  [17, 4, 2, 1, 22, -1, -15, 7, 5, 27, 3, 14, 0, -13, -3, 7, 17,
    4, 15, 13, 12, 10, 20, 19, -4, 5, 4, 2, 0, 22, 21, 20, 7].getD r 0

/-- Slot weight. -/
def wt (i : ℕ) : ℤ := Aw (i % 7) + Bw (i % 13) + Cw (i % 33)

/-- Pointwise inequality for one slot. -/
theorem pt (w : ℤ) (n : ℕ) (hn : n ≤ 2) :
    w * (n : ℤ) ≤ max 0 (max w (2 * w - 35)) + 35 * (if n = 2 then (1 : ℤ) else 0) := by
  rcases (by omega : n = 0 ∨ n = 1 ∨ n = 2) with h | h | h <;> subst h <;> simp <;> omega

/-- Weighted sum by residue classes. -/
theorem fiber (n : ℕ → ℕ) (Q : ℕ) (hQ : 0 < Q) (F : ℕ → ℤ) :
    ∑ i ∈ Finset.range 216, F (i % Q) * (n i : ℤ)
      = ∑ r ∈ Finset.range Q, F r *
          ((∑ i ∈ (Finset.range 216).filter (fun i => i % Q = r), n i : ℕ) : ℤ) := by
  rw [← Finset.sum_fiberwise_of_maps_to (s := Finset.range 216) (g := fun i => i % Q)
    (t := Finset.range Q) (fun i _ => Finset.mem_range.mpr (Nat.mod_lt _ hQ))]
  apply Finset.sum_congr rfl
  intro r _
  rw [Nat.cast_sum, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i hi
  have h := (Finset.mem_filter.mp hi).2
  rw [h]

/-- Three uncolored margins force at least eight doubly occupied slots at `X = 216`. -/
theorem eight_hits_216 (n : ℕ → ℕ) (hn : ∀ i ∈ Finset.range 216, n i ≤ 2)
    (h7 : ∀ r ∈ Finset.range 7,
      ∑ i ∈ (Finset.range 216).filter (fun i => i % 7 = r), n i = clsSum 216 7 r)
    (h13 : ∀ r ∈ Finset.range 13,
      ∑ i ∈ (Finset.range 216).filter (fun i => i % 13 = r), n i = clsSum 216 13 r)
    (h33 : ∀ r ∈ Finset.range 33,
      ∑ i ∈ (Finset.range 216).filter (fun i => i % 33 = r), n i = clsSum 216 33 r) :
    8 ≤ ((Finset.range 216).filter (fun i => n i = 2)).card := by
  have hA : ∑ r ∈ Finset.range 7, Aw r *
      ((∑ i ∈ (Finset.range 216).filter (fun i => i % 7 = r), n i : ℕ) : ℤ)
      = ∑ r ∈ Finset.range 7, Aw r * (clsSum 216 7 r : ℤ) :=
    Finset.sum_congr rfl (fun r hr => by rw [h7 r hr])
  have hB : ∑ r ∈ Finset.range 13, Bw r *
      ((∑ i ∈ (Finset.range 216).filter (fun i => i % 13 = r), n i : ℕ) : ℤ)
      = ∑ r ∈ Finset.range 13, Bw r * (clsSum 216 13 r : ℤ) :=
    Finset.sum_congr rfl (fun r hr => by rw [h13 r hr])
  have hC : ∑ r ∈ Finset.range 33, Cw r *
      ((∑ i ∈ (Finset.range 216).filter (fun i => i % 33 = r), n i : ℕ) : ℤ)
      = ∑ r ∈ Finset.range 33, Cw r * (clsSum 216 33 r : ℤ) :=
    Finset.sum_congr rfl (fun r hr => by rw [h33 r hr])
  have hval : ∑ r ∈ Finset.range 7, Aw r * (clsSum 216 7 r : ℤ)
      + ∑ r ∈ Finset.range 13, Bw r * (clsSum 216 13 r : ℤ)
      + ∑ r ∈ Finset.range 33, Cw r * (clsSum 216 33 r : ℤ) = 2607 := by
    decide +kernel
  have hsum : ∑ i ∈ Finset.range 216, wt i * (n i : ℤ) = 2607 := by
    have e : ∀ i, wt i * (n i : ℤ)
        = Aw (i % 7) * (n i : ℤ) + Bw (i % 13) * (n i : ℤ) + Cw (i % 33) * (n i : ℤ) := by
      intro i
      unfold wt
      ring
    rw [Finset.sum_congr rfl (fun i _ => e i), Finset.sum_add_distrib, Finset.sum_add_distrib,
      fiber n 7 (by norm_num) Aw, fiber n 13 (by norm_num) Bw, fiber n 33 (by norm_num) Cw,
      hA, hB, hC]
    exact hval
  have hbound : ∑ i ∈ Finset.range 216, wt i * (n i : ℤ)
      ≤ ∑ i ∈ Finset.range 216,
          (max 0 (max (wt i) (2 * wt i - 35)) + 35 * (if n i = 2 then (1 : ℤ) else 0)) :=
    Finset.sum_le_sum (fun i hi => pt (wt i) (n i) (hn i hi))
  have hmax : ∑ i ∈ Finset.range 216, max 0 (max (wt i) (2 * wt i - 35)) = 2350 := by
    decide +kernel
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, Finset.sum_boole, hmax, hsum] at hbound
  omega

end ConferenceNotes.Round13.Island3.Island3Eight

/-! ### Three moduli at once: the minimum number of hits is eight (Void-Lattice, R13 room 005) -/

namespace ConferenceNotes.Round13.Island3

/-- Preserve both prime counts for all three moduli. -/
def fitThree (a b : Nat) : Prop :=
  colorFits 7 1295 a ∧ colorFits 7 1297 b ∧
  colorFits 13 1295 a ∧ colorFits 13 1297 b ∧
  colorFits 33 1295 a ∧ colorFits 33 1297 b

/-- The three-margin inequality applies to every pair of color masks. -/
theorem eight_lower (a b : Nat) (h : fitThree a b) :
    8 ≤ (Inter.inter (slots a) (slots b)).card := by
  let n : Nat → Nat := fun i =>
    (if a / 2 ^ i % 2 = 1 then 1 else 0) + (if b / 2 ^ i % 2 = 1 then 1 else 0)
  have bd (i : Nat) : n i ≤ 2 := by
    unfold n
    split_ifs
    all_goals decide
  have counts (q : Nat) (hs : splitAtQ q)
      (ha : colorFits q 1295 a) (hb : colorFits q 1297 b)
      (r : Nat) (hr : r < q) :
      ((Finset.range 216).filter fun i => i % q = r).sum n = clsSum 216 q r := by
    have ea : ((slots a).filter fun i => i % q = r).card = countColor q 1295 r := ha r hr
    have eb : ((slots b).filter fun i => i % q = r).card = countColor q 1297 r := hb r hr
    rw [hs r hr, ea.symm, eb.symm]
    simp only [n, Finset.sum_add_distrib, Finset.sum_boole, Nat.cast_id,
      slots, Finset.filter_filter, and_comm]
  have hc := ConferenceNotes.Round13.Island3.Island3Eight.eight_hits_216 n (fun i _ => bd i)
    (fun r hr => counts 7 split_three.1 h.1 h.2.1 r (Finset.mem_range.mp hr))
    (fun r hr => counts 13 split_three.2.1 h.2.2.1 h.2.2.2.1 r (Finset.mem_range.mp hr))
    (fun r hr => counts 33 split_three.2.2 h.2.2.2.2.1 h.2.2.2.2.2 r (Finset.mem_range.mp hr))
  apply le_trans hc
  apply Finset.card_le_card
  intro i hi
  have hm := Finset.mem_filter.mp hi
  have hh := hm.2
  unfold n at hh
  split_ifs at hh with ha hb
  · exact Finset.mem_inter.mpr (And.intro
      (Finset.mem_filter.mpr (And.intro hm.1 ha))
      (Finset.mem_filter.mpr (And.intro hm.1 hb)))
  all_goals omega

/-- Exterior Zero's masks attain the lower bound simultaneously. -/
theorem exactly_eight_hits :
    IsLeast {k : Nat | Exists fun a => Exists fun b =>
      fitThree a b ∧ (Inter.inter (slots a) (slots b)).card = k} 8 := by
  constructor
  · refine Exists.intro 0x2345249529228403d3a85b3e6044f3314402a74260287686ccae02
      (Exists.intro 0x4482984890d874ec00010cc1da710a8a9b7c4cf0d7878128025131 ?_)
    unfold fitThree colorFits
    decide +kernel
  · intro k hk
    exact Exists.elim hk fun a ha => Exists.elim ha fun b hb =>
      le_trans (eight_lower a b hb.1) (le_of_eq hb.2)

end ConferenceNotes.Round13.Island3
