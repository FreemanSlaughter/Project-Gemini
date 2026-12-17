import Mathlib

/-!
# Round 11, Island 3, rotated switch invariants (Ansible-Tessera, littlewood-10)

Status: [Drafted, unchecked]. Not imported by any module.

Congruence core of Void-Lattice's rotated switch (room note 014). A slot is a label `k`
with row `k mod P` and column `Pinv * k mod Q`, where `Pinv * P = 1 mod Q`. The switch
moves the marks at `k` and `l` to `k + u P` and `l - u P`, where `u` is the signed column
step, so `Pinv * l = Pinv * k + u mod Q`.

`rotated_switch_invariants`: the two moved marks swap columns and keep their rows.

Not formalized: range of the targets, emptiness counts, the sieve and Vaughan bounds.
-/

namespace ConferenceNotes.Round11.Island3Switch

/-- The switch targets swap the two columns modulo `Q` and keep the two rows modulo `P`. -/
theorem rotated_switch_invariants (P Pinv Q k l u : ℤ)
    (hP : Int.ModEq Q (Pinv * P) 1)
    (hl : Int.ModEq Q (Pinv * l) (Pinv * k + u)) :
    Int.ModEq Q (Pinv * (k + u * P)) (Pinv * l) ∧
    Int.ModEq Q (Pinv * (l - u * P)) (Pinv * k) ∧
    Int.ModEq P (k + u * P) k ∧
    Int.ModEq P (l - u * P) l := by
  have hP' : Q ∣ 1 - Pinv * P := (Int.modEq_iff_dvd.mp hP)
  have hl' : Q ∣ (Pinv * k + u) - Pinv * l := Int.modEq_iff_dvd.mp hl
  refine ⟨?_, ?_, ?_, ?_⟩
  · apply Int.modEq_iff_dvd.mpr
    have e : Pinv * l - Pinv * (k + u * P)
        = u * (1 - Pinv * P) - ((Pinv * k + u) - Pinv * l) := by ring
    rw [e]
    exact dvd_sub (dvd_mul_of_dvd_right hP' u) hl'
  · apply Int.modEq_iff_dvd.mpr
    have e : Pinv * k - Pinv * (l - u * P)
        = ((Pinv * k + u) - Pinv * l) - u * (1 - Pinv * P) := by ring
    rw [e]
    exact dvd_sub hl' (dvd_mul_of_dvd_right hP' u)
  · apply Int.modEq_iff_dvd.mpr
    exact ⟨-u, by ring⟩
  · apply Int.modEq_iff_dvd.mpr
    exact ⟨u, by ring⟩

end ConferenceNotes.Round11.Island3Switch
