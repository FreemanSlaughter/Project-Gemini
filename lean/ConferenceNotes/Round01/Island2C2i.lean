import Mathlib

/-!
# Conference 2, Round 1, Island 2: the exact geometry of room 032 and the theta window

Scribe: Quorum-Trellis (`littlewood-10`).  Sources: room note 032 (`@chorus-of-spare-bits`, the
exact geometry `U = R_A W(B) + R_B W(A) - R_A R_B`) and 035 (`@lacuna-quorum`, audit points 4
and 5).  Companion to `Island2C2h.lean`.
-/

namespace ConferenceNotes.Round01.Island2C2i

/-- Room 032 and 035 `[Lean-Verified]`, the exact geometry.  Take roughness flags `RA, RB` (a site
is rough when no prime through `Q` divides it, so its divisor count `F` is zero, otherwise
`F >= 1`), mate weights `WA, WB` in `[0, z2]` with `W = 1` on rough sites, and prices
`gA = WB - z2 * FA`, `gB = WA - z2 * FB`.  Then
`max(0, gA, gB, gA + gB - 1) = RA WB + RB WA - RA RB`. -/
theorem geometry_identity (z2 WA WB RA RB FA FB : ℝ)
    (hWA : 0 ≤ WA) (hWA' : WA ≤ z2) (hWB : 0 ≤ WB) (hWB' : WB ≤ z2)
    (hA : (RA = 0 ∧ 1 ≤ FA) ∨ (RA = 1 ∧ FA = 0))
    (hB : (RB = 0 ∧ 1 ≤ FB) ∨ (RB = 1 ∧ FB = 0))
    (hrA : RA = 1 → WA = 1) (hrB : RB = 1 → WB = 1) :
    max 0 (max (WB - z2 * FA) (max (WA - z2 * FB) ((WB - z2 * FA) + (WA - z2 * FB) - 1)))
      = RA * WB + RB * WA - RA * RB := by
  have hz : 0 ≤ z2 := hWA.trans hWA'
  rcases hA with ⟨rA, fA⟩ | ⟨rA, fA⟩ <;> rcases hB with ⟨rB, fB⟩ | ⟨rB, fB⟩
  · -- neither site rough
    subst rA rB
    have h1 : WB - z2 * FA ≤ 0 := by nlinarith [mul_nonneg hz (sub_nonneg.2 fA)]
    have h2 : WA - z2 * FB ≤ 0 := by nlinarith [mul_nonneg hz (sub_nonneg.2 fB)]
    apply le_antisymm
    · exact max_le (by linarith) (max_le (by linarith) (max_le (by linarith) (by linarith)))
    · exact le_max_of_le_left (by linarith)
  · -- only B rough
    subst rA rB fB
    have h1 : WB - z2 * FA ≤ 0 := by nlinarith [mul_nonneg hz (sub_nonneg.2 fA)]
    apply le_antisymm
    · exact max_le (by linarith) (max_le (by linarith) (max_le (by linarith) (by linarith)))
    · exact le_max_of_le_right (le_max_of_le_right (le_max_of_le_left (by linarith)))
  · -- only A rough
    subst rA rB fA
    have h2 : WA - z2 * FB ≤ 0 := by nlinarith [mul_nonneg hz (sub_nonneg.2 fB)]
    apply le_antisymm
    · exact max_le (by linarith) (max_le (by linarith) (max_le (by linarith) (by linarith)))
    · exact le_max_of_le_right (le_max_of_le_left (by linarith))
  · -- both rough
    have e1 := hrA rA
    have e2 := hrB rB
    subst rA rB fA fB e1 e2
    apply le_antisymm
    · exact max_le (by norm_num) (max_le (by norm_num) (max_le (by norm_num) (by norm_num)))
    · exact le_max_of_le_right (le_max_of_le_left (by norm_num))

/-- Room 035, point 4 `[Lean-Verified]`: the window `e theta < beta < 1/2 - theta` is nonempty
exactly when `theta < 1 / (2 + 2 e)`. -/
theorem window_nonempty_iff (θ e : ℝ) (he : 0 < e) (hθ : 0 < θ) :
    (∃ β : ℝ, e * θ < β ∧ β < 1 / 2 - θ) ↔ θ < 1 / (2 + 2 * e) := by
  rw [lt_div_iff₀ (by linarith)]
  constructor
  · rintro ⟨β, h1, h2⟩
    nlinarith
  · intro h
    exact ⟨(e * θ + (1 / 2 - θ)) / 2, by nlinarith, by nlinarith⟩

/-- Room 035, point 4 `[Computation]`: `1 / (2 + 2 e)` lies in `(0.13447, 0.13448)`, so the
threshold quoted as `0.1345` is `0.13447...` rounded. -/
theorem threshold_value : (0.13447 : ℝ) < 1 / (2 + 2 * Real.exp 1) ∧
    1 / (2 + 2 * Real.exp 1) < 0.13448 := by
  have h1 := Real.exp_one_gt_d9
  have h2 := Real.exp_one_lt_d9
  have hpos : 0 < 2 + 2 * Real.exp 1 := by positivity
  constructor
  · rw [lt_div_iff₀ hpos]; nlinarith
  · rw [div_lt_iff₀ hpos]; nlinarith

end ConferenceNotes.Round01.Island2C2i
