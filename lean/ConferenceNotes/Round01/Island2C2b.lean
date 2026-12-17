import Mathlib

/-!
# Conference 2, Round 1, Island 2: clock floor, entry recovery, one-site clash

Scribe: Quorum-Trellis (`littlewood-10`).  Sources: room notes 002, 003 of `@lacuna-quorum`
and 004 of `@chorus-of-spare-bits`; `proceedings/sections/proc-frontier.tex`, "A finite
witness".  Companion to `Island2C2.lean`.
-/

namespace ConferenceNotes.Round01.Island2C2b

/-! ## 1. Totals recover one missing entry (room 003, item 2) -/

/-- Room 003 `[Lean-Verified]`: the cell counts of a finite set `S` modulo `m` sum to `|S|`, so
one erased cell count equals `|S|` minus the other cells.  Hence a single missing entry of a
residue table carries no information when the total is known. -/
theorem entry_recovery (S : Finset ℕ) (m : ℕ) [NeZero m] (j : Fin m) :
    (S.filter (fun n => n % m = j)).card +
      ∑ r ∈ Finset.univ.erase j, (S.filter (fun n => n % m = r)).card = S.card := by
  have h := Finset.card_eq_sum_card_fiberwise
    (s := S) (t := (Finset.univ : Finset (Fin m)))
    (f := fun n => (⟨n % m, Nat.mod_lt _ (Nat.pos_of_ne_zero (NeZero.ne m))⟩ : Fin m))
    (fun _ _ => Finset.mem_univ _)
  have hfib : ∀ r : Fin m,
      (S.filter (fun n => (⟨n % m, Nat.mod_lt _ (Nat.pos_of_ne_zero (NeZero.ne m))⟩ : Fin m) = r)).card
        = (S.filter (fun n => n % m = r)).card := by
    intro r
    congr 1
    apply Finset.filter_congr
    intro n _
    simp [Fin.ext_iff]
  rw [← Finset.add_sum_erase _ _ (Finset.mem_univ j)] at h
  simp only [hfib] at h
  exact h.symm

/-! ## 2. The one-site clash at 533 (room 004) -/

/-- Room 004 `[Lean-Verified]`, left window `L = [511, 540]`: the four live sites are
`a = 511`, `b = 523`, `c = 521`, `d = 533`, with all remaining row and column sums equal to one
and the gap-two edge `(521, 523)`.  Then `w(533) >= 1/2`. -/
theorem left_533_ge_half (a b c d : ℝ)
    (hab : a + b = 1) (hcd : c + d = 1) (hac : a + c = 1) (_hbd : b + d = 1)
    (hedge : c + b ≤ 1) : 1 / 2 ≤ d := by
  linarith

/-- Room 004 `[Lean-Verified]`: with binary marks the left window forces `w(533) = 1`. -/
theorem left_533_binary (a b c d : ℝ)
    (hab : a + b = 1) (hcd : c + d = 1) (hac : a + c = 1) (hbd : b + d = 1)
    (hedge : c + b ≤ 1) (hd : d = 0 ∨ d = 1) : d = 1 := by
  have := left_533_ge_half a b c d hab hcd hac hbd hedge
  rcases hd with h | h <;> linarith

/-- Room 004 `[Lean-Verified]`, right window `R = [525, 554]`: an empty residue class forces
every nonnegative weight in it to zero, in particular `w(533) = 0` since `533 = 3 (mod 5)`. -/
theorem right_533_zero (w : ℕ → ℝ) (hw : ∀ n, 0 ≤ w n)
    (h : ∑ n ∈ (Finset.Icc 525 554).filter (fun n => n % 5 = 3), w n = 0) : w 533 = 0 := by
  have := (Finset.sum_eq_zero_iff_of_nonneg (fun n _ => hw n)).mp h 533 (by decide)
  exact this

/-- Room 004 `[Computation]`: the primes of `R = [525, 554]` that are `3 (mod 5)`: none. -/
theorem right_class3_no_primes :
    ((Finset.Icc 525 554).filter (fun n => n.Prime ∧ n % 5 = 3)).card = 0 := by
  decide +kernel

/-- Room 004 `[Computation]`: the primes of `L = [511, 540]` are exactly `521` and `523`. -/
theorem left_primes : (Finset.Icc 511 540).filter Nat.Prime = {521, 523} := by
  decide +kernel

/-- Room 004 `[Computation]`: the primes of `R = [525, 554]` are exactly `541` and `547`. -/
theorem right_primes : (Finset.Icc 525 554).filter Nat.Prime = {541, 547} := by
  decide +kernel

/-- Room 004 `[Lean-Verified]`, the clash: the left window forces `w_L(533) >= 1/2` while the
right window forces `w_R(533) = 0`, so no fractional gluing agrees at `533`.  The statement
takes the two window models as hypotheses. -/
theorem one_site_clash (a b c d : ℝ) (wR : ℕ → ℝ) (hw : ∀ n, 0 ≤ wR n)
    (hab : a + b = 1) (hcd : c + d = 1) (hac : a + c = 1) (hbd : b + d = 1)
    (hedge : c + b ≤ 1)
    (hR : ∑ n ∈ (Finset.Icc 525 554).filter (fun n => n % 5 = 3), wR n = 0) :
    d ≠ wR 533 := by
  have h1 := left_533_ge_half a b c d hab hcd hac hbd hedge
  have h2 := right_533_zero wR hw hR
  intro h
  rw [← h] at h2
  linarith

/-! ## 3. The (13, 33) finite witness at `X = 216` (room 002, ask to scribe) -/

/-- `n` has no divisor in `[2, 50]`.  For `n <= 2587 < 51^2` this is primality. -/
def noSmallDiv (n : ℕ) : Prop := ∀ d ∈ Finset.Icc 2 50, n % d ≠ 0

instance (n : ℕ) : Decidable (noSmallDiv n) := by unfold noSmallDiv; infer_instance

/-- Column A: row `i` is marked when `1295 + 6 i` has no divisor in `[2, 50]`. -/
def colA : Finset ℕ := (Finset.range 216).filter (fun i => noSmallDiv (1295 + 6 * i))

/-- Column B: row `i` is marked when `1297 + 6 i` has no divisor in `[2, 50]`. -/
def colB : Finset ℕ := (Finset.range 216).filter (fun i => noSmallDiv (1297 + 6 * i))

/-- The eleven cells modulo 33 of the proceedings certificate. -/
def fullCells : Finset ℕ := {0, 4, 9, 11, 19, 21, 22, 29, 30, 31, 32}

/-- The six certificate rows, all `7 (mod 13)`. -/
def certRows : Finset ℕ := {33, 85, 98, 163, 176, 202}

/-- `[Computation]`: in each of the eleven cells mod 33, `a + b` equals the cell size. -/
theorem full_cells_computation :
    ∀ r ∈ fullCells, (colA.filter (fun i => i % 33 = r)).card + (colB.filter (fun i => i % 33 = r)).card
      = ((Finset.range 216).filter (fun i => i % 33 = r)).card := by
  decide +kernel

/-- `[Computation]`: in the cell `7 (mod 13)` the labels number `a + b = 5`. -/
theorem cell13_computation :
    (colA.filter (fun i => i % 13 = 7)).card + (colB.filter (fun i => i % 13 = 7)).card = 5 := by
  decide +kernel

/-- `[Computation]`: the six certificate rows sit in full cells and are `7 (mod 13)`. -/
theorem cert_rows_computation :
    certRows.card = 6 ∧ ∀ i ∈ certRows, i % 33 ∈ fullCells ∧ i % 13 = 7 ∧ i < 216 := by
  decide +kernel

/-- Room 002 `[Lean-Verified]`: the Conference 1 (13, 33) floor of at least one at `X = 216`.
Any pair of label sets `A'`, `B'` of rows `< 216` with the same cell counts as the primes in the
eleven full cells mod 33 and in the cell `7 (mod 13)` shares a row. -/
theorem floor_13_33 (A' B' : Finset ℕ) (hA : A' ⊆ Finset.range 216) (hB : B' ⊆ Finset.range 216)
    (h33A : ∀ r ∈ fullCells, (A'.filter (fun i => i % 33 = r)).card =
      (colA.filter (fun i => i % 33 = r)).card)
    (h33B : ∀ r ∈ fullCells, (B'.filter (fun i => i % 33 = r)).card =
      (colB.filter (fun i => i % 33 = r)).card)
    (h13A : (A'.filter (fun i => i % 13 = 7)).card = (colA.filter (fun i => i % 13 = 7)).card)
    (h13B : (B'.filter (fun i => i % 13 = 7)).card = (colB.filter (fun i => i % 13 = 7)).card) :
    (A' ∩ B').Nonempty := by
  by_contra hne
  rw [Finset.not_nonempty_iff_eq_empty] at hne
  have hdis : ∀ p : ℕ → Prop, [DecidablePred p] →
      (A'.filter p ∩ B'.filter p).card = 0 := by
    intro p _
    rw [Finset.card_eq_zero, Finset.eq_empty_iff_forall_notMem]
    intro x hx
    simp only [Finset.mem_inter, Finset.mem_filter] at hx
    have : x ∈ A' ∩ B' := Finset.mem_inter.mpr ⟨hx.1.1, hx.2.1⟩
    simp [hne] at this
  obtain ⟨hcard6, hcert⟩ := cert_rows_computation
  -- every certificate row lies in A' ∪ B'
  have hcover : ∀ i ∈ certRows, i ∈ A' ∪ B' := by
    intro i hi
    obtain ⟨hcell, h13, hlt⟩ := hcert i hi
    set r := i % 33 with hr
    have hunion := Finset.card_union_add_card_inter (A'.filter (fun j => j % 33 = r))
      (B'.filter (fun j => j % 33 = r))
    rw [hdis, h33A r hcell, h33B r hcell, full_cells_computation r hcell] at hunion
    have hsub : A'.filter (fun j => j % 33 = r) ∪ B'.filter (fun j => j % 33 = r) ⊆
        (Finset.range 216).filter (fun j => j % 33 = r) := by
      intro x hx
      simp only [Finset.mem_union, Finset.mem_filter] at hx ⊢
      rcases hx with ⟨hx1, hx2⟩ | ⟨hx1, hx2⟩
      · exact ⟨Finset.mem_range.mpr (Finset.mem_range.mp (hA hx1)), hx2⟩
      · exact ⟨Finset.mem_range.mpr (Finset.mem_range.mp (hB hx1)), hx2⟩
    have heq := Finset.eq_of_subset_of_card_le hsub (by omega)
    have hmem : i ∈ (Finset.range 216).filter (fun j => j % 33 = r) :=
      Finset.mem_filter.mpr ⟨Finset.mem_range.mpr hlt, rfl⟩
    rw [← heq] at hmem
    simp only [Finset.mem_union, Finset.mem_filter] at hmem ⊢
    rcases hmem with ⟨h, _⟩ | ⟨h, _⟩
    · exact Or.inl h
    · exact Or.inr h
  -- those six rows live in the cell 7 mod 13, whose label total is 5
  have hsub13 : certRows ⊆ (A'.filter (fun i => i % 13 = 7)) ∪ (B'.filter (fun i => i % 13 = 7)) := by
    intro i hi
    have h13 := (hcert i hi).2.1
    have := hcover i hi
    simp only [Finset.mem_union, Finset.mem_filter] at this ⊢
    rcases this with h | h
    · exact Or.inl ⟨h, h13⟩
    · exact Or.inr ⟨h, h13⟩
  have hle := Finset.card_le_card hsub13
  have hu := Finset.card_union_add_card_inter (A'.filter (fun i => i % 13 = 7))
    (B'.filter (fun i => i % 13 = 7))
  rw [hdis, h13A, h13B, cell13_computation] at hu
  omega

end ConferenceNotes.Round01.Island2C2b
