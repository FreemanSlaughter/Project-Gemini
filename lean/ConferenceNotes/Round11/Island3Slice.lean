import Mathlib

/-!
# Round 11, Island 3, draft batch 3 (Ansible-Tessera, littlewood-10)

Status: [Drafted, unchecked]. Not imported by any module.

Finite-discrete Wall A, slice inequality. Points `x i`, masses `q i >= 0`, edges
`x i + x j <= B` carry `w i + w j >= 1`. If `M` is below every cumulative sum
`C(x < a) + C(x <= B - a)` and below the total mass, then for every `t > 0` the
level sets satisfy `M <= C(w >= t) + C(w > 1 - t)`.

This is the pointwise heart of the weak direction. The layer-cake summation over
`t` in `(0, 1/2]`, which turns the slice bound into `sum q w >= M / 2`, is NOT
formalized here.
-/

namespace ConferenceNotes.Round11.Island3Slice

/-- Slice inequality for the pair-exclusion price. -/
theorem wall_a_slice {ι : Type*} (s : Finset ι) (x q w : ι → ℝ) (B M t : ℝ)
    (hq : ∀ i ∈ s, 0 ≤ q i)
    (hedge : ∀ i ∈ s, ∀ j ∈ s, x i + x j ≤ B → 1 ≤ w i + w j)
    (hM1 : ∀ a : ℝ, M ≤ ∑ i ∈ s.filter (fun i => x i < a), q i
        + ∑ i ∈ s.filter (fun i => x i ≤ B - a), q i)
    (hM2 : M ≤ ∑ i ∈ s, q i) :
    M ≤ ∑ i ∈ s.filter (fun i => t ≤ w i), q i
        + ∑ i ∈ s.filter (fun i => 1 - t < w i), q i := by
  classical
  by_cases hPe : s.filter (fun i => w i < t) = ∅
  · have hall : s.filter (fun i => t ≤ w i) = s := by
      apply Finset.filter_true_of_mem
      intro i hi
      by_contra hlt
      push_neg at hlt
      have hmem : i ∈ s.filter (fun i => w i < t) := Finset.mem_filter.mpr ⟨hi, hlt⟩
      rw [hPe] at hmem
      simp at hmem
    have hnn : 0 ≤ ∑ i ∈ s.filter (fun i => 1 - t < w i), q i :=
      Finset.sum_nonneg (fun i hi => hq i (Finset.mem_filter.mp hi).1)
    rw [hall]
    linarith
  · have hne : (s.filter (fun i => w i < t)).Nonempty :=
      Finset.nonempty_iff_ne_empty.mpr hPe
    obtain ⟨i0, hi0P, hmin⟩ := Finset.exists_min_image (s.filter (fun i => w i < t)) x hne
    have hi0 : i0 ∈ s ∧ w i0 < t := Finset.mem_filter.mp hi0P
    have hsub1 : s.filter (fun i => x i < x i0) ⊆ s.filter (fun i => t ≤ w i) := by
      intro j hj
      rw [Finset.mem_filter] at hj ⊢
      refine ⟨hj.1, ?_⟩
      by_contra hlt
      push_neg at hlt
      have hjP : j ∈ s.filter (fun i => w i < t) := Finset.mem_filter.mpr ⟨hj.1, hlt⟩
      have hle := hmin j hjP
      linarith [hj.2]
    have hsub2 : s.filter (fun i => x i ≤ B - x i0) ⊆ s.filter (fun i => 1 - t < w i) := by
      intro j hj
      rw [Finset.mem_filter] at hj ⊢
      refine ⟨hj.1, ?_⟩
      have h1 := hedge i0 hi0.1 j hj.1 (by linarith [hj.2])
      linarith [hi0.2]
    have h3 : ∑ i ∈ s.filter (fun i => x i < x i0), q i
        ≤ ∑ i ∈ s.filter (fun i => t ≤ w i), q i :=
      Finset.sum_le_sum_of_subset_of_nonneg hsub1
        (fun i hi _ => hq i (Finset.mem_filter.mp hi).1)
    have h4 : ∑ i ∈ s.filter (fun i => x i ≤ B - x i0), q i
        ≤ ∑ i ∈ s.filter (fun i => 1 - t < w i), q i :=
      Finset.sum_le_sum_of_subset_of_nonneg hsub2
        (fun i hi _ => hq i (Finset.mem_filter.mp hi).1)
    linarith [hM1 (x i0)]

end ConferenceNotes.Round11.Island3Slice
