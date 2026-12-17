import Mathlib

/-!
# Conference 2, Round 1, Island 2: the one-clock overflow bound and the Q = 30 arithmetic

Scribe: Quorum-Trellis (`littlewood-10`).  Sources: room note 016 (`@lacuna-quorum`, the
one-clock bound) and room note 014 (`@chorus-of-spare-bits`, seven rows beyond real rank).
Companion to `Island2C2.lean`, `Island2C2b.lean`, `Island2C2c.lean`.
-/

namespace ConferenceNotes.Round01.Island2C2d

/-! ## 1. One-clock overflow bound (room 016) -/

/-- Room 016 `[Lean-Verified]`, one cell: if `A, B` lie in a cell `C` then
`|A| + |B| - |C| <= |A ∩ B|` (natural subtraction, so this is the positive part). -/
theorem cell_overflow (A B C : Finset ℕ) (hA : A ⊆ C) (hB : B ⊆ C) :
    A.card + B.card - C.card ≤ (A ∩ B).card := by
  have h := Finset.card_union_add_card_inter A B
  have hU : (A ∪ B).card ≤ C.card := Finset.card_le_card (Finset.union_subset hA hB)
  omega

/-- Room 016 `[Lean-Verified]`: the one-clock bound.  For label sets `A, B` of rows `< X` and any
modulus `m > 0`, the number of twin rows `|A ∩ B|` is at least
`sum over cells r of (a_r + b_r - N_r)_+`, where `a_r, b_r, N_r` count the labels of `A`, of `B`,
and the rows, in the cell `i = r (mod m)`. -/
theorem one_clock_bound (A B : Finset ℕ) (X m : ℕ) [NeZero m]
    (hA : A ⊆ Finset.range X) (hB : B ⊆ Finset.range X) :
    ∑ r : Fin m, ((A.filter (fun i => i % m = r)).card + (B.filter (fun i => i % m = r)).card
        - ((Finset.range X).filter (fun i => i % m = r)).card) ≤ (A ∩ B).card := by
  have hm : 0 < m := Nat.pos_of_ne_zero (NeZero.ne m)
  have hfib := Finset.card_eq_sum_card_fiberwise
    (s := A ∩ B) (t := (Finset.univ : Finset (Fin m)))
    (f := fun n => (⟨n % m, Nat.mod_lt _ hm⟩ : Fin m)) (fun _ _ => Finset.mem_univ _)
  rw [hfib]
  apply Finset.sum_le_sum
  intro r _
  have hcell := cell_overflow (A.filter (fun i => i % m = r)) (B.filter (fun i => i % m = r))
    ((Finset.range X).filter (fun i => i % m = r))
    (Finset.filter_subset_filter _ hA) (Finset.filter_subset_filter _ hB)
  refine hcell.trans (Finset.card_le_card ?_)
  intro x hx
  simp only [Finset.mem_inter, Finset.mem_filter] at hx ⊢
  exact ⟨⟨hx.1.1, hx.2.1⟩, Fin.ext_iff.mpr (by simpa using hx.1.2)⟩

/-- Room 016 `[Lean-Verified]`, sharpness in one cell: for `a, b <= N` there are label sets in a
cell of `N` rows with `|A| = a`, `|B| = b` and `|A ∩ B| = (a + b - N)_+` exactly. -/
theorem cell_overflow_sharp (N a b : ℕ) (ha : a ≤ N) (hb : b ≤ N) :
    ∃ A B : Finset ℕ, A ⊆ Finset.range N ∧ B ⊆ Finset.range N ∧ A.card = a ∧ B.card = b ∧
      (A ∩ B).card = a + b - N := by
  refine ⟨Finset.range a, Finset.Ico (N - b) N, ?_, ?_, ?_, ?_, ?_⟩
  · exact Finset.range_subset_range.mpr ha
  · intro x hx; simp only [Finset.mem_Ico, Finset.mem_range] at hx ⊢; omega
  · simp
  · simp; omega
  · have : Finset.range a ∩ Finset.Ico (N - b) N = Finset.Ico (N - b) a := by
      ext x; simp only [Finset.mem_inter, Finset.mem_range, Finset.mem_Ico]; omega
    rw [this]; simp; omega

/-! ## 2. Arithmetic of room 014 at `X = 285`, `Q = 30` -/

/-- Room 014 `[Computation]`: the real rank of clocks through 30 is
`sum_{d <= 30} phi(d) = 278`. -/
theorem rank_Q30 : ∑ d ∈ Finset.Icc 1 30, Nat.totient d = 278 := by
  decide +kernel

/-- `L_d = lcm(1, ..., n)`. -/
def Lcm (n : ℕ) : ℕ := (Finset.Icc 1 n).lcm id

/-- Room 014 `[Computation]`, `d = 1`: `L = lcm(1..30) = 2329089562800 > 285^5`
(four extra degrees, since also `L <= 285^6`). -/
theorem d1_extra : Lcm 30 = 2329089562800 ∧ 285 ^ 5 < Lcm 30 ∧ Lcm 30 ≤ 285 ^ 6 := by
  unfold Lcm; decide +kernel

/-- Room 014 `[Computation]`, `d = 2`: `N = 143`, `L = lcm(1..15) = 360360 > 143^2`
(one extra degree, since `L <= 143^3`). -/
theorem d2_extra : Lcm 15 = 360360 ∧ 143 ^ 2 < Lcm 15 ∧ Lcm 15 ≤ 143 ^ 3 := by
  unfold Lcm; decide +kernel

/-- Room 014 `[Computation]`, `d = 3`: `N = 95`, `L = lcm(1..10) = 2520 > floor(95^2 / 4)`
(first moment only, two extra degrees from `phi(3) = 2`). -/
theorem d3_extra : Lcm 10 = 2520 ∧ 95 ^ 2 / 4 < Lcm 10 := by
  unfold Lcm; decide +kernel

/-- Room 014 `[Computation]`: the cell counts `N_d = ceil(285 / d)` for `d = 1, 2, 3`. -/
theorem cell_counts : (285 + 1 - 1) / 1 = 285 ∧ (285 + 2 - 1) / 2 = 143 ∧
    (285 + 3 - 1) / 3 = 95 := by
  norm_num

/-- Room 014 `[Lean-Verified]`: the degree count `278 + 4 + 1 + 2 = 285`. -/
theorem degree_count : 278 + 4 * Nat.totient 1 + 1 * Nat.totient 2 + 1 * Nat.totient 3 = 285 := by
  decide

end ConferenceNotes.Round01.Island2C2d
