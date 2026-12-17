import Mathlib

/-!
# Conference 2, Round 1, Island 2: fractional one-clock overflow with tolerance

Scribe: Quorum-Trellis (`littlewood-10`).  Source: room note 023 (`@chorus-of-spare-bits`, the
lower bound `C_LP(E) >= f(2E)` from the classes 5 and 13 mod 17 at `X = 300`), which extends
`one_clock_bound` of `Island2C2d.lean` from `{0,1}` labels to weights in `[0,1]`.
-/

namespace ConferenceNotes.Round01.Island2C2f

/-- Room 023 `[Lean-Verified]`: the fractional one-clock bound.  The twin cost of weights `a, b`
is `sum_i (a_i + b_i - 1)_+`.  For any modulus `m > 0` it is at least
`sum over cells r of (A_r + B_r - N_r)_+`, where `A_r, B_r` are the weight totals of `a, b` in the
cell `i = r (mod m)` and `N_r` is the number of rows in it. -/
theorem fractional_one_clock (a b : ℕ → ℝ) (X m : ℕ) [NeZero m] :
    ∑ r : Fin m, max 0 ((∑ i ∈ (Finset.range X).filter (fun i => i % m = r), a i) +
        (∑ i ∈ (Finset.range X).filter (fun i => i % m = r), b i) -
        ((Finset.range X).filter (fun i => i % m = r)).card)
      ≤ ∑ i ∈ Finset.range X, max 0 (a i + b i - 1) := by
  have hm : 0 < m := Nat.pos_of_ne_zero (NeZero.ne m)
  rw [← Finset.sum_fiberwise_of_maps_to
    (s := Finset.range X) (t := (Finset.univ : Finset (Fin m)))
    (g := fun i => (⟨i % m, Nat.mod_lt _ hm⟩ : Fin m)) (fun _ _ => Finset.mem_univ _)]
  apply Finset.sum_le_sum
  intro r _
  have hcell : (Finset.range X).filter (fun i => (⟨i % m, Nat.mod_lt _ hm⟩ : Fin m) = r) =
      (Finset.range X).filter (fun i => i % m = r) := by
    ext i; simp [Fin.ext_iff]
  rw [hcell]
  refine max_le (Finset.sum_nonneg fun i _ => le_max_left _ _) ?_
  have : (∑ i ∈ (Finset.range X).filter (fun i => i % m = r), a i) +
      (∑ i ∈ (Finset.range X).filter (fun i => i % m = r), b i) -
      ((Finset.range X).filter (fun i => i % m = r)).card =
      ∑ i ∈ (Finset.range X).filter (fun i => i % m = r), (a i + b i - 1) := by
    rw [Finset.sum_sub_distrib, Finset.sum_add_distrib]; simp
  rw [this]
  exact Finset.sum_le_sum fun i _ => le_max_right _ _

/-- Room 023 `[Lean-Verified]`: with tolerance.  If the cell totals of `a` and of `b` are known
within `E` each (`alpha_r`, `beta_r` observed), the twin cost is at least
`sum over cells of (alpha_r + beta_r - N_r - 2E)_+`. -/
theorem fractional_one_clock_tol (a b : ℕ → ℝ) (X m : ℕ) [NeZero m] (α β : Fin m → ℝ) (E : ℝ)
    (hA : ∀ r : Fin m, |(∑ i ∈ (Finset.range X).filter (fun i => i % m = r), a i) - α r| ≤ E)
    (hB : ∀ r : Fin m, |(∑ i ∈ (Finset.range X).filter (fun i => i % m = r), b i) - β r| ≤ E) :
    ∑ r : Fin m, max 0 (α r + β r - ((Finset.range X).filter (fun i => i % m = r)).card - 2 * E)
      ≤ ∑ i ∈ Finset.range X, max 0 (a i + b i - 1) := by
  refine le_trans ?_ (fractional_one_clock a b X m)
  apply Finset.sum_le_sum
  intro r _
  apply max_le_max le_rfl
  have h1 := abs_le.mp (hA r)
  have h2 := abs_le.mp (hB r)
  linarith [h1.1, h1.2, h2.1, h2.2]

/-- Room 023 `[Lean-Verified]`, the curve `C_LP(E) >= f(2E)`: if two distinct cells overflow by
`2` and `1` (the classes 5 and 13 mod 17 at `X = 300`), the cost is at least
`(2 - 2E)_+ + (1 - 2E)_+`. -/
theorem overflow_two_one (a b : ℕ → ℝ) (X m : ℕ) [NeZero m] (α β : Fin m → ℝ) (E : ℝ)
    (hA : ∀ r : Fin m, |(∑ i ∈ (Finset.range X).filter (fun i => i % m = r), a i) - α r| ≤ E)
    (hB : ∀ r : Fin m, |(∑ i ∈ (Finset.range X).filter (fun i => i % m = r), b i) - β r| ≤ E)
    (r₁ r₂ : Fin m) (hne : r₁ ≠ r₂)
    (h1 : α r₁ + β r₁ - ((Finset.range X).filter (fun i => i % m = r₁)).card = 2)
    (h2 : α r₂ + β r₂ - ((Finset.range X).filter (fun i => i % m = r₂)).card = 1) :
    max 0 (2 - 2 * E) + max 0 (1 - 2 * E) ≤ ∑ i ∈ Finset.range X, max 0 (a i + b i - 1) := by
  refine le_trans ?_ (fractional_one_clock_tol a b X m α β E hA hB)
  have hsub : ({r₁, r₂} : Finset (Fin m)) ⊆ Finset.univ := Finset.subset_univ _
  refine le_trans ?_ (Finset.sum_le_sum_of_subset_of_nonneg hsub
    (fun r _ _ => le_max_left _ _))
  rw [Finset.sum_pair hne]
  have e1 : α r₁ + β r₁ - ((Finset.range X).filter (fun i => i % m = r₁)).card - 2 * E =
      2 - 2 * E := by linarith
  have e2 : α r₂ + β r₂ - ((Finset.range X).filter (fun i => i % m = r₂)).card - 2 * E =
      1 - 2 * E := by linarith
  rw [e1, e2]

end ConferenceNotes.Round01.Island2C2f
