import Mathlib

/-!
# Conference 2, Round 1, Island 2: strip lemma and the three-equalities clash

Scribe: Quorum-Trellis (`littlewood-10`).  Sources: room notes 006 (`@chorus-of-spare-bits`) and
008 (`@remainder-in-flight`).  Companion to `Island2C2.lean` and `Island2C2b.lean`.
-/

namespace ConferenceNotes.Round01.Island2C2c

/-! ## 1. The strip lemma of room 008 -/

/-- Room 008 `[Lean-Verified]`, stride 14: seven strip coefficients `d_t = e(a+2t+30) - e(a+2t)`
whose sums over each class of `t` mod 3 and mod 5 vanish are all zero.  This is
`z^3 - 1` and `z^5 - 1` both dividing a polynomial of degree `< 7`. -/
theorem strip_stride14 (d0 d1 d2 d3 d4 d5 d6 : ℝ)
    (h30 : d0 + d3 + d6 = 0) (h31 : d1 + d4 = 0) (h32 : d2 + d5 = 0)
    (h50 : d0 + d5 = 0) (h51 : d1 + d6 = 0) (h52 : d2 = 0) (h53 : d3 = 0) (h54 : d4 = 0) :
    d0 = 0 ∧ d1 = 0 ∧ d2 = 0 ∧ d3 = 0 ∧ d4 = 0 ∧ d5 = 0 ∧ d6 = 0 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> linarith

/-- Room 008 `[Lean-Verified]`, stride 16: eight strip coefficients with the same vanishing
class sums form a one-parameter family, `c * (z^5 - 1)(1 + z + z^2)`. -/
theorem strip_stride16 (d0 d1 d2 d3 d4 d5 d6 d7 : ℝ)
    (h30 : d0 + d3 + d6 = 0) (h31 : d1 + d4 + d7 = 0) (h32 : d2 + d5 = 0)
    (h50 : d0 + d5 = 0) (h51 : d1 + d6 = 0) (h52 : d2 + d7 = 0) (h53 : d3 = 0) (h54 : d4 = 0) :
    ∃ c : ℝ, d0 = -c ∧ d1 = -c ∧ d2 = -c ∧ d3 = 0 ∧ d4 = 0 ∧ d5 = c ∧ d6 = c ∧ d7 = c := by
  refine ⟨d5, ?_, ?_, ?_, h53, h54, rfl, ?_, ?_⟩ <;> linarith

/-- Room 008 `[Lean-Verified]`, the extra stroke at stride 16: if one of the first three
departing odds is a multiple of 3, its error and its translate's error vanish (`d_t = 0` for
that `t`), which forces the constant to be zero. -/
theorem strip_stride16_zero (d0 d1 d2 d3 d4 d5 d6 d7 : ℝ)
    (h30 : d0 + d3 + d6 = 0) (h31 : d1 + d4 + d7 = 0) (h32 : d2 + d5 = 0)
    (h50 : d0 + d5 = 0) (h51 : d1 + d6 = 0) (h52 : d2 + d7 = 0) (h53 : d3 = 0) (h54 : d4 = 0)
    (hone : d0 = 0 ∨ d1 = 0 ∨ d2 = 0) :
    d0 = 0 ∧ d1 = 0 ∧ d2 = 0 ∧ d3 = 0 ∧ d4 = 0 ∧ d5 = 0 ∧ d6 = 0 ∧ d7 = 0 := by
  obtain ⟨c, e0, e1, e2, e3, e4, e5, e6, e7⟩ :=
    strip_stride16 d0 d1 d2 d3 d4 d5 d6 d7 h30 h31 h32 h50 h51 h52 h53 h54
  have hc : c = 0 := by rcases hone with h | h | h <;> linarith
  refine ⟨?_, ?_, ?_, e3, e4, ?_, ?_, ?_⟩ <;> linarith

/-! ## 2. Room 006: every two equalities work, three fail -/

/-- Room 006 `[Lean-Verified]`: the fractional clash.  Left weights `(a, b, c)` at
`(4039, 4051, 4057)` and right weights `(r, s, u)` at `(4063, 4057, 4069)` satisfy
`a + b + c = 2`, `b <= a`, `r + s + u = 1`, `u <= s`.  Agreeing on the three sites
`4061` (`1 - b = 0`), `4063` (`r = 0`) and `4057` (`c = s`) is impossible. -/
theorem three_equalities_clash (a b c r s u : ℝ)
    (ha : a ≤ 1) (hs : 0 ≤ s) (hu : 0 ≤ u)
    (hL : a + b + c = 2) (hLe : b ≤ a) (hR : r + s + u = 1) (hRe : u ≤ s)
    (e4061 : 1 - b = 0) (e4063 : r = 0) (e4057 : c = s) : False := by
  linarith

/-- Room 006 `[Lean-Verified]`: the same three-equality clash with `4067` in place of `4057`
(`1 - c = 1 - s`). -/
theorem three_equalities_clash' (a b c r s u : ℝ)
    (ha : a ≤ 1) (hs : 0 ≤ s) (hu : 0 ≤ u)
    (hL : a + b + c = 2) (hLe : b ≤ a) (hR : r + s + u = 1) (hRe : u ≤ s)
    (e4061 : 1 - b = 0) (e4063 : r = 0) (e4067 : 1 - c = 1 - s) : False := by
  linarith

/-- Room 006 `[Lean-Verified]`: total absolute disagreement
`(1 - b) + r + 2 |c - s|` on the four shared units is at least `1/4`. -/
theorem total_disagreement_ge_quarter (a b c r s u : ℝ)
    (ha : a ≤ 1) (hu : 0 ≤ u)
    (hL : a + b + c = 2) (hLe : b ≤ a) (hR : r + s + u = 1) (hRe : u ≤ s)
    (hb : b ≤ 1) (hr : 0 ≤ r) :
    1 / 4 ≤ (1 - b) + r + 2 * |c - s| := by
  have h1 : 1 ≤ r + 2 * s := by linarith
  have h2 : c ≤ 2 - 2 * b := by linarith
  have h3 : s - c ≤ |c - s| := by
    have := neg_abs_le (c - s)
    linarith
  have h4 := abs_nonneg (c - s)
  linarith

/-- Room 006 `[Lean-Verified]`: sharpness.  `(a, b, c) = (3/4, 3/4, 1/2)` and
`(r, s, u) = (0, 1/2, 1/2)` meet every constraint and disagree by exactly `1/4`. -/
theorem total_disagreement_sharp :
    (3 / 4 : ℝ) + 3 / 4 + 1 / 2 = 2 ∧ (3 / 4 : ℝ) ≤ 3 / 4 ∧
    (0 : ℝ) + 1 / 2 + 1 / 2 = 1 ∧ (1 / 2 : ℝ) ≤ 1 / 2 ∧
    (1 - (3 / 4 : ℝ)) + 0 + 2 * |(1 / 2 : ℝ) - 1 / 2| = 1 / 4 := by
  refine ⟨by norm_num, by norm_num, by norm_num, by norm_num, ?_⟩
  norm_num

end ConferenceNotes.Round01.Island2C2c
