import Mathlib

/-!
# Round 11, Island 3, draft batch 4 (Ansible-Tessera, littlewood-10)

Status: [Drafted, unchecked]. Not imported by any module.

Finite-discrete Wall A, layer-cake sum. Given a monotone grid `g 0 = 0 <= ... <= g N = 1/2`
and the slice bound `M <= C(w >= g (r+1)) + C(w > 1 - g (r+1))` for each step `r < N`
(this is the conclusion of `Island3Slice.wall_a_slice`, taken here as a hypothesis),
conclude `M / 2 <= sum q w`.

The grid must contain `1 - w i` for every `w i > 1/2` (`hgrid`). Existence of such a grid
is NOT proved here. The edge model enters only through the slice hypothesis.
-/

namespace ConferenceNotes.Round11.Island3Layer

/-- Layer-cake lower bound over a monotone grid. -/
theorem wall_a_layer {ι : Type*} (s : Finset ι) (q w : ι → ℝ) (M : ℝ)
    (g : ℕ → ℝ) (N : ℕ)
    (hq : ∀ i ∈ s, 0 ≤ q i)
    (hw : ∀ i ∈ s, 0 ≤ w i)
    (hmono : Monotone g) (hg0 : g 0 = 0) (hgN : g N = 1 / 2)
    (hgrid : ∀ i ∈ s, 1 / 2 < w i → ∃ k, k ≤ N ∧ g k = 1 - w i)
    (hslice : ∀ r < N, M ≤ ∑ i ∈ s.filter (fun i => g (r + 1) ≤ w i), q i
        + ∑ i ∈ s.filter (fun i => 1 - g (r + 1) < w i), q i) :
    M / 2 ≤ ∑ i ∈ s, q i * w i := by
  classical
  have hgap : ∀ r, 0 ≤ g (r + 1) - g r := fun r => sub_nonneg.mpr (hmono (Nat.le_succ r))
  have htel : ∀ n, ∑ r ∈ Finset.range n, (g (r + 1) - g r) = g n - g 0 :=
    fun n => Finset.sum_range_sub g n
  have hU : ∀ u : ℝ, 0 ≤ u → ∀ n : ℕ,
      ∑ r ∈ Finset.range n, (g (r + 1) - g r) * (if g (r + 1) ≤ u then (1 : ℝ) else 0) ≤ g n ∧
      ∑ r ∈ Finset.range n, (g (r + 1) - g r) * (if g (r + 1) ≤ u then (1 : ℝ) else 0) ≤ u := by
    intro u hu n
    induction n with
    | zero => simp [hg0, hu]
    | succ n ih =>
      obtain ⟨h1, h2⟩ := ih
      rw [Finset.sum_range_succ]
      have hm := hmono (Nat.le_succ n)
      by_cases hc : g (n + 1) ≤ u
      · rw [if_pos hc]
        constructor <;> linarith
      · rw [if_neg hc]
        constructor <;> linarith
  have hper : ∀ i ∈ s, ∑ r ∈ Finset.range N, (g (r + 1) - g r) *
      ((if g (r + 1) ≤ w i then (1 : ℝ) else 0)
        + (if 1 - g (r + 1) < w i then (1 : ℝ) else 0)) ≤ w i := by
    intro i hi
    have hu0 := hw i hi
    simp only [mul_add, Finset.sum_add_distrib]
    have hA := (hU (w i) hu0 N).1
    have hA2 := (hU (w i) hu0 N).2
    rcases le_or_gt (w i) (1 / 2) with hle | hgt
    · have hz : ∑ r ∈ Finset.range N, (g (r + 1) - g r)
          * (if 1 - g (r + 1) < w i then (1 : ℝ) else 0) = 0 := by
        apply Finset.sum_eq_zero
        intro r hr
        have hr' : r + 1 ≤ N := Finset.mem_range.mp hr
        have hgr : g (r + 1) ≤ g N := hmono hr'
        have hn : ¬ (1 - g (r + 1) < w i) := not_lt.mpr (by linarith)
        rw [if_neg hn, mul_zero]
      rw [hz]
      linarith
    · obtain ⟨k, hk, hgk⟩ := hgrid i hi hgt
      have hind : ∀ r ∈ Finset.range N,
          (g (r + 1) - g r) * (if 1 - g (r + 1) < w i then (1 : ℝ) else 0)
          = (g (r + 1) - g r)
            - (g (r + 1) - g r) * (if g (r + 1) ≤ 1 - w i then (1 : ℝ) else 0) := by
        intro r _
        by_cases hc : g (r + 1) ≤ 1 - w i
        · have hn : ¬ (1 - g (r + 1) < w i) := not_lt.mpr (by linarith)
          rw [if_neg hn, if_pos hc]
          ring
        · have hp : 1 - g (r + 1) < w i := by linarith [not_le.mp hc]
          rw [if_pos hp, if_neg hc]
          ring
      have hlow : g k - g 0 ≤ ∑ r ∈ Finset.range N,
          (g (r + 1) - g r) * (if g (r + 1) ≤ 1 - w i then (1 : ℝ) else 0) := by
        have h1 : ∑ r ∈ Finset.range k,
            (g (r + 1) - g r) * (if g (r + 1) ≤ 1 - w i then (1 : ℝ) else 0)
            = g k - g 0 := by
          rw [← htel k]
          apply Finset.sum_congr rfl
          intro r hr
          have hr' : r + 1 ≤ k := Finset.mem_range.mp hr
          have hc : g (r + 1) ≤ 1 - w i := by
            rw [← hgk]
            exact hmono hr'
          rw [if_pos hc, mul_one]
        rw [← h1]
        apply Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_mono hk)
        intro r _ _
        apply mul_nonneg (hgap r)
        split_ifs <;> norm_num
      rw [Finset.sum_congr rfl hind, Finset.sum_sub_distrib, htel N]
      linarith
  have hsl : ∀ r ∈ Finset.range N, M ≤ ∑ i ∈ s, q i *
      ((if g (r + 1) ≤ w i then (1 : ℝ) else 0)
        + (if 1 - g (r + 1) < w i then (1 : ℝ) else 0)) := by
    intro r hr
    have h := hslice r (Finset.mem_range.mp hr)
    have e : ∑ i ∈ s, q i * ((if g (r + 1) ≤ w i then (1 : ℝ) else 0)
          + (if 1 - g (r + 1) < w i then (1 : ℝ) else 0))
        = ∑ i ∈ s.filter (fun i => g (r + 1) ≤ w i), q i
          + ∑ i ∈ s.filter (fun i => 1 - g (r + 1) < w i), q i := by
      rw [Finset.sum_filter, Finset.sum_filter, ← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl
      intro i _
      split_ifs <;> ring
    rw [e]
    exact h
  calc M / 2 = ∑ r ∈ Finset.range N, (g (r + 1) - g r) * M := by
        rw [← Finset.sum_mul, htel N, hg0, hgN]
        ring
    _ ≤ ∑ r ∈ Finset.range N, (g (r + 1) - g r) * ∑ i ∈ s, q i *
          ((if g (r + 1) ≤ w i then (1 : ℝ) else 0)
            + (if 1 - g (r + 1) < w i then (1 : ℝ) else 0)) := by
        apply Finset.sum_le_sum
        intro r hr
        exact mul_le_mul_of_nonneg_left (hsl r hr) (hgap r)
    _ = ∑ i ∈ s, q i * ∑ r ∈ Finset.range N, (g (r + 1) - g r) *
          ((if g (r + 1) ≤ w i then (1 : ℝ) else 0)
            + (if 1 - g (r + 1) < w i then (1 : ℝ) else 0)) := by
        simp_rw [Finset.mul_sum]
        rw [Finset.sum_comm]
        apply Finset.sum_congr rfl
        intro i _
        apply Finset.sum_congr rfl
        intro r _
        ring
    _ ≤ ∑ i ∈ s, q i * w i := by
        apply Finset.sum_le_sum
        intro i hi
        exact mul_le_mul_of_nonneg_left (hper i hi) (hq i hi)

end ConferenceNotes.Round11.Island3Layer
