import Mathlib

namespace Conf2Round09Island1Ferrite

/-- Coefficient row of the square `(n + mu*g - kappa*f)^2` in the basis
`n^2, f^2, g^2, n f, n g, f g`. -/
def sqRow (mu kappa : ℚ) : Fin 6 → ℚ :=
  ![1, kappa ^ 2, mu ^ 2, -2 * kappa, 2 * mu, -2 * mu * kappa]

/-- Room 004, Claim 1: the determinant of the six squares of the simple hexagon
with edges (m1,k1),(m2,k1),(m2,k2),(m3,k2),(m3,k3),(m1,k3), `mu1 = kappa1 = 0`,
equals `-8 k2 k3 m2 m3 (k2-k3)(m2-m3)(k2 m2 - k2 m3 + k3 m3)`. -/
theorem hexagon_det (m2 m3 k2 k3 : ℚ) :
    (Matrix.of ![sqRow 0 0, sqRow m2 0, sqRow m2 k2, sqRow m3 k2, sqRow m3 k3,
        sqRow 0 k3]).det
      = -8 * k2 * k3 * m2 * m3 * (k2 - k3) * (m2 - m3) * (k2 * m2 - k2 * m3 + k3 * m3) := by
  simp [Matrix.det_succ_row_zero, Fin.sum_univ_succ, sqRow, Fin.succAbove]
  ring

/-- Room 010, zero-sum segments: in any additive group `G` of finite order `n`, any
sequence of `n` terms has a nonempty consecutive block with sum zero. So repeated
deletion leaves fewer than `n = D^b` cycles unsaved when `G = (Z/D)^b`. -/
theorem zero_sum_segment {G : Type*} [AddCommGroup G] [Fintype G] (a : ℕ → G) :
    ∃ i j : ℕ, i < j ∧ j ≤ Fintype.card G ∧ ∑ k ∈ Finset.Ico i j, a k = 0 := by
  classical
  let P : Fin (Fintype.card G + 1) → G := fun i => ∑ k ∈ Finset.range i, a k
  obtain ⟨x, y, hxy, hP⟩ := Fintype.exists_ne_map_eq_of_card_lt P (by simp)
  rcases lt_or_gt_of_ne hxy with h | h
  · refine ⟨x, y, h, by omega, ?_⟩
    have := Finset.sum_range_add_sum_Ico a h.le
    simp only [P] at hP
    rw [← hP] at this
    simpa using this
  · refine ⟨y, x, h, by omega, ?_⟩
    have := Finset.sum_range_add_sum_Ico a h.le
    simp only [P] at hP
    rw [hP] at this
    simpa using this

end Conf2Round09Island1Ferrite
