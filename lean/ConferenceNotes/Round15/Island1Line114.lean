import Mathlib

/-!
# Round 15, Island 1, Tessera-Kernel: line 114 at the `2249/5247` constants

Status: live draft. Scalar arithmetic only. Candidate of Void room 016, audited by Glint r15-05.
Not part of the signed Theorem 5.
-/

namespace ConferenceNotes.Round15.Island1Line114

/-- Line 114 hypothesis rows at `s = m/500`, `T <= 5 s = m/100`, `D = m/12`, with
`X + Dg + 2 d0 <= T`, `0 <= c, d, e <= Dg`, `0 <= L, W <= X`, `d0 >= 0`,
`Mp = m - L - c`, `Ys = m/2 - W - d0 - c`, `7m/4 < beta`, `p = beta - Dg`. The five rows are
those of `line114_rows` (Round 14) with `T` in place of `37 s`. -/
theorem line114_rows_2249 (m s T D X Dg d0 c d e L W Mp Ys beta p : Real)
    (hm : 0 < m) (hs : s = m / 500) (hT : T ≤ 5 * s) (hD : D = m / 12)
    (hX : X + Dg + 2 * d0 ≤ T) (hc : 0 ≤ c) (hcd : c ≤ Dg) (hdD : d ≤ Dg)
    (heD : e ≤ Dg) (hL : 0 ≤ L) (hLX : L ≤ X) (hWX : W ≤ X)
    (hd0 : 0 ≤ d0) (hMp : Mp = m - L - c) (hYs : Ys = m / 2 - W - d0 - c)
    (hbeta : 7 * m / 4 < beta) (hp : p = beta - Dg) :
    (m - 2 * T ≤ Mp - d ∧ 0 < m - 2 * T) ∧
    (5 * m / 12 - 2 * T ≤ Ys - e - D ∧ 0 < 5 * m / 12 - 2 * T) ∧
    (3 * m / 4 - T ≤ p - Mp ∧ 2 * D ≤ 3 * m / 4 - T) ∧
    (p - Mp) + d + 2 * D < p ∧ 3 * m / 2 < p := by
  subst hs hD hMp hYs hp
  refine ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩, ?_, ?_⟩ <;> linarith

/-- Red witness for the second row: row 2 needs `T < 5m/24`, which is `T < 104.1 s` at
`s = m/500`. At `T = 105 s` it fails, while at `T = 5 s` it holds. -/
theorem row2_threshold_2249 (m : Real) (hm : 0 < m) :
    5 * m / 12 - 2 * (105 * (m / 500)) < 0 ∧ 0 < 5 * m / 12 - 2 * (5 * (m / 500)) := by
  constructor <;> linarith

end ConferenceNotes.Round15.Island1Line114
