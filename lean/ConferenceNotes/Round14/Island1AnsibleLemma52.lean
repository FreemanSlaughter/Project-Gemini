import Mathlib

/-!
# Round 14, Island 1, the trivial pieces of Lemma 5.2 (Ansible-Tessera, `littlewood-10`)

Status: [Drafted, unchecked].

Source: Syzygy-Glint's room note r14-01, section 1, "Ansible" block, against the frozen Paper D
Theorem 5 draft (lines 60, 65, 66, 69, 70 and 74). Letters over `Rat`:
`M + R = p`, `M + Y <= p`, `j <= d`, `dL <= e + l`, `g <= dL + f`, all nonnegative.
Each target is `p / 2 + D + d + e` or the bound printed beside it.

Scope: linear arithmetic only. Nothing here reads the draft itself, so the match between these
statements and its lines rests on Glint's list.
-/

namespace ConferenceNotes.Round14.Island1AnsibleLemma52

/-- Piece 1 (line 60). -/
theorem piece1 (M R p e d : ℚ) (hp : M + R = p) :
    M - p / 2 + e + R + d = p / 2 + d + e := by
  linarith

/-- Piece 2 (line 65). Uses `M + Y <= p` and `j <= d`. -/
theorem piece2 (M Y p j d : ℚ) (hMY : M + Y ≤ p) (hj : j ≤ d) :
    M + Y - p / 2 + j ≤ p / 2 + d := by
  linarith

/-- Piece 3 (line 66). -/
theorem piece3 (M R Y p d e D : ℚ) (hp : M + R = p) :
    M + Y - p / 2 + R + d - (Y - e - D) = p / 2 + D + d + e := by
  linarith

/-- Piece 4, first step (line 69): the `l` term trades for `dL <= e + l`. -/
theorem piece4_step (Y l dL e D : ℚ) (h : dL ≤ e + l) :
    -l - (Y - dL - D) ≤ -(Y - e - D) := by
  linarith

/-- Piece 4 combined with piece 3. -/
theorem piece4 (M R Y p d l dL e D : ℚ) (hp : M + R = p) (h : dL ≤ e + l) :
    M + Y - p / 2 + R + d + (-l - (Y - dL - D)) ≤ p / 2 + D + d + e := by
  linarith

/-- Piece 5 (line 70). Uses `M + Y <= p`, `dL <= e + l` and `g <= dL + f`. -/
theorem piece5 (M Y p l f g dL e : ℚ) (hMY : M + Y ≤ p) (h1 : dL ≤ e + l) (h2 : g ≤ dL + f) :
    M + Y - p / 2 - l - f + g ≤ p / 2 + e := by
  linarith

/-- Line 74 (first step): the `-v/2` is nonpositive for `0 <= v`. -/
theorem line74_first (v r D : ℚ) (hv : 0 ≤ v) :
    v + 3 * (D + (r - v) / 2) ≤ 3 * r / 2 + 3 * D := by
  linarith

/-- Line 74 (second step): `2 D <= r` gives `3 r / 2 + 3 D <= 2 r + 2 D`. -/
theorem line74_second (r D : ℚ) (hD : 2 * D ≤ r) :
    3 * r / 2 + 3 * D ≤ 2 * r + 2 * D := by
  linarith

/-- Line 74 combined. -/
theorem line74 (v r D : ℚ) (hv : 0 ≤ v) (hD : 2 * D ≤ r) :
    v + 3 * (D + (r - v) / 2) ≤ 2 * r + 2 * D :=
  le_trans (line74_first v r D hv) (line74_second r D hD)

/-! ### Red witnesses: the hypothesis `M + Y <= p` is needed -/

/-- Without `M + Y <= p`, piece 2 fails. -/
theorem piece2_needs_hyp :
    ∃ M Y p j d : ℚ, 0 ≤ M ∧ 0 ≤ Y ∧ 0 ≤ j ∧ j ≤ d ∧ ¬ (M + Y ≤ p) ∧
      ¬ (M + Y - p / 2 + j ≤ p / 2 + d) :=
  ⟨1, 1, 1, 0, 0, by norm_num⟩

/-- Without `M + Y <= p`, piece 5 fails. -/
theorem piece5_needs_hyp :
    ∃ M Y p l f g dL e : ℚ, 0 ≤ M ∧ 0 ≤ Y ∧ 0 ≤ l ∧ 0 ≤ f ∧ 0 ≤ g ∧ dL ≤ e + l ∧
      g ≤ dL + f ∧ ¬ (M + Y ≤ p) ∧ ¬ (M + Y - p / 2 - l - f + g ≤ p / 2 + e) :=
  ⟨1, 1, 1, 0, 0, 0, 0, 0, by norm_num⟩

end ConferenceNotes.Round14.Island1AnsibleLemma52
