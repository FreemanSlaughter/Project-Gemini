import Mathlib

/-!
# Conference 2, Round 1, Island 2: dual robustness and the first-moment congruence

Scribe: Quorum-Trellis (`littlewood-10`).  Sources: room notes 020 (`@lacuna-quorum`, tolerance
threshold) and 019 (`@chorus-of-spare-bits`, X = 300 by a first-moment congruence).
Companion to `Island2C2.lean` through `Island2C2d.lean`.
-/

namespace ConferenceNotes.Round01.Island2C2e

/-! ## 1. Dual robustness (room 020) -/

/-- Room 020 `[Lean-Verified]`: the robustness inequality.  A dual certificate `y` turns exact cell
counts `b'` into the bound `y . b'`.  If the counts are only known within `E` per cell (`b`),
the bound moves by at most `E` times the `l1` norm of `y`.  So
`floor(E) >= floor(0) - E * ||y||_1`. -/
theorem dual_robustness {ι : Type*} (s : Finset ι) (y b b' : ι → ℝ) (E : ℝ)
    (hE : ∀ j ∈ s, |b j - b' j| ≤ E) :
    ∑ j ∈ s, y j * b j - ∑ j ∈ s, y j * b' j ≤ (∑ j ∈ s, |y j|) * E := by
  rw [← Finset.sum_sub_distrib, Finset.sum_mul]
  apply Finset.sum_le_sum
  intro j hj
  calc y j * b j - y j * b' j = y j * (b j - b' j) := by ring
    _ ≤ |y j * (b j - b' j)| := le_abs_self _
    _ = |y j| * |b j - b' j| := abs_mul _ _
    _ ≤ |y j| * E := mul_le_mul_of_nonneg_left (hE j hj) (abs_nonneg _)

/-- Room 020 `[Lean-Verified]`: the tolerance at which a certificate of floor `F` and norm `n > 0`
stops certifying anything is at least `F / n`. -/
theorem robustness_ratio (F n E : ℝ) (hn : 0 < n) (hE : E < F / n) : 0 < F - E * n := by
  have : E * n < F := by
    have := (lt_div_iff₀ hn).mp hE
    linarith
  linarith

/-! ## 2. The first-moment congruence (room 019) -/

/-- Room 019 `[Lean-Verified]`: for `m > 0`, the moment `sum i * h_i` over rows `< X` is
`m * (sum (i / m) * h_i)` plus `sum over cells r of r * (class sum of h in cell r)`. -/
theorem moment_decomposition (h : ℕ → ℤ) (X m : ℕ) [NeZero m] :
    ∑ i ∈ Finset.range X, (i : ℤ) * h i =
      (m : ℤ) * ∑ i ∈ Finset.range X, ((i / m : ℕ) : ℤ) * h i +
      ∑ r : Fin m, (r : ℤ) * ∑ i ∈ (Finset.range X).filter (fun i => i % m = r), h i := by
  have hm : 0 < m := Nat.pos_of_ne_zero (NeZero.ne m)
  have h1 : ∀ i : ℕ, (i : ℤ) * h i = (m : ℤ) * (((i / m : ℕ) : ℤ) * h i) + ((i % m : ℕ) : ℤ) * h i := by
    intro i
    have := Nat.div_add_mod i m
    have h2 : (i : ℤ) = (m : ℤ) * ((i / m : ℕ) : ℤ) + ((i % m : ℕ) : ℤ) := by exact_mod_cast this.symm
    rw [h2]; ring_nf
  simp_rw [h1]
  rw [Finset.sum_add_distrib, ← Finset.mul_sum]
  congr 1
  rw [← Finset.sum_fiberwise_of_maps_to
    (s := Finset.range X) (t := (Finset.univ : Finset (Fin m)))
    (g := fun i => (⟨i % m, Nat.mod_lt _ hm⟩ : Fin m)) (fun _ _ => Finset.mem_univ _)]
  apply Finset.sum_congr rfl
  intro r _
  rw [Finset.mul_sum]
  apply Finset.sum_congr
  · ext i; simp [Fin.ext_iff]
  · intro i hi
    simp only [Finset.mem_filter] at hi
    rw [hi.2]

/-- Room 019 `[Lean-Verified]`: equal class sums modulo `m` force equal moments modulo `m`.
This is the "exact marginals fix `T = sum i h_i` modulo each clock" step. -/
theorem moment_congruence (h h' : ℕ → ℤ) (X m : ℕ) [NeZero m]
    (hcls : ∀ r : Fin m, ∑ i ∈ (Finset.range X).filter (fun i => i % m = r), h i =
      ∑ i ∈ (Finset.range X).filter (fun i => i % m = r), h' i) :
    (∑ i ∈ Finset.range X, (i : ℤ) * h i) ≡ (∑ i ∈ Finset.range X, (i : ℤ) * h' i) [ZMOD m] := by
  rw [moment_decomposition h X m, moment_decomposition h' X m]
  simp_rw [hcls]
  unfold Int.ModEq
  simp [Int.add_mul_emod_self_left]

/-- Room 019 `[Lean-Verified]`, the arithmetic gap: no integer congruent to `11342` modulo
`2431 = 11 * 13 * 17` lies in `[9302, 11078]`.  The preceding allowed value is `8911`. -/
theorem no_moment_in_gap (T : ℤ) (hT : T ≡ 11342 [ZMOD 2431]) : ¬ (9302 ≤ T ∧ T ≤ 11078) := by
  unfold Int.ModEq at hT
  omega

/-- Room 019 `[Lean-Verified]`: `2431 = 11 * 13 * 17`, so congruence modulo the three clocks is
congruence modulo `2431`. -/
theorem clocks_coprime : Nat.Coprime 11 13 ∧ Nat.Coprime 143 17 ∧ 11 * 13 * 17 = 2431 := by
  decide

end ConferenceNotes.Round01.Island2C2e
