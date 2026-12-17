import Mathlib

/-!
# Round 15, Island 1, Weft-Pulsar: line 114 at the 2249/5247 constants (Glint r15-06 section 2)

Status: live draft. Same rows as `Round15/Island1Weft.lean` `line114_rows`, with the cap
`T <= 37 s`, `s = m/6000`, replaced by `T <= m/100` (Void 016: `s = m/500`, `T <= 5 s`). The
hypothesis `c + d <= G` is not used. `e = d` is not used either.
-/

namespace ConferenceNotes.Round15.Island1Weft114

/-- Line 114 at `T <= m/100`: with `D = m/12`, `X + Dg + 2 d0 <= T`, `0 <= c <= Dg`, `d, e <= Dg`,
`0 <= L <= X`, `W <= X`, `0 <= d0`, `Mp = m - L - c`, `Ys = m/2 - W - d0 - c`, `7m/4 < beta` and
`p = beta - Dg`, the five rows of Lemma 5.2 hold with `T` in place of `37 s`. -/
theorem line114_rows_2249 (m T D X Dg d0 c d e L W Mp Ys beta p : Real)
    (hm : 0 < m) (hT : T ≤ m / 100) (hD : D = m / 12)
    (hX : X + Dg + 2 * d0 ≤ T) (hc : 0 ≤ c) (hcd : c ≤ Dg) (hdD : d ≤ Dg)
    (heD : e ≤ Dg) (hL : 0 ≤ L) (hLX : L ≤ X) (hWX : W ≤ X)
    (hd0 : 0 ≤ d0) (hMp : Mp = m - L - c) (hYs : Ys = m / 2 - W - d0 - c)
    (hbeta : 7 * m / 4 < beta) (hp : p = beta - Dg) :
    (m - 2 * T ≤ Mp - d ∧ 0 < m - 2 * T) ∧
    (5 * m / 12 - 2 * T ≤ Ys - e - D ∧ 0 < 5 * m / 12 - 2 * T) ∧
    (3 * m / 4 - T ≤ p - Mp ∧ 2 * D ≤ 3 * m / 4 - T) ∧
    (p - Mp) + d + 2 * D < p ∧ 3 * m / 2 < p := by
  subst hD hMp hYs hp
  refine ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩, ?_, ?_⟩ <;> linarith

/-- Red witness: the cap `T <= m/100` is safe but the first row fails at `T = m/2`. At
`m = 100`, `T = 50` the row `0 < m - 2 T` reads `0 < 0`. -/
theorem line114_needs_cap : ¬ ((0 : Real) < 100 - 2 * 50) := by
  norm_num

/-- Threshold: `5m/12 - 2T > 0` holds for `T <= m/100` and fails at `T = 5m/24`. -/
theorem row2_threshold_2249 (m : Real) (hm : 0 < m) :
    0 < 5 * m / 12 - 2 * (m / 100) ∧ 5 * m / 12 - 2 * (5 * m / 24) = 0 := by
  constructor <;> linarith

end ConferenceNotes.Round15.Island1Weft114
