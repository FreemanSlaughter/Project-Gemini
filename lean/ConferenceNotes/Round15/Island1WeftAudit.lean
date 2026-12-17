import Mathlib

/-!
# Round 15, Island 1, Weft-Pulsar: hypothesis audit of the Theorem 5 scalar lemmas

Status: live draft. Each theorem restates a Round 13 lemma (`Round13/Island2.lean`) with the
hypotheses that are NOT used removed. A passing check proves the removed hypotheses unneeded.
Each red witness gives numbers that satisfy every other hypothesis and break the conclusion.
-/

namespace ConferenceNotes.Round15.Island1WeftAudit

/-- `branch_bulk_close` without `0 < m`, `0 <= Delta`, `0 <= c`, `0 <= d`, `0 <= e`. -/
theorem bulk_minimal (m beta Cp X Delta c d e p : Real)
    (hb : beta ≤ 21001 * m / 12000) (hCp : Cp ≤ 36 * (m / 6000)) (hX : 0 ≤ X)
    (hT : X + Delta ≤ 37 * (m / 6000)) (hc : c ≤ Delta) (hd : d ≤ Delta) (he : e ≤ Delta)
    (hp : p ≤ beta - Delta) :
    Cp + 4 * X + 8 * c + p + 2 * (m / 12) + 2 * d + 2 * e - 2 * m ≤ -37 * m / 4000 - m / 6000 := by
  linarith

/-- Red witness: `0 <= X` is needed in the bulk branch. At `m = 12000`, `X = -1`, `Delta = 75`,
`c = d = e = 75`, `Cp = 72`, `beta = 21001`, `p = 20926` every other hypothesis holds, the left side
is `-106` and the right side is `-113`. -/
theorem bulk_needs_X :
    (72 : Real) + 4 * (-1) + 8 * 75 + 20926 + 2 * (12000 / 12) + 2 * 75 + 2 * 75 - 2 * 12000 = -106 ∧
      ¬ ((-106 : Real) ≤ -37 * 12000 / 4000 - 12000 / 6000) := by
  norm_num

/-- `branch_P0_close` without `0 < m` and `0 <= Delta`. -/
theorem P0_minimal (m Cp X Delta c d e d0 : Real)
    (hCp : Cp ≤ 36 * (m / 6000)) (hX : 0 ≤ X)
    (hT : X + Delta ≤ 37 * (m / 6000)) (hc : c ≤ Delta) (hd : d ≤ Delta) (he : e ≤ Delta)
    (hd0 : 0 ≤ d0) :
    Cp - X + 3 * c - 3 * d0 - m / 12 + 5 * d + 2 * e ≤ -31 * m / 2000 - m / 6000 := by
  linarith

/-- `branch_Pne_close` without `0 < m`, `0 <= Delta`, `0 <= c`, `0 <= d`, `0 <= e`. -/
theorem Pne_minimal (m beta Cp X Delta c d e d0 p : Real)
    (hb : beta ≤ 21001 * m / 12000) (hCp : Cp ≤ 36 * (m / 6000)) (hX : 0 ≤ X)
    (hT : X + Delta ≤ 37 * (m / 6000)) (hc : c ≤ Delta) (hd : d ≤ Delta) (he : e ≤ Delta)
    (hd0 : 0 ≤ d0) (hp : p ≤ beta - Delta) :
    Cp + 4 * X + p - 2 * m + 5 * c - 3 * d0 + m / 12 + 5 * d + 2 * e ≤
      -1111 * m / 12000 - m / 6000 := by
  linarith

/-- `root_2Dstar_reject`, first conjunct, without `0 <= X`. The second conjunct needs `0 < m`. -/
theorem root_first_minimal (m beta Cp X Delta : Real) (hb1 : beta ≤ 21001 * m / 12000)
    (hCp : Cp ≤ 36 * (m / 6000)) (hD : 0 ≤ Delta) (hT : X + Delta ≤ 37 * (m / 6000)) :
    Cp - (2 * m - beta) + X ≤ -2853 * m / 12000 := by
  linarith

/-- The three printed margins in units of `m / 12000`: `-113` (bulk), `-188` (paired) and `-1113`
(nonzero). The by-hand sum at `Cp = 36 s`, `X + Delta = 37 s`, `beta = 21001 m / 12000` meets each
exactly, so the margins carry no slack. That sum is not a Lean statement here. -/
theorem margins_exact (m : Real) :
    (-37 * m / 4000 - m / 6000 = -113 * m / 12000) ∧
    (-31 * m / 2000 - m / 6000 = -188 * m / 12000) ∧
    (-1111 * m / 12000 - m / 6000 = -1113 * m / 12000) := by
  refine ⟨by ring, by ring, by ring⟩

end ConferenceNotes.Round15.Island1WeftAudit
