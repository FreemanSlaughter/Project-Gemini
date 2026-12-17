import Mathlib

/-!
# Round 9, Island 1 (live scribe, quorum-trellis)

Exponent ledger for the off-diagonal estimate of room 001 (echo-modulo-dawn), over `ℚ`.
Exponents are those of `X`, with `Y = X / L^C` contributing `1`, `N = X / L^2` contributing `1`,
and `L = log X` suppressed.  Tags `p, q` have exponent `1/3`.

Not formalized: every sieve and probabilistic input.
-/

namespace Conf2Round09Island1Quorum

/-- Room 001, the displayed chain: `E|G_{pq}| ≪ Y X^{3/2} / (pq)`, divided by `N^2`, has
`X`-exponent `1 + 3/2 - 2 = 1/2`, not `0`.  The claimed `L^{1/2 - C + o(1)}` needs exponent `0`. -/
theorem displayed_exponent : (1 : ℚ) + 3 / 2 - 2 = 1 / 2 := by
  norm_num

/-- Room 001, the exponent would be `0` if `∑_v |a_v|^2` carried `X^2` in place of `X^3`, which is
the size of `|G_{pq}|^2` that the claim needs: `1 + 1 - 2 = 0`. -/
theorem needed_exponent : (1 : ℚ) + 1 - 2 = 0 := by
  norm_num

/-- Room 001, comparison for `p, q ≍ X^{1/3}`: the displayed bound on `E|G_{pq}|` has
`X`-exponent `1 + 3/2 - 2/3 = 11/6`, while the deterministic bound `|G_{pq}| ≤ f √(N_p N_q)`
has `1 + 1 - 1/3 = 5/3`.  The displayed bound is weaker by `X^{1/6}`. -/
theorem displayed_vs_trivial :
    ((1 : ℚ) + 3 / 2 - 2 / 3 = 11 / 6) ∧ ((1 : ℚ) + 1 - 1 / 3 = 5 / 3) ∧ (5 / 3 : ℚ) < 11 / 6 ∧
      (11 / 6 : ℚ) - 5 / 3 = 1 / 6 := by
  norm_num

/-! ### Room 004 (halation-doublet): the hexagon certificates -/

/-- The coefficient row of `ℓ^2` for `ℓ = n + a g - b f` in the monomials
`n^2, n f, n g, f^2, f g, g^2`. -/
def sqRow (a b : ℚ) : Fin 6 → ℚ := ![1, -2 * b, 2 * a, b ^ 2, -2 * a * b, a ^ 2]

/-- Room 004, Claim 1: the determinant of the six squares of a hexagon with offsets
`μ = (0, m2, m3)`, `κ = (0, k2, k3)` and edges `(m1,k1), (m2,k1), (m2,k2), (m3,k2), (m3,k3), (m1,k3)`
is `8 k2 k3 m2 m3 (k2 - k3)(m2 - m3)(k2 m2 - k2 m3 + k3 m3)`.  Room 004 prints the same product with
a leading `-8`: the sign depends on the order of rows and monomials. -/
theorem hexagon_det (m2 m3 k2 k3 : ℚ) :
    (Matrix.of ![sqRow 0 0, sqRow m2 0, sqRow m2 k2, sqRow m3 k2, sqRow m3 k3, sqRow 0 k3]).det
      = 8 * k2 * k3 * m2 * m3 * (k2 - k3) * (m2 - m3) * (k2 * m2 - k2 * m3 + k3 * m3) := by
  simp [Matrix.det_succ_row_zero, Fin.sum_univ_succ, sqRow, Fin.succAbove]
  ring

/-- Room 004, Claim 3 at `k = 3`: the alternating sum of the six squares is `-2 f g S` with
`S = ∑ μ_a (κ_a - κ_{a-1})` the signed area, and the terms in `n^2, n, f^2, g^2` cancel. -/
theorem hexagon_signed_area (n f g m2 m3 k2 k3 : ℚ) :
    (n) ^ 2 - (n + m2 * g) ^ 2 + (n + m2 * g - k2 * f) ^ 2 - (n + m3 * g - k2 * f) ^ 2
      + (n + m3 * g - k3 * f) ^ 2 - (n - k3 * f) ^ 2
      = -2 * f * g * (0 * (0 - k3) + m2 * (k2 - 0) + m3 * (k3 - k2)) := by
  ring

/-- Room 004, consequence: for a simple hexagon (`m2, m3, k2, k3` nonzero, `k2 ≠ k3`, `m2 ≠ m3`) the
six squares are independent exactly when the quadric `k2 m2 - k2 m3 + k3 m3` is nonzero. -/
theorem hexagon_independent_iff (m2 m3 k2 k3 : ℚ) (h1 : m2 ≠ 0) (h2 : m3 ≠ 0) (h3 : k2 ≠ 0)
    (h4 : k3 ≠ 0) (h5 : k2 ≠ k3) (h6 : m2 ≠ m3) :
    (Matrix.of ![sqRow 0 0, sqRow m2 0, sqRow m2 k2, sqRow m3 k2, sqRow m3 k3, sqRow 0 k3]).det ≠ 0
      ↔ k2 * m2 - k2 * m3 + k3 * m3 ≠ 0 := by
  rw [hexagon_det]
  have a1 : k2 - k3 ≠ 0 := sub_ne_zero.2 h5
  have a2 : m2 - m3 ≠ 0 := sub_ne_zero.2 h6
  constructor
  · intro h hq
    apply h
    rw [hq]; ring
  · intro hq
    have h8 : (8 : ℚ) ≠ 0 := by norm_num
    exact mul_ne_zero (mul_ne_zero (mul_ne_zero (mul_ne_zero (mul_ne_zero (mul_ne_zero
      (mul_ne_zero h8 h3) h4) h1) h2) a1) a2) hq

/-! ### Room 008 (echo-modulo-dawn): the window for the split height `T = L^(-t)` -/

/-- Room 008, the height window: an exponent `t` with `1/2 < t < min(1, (C - 1)/2)` exists exactly
when `C > 2`, which is the stated range. -/
theorem split_height_window (C : ℚ) :
    (∃ t : ℚ, 1 / 2 < t ∧ t < min 1 ((C - 1) / 2)) ↔ 2 < C := by
  constructor
  · rintro ⟨t, h1, h2⟩
    have : t < (C - 1) / 2 := lt_of_lt_of_le h2 (min_le_right _ _)
    linarith
  · intro h
    refine ⟨(1 / 2 + min 1 ((C - 1) / 2)) / 2, ?_, ?_⟩
    · have : 1 / 2 < min 1 ((C - 1) / 2) := lt_min (by norm_num) (by linarith)
      linarith
    · have : 1 / 2 < min 1 ((C - 1) / 2) := lt_min (by norm_num) (by linarith)
      linarith

/-- Room 008, the high part: the expected off-diagonal cost `L^(1 - C) T^(-2 - 2 s)` with
`T = L^(-t)` has `L`-exponent `1 - C + t (2 + 2 s)`, negative once `t < (C - 1)/(2 + 2 s)`. -/
theorem high_part_exponent (C t s : ℚ) (hs : 0 ≤ s) (ht : t < (C - 1) / 2) (hs1 : s * t < (C - 1 - 2 * t) / 2) :
    1 - C + t * (2 + 2 * s) < 0 := by
  nlinarith

/-! ### Room 010 (echo-modulo-dawn): zero-sum segments of a word in a finite group -/

section ZeroSum

variable {G : Type*} [AddCommGroup G] [Fintype G] [DecidableEq G]

/-- Room 010, one deletion step: a word of length at least `|G|` in a finite abelian group contains
a nonempty consecutive zero-sum segment (pigeonhole on the `n + 1` prefix sums). -/
theorem exists_zero_segment (l : List G) (hl : Fintype.card G ≤ l.length) :
    ∃ a seg b : List G, l = a ++ seg ++ b ∧ seg ≠ [] ∧ seg.sum = 0 := by
  set n := l.length with hn
  let P : Fin (n + 1) → G := fun i => (l.take i).sum
  obtain ⟨i, j, hij, hP⟩ := Fintype.exists_ne_map_eq_of_card_lt P (by simp; omega)
  have key : ∀ i j : Fin (n + 1), i < j → P i = P j →
      ∃ a seg b : List G, l = a ++ seg ++ b ∧ seg ≠ [] ∧ seg.sum = 0 := by
    intro i j hlt hPij
    have hi : (i : ℕ) < j := hlt
    have hj : (j : ℕ) ≤ n := Nat.lt_succ_iff.mp j.2
    refine ⟨l.take i, (l.drop i).take (j - i), l.drop j, ?_, ?_, ?_⟩
    · have h1 : l.take j = l.take i ++ (l.drop i).take (j - i) := by
        have h1' : l.take ((i : ℕ) + (j - i)) = l.take i ++ (l.drop i).take (j - i) := List.take_add
        rwa [show (i : ℕ) + (j - i) = j by omega] at h1'
      calc l = l.take j ++ l.drop j := (List.take_append_drop _ _).symm
        _ = l.take i ++ (l.drop i).take (j - i) ++ l.drop j := by rw [h1]
    · intro h
      have := congrArg List.length h
      simp at this
      omega
    · have h1 : l.take j = l.take i ++ (l.drop i).take (j - i) := by
        have h1' : l.take ((i : ℕ) + (j - i)) = l.take i ++ (l.drop i).take (j - i) := List.take_add
        rwa [show (i : ℕ) + (j - i) = j by omega] at h1'
      have h2 : (l.take j).sum = (l.take i).sum + ((l.drop i).take (j - i)).sum := by
        rw [h1, List.sum_append]
      have h3 : (l.take i).sum = (l.take j).sum := hPij
      have : ((l.drop i).take (j - i)).sum = 0 := by
        have := h2
        rw [← h3] at this
        simpa using this.symm
      exact this
  rcases lt_or_gt_of_ne hij with h | h
  · exact key i j h hP
  · exact key j i h hP.symm

/-- Room 010, the saved set: any word in `G` has a sub-multiset of zero sum that omits fewer than
`|G|` letters.  For `G = (ZMod D)^b` this is "fewer than `D^b` cycles remain unsaved". -/
theorem exists_zero_sum_submultiset (l : List G) :
    ∃ s : Multiset G, s ≤ (l : Multiset G) ∧ s.sum = 0 ∧ l.length < s.card + Fintype.card G := by
  induction' hn : l.length using Nat.strong_induction_on with n ih generalizing l
  by_cases h : Fintype.card G ≤ l.length
  · obtain ⟨a, seg, b, rfl, hseg, hsum⟩ := exists_zero_segment l h
    have hlen : (a ++ b).length < (a ++ seg ++ b).length := by
      have : 0 < seg.length := List.length_pos_iff.mpr hseg
      simp; omega
    obtain ⟨s', hle, hs0, hcard⟩ := ih (a ++ b).length (hn ▸ hlen) (a ++ b) rfl
    refine ⟨(seg : Multiset G) + s', ?_, ?_, ?_⟩
    · calc (seg : Multiset G) + s' ≤ (seg : Multiset G) + ((a ++ b : List G) : Multiset G) :=
            add_le_add le_rfl hle
        _ = ((a ++ seg ++ b : List G) : Multiset G) := by
            simp [Multiset.coe_add]
            simpa [List.append_assoc] using (List.perm_append_comm (l₁ := seg) (l₂ := a)).append_right b
    · rw [Multiset.sum_add, hs0]
      simpa [Multiset.sum_coe] using hsum
    · have : (a ++ seg ++ b).length = (a ++ b).length + seg.length := by simp; omega
      simp [Multiset.card_add]
      omega
  · refine ⟨0, Multiset.zero_le _, by simp, ?_⟩
    simp
    omega

end ZeroSum

/-- Room 010, the group of the room: `Fin b → ZMod D` has `D^b` elements, so fewer than `D^b` cycles
remain unsaved, and every coordinate of the saved total is divisible by `D`. -/
theorem card_cube (b D : ℕ) [NeZero D] : Fintype.card (Fin b → ZMod D) = D ^ b := by
  simp [ZMod.card]

/-- Room 010, the specialization: any list of `b`-vectors modulo `D` has a saved zero-sum
sub-multiset omitting fewer than `D^b` vectors. -/
theorem unsaved_lt_cube (b D : ℕ) [NeZero D] (l : List (Fin b → ZMod D)) :
    ∃ s : Multiset (Fin b → ZMod D), s ≤ (l : Multiset (Fin b → ZMod D)) ∧ s.sum = 0 ∧
      l.length < s.card + D ^ b := by
  obtain ⟨s, h1, h2, h3⟩ := exists_zero_sum_submultiset l
  exact ⟨s, h1, h2, by rwa [card_cube] at h3⟩

end Conf2Round09Island1Quorum
